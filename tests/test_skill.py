import os
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

# Why this way: `python3 -m unittest tests.test_skill` does not put tests/ on the path,
# so the runner is added by hand; `discover -s tests` finds it either way.
sys.path.insert(0, str(Path(__file__).resolve().parent))

import run_scenarios  # noqa: E402

SKILL_DIR = Path(__file__).resolve().parent.parent / "skills" / "ph-dev-law"
SKILL = SKILL_DIR / "SKILL.md"
REFERENCES = SKILL_DIR / "references"
# Why this way: built like SKILL_DIR, as a sibling folder; the skill reads the
# references through ../ph-dev-law/, so the two folders must stay side by side.
SUGGEST_SKILL = (Path(__file__).resolve().parent.parent
                 / "skills" / "compliance-suggest" / "SKILL.md")
RUNBOOK_INDEX = (Path(__file__).resolve().parent.parent
                 / "skills" / "compliance-runbook" / "situations.md")
RUNBOOK_SKILL = (Path(__file__).resolve().parent.parent
                 / "skills" / "compliance-runbook" / "SKILL.md")

# Global Constraints: the nine trait IDs every file agrees on.
TRAITS = {
    "personal-info", "location", "people-media", "user-posts", "minors",
    "sells-online", "moves-money", "earns-income", "third-party-assets",
}

DISCLAIMER = ("Information, not legal advice. Law text is as first enacted; "
              "known amendments are noted.")

# Spec §6.2: the routing table, trait ID -> the reference files it loads.
ROUTING = {
    "personal-info": {"personal-data.md"},
    "location": {"personal-data.md"},
    "people-media": {"personal-data.md", "user-content.md"},
    "user-posts": {"user-content.md"},
    "minors": {"user-content.md", "personal-data.md"},
    "sells-online": {"online-selling.md"},
    "moves-money": {"payments.md", "online-selling.md"},
    "earns-income": {"business-tax.md"},
    "third-party-assets": {"ip-licences.md"},
}

REQUIRED_SENTENCES = [
    "Does it earn money in any way?",
    "Does it collect any data about users, including analytics or crash reports?",
    "Could users be under 18?",
    DISCLAIMER,
    "quoting is unavailable",
    "If no manifest file is recognised, ask for the traits directly.",
    "Never say or imply that the product is compliant, legal or safe.",
    "Every reply starts with the disclaimer line, word for word.",
    "Write nothing before the disclaimer line: no greeting, status or plan.",
    "Number the items across the whole answer, so \"expand 7\" names one item.",
    "Expand shows one area per reply.",
    "If you have no search tool, read the whole file, in parts, and read every part.",
    "Never fetch `ra/1997/8424/sec-018.md`, from any field that links it "
    "(Cite, Read or Changes).",
    "Give the E-Library link and say quoting is unavailable for that provision.",
    "the conditions, exceptions, amounts and deadlines the one-sentence summaries "
    "leave out (expand an item and read its cited provisions before acting)",
]

TICKED = re.compile(r"`([a-z][a-z-]*)`")
# The backticked tokens, comma-separated, right after the field name.
LEADING_TRAITS = re.compile(r"- \*\*Applies when:\*\* ((?:`[a-z][a-z-]*`(?:,\s*)?)+)")


def skill_text() -> str:
    return SKILL.read_text(encoding="utf-8")


def routing_rows(text: str):
    """(first cell, second cell) of every table row, header and rule rows included."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                rows.append((cells[0], cells[1]))
    return rows


def routing_pairs(text: str):
    """(trait ID, set of file names) for each ID in a table row's first column.

    A row with two IDs gives two pairs, so a stray ID is counted, not hidden.
    """
    pairs = []
    for first, loads in routing_rows(text):
        files = set(re.findall(r"references/([a-z-]+\.md)", loads))
        pairs.extend((trait, files) for trait in TICKED.findall(first))
    return pairs


def applies_when_traits() -> dict:
    """Backticked tokens in each reference file's `Applies when` fields."""
    found = {}
    for path in sorted(REFERENCES.glob("*.md")):
        tokens = set()
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("- **Applies when:**"):
                tokens.update(TICKED.findall(line))
        found[path.name] = tokens
    return found


