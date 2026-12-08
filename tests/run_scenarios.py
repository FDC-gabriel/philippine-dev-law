"""Run the scenarios in tests/scenarios.md through headless Claude Code.

Usage: python3 tests/run_scenarios.py [reply_dir] [--only {routing,suggestion,runbook}] [--clean-env]

Each scenario gets a fresh temp project whose .claude/skills/ holds a symlink to each skill
folder (a copy where the OS refuses symlinks), so `claude -p` finds the skills the way
installed ones are found.

Routing scenarios (`## <n>.`) run /ph-dev-law on a description. Grading is exact: the AREAS
set must equal the Expected set.

Suggestion scenarios (`## S<n>.`) also copy tests/fixtures/sample-app/ into the project as
its code, then run /ph-dev-law and /compliance-suggest <area>. Grading: each anchor
obligation named in Expected must carry the expected result kind on the KINDS line, and
each anchor whose kind includes Steps must have its reference file's Steps line in the
reply word for word.

Runbook scenarios (`## R<n>.`) install only ph-dev-law and compliance-runbook, copy no code,
and run /compliance-runbook <situation id>. Grading: the heading of every entry the index
lists for that situation appears in the reply in index order, and each entry's Applies when
line, its Obligation text (the Duty line) and, where its reference file has one, its Steps
line appear word for word.

With reply_dir, each full reply is saved as scenario-<n>.txt (or scenario-S<n>.txt,
scenario-R<n>.txt) for reading a FAIL.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Mapping
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ph-dev-law"
SUGGEST_SKILL_DIR = ROOT / "skills" / "compliance-suggest"
RUNBOOK_SKILL_DIR = ROOT / "skills" / "compliance-runbook"
RUNBOOK_INDEX = RUNBOOK_SKILL_DIR / "situations.md"
REFERENCES = SKILL_DIR / "references"
SAMPLE_APP = Path(__file__).resolve().parent / "fixtures" / "sample-app"
SCENARIOS = Path(__file__).resolve().parent / "scenarios.md"

PROMPT = (
    "Use the ph-dev-law skill. The product: {description} "
    "Treat every trait in this description as confirmed by the developer and do not ask questions. "
    "Do not write the checklist. "
    "End your reply with exactly one line: AREAS: followed by the reference file names "
    "you would load, without .md, comma-separated."
)

SUGGEST_PROMPT = (
    "This folder is a product's repo: its README.md describes the product and its source "
    "code is in src/. Run /ph-dev-law (the ph-dev-law skill) for the product the README "
    "describes. Treat every trait the README describes as confirmed by the developer and "
    "do not ask questions. Write the full checklist. "
    "Then run /compliance-suggest {area} (the compliance-suggest skill, with the argument "
    "\"{area}\"). "
    "End your reply with exactly one line: KINDS: followed by <obligation title>=<kind> for "
    "every item in that area, separated by \"; \". Write each title word for word as the "
    "checklist shows it. The kind is Suggestion, Steps, Can't check or Already in your "
    "code; when an item gets two results, join them with +, as in Suggestion+Steps."
)

RUNBOOK_PROMPT = "Run /compliance-runbook {situation}."

RESULT_KINDS = ("Suggestion", "Steps", "Can't check", "Already in your code")


# Why this way: only the listed tools exist for the run (--tools) and all are pre-approved,
# so `-p` never stalls on a prompt and the model has no write or shell tool to use.
# --setting-sources project keeps the developer's user plugins and hooks out of the run.
# The prompt comes right after -p: --allowedTools takes a list and would swallow a later one.
def claude_cmd(prompt: str, tools: str) -> list[str]:
    return ["claude", "-p", prompt, "--model", "sonnet", "--tools", tools,
            "--allowedTools", tools, "--setting-sources", "project",
            "--no-session-persistence"]


ROUTING_TOOLS = "Skill,Read"
# Why this way: /compliance-suggest searches the code, so it also needs Grep and Glob;
# like Skill and Read they only read.
SUGGEST_TOOLS = "Skill,Read,Grep,Glob"

TIMEOUT_SECONDS = 600
# Two skills run back to back and the second searches the code.
SUGGEST_TIMEOUT_SECONDS = 1200


def parse_scenarios(text: str) -> list[tuple[str, str, set[str]]]:
    """(name, description, expected areas) for each `## <n>. <name>` section."""
    out = []
    # The lookahead stops at the next `#` or `##` heading, so scenario 5 never reads on
    # into the suggestion scenarios that follow it.
    for m in re.finditer(r"^## \d+\. ([^\n]+)\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S):
        name, body = m.group(1).strip(), m.group(2)
        desc = re.search(r"^Description:\s*(.*?)\s*^Expected:", body, re.M | re.S)
        exp = re.search(r"^Expected:\s*(.+)$", body, re.M)
        if not desc or not exp:
            raise ValueError(f"scenario {name!r} lacks a Description: paragraph or an Expected: line")
        out.append((name, " ".join(desc.group(1).split()),
                    {a.strip() for a in exp.group(1).split(",") if a.strip()}))
    return out


def parse_areas(reply: str) -> set[str] | None:
    """The area names on the last line starting `AREAS:`, or None if there is none."""
    lines = re.findall(r"^[*`\s]*AREAS:[*`\s]*(.*)$", reply, re.M)
    if not lines:
        return None
    # Why this way: tolerate formatting (backticks, a trailing full stop, a stray .md) so a
    # style slip is not a routing FAIL; the area names themselves are still compared exactly.
    names = (a.strip(" `*.").removesuffix(".md") for a in lines[-1].split(","))
    return {n for n in names if n}


# Why this way: titles hold commas and semicolons ("...mechanism; an aggrieved party..."),
# so splitting on "; " would cut one in two. `=` never appears in a title and `;` never in a
# kind, so each pair is `title=kind` up to the next `;` or the end of the line.
PAIR = re.compile(r"\s*([^=]+?)\s*=\s*([^;=]+?)\s*(?:;|$)")
NUMBER = re.compile(r"^\d+\.\s*")  # the checklist's item number before a title


def parse_suggestion_scenarios(text: str) -> list[tuple[str, str, dict[str, str]]]:
    """(name, area, {obligation title: kind}) for each `## S<n>. <name>` section."""
    out = []
    # The lookahead stops at the next `#` or `##` heading, so a section never reads on
    # into whatever follows it.
    for m in re.finditer(r"^## S\d+\. ([^\n]+)\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S):
        name, body = m.group(1).strip(), m.group(2)
        area = re.search(r"^Area:\s*(.+?)\s*$", body, re.M)
        exp = re.search(r"^Expected:\s*(.+?)\s*$", body, re.M)
        if not area or not exp:
            raise ValueError(f"scenario {name!r} lacks an Area: line or an Expected: line")
        if PAIR.sub("", exp.group(1)).strip():
            raise ValueError(f"scenario {name!r}: Expected: is not `title=kind` pairs")
        out.append((name, area.group(1), dict(PAIR.findall(exp.group(1)))))
    return out


# Why this way: the index is read by this parser and, in the skill, by the model, so it stays
# plain: `## <id> — <name>` (U+2014), `Triggers:`, an optional `About:`, then `<n>. <stem> | <title>`.
# A title may hold commas and semicolons but the stem never holds a space, so the first ` | `
# splits an entry.
SITUATION_HEADING = re.compile(r"^## ([a-z][a-z0-9-]*) — (\S.*)$")
SITUATION_ENTRY = re.compile(r"^(\d+)\. ([a-z][a-z-]*) \| (\S.*)$")


def parse_situations(text: str) -> dict[str, dict]:
    """{id: {name, triggers, about, entries}} for each `## <id> — <name>` section, in file order.

    `triggers` are lower-cased; `entries` are (reference file stem, `### ` title) in the
    order written. Text before the first `## ` heading is ignored. Raises ValueError for a
    repeated id, for any line in a section that is not Triggers:, About: or an entry, and for an
    entry whose number is not one more than the one before it (the first is 1), so a typo
    cannot drop an entry silently.
    """
    out: dict[str, dict] = {}
    current = None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if raw.startswith("## "):
            m = SITUATION_HEADING.match(line)
            if not m:
                raise ValueError(f"line {number}: not `## <id> — <name>`: {raw!r}")
            if m[1] in out:
                raise ValueError(f"line {number}: situation {m[1]!r} appears twice")
            current = out[m[1]] = {"name": m[2].strip(), "triggers": [], "about": None,
                                   "entries": []}
        elif current is None or not line:
            continue
        elif line.startswith("Triggers:") and not current["triggers"]:
            current["triggers"] = [t.strip().lower() for t in line[len("Triggers:"):].split(",")
                                   if t.strip()]
        elif line.startswith("About:") and current["about"] is None:
            current["about"] = line[len("About:"):].strip()
        else:
            entry = SITUATION_ENTRY.match(line)
            # Why this way: raise, never skip, a line that fits no pattern. A typo such as
            # `1. payments - Title` would otherwise drop the entry and every test would pass.
            if not entry:
                raise ValueError(f"line {number}: not Triggers:, About: or an entry "
                                 f"(`<n>. <stem> | <title>`), or repeated: {raw!r}")
            # Why this way: the model follows the numbers and the page copies them, so a
            # skipped or repeated number would put an entry in the wrong place unseen.
            if int(entry[1]) != len(current["entries"]) + 1:
                raise ValueError(f"line {number}: entry numbered {entry[1]}, expected "
                                 f"{len(current['entries']) + 1}: {raw!r}")
            current["entries"].append((entry[2], entry[3]))
    return out


def parse_runbook_scenarios(text: str) -> list[tuple[str, str]]:
    """(name, situation id) for each `## R<n>. <name>` section."""
    out = []
    # The lookahead stops at the next `#` or `##` heading, so a section never reads on
    # into whatever follows it.
    for m in re.finditer(r"^## R\d+\. ([^\n]+)\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S):
        name, body = m.group(1).strip(), m.group(2)
        situation = re.search(r"^Situation:\s*(\S+)\s*$", body, re.M)
        if not situation:
            raise ValueError(f"scenario {name!r} lacks a `Situation: <id>` line")
        out.append((name, situation.group(1)))
    return out


def parse_kinds(reply: str) -> dict[str, str] | None:
    """{obligation title: kind} from the last line starting `KINDS:`, or None if none."""
    lines = re.findall(r"^[*`\s]*KINDS:[*`\s]*(.*)$", reply, re.M)
    if not lines:
        return None
    # Why this way: same tolerance as parse_areas (backticks, bold, a trailing full stop),
    # plus a curly apostrophe in "Can't check" and the checklist's item number before a
    # title ("3. Penalties under the Act"); titles and kinds are still compared exactly.
    line = lines[-1].replace("’", "'").strip(" `*.")
    return {NUMBER.sub("", t.strip(" `*")): k.strip(" `*") for t, k in PAIR.findall(line)}


def kind_parts(kind: str) -> set[str]:
    """The results of a mixed item, written `Suggestion+Steps` or `Suggestion and Steps`."""
    return {k.strip() for k in re.split(r"\+|\s+and\s+", kind)}


def kinds_match(expected: str, got: str) -> bool:
    """A mixed item's kind matches in any order."""
    return kind_parts(expected) == kind_parts(got)


