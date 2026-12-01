import sys
import unittest

sys.path.insert(0, "scripts")

from check_citations import parse_reference  # noqa: E402

URL = "https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md"

# Line numbers the tests assert against: Cite bullet 14, quote header 20, prose 24.
SAMPLE = f"""\
---
area: personal-data
last-checked: 2026-12-01
reviewed-by: []
sources:
  - RA 10173
---

# Personal data

### Report a breach to the regulator
- **Obligation:** Tell the National Privacy Commission about a serious breach.
- **Applies when:** `personal-info`
- **Cite:** [RA 10173 Sec. 16]({URL})
- **Agency:** NPC
- **Changes:** None known.
- **See a lawyer when:** A breach exposes sensitive personal information.
- **Read:** The law text is quoted below.

> Quote — [RA 10173 Sec. 16]({URL})
> The data subject is entitled to be informed
> whether personal information is processed.

Also see RA 10175.
"""


class ParseReferenceTest(unittest.TestCase):
    def setUp(self):
        self.ref = parse_reference(SAMPLE)

    def test_parses_front_matter(self):
        self.assertEqual(self.ref.front["area"], "personal-data")
        self.assertEqual(self.ref.front["last-checked"], "2026-12-01")
        self.assertEqual(self.ref.front["reviewed-by"], [])
        self.assertEqual(self.ref.front["sources"], ["RA 10173"])

    def test_finds_citations_with_lines(self):
        first = self.ref.citations[0]
        self.assertEqual(first.label, "RA 10173 Sec. 16")
        self.assertEqual(first.url, URL)
        self.assertEqual(first.line, 14)

    def test_groups_fields_by_obligation(self):
        self.assertEqual(len(self.ref.obligations), 1)
        ob = self.ref.obligations[0]
        self.assertEqual(ob.title, "Report a breach to the regulator")
        self.assertEqual(ob.line, 11)
        self.assertEqual(
            list(ob.fields),
            ["Obligation", "Applies when", "Cite", "Agency", "Changes",
             "See a lawyer when", "Read"],
        )
        self.assertIn(f"[RA 10173 Sec. 16]({URL})", ob.fields["Cite"])
        self.assertEqual(ob.fields["Agency"], "NPC")

    def test_reads_quote_block(self):
        quotes = self.ref.obligations[0].quotes
        self.assertEqual(len(quotes), 1)
        quote = quotes[0]
        self.assertEqual(quote.citation.label, "RA 10173 Sec. 16")
        self.assertEqual(quote.line, 20)
        self.assertEqual(
            quote.text,
            "The data subject is entitled to be informed "
            "whether personal information is processed.",
        )

    def test_reports_bare_act_mentions(self):
        # RA 10173 sits in link labels and front matter only, so it is not bare.
        self.assertEqual(self.ref.bare_mentions, [(24, "RA 10175")])


if __name__ == "__main__":
    unittest.main()
