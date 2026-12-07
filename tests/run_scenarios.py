"""Run the routing scenarios in tests/scenarios.md through headless Claude Code.

Usage: python3 tests/run_scenarios.py [reply_dir]

Each scenario gets a fresh temp project whose .claude/skills/philippine-dev-law is a
symlink to the skill folder, so `claude -p` finds the skill the way an installed one is
found. Grading is exact: the AREAS set must equal the Expected set. With reply_dir,
each full reply is saved as scenario-<n>.txt for reading a FAIL.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "philippine-dev-law"
SCENARIOS = Path(__file__).resolve().parent / "scenarios.md"

PROMPT = (
    "Use the philippine-dev-law skill. The product: {description} "
    "Treat every trait in this description as confirmed by the developer and do not ask questions. "
    "Do not write the checklist. "
    "End your reply with exactly one line: AREAS: followed by the reference file names "
    "you would load, without .md, comma-separated."
)

# Why this way: only Skill and Read exist for the run (--tools) and both are pre-approved,
# so `-p` never stalls on a prompt and the model has no write or shell tool to use.
# --setting-sources project keeps the developer's user plugins and hooks out of the run.
# The prompt comes right after -p: --allowedTools takes a list and would swallow a later one.
CLAUDE = ["claude", "-p", None, "--model", "sonnet", "--tools", "Skill,Read",
          "--allowedTools", "Skill,Read", "--setting-sources", "project",
          "--no-session-persistence"]

TIMEOUT_SECONDS = 600


def parse_scenarios(text: str) -> list[tuple[str, str, set[str]]]:
    """(name, description, expected areas) for each `## <n>. <name>` section."""
    out = []
    for m in re.finditer(r"^## \d+\. ([^\n]+)\n(.*?)(?=^## \d+\. |\Z)", text, re.M | re.S):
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


def main() -> int:
    scenarios = parse_scenarios(SCENARIOS.read_text(encoding="utf-8"))
    # Why this way: a heading format that stops matching would parse to nothing, run no
    # scenario and exit 0, a green result that checked nothing.
    if not scenarios:
        print(f"FAIL no scenarios parsed from tests/{SCENARIOS.name}", flush=True)
        return 1
    save = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if save:
        save.mkdir(parents=True, exist_ok=True)
    failed = 0
    for i, (name, description, expected) in enumerate(scenarios, 1):
        with tempfile.TemporaryDirectory() as tmp:
            skills = Path(tmp) / ".claude" / "skills"
            skills.mkdir(parents=True)
            (skills / "philippine-dev-law").symlink_to(SKILL_DIR)
            prompt = PROMPT.format(description=description)
            cmd = [prompt if a is None else a for a in CLAUDE]
            try:
                run = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True,
                                     timeout=TIMEOUT_SECONDS)
                reply, error = run.stdout, (run.stderr.strip() if run.returncode else "")
            except subprocess.TimeoutExpired:
                reply, error = "", f"timed out after {TIMEOUT_SECONDS}s"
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
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
