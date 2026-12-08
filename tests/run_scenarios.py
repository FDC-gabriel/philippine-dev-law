"""Run the scenarios in tests/scenarios.md through headless Claude Code.

Usage: python3 tests/run_scenarios.py [reply_dir]

Each scenario gets a fresh temp project whose .claude/skills/ holds symlinks to the skill
folders, so `claude -p` finds the skills the way installed ones are found.

Routing scenarios (`## <n>.`) run /ph-dev-law on a description. Grading is exact: the AREAS
set must equal the Expected set.

Suggestion scenarios (`## S<n>.`) also copy tests/fixtures/sample-app/ into the project as
its code, then run /ph-dev-law and /compliance-suggest <area>. Grading: each anchor
obligation named in Expected must carry the expected result kind on the KINDS line, and
each anchor whose kind includes Steps must have its reference file's Steps line in the
reply word for word.

With reply_dir, each full reply is saved as scenario-<n>.txt (or scenario-S<n>.txt) for
reading a FAIL.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ph-dev-law"
SUGGEST_SKILL_DIR = ROOT / "skills" / "compliance-suggest"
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
        lines = path.read_text(encoding="utf-8").splitlines()
        if f"# {area}" not in lines:
            continue
        if f"### {title}" not in lines:
            raise ValueError(f"no `### {title}` heading in {path.name}")
        for line in lines[lines.index(f"### {title}") + 1:]:
            if line.startswith("#"):
                break
            if line.startswith("- **Steps:** "):
                return line[len("- **Steps:** "):].strip()
        raise ValueError(f"{title!r} in {path.name} has no Steps line")
    raise ValueError(f"no reference file has the title `# {area}`")


def steps_copied(reply: str, steps: str) -> bool:
    """True when the reply holds `steps` word for word, line breaks and spacing aside."""
    return " ".join(steps.split()) in " ".join(reply.split())


def run_headless(prompt: str, tools: str, timeout: int, skills: list[Path],
                 code: Path | None = None) -> tuple[str, str]:
    """(reply, error) from one `claude -p` run in a fresh temp project.

    The project's .claude/skills/ holds a symlink to each skill folder; with `code`, a
    copy of that folder is the project's own files.
    """
    with tempfile.TemporaryDirectory() as tmp:
        if code:
            shutil.copytree(code, tmp, dirs_exist_ok=True)
        skills_dir = Path(tmp) / ".claude" / "skills"
        skills_dir.mkdir(parents=True)
        for skill in skills:
            (skills_dir / skill.name).symlink_to(skill)
        try:
            # Why this way: Claude writes UTF-8, but text=True alone decodes with the locale
            # (cp1252 on Windows): "’" turns into mojibake and a byte such as 0x9D raises
            # UnicodeDecodeError, which would lose the paid reply.
            run = subprocess.run(claude_cmd(prompt, tools), cwd=tmp, capture_output=True,
                                 text=True, encoding="utf-8", timeout=timeout)
            return run.stdout, (run.stderr.strip() if run.returncode else "")
        except subprocess.TimeoutExpired:
            return "", f"timed out after {timeout}s"


def main() -> int:
    # Why this way: redirected output on Windows is cp1252, and a reply title or a
    # curly apostrophe in a FAIL line would raise UnicodeEncodeError after a paid run.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    text = SCENARIOS.read_text(encoding="utf-8")
    scenarios = parse_scenarios(text)
    suggestions = parse_suggestion_scenarios(text)
    # Why this way: a heading format that stops matching would parse to nothing, run no
    # scenario and exit 0, a green result that checked nothing.
    if not scenarios or not suggestions:
        print(f"FAIL no scenarios parsed from tests/{SCENARIOS.name}", flush=True)
        return 1
    save = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if save:
        save.mkdir(parents=True, exist_ok=True)
    failed = 0
    for i, (name, description, expected) in enumerate(scenarios, 1):
        prompt = PROMPT.format(description=description)
        reply, error = run_headless(prompt, ROUTING_TOOLS, TIMEOUT_SECONDS, [SKILL_DIR])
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
            [SKILL_DIR, SUGGEST_SKILL_DIR], code=SAMPLE_APP)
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
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
