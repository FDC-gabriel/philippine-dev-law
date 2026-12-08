import contextlib
import io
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
# Why this way: the owner chose that a bare "takedown" should make the skill ask which of
# illegal-listing and infringement-notice is meant, so exactly this one phrase may sit in two
# situations. Any other shared phrase still fails: it would send a developer to the wrong page.
SHARED_TRIGGERS = {"takedown"}


def trigger_matches(trigger: str, words: str) -> bool:
    """SKILL.md's matching rule: case-insensitive, whole words, hyphens read as spaces, and a
    word still matches when it only adds -s, -es, -d, -ed or -ing."""
    ending = r"(?:s|es|d|ed|ing)?"
    pattern = r"\s+".join(re.escape(w) + ending for w in trigger.lower().replace("-", " ").split())
    return re.search(rf"\b{pattern}\b", words.lower().replace("-", " ")) is not None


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
        # One trigger in two situations would match both and make the page ask which; only
        # the phrases in SHARED_TRIGGERS may do that.
        owner = {}
        for sid, situation in self.situations().items():
            for trigger in situation["triggers"]:
                if trigger in SHARED_TRIGGERS:
                    continue
                self.assertNotIn(trigger, owner,
                                 f"trigger {trigger!r} is in {owner.get(trigger)} and {sid}")
                owner[trigger] = sid

    def test_every_situation_has_triggers_and_entries(self):
        for sid, situation in self.situations().items():
            with self.subTest(situation=sid):
                self.assertTrue(situation["triggers"], f"{sid}: no Triggers: line")
                self.assertTrue(situation["entries"], f"{sid}: no entries")
                # SKILL.md prints the About line for every situation, in the page header and
                # in the list of situations, so an empty one prints nothing.
                self.assertTrue(situation["about"], f"{sid}: no About: line")

    def test_each_situation_name_matches_one_of_its_own_triggers(self):
        # Pins the matching helper to SKILL.md's rule before it judges the index.
        self.assertTrue(trigger_matches("subpoena", "We got SUBPOENAED today"))
        self.assertTrue(trigger_matches("delete their data", "Users delete-their data"))
        self.assertFalse(trigger_matches("warrant", "a warranty claim"))
        # The name is what the list of situations shows, so a developer who types it back
        # must reach that situation: data-request's listed name routes to itself.
        for sid, situation in self.situations().items():
            with self.subTest(situation=sid):
                self.assertTrue(
                    any(trigger_matches(t, situation["name"]) for t in situation["triggers"]),
                    f"{sid}: no trigger of its own matches its name {situation['name']!r}")

    def test_runbook_entries_fit_the_skill_twelve_line_read(self):
        # Why this way: SKILL.md reads 12 lines from each `### ` heading, the heading and the
        # 11 after it. A wrapped line or a blank line inside a block pushes the `Read:` bullet,
        # the last field, past line 12, so Steps or See a lawyer when could be cut off. The
        # checker lets Obligation, Changes and Read wrap and ignores blank lines, so only this
        # test catches that.
        for sid, situation in self.situations().items():
            for stem, title in situation["entries"]:
                with self.subTest(situation=sid, title=title):
                    lines = (REFERENCES / f"{stem}.md").read_text(encoding="utf-8").splitlines()
                    at = lines.index(f"### {title}")
                    window = lines[at + 1:at + 12]
                    reads = [i for i, line in enumerate(window) if line.startswith("- **Read:** ")]
                    self.assertTrue(reads, f"{stem}.md: no Read: line within 12 lines of "
                                           f"`### {title}`")
                    # Every line up to Read is a field bullet; only the first may be the one
                    # blank line the files leave under the heading.
                    block = window[:reads[0] + 1]
                    stray = [line for i, line in enumerate(block)
                             if (line.strip() or i) and not line.startswith("- **")]
                    self.assertEqual(stray, [], f"{stem}.md: a wrapped or blank line inside "
                                                f"`### {title}`")

    def test_parse_situations_rejects_a_repeat_a_typo_and_a_wrong_number(self):
        good = "## a — A\nTriggers: x\nAbout: y\n\n1. payments | T\n"
        self.assertEqual(run_scenarios.parse_situations(good)["a"]["entries"],
                         [("payments", "T")])
        for bad in (good + good,
                    good.replace("1. payments | T", "1. payments - Title"),
                    good.replace("1. payments", "2. payments")):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    run_scenarios.parse_situations(bad)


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