class SkillTests(unittest.TestCase):
    def test_front_matter(self):
        text = skill_text()
        self.assertTrue(text.startswith("---\n"), "SKILL.md must open with front matter")
        front = text.split("\n---\n", 1)[0]
        name = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(name, "front matter has no name")
        self.assertEqual(name.group(1), "ph-dev-law")
        description = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(description, "front matter has no one-line description")
        value = description.group(1).strip("\"'")
        self.assertLessEqual(len(value), 1024)
        self.assertIn("Philippine", value)

    def test_under_300_lines(self):
        self.assertLess(len(skill_text().splitlines()), 300)

    def test_routing_table_files_exist(self):
        named = set(re.findall(r"references/([a-z-]+)\.md", skill_text()))
        on_disk = {p.stem for p in REFERENCES.glob("*.md")}
        self.assertEqual(len(on_disk), 6)
        for name in sorted(named):
            self.assertTrue((REFERENCES / f"{name}.md").is_file(),
                            f"SKILL.md names references/{name}.md, which is missing")
        self.assertEqual(named, on_disk, "SKILL.md must name all six reference files")

    def test_trait_ids_match(self):
        # Ruling 5: trait IDs are the backticked tokens in the first column only.
        table_ids = set()
        for first, _loads in routing_rows(skill_text()):
            table_ids.update(TICKED.findall(first))
        self.assertEqual(table_ids, TRAITS)
        found = applies_when_traits()
        self.assertEqual(len(found), 6)
        for name, tokens in found.items():
            self.assertLessEqual(tokens, TRAITS, f"{name}: unknown trait ID in Applies when")

    def test_every_applies_when_names_a_trait(self):
        # The compact answer shows trait IDs, so an obligation whose Applies when
        # names none would read "applies because:" with nothing after it. SKILL.md
        # reads the backticked tokens at the START of the line, so a trait ID only
        # later in the scope text does not count.
        for path in sorted(REFERENCES.glob("*.md")):
            lines = path.read_text(encoding="utf-8").splitlines()
            for number, line in enumerate(lines, 1):
                if line.startswith("- **Applies when:**"):
                    lead = LEADING_TRAITS.match(line)
                    self.assertTrue(lead and set(TICKED.findall(lead[1])) & TRAITS,
                                    f"{path.name}:{number}: Applies when starts with no "
                                    "trait ID")

    def test_scenarios_parse(self):
        scenarios = run_scenarios.parse_scenarios(
            run_scenarios.SCENARIOS.read_text(encoding="utf-8"))
        self.assertEqual(len(scenarios), 5)
        stems = {p.stem for p in REFERENCES.glob("*.md")}
        for name, _description, expected in scenarios:
            self.assertTrue(expected, f"{name}: empty Expected set")
            self.assertLessEqual(expected, stems, f"{name}: Expected names an unknown area")

    def test_routing_matches_spec(self):
        pairs = routing_pairs(skill_text())
        self.assertEqual(len(pairs), len(TRAITS), "one row and one trait ID per table row")
        self.assertEqual(dict(pairs), ROUTING)

    def test_table_routes_every_applies_when_trait(self):
        # A trait named in a file's Applies when must load that file, or the
        # obligation can never be reached by that trait.
        routed = dict(routing_pairs(skill_text()))
        for name, tokens in applies_when_traits().items():
            for trait in sorted(tokens):
                self.assertIn(name, routed.get(trait, set()),
                              f"`{trait}` is in {name} Applies when but does not load it")

    def test_required_sentences(self):
        text = skill_text()
        for sentence in REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence):
                self.assertIn(sentence, text)


# Why this way: like REQUIRED_SENTENCES above, each string is a promise of the skill
# that a "simplifying" edit could drop without any other test noticing. The last one
# came from review: three reviews caught a conditional duty turned into unconditional
# advice, so the skill must carry the condition into the suggestion.
SUGGEST_REQUIRED_SENTENCES = [
    DISCLAIMER,
    "Can't check",
    "Already in your code",
    "Never edit, create or delete a file.",
    "Never send code, file contents or the product description to the law database "
    "or any other service.",
    "If no /ph-dev-law checklist is in this conversation, ask the developer to run "
    "/ph-dev-law first and stop.",
    "If ../ph-dev-law/references/ is missing, say to install ph-dev-law too and stop.",
    "One area per reply.",
    "When an item's In code line names a condition, the suggestion starts with that "
    "condition.",
]