def reference_steps(area: str, title: str, references: Path = REFERENCES) -> str:
    """The text after `- **Steps:** ` under `### <title>` in the file titled `# <area>`.

    Raises ValueError when the file, the title or its Steps line is missing: that is a
    mistake in scenarios.md, not something a model got wrong.
    """
    for path in sorted(references.glob("*.md")):
        if f"# {area}" in path.read_text(encoding="utf-8").splitlines():
            steps = reference_field(path.stem, title, "Steps", references)
            if steps is None:
                raise ValueError(f"{title!r} in {path.name} has no Steps line")
            return steps
    raise ValueError(f"no reference file has the title `# {area}`")


def reference_field(stem: str, title: str, field: str,
                    references: Path = REFERENCES) -> str | None:
    """The text after `- **<field>:** ` under `### <title>` in references/<stem>.md, or None.

    None means the obligation has no such field (Steps is optional). Raises ValueError when
    the file or the title is missing: that is a mistake in the index, not something a model
    got wrong.
    """
    path = references / f"{stem}.md"
    if not path.is_file():
        raise ValueError(f"no reference file {path.name}")
    lines = path.read_text(encoding="utf-8").splitlines()
    if f"### {title}" not in lines:
        raise ValueError(f"no `### {title}` heading in {path.name}")
    label = f"- **{field}:** "
    for line in lines[lines.index(f"### {title}") + 1:]:
        if line.startswith("#"):
            break
        if line.startswith(label):
            return line[len(label):].strip()
    return None