class RunbookScenarioTests(unittest.TestCase):
    """The runbook scenario: its format, its grading and the runner option. No `claude` call."""

    def scenarios_text(self) -> str:
        return run_scenarios.SCENARIOS.read_text(encoding="utf-8")

    def situations(self) -> dict:
        return run_scenarios.parse_situations(RUNBOOK_INDEX.read_text(encoding="utf-8"))

    def perfect_reply(self, sid: str) -> str:
        """A reply that copies every entry of the situation the way the skill should."""
        parts = []
        for number, (stem, title) in enumerate(self.situations()[sid]["entries"], 1):
            parts.append(f"{number}. {title}")
            parts.append("   Applies when: "
                         + run_scenarios.reference_field(stem, title, "Applies when"))
            steps = run_scenarios.reference_field(stem, title, "Steps")
            if steps is not None:
                parts.append("   Steps: " + steps)
        return "\n".join(parts)

    def test_parse_runbook_scenarios(self):
        text = ("# Routing scenarios\n\n## 1. Not me\n\nDescription: x\n\nExpected: personal-data\n\n"
                "# Runbook scenarios\n\nIntro.\n\n## R1. Data breach\n\nSituation: breach\n\n"
                "## R2. A police order\n\nSituation:   police-order  \n\n"
                "# Suggestion scenarios\n\n## S1. Not me\n\nArea: Personal data\n\n"
                "Expected: A=Steps\n")
        self.assertEqual(run_scenarios.parse_runbook_scenarios(text),
                         [("Data breach", "breach"), ("A police order", "police-order")])
        self.assertEqual(run_scenarios.parse_runbook_scenarios("# Nothing here\n"), [])
        # A scenario with no Situation: line is a mistake in scenarios.md, so it raises.
        with self.assertRaises(ValueError):
            run_scenarios.parse_runbook_scenarios("## R1. No situation\n\nSomething.\n")
        self.assertEqual(run_scenarios.parse_runbook_scenarios(self.scenarios_text()),
                         [("Data breach", "breach")])

    def test_runbook_scenarios_name_real_situations(self):
        scenarios = run_scenarios.parse_runbook_scenarios(self.scenarios_text())
        self.assertGreaterEqual(len(scenarios), 1)
        for name, sid in scenarios:
            self.assertIn(sid, self.situations(), f"{name}: no situation {sid!r} in the index")

    def test_existing_parsers_return_what_they_returned_before_the_runbook_section(self):
        text = self.scenarios_text()
        self.assertIn("# Runbook scenarios", text)
        before = text.split("# Runbook scenarios")[0]
        self.assertEqual(run_scenarios.parse_scenarios(text), run_scenarios.parse_scenarios(before))
        suggestions = run_scenarios.parse_suggestion_scenarios(text)
        self.assertEqual(suggestions, run_scenarios.parse_suggestion_scenarios(before))
        # And the values themselves, as they were when the runbook was added.
        self.assertEqual(
            [(name, expected) for name, _description, expected
             in run_scenarios.parse_scenarios(text)],
            [("Free hazard-report map app", {"personal-data", "user-content", "ip-licences"}),
             ("Online store for local sellers",
              {"online-selling", "payments", "personal-data", "business-tax", "ip-licences"}),
             ("Free chat app aimed at teenagers",
              {"user-content", "personal-data", "ip-licences"}),
             ("Offline single-player game on the Play Store",
              {"online-selling", "business-tax", "ip-licences"}),
             ("Invoicing tool for Philippine freelancers",
              {"personal-data", "online-selling", "business-tax", "ip-licences"})])
        self.assertEqual(suggestions, [
            ("Personal data on the sample app", "Personal data", {
                "Meet a lawful-processing condition before processing personal information":
                    "Already in your code",
                "Let data subjects suspend, withdraw, block, remove or destroy their data, "
                "and take a copy": "Suggestion",
                "Register personal data processing systems with the NPC where its registration "
                "rules require": "Steps",
                "Penalties under the Act": "Can't check"}),
            ("Online selling on the sample app", "Online selling", {
                "Provide a complaint or reporting mechanism; an aggrieved party must use it "
                "first": "Suggestion+Steps",
                "Warranty terms, repair, replacement and refund claims; the e-retailer or "
                "online merchant is primarily liable": "Suggestion",
                "Consumer products sold domestically: minimum labels; wholesale and retail "
                "distributors are bound only when they pack or label, prescribe how, or "
                "knowingly refuse to disclose the source": "Steps",
                "Do not use deceptive sales acts or practices": "Can't check"})])

    def test_runbook_order_check(self):
        in_order = run_scenarios.entries_in_order
        titles = ["Alpha one", "Beta two", "Gamma"]
        self.assertTrue(in_order("1. Alpha one\n   text\n2. Beta two\n3. Gamma", titles))
        # Line breaks and spacing inside a title do not matter.
        self.assertTrue(in_order("1. Alpha\n   one 2. Beta  two 3. Gamma", titles))
        self.assertFalse(in_order("2. Beta two\n1. Alpha one\n3. Gamma", titles))
        self.assertFalse(in_order("1. Alpha one\n2. Beta two", titles))
        # Each title is searched for after the one before it, not anywhere in the reply.
        self.assertFalse(in_order("Gamma 1. Alpha one 2. Beta two", titles))
        # A title that repeats needs two places in the reply.
        self.assertFalse(in_order("A", ["A", "A"]))
        self.assertTrue(in_order("A and then A", ["A", "A"]))

    def test_reference_field_reads_one_field_under_a_title(self):
        # CRLF, like the reference files in a Windows working tree.
        text = ("# Area A\r\n\r\n### One\r\n- **Applies when:** `moves-money`: you hold funds.\r\n"
                "- **Steps:** 1. Do one. (checked 2026-12-08)\r\n- **Read:** none\r\n\r\n"
                "### Two\r\n- **Applies when:** Always.\r\n- **Read:** none\r\n")
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a-file.md").write_bytes(text.encode("utf-8"))

            def field(title, name):
                return run_scenarios.reference_field("a-file", title, name, Path(tmp))

            self.assertEqual(field("One", "Applies when"), "`moves-money`: you hold funds.")
            self.assertEqual(field("One", "Steps"), "1. Do one. (checked 2026-12-08)")
            self.assertEqual(field("Two", "Applies when"), "Always.")
            # An entry with no such field gives None: the field is optional.
            self.assertIsNone(field("Two", "Steps"))
            # A missing file or title is a mistake in the index, so it raises.
            for stem, title in (("a-file", "Three"), ("b-file", "One")):
                with self.subTest(stem=stem, title=title):
                    with self.assertRaises(ValueError):
                        run_scenarios.reference_field(stem, title, "Steps", Path(tmp))

    def test_every_runbook_entry_has_an_applies_when_line_to_grade(self):
        for sid, situation in self.situations().items():
            for stem, title in situation["entries"]:
                with self.subTest(situation=sid, title=title):
                    self.assertTrue(run_scenarios.reference_field(stem, title, "Applies when"))

    def test_runbook_grading_on_the_breach_index(self):
        entries = self.situations()["breach"]["entries"]
        reply = self.perfect_reply("breach")
        self.assertEqual(run_scenarios.runbook_problems(reply, entries), [])
        # The breach page has entries with a Steps line; losing one is a FAIL naming it.
        with_steps = [(stem, title) for stem, title in entries
                      if run_scenarios.reference_field(stem, title, "Steps")]
        self.assertGreaterEqual(len(with_steps), 2)
        stem, title = with_steps[0]
        steps = run_scenarios.reference_field(stem, title, "Steps")
        problems = run_scenarios.runbook_problems(reply.replace(steps, steps[:-30]), entries)
        self.assertEqual(len(problems), 1)
        self.assertIn(title, problems[0])
        self.assertIn("Steps", problems[0])
        # An Applies when line that is not copied word for word is a FAIL too.
        stem, title = entries[0]
        applies = run_scenarios.reference_field(stem, title, "Applies when")
        problems = run_scenarios.runbook_problems(reply.replace(applies, applies.upper()), entries)
        self.assertEqual(len(problems), 1)
        self.assertIn("Applies when", problems[0])
        # A dropped entry and a reordered page are FAILs.
        self.assertTrue(run_scenarios.runbook_problems(reply.replace(entries[1][1], ""), entries))
        first, second = entries[0][1], entries[1][1]
        swapped = (reply.replace(first, "\0").replace(second, first).replace("\0", second))
        self.assertTrue(run_scenarios.runbook_problems(swapped, entries))

    def run_main(self, argv, reply=""):
        """(exit code, stdout, the run_headless calls) for main() with `claude` replaced."""
        calls = []

        def fake_run_headless(prompt, tools, timeout, skills, code=None, clean_env=False):
            calls.append({"prompt": prompt, "tools": tools, "skills": skills, "code": code,
                          "clean_env": clean_env})
            return reply, ""

        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", write_through=True)
        with mock.patch.object(run_scenarios, "run_headless", fake_run_headless), \
                mock.patch.object(sys, "argv", ["run_scenarios.py", *argv]), \
                contextlib.redirect_stdout(out):
            code = run_scenarios.main()
        return code, out.buffer.getvalue().decode("utf-8"), calls

    def test_only_runbook_runs_the_runbook_scenario_alone(self):
        code, out, calls = self.run_main(["--only", "runbook"], self.perfect_reply("breach"))
        self.assertEqual((code, out.strip()), (0, "PASS Data breach"))
        self.assertEqual(len(calls), 1)
        call = calls[0]
        self.assertEqual(call["prompt"], "Run /compliance-runbook breach.")
        self.assertEqual(call["tools"], "Skill,Read,Grep,Glob")
        # The standalone skill with the law files, and no code of the developer's.
        self.assertEqual(call["skills"], [run_scenarios.SKILL_DIR, run_scenarios.RUNBOOK_SKILL_DIR])
        self.assertIsNone(call["code"])
        self.assertFalse(call["clean_env"])

    def test_runbook_scenario_fails_on_a_reply_that_copies_nothing(self):
        code, out, _calls = self.run_main(["--only", "runbook"], "Information, not legal advice.")
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("FAIL Data breach: "), out)

    def test_runbook_scenario_honours_clean_env_and_saves_the_reply(self):
        with tempfile.TemporaryDirectory() as tmp:
            reply = self.perfect_reply("breach")
            code, _out, calls = self.run_main([tmp, "--only", "runbook", "--clean-env"], reply)
            self.assertEqual(code, 0)
            self.assertTrue(calls[0]["clean_env"])
            self.assertEqual((Path(tmp) / "scenario-R1.txt").read_text(encoding="utf-8"), reply)

    def test_only_routing_and_only_suggestion_never_run_the_runbook(self):
        for only, expected in (("routing", 5), ("suggestion", 2)):
            with self.subTest(only=only):
                _code, _out, calls = self.run_main(["--only", only])
                self.assertEqual(len(calls), expected)
                self.assertFalse([c for c in calls if "compliance-runbook" in c["prompt"]])

    def test_no_option_runs_all_three_kinds(self):
        _code, _out, calls = self.run_main([])
        self.assertEqual(len(calls), 5 + 2 + 1)
        self.assertEqual(len([c for c in calls if c["prompt"].startswith("Run /compliance-runbook")]), 1)

    def test_runbook_run_with_no_scenario_in_the_file_fails_loudly(self):
        # A heading format that stops matching must not turn into a green run that checked nothing.
        with tempfile.TemporaryDirectory() as tmp:
            empty = Path(tmp) / "scenarios.md"
            empty.write_text("# Runbook scenarios\n\nNo scenario headings.\n", encoding="utf-8")
            with mock.patch.object(run_scenarios, "SCENARIOS", empty):
                code, out, calls = self.run_main(["--only", "runbook"])
        self.assertEqual((code, calls), (1, []))
        self.assertIn("FAIL no scenarios parsed", out)

    def test_parse_args_accepts_only_runbook(self):
        self.assertEqual(run_scenarios.parse_args(["--only", "runbook"]).only, "runbook")


if __name__ == "__main__":
    unittest.main()