class SuggestSkillTest(unittest.TestCase):
    def text(self) -> str:
        return SUGGEST_SKILL.read_text(encoding="utf-8")

    def test_front_matter(self):
        text = self.text()
        self.assertTrue(text.startswith("---\n"), "SKILL.md must open with front matter")
        front = text.split("\n---\n", 1)[0]
        name = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(name, "front matter has no name")
        self.assertEqual(name.group(1), "compliance-suggest")
        description = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(description, "front matter has no one-line description")
        value = description.group(1).strip("\"'")
        self.assertLessEqual(len(value), 1024)
        self.assertIn("Philippine", value)

    def test_under_300_lines(self):
        self.assertLess(len(self.text().splitlines()), 300)

    def test_required_sentences(self):
        text = self.text()
        for sentence in SUGGEST_REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence):
                self.assertIn(sentence, text)


class SuggestionScenarioTests(unittest.TestCase):
    """The sample-app scenarios: their format, their anchors and the reply parser."""

    def scenarios(self):
        return run_scenarios.parse_suggestion_scenarios(
            run_scenarios.SCENARIOS.read_text(encoding="utf-8"))

    def test_parse_kinds(self):
        # Titles hold commas and semicolons, so the split must key on `=` and the kind.
        reply = (
            "Information, not legal advice.\n"
            "KINDS: stale line=Steps\n"
            "More text.\n"
            "KINDS: Let data subjects suspend, withdraw, block or remove their data=Suggestion; "
            "Provide a complaint or reporting mechanism; an aggrieved party must use it "
            "first=Suggestion+Steps; Penalties under the Act=Can't check; "
            "Meet a lawful-processing condition=Already in your code\n")
        self.assertEqual(run_scenarios.parse_kinds(reply), {
            "Let data subjects suspend, withdraw, block or remove their data": "Suggestion",
            "Provide a complaint or reporting mechanism; an aggrieved party must use it first":
                "Suggestion+Steps",
            "Penalties under the Act": "Can't check",
            "Meet a lawful-processing condition": "Already in your code",
        })
        # A style slip is not a FAIL: backticks, bold, a trailing full stop, a curly apostrophe.
        self.assertEqual(
            run_scenarios.parse_kinds("**`KINDS: A, b=Steps; C=Can’t check.`**"),
            {"A, b": "Steps", "C": "Can't check"})
        self.assertIsNone(run_scenarios.parse_kinds("No kinds here.\nAREAS: personal-data\n"))

    def test_kinds_compared_as_a_set(self):
        self.assertTrue(run_scenarios.kinds_match("Suggestion+Steps", "Steps + Suggestion"))
        self.assertFalse(run_scenarios.kinds_match("Suggestion+Steps", "Suggestion"))
        self.assertFalse(run_scenarios.kinds_match("Steps", "Can't check"))

    def test_parse_kinds_drops_a_leading_item_number(self):
        # The checklist numbers its items, and the model sometimes keeps the number.
        self.assertEqual(
            run_scenarios.parse_kinds(
                "KINDS: 3. Penalties under the Act=Can't check; "
                "12. Let data subjects suspend, withdraw or remove their data=Suggestion; "
                "Plain title=Steps"),
            {"Penalties under the Act": "Can't check",
             "Let data subjects suspend, withdraw or remove their data": "Suggestion",
             "Plain title": "Steps"})

    def test_kinds_may_be_joined_by_and(self):
        self.assertTrue(run_scenarios.kinds_match("Suggestion+Steps", "Suggestion and Steps"))
        self.assertTrue(run_scenarios.kinds_match("Suggestion+Steps", "Steps and Suggestion"))
        self.assertTrue(run_scenarios.kinds_match("Already in your code+Steps",
                                                   "Already in your code and Steps"))
        self.assertFalse(run_scenarios.kinds_match("Suggestion+Steps",
                                                    "Suggestion and Can't check"))
        self.assertFalse(run_scenarios.kinds_match("Steps", "Steps and Suggestion"))
        self.assertEqual(
            run_scenarios.parse_kinds("KINDS: A=Suggestion and Steps; B=Steps"),
            {"A": "Suggestion and Steps", "B": "Steps"})

    def test_reference_steps_reads_the_line_under_the_title(self):
        # CRLF, like the reference files in a Windows working tree.
        files = {
            "a.md": ("---\r\nlast-checked: 2026-12-08\r\n---\r\n# Area A\r\n\r\nIntro.\r\n\r\n"
                     "### One\r\n- **In code:** none (outside code) — x\r\n"
                     "- **Steps:** 1. Do one. (checked 2026-12-08)\r\n\r\n"
                     "### Two\r\n- **Summary:** Two.\r\n"
                     "- **Steps:** 1. Do two. (checked 2026-12-08)\r\n"
                     "- **Read:** none\r\n\r\n"
                     "### Three\r\n- **Summary:** No steps here.\r\n"),
            "b.md": "# Area B\n\n### One\n- **Steps:** 1. Other. (checked 2026-12-08)\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                (Path(tmp) / name).write_bytes(text.encode("utf-8"))

            def steps(area, title):
                return run_scenarios.reference_steps(area, title, Path(tmp))

            self.assertEqual(steps("Area A", "One"), "1. Do one. (checked 2026-12-08)")
            self.assertEqual(steps("Area A", "Two"), "1. Do two. (checked 2026-12-08)")
            self.assertEqual(steps("Area B", "One"), "1. Other. (checked 2026-12-08)")
            # Each of these is a mistake in scenarios.md, not a model failure, so it raises.
            for area, title in (("Area A", "Three"), ("Area A", "Four"), ("Area C", "One")):
                with self.subTest(area=area, title=title):
                    with self.assertRaises(ValueError):
                        steps(area, title)

    def test_steps_copy_is_compared_after_squeezing_whitespace(self):
        steps = "1. Open [the page](https://www.bir.gov.ph/a). 2. File it. (checked 2026-12-08)"
        copied = run_scenarios.steps_copied
        self.assertTrue(copied(steps, steps))
        self.assertTrue(copied(
            "- 5. Title — Steps\n  1. Open [the page](https://www.bir.gov.ph/a).\n"
            "  2. File it.   (checked 2026-12-08)\n", steps))
        # A cut, a dropped date and a changed link are not copies.
        self.assertFalse(copied("1. Open [the page](https://www.bir.gov.ph/a).", steps))
        self.assertFalse(copied(
            "1. Open [the page](https://www.bir.gov.ph/a). 2. File it.", steps))
        self.assertFalse(copied(
            "1. Open [the page](https://www.bir.gov.ph/b). 2. File it. (checked 2026-12-08)",
            steps))

    def test_every_steps_anchor_has_a_steps_line_to_copy(self):
        seen = 0
        for name, area, anchors in self.scenarios():
            for title, kind in anchors.items():
                if "Steps" in re.split(r"\+|\s+and\s+", kind):
                    seen += 1
                    with self.subTest(scenario=name, title=title):
                        steps = run_scenarios.reference_steps(area, title)
                        self.assertTrue(steps.startswith("1. "), steps[:40])
                        self.assertTrue(run_scenarios.steps_copied(steps, steps))
        self.assertGreaterEqual(seen, 3)

    def test_suggestion_scenarios_parse(self):
        scenarios = self.scenarios()
        self.assertEqual(len(scenarios), 2)
        # Area name (the file's `#` title) -> the headings of that file.
        headings = {}
        for path in REFERENCES.glob("*.md"):
            lines = path.read_text(encoding="utf-8").splitlines()
            area = next(l[2:] for l in lines if l.startswith("# "))
            headings[area] = {l[4:] for l in lines if l.startswith("### ")}
        self.assertEqual(len(headings), 6)
        for name, area, anchors in scenarios:
            with self.subTest(scenario=name):
                self.assertIn(area, headings, f"{name}: Area is not one of the six areas")
                self.assertGreaterEqual(len(anchors), 3)
                for title, kind in anchors.items():
                    self.assertIn(title, headings[area],
                                  f"{name}: no `### ` heading {title!r} in {area}")
                    for part in kind.split("+"):
                        self.assertIn(part.strip(), run_scenarios.RESULT_KINDS,
                                      f"{name}: unknown kind {kind!r} for {title!r}")

    def test_headless_output_decoded_as_utf8(self):
        # Without encoding=, text=True decodes with the locale (cp1252 on the owner's
        # machine): a curly apostrophe arrives as mojibake and a byte such as 0x9D raises
        # UnicodeDecodeError, which would lose a paid reply. No Claude run, no symlinks.
        seen = {}

        def fake_run(cmd, **kwargs):
            seen.update(kwargs)
            return types.SimpleNamespace(stdout="", stderr="", returncode=0)

        with mock.patch.object(run_scenarios.subprocess, "run", fake_run):
            run_scenarios.run_headless("prompt", "Skill,Read", 5, [])
        self.assertEqual(seen.get("encoding"), "utf-8")
        # The default inherits the environment: --clean-env is opt-in at the call too.
        self.assertIsNone(seen.get("env"))

    def test_routing_parser_ignores_suggestion_scenarios(self):
        text = run_scenarios.SCENARIOS.read_text(encoding="utf-8")
        routing = run_scenarios.parse_scenarios(text)
        self.assertEqual([name for name, _d, _e in routing], [
            "Free hazard-report map app", "Online store for local sellers",
            "Free chat app aimed at teenagers", "Offline single-player game on the Play Store",
            "Invoicing tool for Philippine freelancers"])
        for _name, description, expected in routing:
            self.assertNotIn("Area:", description)
            self.assertLessEqual(expected, {p.stem for p in REFERENCES.glob("*.md")})


class RunnerOptionTests(unittest.TestCase):
    """Runner options that touch the environment, not Claude: no `claude` call, no real symlink."""

    def test_child_env_drops_claude_and_anthropic_variables(self):
        environ = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": "s", "ANTHROPIC_BASE_URL": "u",
                   "anthropic_x": "k", "PATH": "/bin", "HOME": "/home/me"}
        self.assertEqual(run_scenarios.child_env(environ, True),
                         {"PATH": "/bin", "HOME": "/home/me"})

    def test_child_env_inherits_when_not_clean(self):
        self.assertIsNone(run_scenarios.child_env({"CLAUDECODE": "1"}, False))

    def test_run_headless_copies_skill_when_symlink_fails(self):
        # WinError 1314: no symlink permission on Windows. The skill must still be found.
        seen = {}

        def fake_run(cmd, **kwargs):
            skill = Path(kwargs["cwd"]) / ".claude" / "skills" / SKILL_DIR.name
            seen["installed"] = (skill / "SKILL.md").is_file()
            return types.SimpleNamespace(stdout="", stderr="", returncode=0)

        with mock.patch("pathlib.Path.symlink_to", side_effect=OSError(1314, "no privilege")):
            with mock.patch.object(run_scenarios.subprocess, "run", fake_run):
                run_scenarios.run_headless("prompt", "Skill,Read", 5, [SKILL_DIR])
        self.assertTrue(seen["installed"])

    def test_run_headless_clean_env_strips_claude_and_anthropic(self):
        seen = {}

        def fake_run(cmd, **kwargs):
            seen.update(kwargs)
            return types.SimpleNamespace(stdout="", stderr="", returncode=0)

        host = {"CLAUDECODE": "1", "ANTHROPIC_BASE_URL": "u", "PATH": "/bin"}
        with mock.patch.dict(os.environ, host):
            with mock.patch.object(run_scenarios.subprocess, "run", fake_run):
                run_scenarios.run_headless("prompt", "Skill,Read", 5, [], clean_env=True)
        self.assertIn("PATH", seen["env"])
        self.assertEqual([k for k in seen["env"]
                          if k.upper().startswith(("CLAUDE", "ANTHROPIC"))], [])

    def test_parse_args(self):
        args = run_scenarios.parse_args([])
        self.assertEqual((args.reply_dir, args.only, args.clean_env), (None, None, False))
        args = run_scenarios.parse_args(["out", "--only", "suggestion", "--clean-env"])
        self.assertEqual((args.reply_dir, args.only, args.clean_env),
                         (Path("out"), "suggestion", True))