def steps_copied(reply: str, steps: str) -> bool:
    """True when the reply holds `steps` word for word, line breaks and spacing aside."""
    return " ".join(steps.split()) in " ".join(reply.split())


def first_missing_title(reply: str, titles: list[str]) -> str | None:
    """The first title not found in the reply after the one before it (spacing aside), or None."""
    text, at = " ".join(reply.split()), 0
    for title in titles:
        title = " ".join(title.split())
        found = text.find(title, at)
        if found < 0:
            return title
        at = found + len(title)
    return None


def runbook_problems(reply: str, entries: list[tuple[str, str]],
                     references: Path = REFERENCES) -> list[str]:
    """What is wrong with a runbook reply, for the index's (file stem, title) entries."""
    problems = []
    # Why this way: the titles are searched only after the `Runbook:` header line, for two
    # reasons. A stale-steps warning at the top of the page can name entries in order and would
    # satisfy the search even when the entries below are in the wrong order. And a reply with no
    # header at all is a FAIL of its own: without this check the split would leave the whole
    # reply to be graded, warning included, and the missing header would go unreported.
    if "Runbook:" not in reply:
        problems.append("page header missing: no `Runbook:` line")
    missing = first_missing_title(reply.split("Runbook:", 1)[-1],
                                  [title for _stem, title in entries])
    if missing is not None:
        problems.append(f"{missing}: heading missing or out of index order")
    # Why this way: Applies when, the Obligation (shown as the Duty line, with the deadlines)
    # and Steps are copied to every developer word for word, so each entry's line must be in
    # the reply. Steps is optional in a reference file; the other two are not.
    for stem, title in entries:
        for field in ("Applies when", "Obligation", "Steps"):
            text = reference_field(stem, title, field, references)
            if text is not None and not steps_copied(reply, text):
                problems.append(f"{title}: {field} text missing or not word for word")
    return problems


