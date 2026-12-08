import re
import sys
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