RUNBOOK_IDS = {"breach", "data-request", "csaem", "police-order", "complaint-refund",
               "disputed-transaction", "illegal-listing", "infringement-notice"}


class RunbookIndexTest(unittest.TestCase):
    """skills/compliance-runbook/situations.md: the situations and the obligations each lists."""

    def situations(self) -> dict:
        return run_scenarios.parse_situations(RUNBOOK_INDEX.read_text(encoding="utf-8"))

    def test_runbook_index_has_the_eight_situations(self):
        # parse_situations raises on a repeated id, so a set equal to the eight also
        # means none is listed twice.
        self.assertEqual(set(self.situations()), RUNBOOK_IDS)

    def test_runbook_titles_exist(self):
        # The staleness check: rename an obligation in a reference file and this fails
        # until situations.md follows.
        headings = {}
        for path in REFERENCES.glob("*.md"):
            lines = path.read_text(encoding="utf-8").splitlines()
            headings[path.stem] = {l[4:] for l in lines if l.startswith("### ")}
        for sid, situation in self.situations().items():
            for stem, title in situation["entries"]:
                with self.subTest(situation=sid, stem=stem, title=title):
                    self.assertIn(stem, headings, f"{sid}: no reference file {stem}.md")
                    self.assertIn(title, headings[stem],
                                  f"{sid}: no `### ` heading {title!r} in {stem}.md")

    def test_runbook_entries_unique_per_situation(self):
        for sid, situation in self.situations().items():
            with self.subTest(situation=sid):
                entries = situation["entries"]
                self.assertEqual(len(entries), len(set(entries)), f"{sid}: an entry repeats")

    def test_runbook_triggers_are_unique(self):
        # One trigger in two situations would match both and make the page ask which.
        owner = {}
        for sid, situation in self.situations().items():
            for trigger in situation["triggers"]:
                self.assertNotIn(trigger, owner,
                                 f"trigger {trigger!r} is in {owner.get(trigger)} and {sid}")
                owner[trigger] = sid

    def test_every_situation_has_triggers_and_entries(self):
        for sid, situation in self.situations().items():
            with self.subTest(situation=sid):
                self.assertTrue(situation["name"], f"{sid}: no name")
                self.assertTrue(situation["triggers"], f"{sid}: no Triggers: line")
                self.assertTrue(situation["entries"], f"{sid}: no entries")