# Why this way: run from inside Claude Code or the Claude desktop app, the child inherits the
# host session's settings (its API base URL, host auth refresh, child-session flags), cannot
# use or renew the developer's own CLI login, and fails with "OAuth session expired and could
# not be refreshed". Opt-in, not automatic, so it never strips a deliberate ANTHROPIC_API_KEY.
def child_env(environ: Mapping[str, str], clean: bool) -> dict[str, str] | None:
    """The environment for `claude -p`: None inherits; clean drops CLAUDE*/ANTHROPIC* variables."""
    if not clean:
        return None
    return {k: v for k, v in environ.items()
            if not k.upper().startswith(("CLAUDE", "ANTHROPIC"))}


def run_headless(prompt: str, tools: str, timeout: int, skills: list[Path],
                 code: Path | None = None, clean_env: bool = False) -> tuple[str, str]:
    """(reply, error) from one `claude -p` run in a fresh temp project.

    The project's .claude/skills/ holds a symlink to each skill folder, or a copy where the
    OS refuses symlinks; with `code`, a copy of that folder is the project's own files.
    With `clean_env`, the child runs without the CLAUDE*/ANTHROPIC* variables (see child_env).
    """
    with tempfile.TemporaryDirectory() as tmp:
        if code:
            shutil.copytree(code, tmp, dirs_exist_ok=True)
        skills_dir = Path(tmp) / ".claude" / "skills"
        skills_dir.mkdir(parents=True)
        for skill in skills:
            try:
                (skills_dir / skill.name).symlink_to(skill)
            except OSError:
                # Why this way: the copy installs identical files; only the link fails (WinError 1314)
                shutil.copytree(skill, skills_dir / skill.name)
        try:
            # Why this way: Claude writes UTF-8, but text=True alone decodes with the locale
            # (cp1252 on Windows): "’" turns into mojibake and a byte such as 0x9D raises
            # UnicodeDecodeError, which would lose the paid reply.
            run = subprocess.run(claude_cmd(prompt, tools), cwd=tmp, capture_output=True,
                                 text=True, encoding="utf-8", timeout=timeout,
                                 env=child_env(os.environ, clean_env))
            return run.stdout, (run.stderr.strip() if run.returncode else "")
        except subprocess.TimeoutExpired:
            return "", f"timed out after {timeout}s"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Run the scenarios in tests/scenarios.md.")
    ap.add_argument("reply_dir", nargs="?", type=Path,
                    help="save each full reply here as scenario-<n>.txt / scenario-S<n>.txt / "
                         "scenario-R<n>.txt")
    ap.add_argument("--only", choices=("routing", "suggestion", "runbook"),
                    help="run only that kind of scenario (default: all three)")
    ap.add_argument("--clean-env", action="store_true",
                    help="run claude without the CLAUDE*/ANTHROPIC* environment variables")
    return ap.parse_args(argv)