# Why this way: like the lists above, each string is a promise that a "simplifying" edit
# could drop without any other test noticing. The last two are the rule-entry sentence and
# the whole-word rule: "warrant" (police-order) must never match "warranty" (complaint-refund).
RUNBOOK_REQUIRED_SENTENCES = [
    DISCLAIMER,
    "Never edit, create or delete a file.",
    "Never read the developer's code.",
    "If ../ph-dev-law/references/ is missing, say to install ph-dev-law too and stop.",
    "One situation per reply.",
    "Copy every line word for word from the reference file.",
    "Show every entry's Applies when line.",
    "When the words match more than one situation, list them and ask which.",
    "This states a rule or penalty; there is nothing to file.",
    "`warrant` does not match `warranty`",
]


class RunbookSkillTest(unittest.TestCase):
    def text(self) -> str:
        return RUNBOOK_SKILL.read_text(encoding="utf-8")

    def test_front_matter(self):
        text = self.text()
        self.assertTrue(text.startswith("---\n"), "SKILL.md must open with front matter")
        front = text.split("\n---\n", 1)[0]
        name = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(name, "front matter has no name")
        self.assertEqual(name.group(1), "compliance-runbook")
        description = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
        self.assertIsNotNone(description, "front matter has no one-line description")
        value = description.group(1).strip("\"'")
        self.assertLessEqual(len(value), 1024)
        self.assertIn("Philippine", value)

    def test_under_300_lines(self):
        self.assertLess(len(self.text().splitlines()), 300)

    def test_required_sentences(self):
        text = self.text()
        for sentence in RUNBOOK_REQUIRED_SENTENCES:
            with self.subTest(sentence=sentence):
                self.assertIn(sentence, text)


if __name__ == "__main__":
    unittest.main()