def main() -> int:
    args = parse_args()
    # Why this way: redirected output on Windows is cp1252, and a reply title or a
    # curly apostrophe in a FAIL line would raise UnicodeEncodeError after a paid run.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    text = SCENARIOS.read_text(encoding="utf-8")
    want_routing, want_suggestion, want_runbook = (
        args.only in (None, kind) for kind in ("routing", "suggestion", "runbook"))
    scenarios = parse_scenarios(text) if want_routing else []
    suggestions = parse_suggestion_scenarios(text) if want_suggestion else []
    runbooks = parse_runbook_scenarios(text) if want_runbook else []
    # Why this way: a heading format that stops matching would parse to nothing, run no
    # scenario and exit 0, a green result that checked nothing. Only the selected kinds count.
    if ((want_routing and not scenarios) or (want_suggestion and not suggestions)
            or (want_runbook and not runbooks)):
        print(f"FAIL no scenarios parsed from tests/{SCENARIOS.name}", flush=True)
        return 1
    save = args.reply_dir
    if save:
        save.mkdir(parents=True, exist_ok=True)
    failed = 0
    for i, (name, description, expected) in enumerate(scenarios, 1):
        prompt = PROMPT.format(description=description)
        reply, error = run_headless(prompt, ROUTING_TOOLS, TIMEOUT_SECONDS, [SKILL_DIR],
                                    clean_env=args.clean_env)
        if save:
            (save / f"scenario-{i}.txt").write_text(reply, encoding="utf-8")
        got = parse_areas(reply)
        if got == expected and not error:
            print(f"PASS {name}", flush=True)
        else:
            failed += 1
            shown = "no AREAS line" if got is None else sorted(got)
            print(f"FAIL {name}: expected {sorted(expected)} got {shown}"
                  + (f" ({error})" if error else ""), flush=True)
    for i, (name, area, anchors) in enumerate(suggestions, 1):
        reply, error = run_headless(
            SUGGEST_PROMPT.format(area=area), SUGGEST_TOOLS, SUGGEST_TIMEOUT_SECONDS,
            [SKILL_DIR, SUGGEST_SKILL_DIR], code=SAMPLE_APP,
            clean_env=args.clean_env)
        if save:
            (save / f"scenario-S{i}.txt").write_text(reply, encoding="utf-8")
        got = parse_kinds(reply)
        wrong = ["no KINDS line"] if got is None else [
            f"{title}: expected {kind}, got {got.get(title, 'nothing')}"
            for title, kind in anchors.items()
            if title not in got or not kinds_match(kind, got[title])]
        # Steps text is copied to every developer word for word, so the reply must hold
        # each Steps anchor's line from the reference file.
        wrong += [f"{title}: Steps text missing or not word for word"
                  for title, kind in anchors.items()
                  if "Steps" in kind_parts(kind)
                  and not steps_copied(reply, reference_steps(area, title))]
        if not wrong and not error:
            print(f"PASS {name}", flush=True)
        else:
            failed += 1
            print(f"FAIL {name}: " + "; ".join(wrong) + (f" ({error})" if error else ""),
                  flush=True)
    situations = parse_situations(RUNBOOK_INDEX.read_text(encoding="utf-8")) if runbooks else {}
    for i, (name, situation) in enumerate(runbooks, 1):
        # No code is copied in: the skill stands alone and must never need the developer's code.
        # Why this way: same tools and time as the suggestion runs; police-order pages reach
        # ~65,000 characters, breach ~32,000.
        reply, error = run_headless(
            RUNBOOK_PROMPT.format(situation=situation), SUGGEST_TOOLS, SUGGEST_TIMEOUT_SECONDS,
            [SKILL_DIR, RUNBOOK_SKILL_DIR], clean_env=args.clean_env)
        if save:
            (save / f"scenario-R{i}.txt").write_text(reply, encoding="utf-8")
        wrong = runbook_problems(reply, situations[situation]["entries"])
        if not wrong and not error:
            print(f"PASS {name}", flush=True)
        else:
            failed += 1
            print(f"FAIL {name}: " + "; ".join(wrong) + (f" ({error})" if error else ""),
                  flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
