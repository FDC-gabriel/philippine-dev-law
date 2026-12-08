import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, "scripts")

from check_citations import (  # noqa: E402
    Citation,
    check_reference,
    load_allowlist,
    main,
    normalise,
    parse_reference,
    resolve,
    typed_figures,
    verbatim_in,
)

URL = "https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md"

# Line numbers the tests assert against: Cite bullet 15, quote header 21, prose 25.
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
- **Summary:** Tell the regulator about a serious breach.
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
        self.assertEqual(first.line, 15)

    def test_groups_fields_by_obligation(self):
        self.assertEqual(len(self.ref.obligations), 1)
        ob = self.ref.obligations[0]
        self.assertEqual(ob.title, "Report a breach to the regulator")
        self.assertEqual(ob.line, 11)
        self.assertEqual(
            list(ob.fields),
            ["Summary", "Obligation", "Applies when", "Cite", "Agency", "Changes",
             "See a lawyer when", "Read"],
        )
        self.assertIn(f"[RA 10173 Sec. 16]({URL})", ob.fields["Cite"])
        self.assertEqual(ob.fields["Agency"], "NPC")

    def test_reads_quote_block(self):
        quotes = self.ref.obligations[0].quotes
        self.assertEqual(len(quotes), 1)
        quote = quotes[0]
        self.assertEqual(quote.citation.label, "RA 10173 Sec. 16")
        self.assertEqual(quote.line, 21)
        self.assertEqual(
            quote.text,
            "The data subject is entitled to be informed "
            "whether personal information is processed.",
        )

    def test_reports_bare_act_mentions(self):
        # RA 10173 sits in link labels and front matter only, so it is not bare.
        self.assertEqual(self.ref.bare_mentions, [(25, "RA 10175")])

    def test_joins_wrapped_field_lines(self):
        ref = parse_reference(
            "### Notify\n"
            "- **Obligation:** Tell the Commission about a breach\n"
            "  within the period the law sets.\n"
            "- **Agency:** NPC\n"
            "\n"
            "  indented prose after a blank line\n"
        )
        fields = ref.obligations[0].fields
        self.assertEqual(
            fields["Obligation"],
            "Tell the Commission about a breach within the period the law sets.",
        )
        # A new bullet starts a new field; a blank line ends the continuation.
        self.assertEqual(fields["Agency"], "NPC")

    def test_keeps_quote_outside_obligation(self):
        ref = parse_reference(
            "# Title\n"
            f"> Quote — [RA 10173 Sec. 16]({URL})\n"
            "> Loose text.\n"
            "\n"
            "### Later\n"
            "- **Agency:** NPC\n"
        )
        self.assertEqual(len(ref.stray_quotes), 1)
        stray = ref.stray_quotes[0]
        self.assertEqual(stray.citation.label, "RA 10173 Sec. 16")
        self.assertEqual(stray.text, "Loose text.")
        self.assertEqual(stray.line, 2)
        self.assertEqual(ref.obligations[0].quotes, [])
        self.assertEqual([c.line for c in ref.citations], [2])
        # An ordinary reference has none.
        self.assertEqual(self.ref.stray_quotes, [])

    def test_quote_header_accepts_hyphen(self):
        for dash in ("\u2014", "\u2013", "-"):  # em dash, en dash, hyphen
            with self.subTest(dash=dash):
                ref = parse_reference(
                    "### T\n"
                    f"> Quote {dash} [RA 10173 Sec. 16]({URL})\n"
                    "> Some text.\n"
                )
                quotes = ref.obligations[0].quotes
                self.assertEqual(len(quotes), 1)
                self.assertEqual(quotes[0].citation.label, "RA 10173 Sec. 16")
                self.assertEqual(quotes[0].text, "Some text.")

    def test_adjacent_quotes_stay_separate(self):
        ref = parse_reference(
            "### T\n"
            f"> Quote — [RA 10173 Sec. 16]({URL})\n"
            "> First text.\n"
            f"> Quote — [RA 10173 Sec. 20]({URL20})\n"
            "> Second text.\n"
        )
        quotes = ref.obligations[0].quotes
        self.assertEqual([q.text for q in quotes], ["First text.", "Second text."])
        self.assertEqual([q.citation.label for q in quotes],
                         ["RA 10173 Sec. 16", "RA 10173 Sec. 20"])
        self.assertEqual([q.line for q in quotes], [2, 4])


FIXTURE = Path(__file__).parent / "fixtures" / "lexifina"
BASE = "https://github.com/lexifina/philippines-law"
URL20 = f"{BASE}/blob/main/ra/2012/10173/sec-20.md"
URL99 = f"{BASE}/blob/main/ra/2012/10173/sec-99.md"
URL_4 = f"{BASE}/blob/main/ra/2012/10175/sec-004.md"
URL13 = f"{BASE}/blob/main/ra/2012/10175/sec-013.md"
URL29 = f"{BASE}/blob/main/ra/2012/10173/sec-29.md"
URL35 = f"{BASE}/blob/main/ra/2012/10173/sec-35.md"
URL_ACT = f"{BASE}/tree/main/ra/2012/10173"
ELIBRARY = "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/4371"
SEC20_HEAD = "SEC. 20. Security of Personal Information."


def front(area="demo", checked="2026-12-01", reviewed="[]", sources=("RA 10173",)):
    """Front matter text; pass None to leave a key out."""
    lines = ["---"]
    if area is not None:
        lines.append(f"area: {area}")
    if checked is not None:
        lines.append(f"last-checked: {checked}")
    if reviewed is not None:
        lines.append(f"reviewed-by: {reviewed}")
    if sources is not None:
        lines.append("sources:" if sources else "sources: []")
        lines += [f"  - {s}" for s in sources]
    return "\n".join(lines + ["---", "", ""])


def obligation(label, url, text="Keep personal information secure.", quotes=(),
               read="the quote below.", cite_tail="",
               summary="Keep personal information secure.",
               in_code="a stored record of the user's consent", steps=None):
    """A conforming obligation; Summary sits right after the heading and Cite right
    after Obligation, so Cite is the heading's line plus 2. `in_code` and `steps`
    add those bullets between See a lawyer when and Read; None leaves them out."""
    extra = "".join(f"- **{name}:** {value}\n"
                    for name, value in (("In code", in_code), ("Steps", steps))
                    if value is not None)
    out = (f"### T\n- **Summary:** {summary}\n- **Obligation:** {text}\n"
           f"- **Cite:** [{label}]({url}){cite_tail}\n"
           "- **Applies when:** `personal-info`\n- **Agency:** NPC\n"
           f"- **Changes:** none known\n- **See a lawyer when:** unsure\n"
           f"{extra}- **Read:** {read}\n")
    for quote_label, quote_url, *rows in quotes:
        out += f"\n> Quote — [{quote_label}]({quote_url})\n"
        out += "".join(f"> {row}\n" for row in rows)
    return out


def run(body, head=None, allowlist=None, name="demo.md"):
    ref = parse_reference((front() if head is None else head) + body)
    return check_reference(name, ref, FIXTURE, allowlist or {})


def rules(problems):
    """Rule numbers of the failures; warnings are asserted on their own."""
    return [p.rule for p in problems if not p.warning]


def digit_runs(text):
    return [digits for digits, _ in typed_figures(text)]


class HelpersTest(unittest.TestCase):
    def test_normalise_collapses_whitespace(self):
        self.assertEqual(normalise("  a \n\t b  c  "), "a b c")

    def test_figures_follow_the_definition(self):
        self.assertEqual(
            digit_runs("Pay ₱500,000 or PHP 1,000.50 or P20 within 15 calendar days; "
                       "3% and 2 percent, a 10-year term, 6 months, 48 hours"),
            ["500,000", "1,000.50", "20", "15", "3", "2", "10", "6", "48"],
        )
        self.assertEqual(
            digit_runs("₱ 75, then 10 working days and 5 business days"),
            ["75", "10", "5"],
        )

    def test_typed_figures_carry_their_kind(self):
        self.assertEqual(
            typed_figures("Pay ₱500 or Php 1,000.50 or 3% or 2 percent within "
                          "15 calendar days, 1 working day, 4 hours, 6 months, 2 years"),
            [("500", "currency"), ("1,000.50", "currency"), ("3", "percent"),
             ("2", "percent"), ("15", "day"), ("1", "day"), ("4", "hour"),
             ("6", "month"), ("2", "year")],
        )

    def test_typed_figures_read_parenthesised_statute_style(self):
        self.assertEqual(
            typed_figures("within seventy-two (72) hours and fifteen (15) calendar days"),
            [("72", "hour"), ("15", "day")],
        )
        self.assertEqual(typed_figures("Five hundred pesos (Php500.00)"),
                         [("500.00", "currency")])
        # A list marker before a word is not a figure.
        self.assertEqual(typed_figures("(1) Safeguards to protect its network"), [])

    def test_typed_figures_read_counts_and_per_cent(self):
        self.assertEqual(typed_figures("100 or more individuals, 1,000 or fewer, 5 times"),
                         [("100", "count"), ("1,000", "count"), ("5", "count")])
        self.assertEqual(typed_figures("5 per cent and 2 percentum"),
                         [("5", "percent"), ("2", "percent")])

    def test_typed_figures_read_at_least_counts(self):
        self.assertEqual(
            typed_figures("at least one hundred (100) persons, at least 100 persons, "
                          "At Least 1,000 persons"),
            [("100", "count"), ("100", "count"), ("1,000", "count")],
        )
        # A unit or percent after the number wins, and "1,000" is never cut to "1".
        self.assertEqual(
            typed_figures("at least two (2) years, at least 5 days, at least 3%, "
                          "at least 1,000 per cent"),
            [("2", "year"), ("5", "day"), ("3", "percent"), ("1,000", "percent")],
        )
        # No number within three words, or none at all: no figure.
        self.assertEqual(
            typed_figures("at least one of these, at least four more words in 7"), [])

    def test_figures_ignore_plain_numbers(self):
        self.assertEqual(digit_runs("See Section 4 of the 2012 act, item 3"), [])
        # A P or PHP glued to a word is not a peso mark.
        self.assertEqual(digit_runs("SEP5 and APHP 5"), [])

    def test_resolve_finds_files_by_their_exact_name_and_act_folders(self):
        sec16 = Citation("RA 10173 Sec. 16", URL, 1)
        sec4 = Citation("RA 10175 Sec. 4", URL_4, 1)
        act = Citation("RA 10173", URL_ACT, 1)
        self.assertEqual(resolve(sec16, FIXTURE), FIXTURE / "ra/2012/10173/sec-16.md")
        self.assertEqual(resolve(sec4, FIXTURE), FIXTURE / "ra/2012/10175/sec-004.md")
        self.assertEqual(resolve(act, FIXTURE), FIXTURE / "ra/2012/10173")

    def test_resolve_rejects_other_paddings_of_a_real_file(self):
        # GitHub would 404 on these, so a green check would ship a dead link.
        for url in (URL_4.replace("sec-004", "sec-4"),
                    URL_4.replace("sec-004", "sec-0004"),
                    URL.replace("sec-16", "sec-016")):
            with self.subTest(url=url):
                self.assertIsNone(resolve(Citation("x", url, 1), FIXTURE))

    def test_verbatim_in_accepts_whole_tokens(self):
        law = "within fifteen (15) days of the order, a fine of Php500,000.00 applies."
        for quote in ("(15) days", "fifteen (15) days of the order,",
                      "Php500,000.00", "a fine of Php500,000.00 applies.", "(15)"):
            with self.subTest(quote=quote):
                self.assertTrue(verbatim_in(quote, law))

    def test_verbatim_in_rejects_cuts_inside_a_word_or_number(self):
        law = "within fifteen (15) days of the order, a fine of Php500,000.00 applies."
        for quote in ("5) days", "(1", "ifteen (15)", "fine of Php500", "Php500,000",
                      ",000.00", "000.00 applies", "fine of Php500,000.00 appl"):
            with self.subTest(quote=quote):
                self.assertFalse(verbatim_in(quote, law))

    def test_verbatim_in_checks_every_occurrence(self):
        self.assertTrue(verbatim_in("ab", "xab ab"))
        self.assertFalse(verbatim_in("ab", "xab abc"))
        # The clean occurrence overlaps the bad one (a cut inside "ba").
        self.assertTrue(verbatim_in("a-a", "ba-a-a"))

    def test_resolve_returns_none_for_other_urls_and_missing_targets(self):
        for url in (ELIBRARY, URL99, f"{BASE}/tree/main/ra/2012/99999",
                    f"{BASE}/blob/main/data/laws.csv"):
            with self.subTest(url=url):
                self.assertIsNone(resolve(Citation("x", url, 1), FIXTURE))


class CitationRulesTest(unittest.TestCase):
    def test_resolves_padded_sections(self):
        body = (obligation("RA 10173 Sec. 16", URL)
                + obligation("RA 10175 Sec. 4(c)(4)", URL_4))
        head = front(sources=("RA 10173", "RA 10175"))
        self.assertEqual(rules(run(body, head)), [])

    def test_whole_act_url_needs_a_label_without_section(self):
        # A whole-act link is no Cite link (see below), so these sit in Read.
        whole = obligation("RA 10173 Sec. 16", URL, read=f"[RA 10173]({URL_ACT})")
        self.assertEqual(rules(run(whole)), [])
        sec = obligation("RA 10173 Sec. 16", URL, read=f"[RA 10173 Sec. 16]({URL_ACT})")
        self.assertEqual(rules(run(sec)), [1])
        self.assertEqual(rules(run(obligation("RA 10173", URL))), [1])

    def test_cite_link_to_a_whole_act_is_rule_1(self):
        self.assertEqual(rules(run(obligation("RA 10173", URL_ACT))), [1])

    def test_label_section_must_match_url(self):
        self.assertEqual(rules(run(obligation("RA 10173 Sec. 20", URL))), [1])

    def test_label_act_and_kind_must_match_url(self):
        for label in ("RA 10175 Sec. 16", "PD 10173 Sec. 16", "RA 10173 Art. 16"):
            with self.subTest(label=label):
                head = front(sources=("RA 10173", label[:8]))
                self.assertEqual(rules(run(obligation(label, URL), head)), [1])

    def test_unknown_lexifina_file(self):
        self.assertEqual(rules(run(obligation("RA 10173 Sec. 99", URL99))), [1])

    def test_padding_variant_of_a_real_file_is_a_dead_link(self):
        # The fixture holds sec-004.md; sec-4.md is a 404 on GitHub.
        url = URL_4.replace("sec-004", "sec-4")
        head = front(sources=("RA 10173", "RA 10175"))
        self.assertEqual(rules(run(obligation("RA 10175 Sec. 4", url), head)), [1])

    def test_malformed_lexifina_url(self):
        url = f"{BASE}/blob/main/data/laws.csv"
        self.assertEqual(rules(run(obligation("RA 10173 Sec. 16", url))), [1])

    def test_non_lexifina_url_needs_allowlist(self):
        body = obligation("RA 8293 Sec. 172", ELIBRARY)
        head = front(sources=("RA 10173", "RA 8293"))
        self.assertEqual(rules(run(body, head)), [1])
        # The fixture csv holds ra-8293, so an allowlisted cite also warns (rule 7).
        self.assertEqual(rules(run(body, head, {"RA 8293": ELIBRARY})), [])

    def test_longest_allowlist_key_wins(self):
        body = obligation("IC Circular 2023-01-A Sec. 1", ELIBRARY)
        head = front(sources=("RA 10173", "IC Circular 2023-01-A"))
        allowed = {"IC Circular 2023-01": ELIBRARY, "IC Circular 2023-01-A": ELIBRARY}
        self.assertEqual(rules(run(body, head, allowed)), [])

    def test_problems_come_back_in_line_order(self):
        body = obligation("RA 10173 Sec. 20", URL)  # rule 1, on the Cite line
        got = run(body, front(reviewed=None))  # rule 4, on the first line
        self.assertEqual([(p.line, p.rule) for p in got], [(1, 4), (11, 1)])

    def test_allowlist_key_must_end_at_a_word_boundary(self):
        body = obligation("RA 82930 Sec. 1", ELIBRARY)
        head = front(sources=("RA 10173", "RA 82930"))
        self.assertEqual(rules(run(body, head, {"RA 8293": ELIBRARY})), [1])


class ReferenceLinkTest(unittest.TestCase):
    """Rules 1 and 4 cover Cite fields, quote headers and source-keyed labels only."""

    def read(self, link):
        return obligation("RA 10173 Sec. 16", URL, read=link)

    def test_read_link_with_free_label_is_not_a_citation(self):
        for label, url in (("pribado", "https://github.com/reiinnprojects/pribado"),
                           ("LawPhil page", "https://lawphil.net/statutes/repacts/")):
            with self.subTest(label=label):
                self.assertEqual(rules(run(self.read(f"[{label}]({url})"))), [])

    def test_cite_field_link_with_free_label_fails(self):
        body = obligation("LawPhil page", "https://lawphil.net/statutes/repacts/")
        self.assertEqual(rules(run(body)), [1])

    def test_wrapped_cite_field_links_are_all_checked(self):
        body = obligation("RA 10173 Sec. 16", URL, cite_tail=(
            "\n  [LawPhil page](https://lawphil.net/statutes/repacts/)"))
        # Rule 1 on the wrapped link, then rule 8 for the wrap itself.
        self.assertEqual(rules(run(body)), [1, 8])

    def test_act_key_label_in_read_still_checked(self):
        self.assertEqual(rules(run(self.read(f"[RA 10173 Sec. 99]({URL99})"))), [1])

    def test_allowlist_key_label_in_read_still_needs_sources(self):
        body = self.read(f"[NPC Circular 16-03]({ELIBRARY})")
        allowed = {"NPC Circular 16-03": ELIBRARY}
        self.assertEqual(rules(run(body, allowlist=allowed)), [4])

    def test_act_key_mid_label_is_bare_mention(self):
        for label in ("see RA 10173", "LawPhil page for RA 10173"):
            with self.subTest(label=label):
                body = self.read(f"[{label}](https://example.org)")
                self.assertEqual(rules(run(body)), [6])

    def test_act_key_at_label_start_is_not_bare(self):
        self.assertEqual(rules(run(self.read(f"[RA 10173]({URL_ACT})"))), [])

    def test_label_starting_with_an_allowlist_key_is_not_bare(self):
        # The key itself holds an act key, but the label starts with the whole key.
        key = "BSP Circular 1048 (RA 11127)"
        body = self.read(f"[{key} Sec. 2]({ELIBRARY})")
        head = front(sources=("RA 10173", key))
        self.assertEqual(rules(run(body, head, {key: ELIBRARY})), [])

    def test_free_link_not_required_in_sources(self):
        # A free-label link to another act's lexifina file: not a citation, so
        # neither rule 1 (label shape) nor rule 4 (RA 10175 is not in sources).
        body = f"See [the cybercrime text]({URL_4}).\n\n" + self.read("none")
        self.assertEqual(rules(run(body)), [])


class ObligationShapeTest(unittest.TestCase):
    """Rule 8: the structure the other rules rely on to find fields and links."""

    GOOD = obligation("RA 10173 Sec. 16", URL)
    CITE = f"- **Cite:** [RA 10173 Sec. 16]({URL})\n"
    LAWPHIL = "[LawPhil page](https://lawphil.net/statutes/repacts/)"
    FIELDS = ("Summary", "Obligation", "Applies when", "Cite", "Agency", "Changes",
              "See a lawyer when", "In code", "Read")

    def swap_cite(self, new):
        self.assertIn(self.CITE, self.GOOD)
        return self.GOOD.replace(self.CITE, new)

    def test_conforming_obligation_passes(self):
        self.assertEqual(rules(run(self.GOOD)), [])

    def test_missing_field_is_rule_8(self):
        for name in self.FIELDS:
            with self.subTest(field=name):
                rows = self.GOOD.splitlines(keepends=True)
                body = "".join(r for r in rows if not r.startswith(f"- **{name}:**"))
                self.assertEqual(rules(run(body)), [8])

    def test_missing_in_code_fails_rule_8(self):
        # The one field a reference file may not skip: /compliance-suggest reads it
        # for every obligation.
        self.assertEqual(rules(run(obligation("RA 10173 Sec. 16", URL, in_code=None))), [8])

    def test_duplicate_cite_bullet_is_rule_8_and_both_are_checked(self):
        # The second Cite bullet used to overwrite the first and escape rule 1.
        body = self.swap_cite(self.CITE + f"- **Cite:** {self.LAWPHIL}\n")
        self.assertEqual(rules(run(body)), [1, 8])

    def test_duplicate_obligation_bullet_keeps_its_figures_in_rule_5(self):
        once = "- **Obligation:** Keep personal information secure.\n"
        body = self.GOOD.replace(once, once + "- **Obligation:** Report within 15 days.\n")
        self.assertEqual(rules(run(body)), [5, 8])

    def test_cite_field_without_a_link_is_rule_8(self):
        self.assertEqual(rules(run(self.swap_cite("- **Cite:** none\n"))), [8])

    def test_unindented_continuation_is_rule_8(self):
        # Markdown reads this as part of the Cite bullet; the parser does not.
        body = self.swap_cite(self.CITE + f"{self.LAWPHIL}\n")
        self.assertEqual(rules(run(body)), [8])

    def test_unclosed_bracket_before_an_indented_wrap(self):
        cite = f"- **Cite:** [RA 10173 Sec. 16]({URL}) [as amended,\n  {self.LAWPHIL}\n"
        # Line 12: the `[` with no `](`; line 13: a free-label link in the Cite field
        # (rule 1) and the wrap itself (rule 8).
        self.assertEqual(rules(run(self.swap_cite(cite))), [8, 1, 8])

    def test_wrapped_search_fields_are_rule_8(self):
        # SKILL.md finds the first four by their bullet line alone, and
        # /compliance-suggest copies See a lawyer when from that line word for word, so
        # a wrap would hide the rest of the field from the agent.
        for name in ("Summary", "Applies when", "Cite", "Agency", "See a lawyer when"):
            with self.subTest(field=name):
                bullet = next(r for r in self.GOOD.splitlines(keepends=True)
                              if r.startswith(f"- **{name}:**"))
                problems = run(self.GOOD.replace(bullet, bullet + "  and more words.\n"))
                self.assertEqual([p.rule for p in problems if p.rule == 8], [8])
                self.assertIn(f"keep {name} on one line",
                              next(p.message for p in problems if p.rule == 8))

    def test_other_fields_may_wrap(self):
        # Expand reads the whole ### block, so these three are not searched by line.
        for name in ("Obligation", "Changes", "Read"):
            with self.subTest(field=name):
                bullet = next(r for r in self.GOOD.splitlines(keepends=True)
                              if r.startswith(f"- **{name}:**"))
                body = self.GOOD.replace(bullet, bullet + "  and more.\n")
                self.assertEqual(rules(run(body)), [])

    def test_misnamed_bullets_are_rule_8(self):
        for bullet in ("- **Cite :** ", "- **Cites:** ", "* **Cite:** ", "- **Cite**: "):
            with self.subTest(bullet=bullet):
                body = self.swap_cite(f"{bullet}[RA 10173 Sec. 16]({URL})\n")
                # The bad bullet itself, and the Cite field the obligation lacks.
                self.assertEqual(rules(run(body)), [8, 8])

    def test_cite_bullet_under_a_section_heading_is_rule_8(self):
        body = self.GOOD + f"\n## Notes\n\n- **Cite:** {self.LAWPHIL}\n"
        self.assertEqual(rules(run(body)), [8])

    def test_field_bullet_before_any_obligation_is_rule_8(self):
        self.assertEqual(rules(run("- **Note:** x\n\n" + self.GOOD)), [8])

    def test_prose_inside_an_obligation_is_rule_8(self):
        self.assertEqual(rules(run(self.GOOD + "\nSome closing words.\n")), [8])

    def test_quote_header_with_trailing_text_is_rule_8(self):
        body = self.GOOD + f"\n> Quote — {self.LAWPHIL} excerpt\n> Some text.\n"
        self.assertEqual(rules(run(body)), [8])

    def test_link_split_across_lines_is_rule_8(self):
        body = obligation("RA 10173 Sec. 16", URL,
                          read="[a link that\n  wraps](https://example.org)")
        self.assertEqual(rules(run(body)), [8, 8])  # the [ line and the ] line

    def test_brackets_in_a_quote_body_are_not_split_links(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          quotes=[("RA 10173 Sec. 20", URL20, "text with a [bracket")])
        self.assertEqual(rules(run(body)), [2])  # not verbatim, but no rule 8

    def test_parser_records_the_lines_each_field_covers(self):
        ref = parse_reference("### T\n- **Cite:** a\n  b\n- **Agency:** NPC\n")
        self.assertEqual(ref.obligations[0].field_lines,
                         {"Cite": [2, 3], "Agency": [4]})


class MentionSpellingTest(unittest.TestCase):
    """Rule 6 reads the ways an author writes an act key, outside quote bodies."""

    GOOD = obligation("RA 10173 Sec. 16", URL)

    def test_spellings_are_bare_mentions(self):
        for text in ("Republic Act No. 10173", "Republic Act No 10173", "R.A. 10173",
                     "ra 10173", "RA\u00a010173"):
            with self.subTest(text=text):
                self.assertEqual(rules(run(f"See {text}.\n\n" + self.GOOD)), [6])

    def test_spelling_inside_a_non_citation_label_is_bare(self):
        body = obligation("RA 10173 Sec. 16", URL,
                          read="[LawPhil page for Republic Act No. 10173](https://example.org)")
        self.assertEqual(rules(run(body)), [6])

    def test_spelling_in_a_quote_body_is_not_bare(self):
        # The law's own text says "Republic Act No. 9775"; it is quoted, not mentioned.
        body = obligation("RA 10175 Sec. 4", URL_4, quotes=[(
            "RA 10175 Sec. 4", URL_4,
            "punishable by Republic Act No. 9775 or the Anti-Child Pornography Act of 2009",
        )])
        head = front(sources=("RA 10173", "RA 10175"))
        self.assertEqual(rules(run(body, head)), [])


class QuoteRulesTest(unittest.TestCase):
    LINES = (
        "The personal  information controller must",
        "implement reasonable   and appropriate",
        "organizational, physical and technical measures",
    )

    def test_quote_matches_across_lines(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          quotes=[("RA 10173 Sec. 20", URL20, *self.LINES)])
        self.assertEqual(rules(run(body)), [])

    def test_quote_with_changed_word_fails(self):
        changed = (self.LINES[0].replace("must", "should"), *self.LINES[1:])
        body = obligation("RA 10173 Sec. 20", URL20,
                          quotes=[("RA 10173 Sec. 20", URL20, *changed)])
        self.assertEqual(rules(run(body)), [2])

    def test_quote_may_not_match_the_title_line(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          quotes=[("RA 10173 Sec. 20", URL20, "Section 20")])
        self.assertEqual(rules(run(body)), [2])

    def test_empty_quote_fails(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          quotes=[("RA 10173 Sec. 20", URL20)])
        self.assertEqual(rules(run(body)), [2])

    def test_quote_must_cite_a_lexifina_file(self):
        head = front(sources=("RA 10173", "RA 8293"))
        body = obligation("RA 8293 Sec. 172", ELIBRARY,
                          quotes=[("RA 8293 Sec. 172", ELIBRARY, "Some text.")])
        self.assertEqual(rules(run(body, head, {"RA 8293": ELIBRARY})), [2])
        # The Cite link is a provision file; only the quote header names a whole act.
        body = obligation("RA 10173 Sec. 16", URL,
                          quotes=[("RA 10173", URL_ACT, "Some text.")])
        self.assertEqual(rules(run(body)), [2])

    def test_quote_on_a_missing_file_is_a_rule_1_problem_only(self):
        body = obligation("RA 10173 Sec. 99", URL99,
                          quotes=[("RA 10173 Sec. 99", URL99, "Some text.")])
        # One rule 1 for the Cite link, one for the quote's own link; no rule 2.
        self.assertEqual(rules(run(body)), [1, 1])

    def test_stray_quote_is_checked_too(self):
        body = f"> Quote — [RA 10173 Sec. 20]({URL20})\n> Made-up words.\n"
        # Rule 2 still reads it; rule 8 says a quote belongs inside an obligation.
        self.assertEqual(rules(run(body)), [2, 8])

    def cut(self, text, *rows):
        quote = ("RA 10173 Sec. 29", URL29, *rows)
        body = obligation("RA 10173 Sec. 29", URL29, text=text, quotes=[quote])
        return rules(run(body))

    def test_quote_may_not_end_inside_a_number(self):
        # Cut from "(Php500,000.00)": it would back a P500 fine the law never sets.
        self.assertEqual(
            self.cut("Fine of ₱500.", "Five hundred thousand pesos (Php500"), [2])
        self.assertEqual(
            self.cut("Fine of ₱2,000.", "Two million pesos (Php2,000"), [2])

    def test_quote_may_not_start_inside_a_number_or_word(self):
        self.assertEqual(self.cut("A fine applies.", "000.00) shall be imposed"), [2])
        self.assertEqual(self.cut("A fine applies.", "mprisonment ranging from"), [2])

    def test_whole_token_quote_still_passes(self):
        pesos = "Five hundred thousand pesos (Php500,000.00)"
        self.assertEqual(self.cut("Fine of ₱500,000.", pesos), [])
        years = "from one (1) year to three (3) years"
        self.assertEqual(self.cut("Up to 3 years.", years), [])


class FrontMatterRulesTest(unittest.TestCase):
    BODY = obligation("RA 10173 Sec. 16", URL)

    def test_front_matter_missing_key(self):
        self.assertEqual(rules(run(self.BODY, front(reviewed=None))), [4])

    def test_every_front_key_is_required(self):
        for missing in ("area", "checked", "reviewed", "sources"):
            with self.subTest(missing=missing):
                got = rules(run(self.BODY, front(**{missing: None})))
                # No sources key also leaves the cited act unlisted.
                self.assertEqual(set(got), {4})

    def test_front_matter_values_are_checked(self):
        bad = [
            front(area="other"),
            front(checked="01/12/2026"),
            front(checked="2026-13-45"),
            front(reviewed="Alice"),
        ]
        for head in bad:
            with self.subTest(head=head):
                self.assertEqual(rules(run(self.BODY, head)), [4])

    def test_area_ignores_the_directory_part_of_the_name(self):
        name = "skills/x/references/demo.md"
        self.assertEqual(rules(run(self.BODY, name=name)), [])

    def test_cited_act_missing_from_sources(self):
        self.assertEqual(rules(run(self.BODY, front(sources=("RA 10175",)))), [4])

    def test_allowlist_key_missing_from_sources(self):
        body = obligation("RA 8293 Sec. 172", ELIBRARY)
        self.assertEqual(rules(run(body, front(), {"RA 8293": ELIBRARY})), [4])


class FigureRulesTest(unittest.TestCase):
    # Real lexifina text: RA 10175 Sec. 13 ("six (6) months") and RA 10173
    # Sec. 29 ("Five hundred thousand pesos (Php500,000.00)").
    MONTHS = ("RA 10175 Sec. 13", URL13,
              "preserved for a minimum period of six (6) months from the date",
              "of the transaction.")
    PESOS = ("RA 10173 Sec. 29", URL29,
             "a fine of not less than Five hundred thousand pesos (Php500,000.00)",
             "but not more than Two million pesos (Php2,000,000.00)")
    # Real lexifina text: RA 10173 Sec. 35 spells the threshold out.
    LEAST = ("RA 10173 Sec. 35", URL35,
             "when the personal information of at least one hundred (100) persons",
             "is harmed, affected or involved as the result of the above mentioned",
             "actions.")
    HEAD = front(sources=("RA 10173", "RA 10175"))

    def check(self, text, quote):
        body = obligation(quote[0], quote[1], text=text, quotes=[quote])
        return rules(run(body, self.HEAD))

    def test_figure_needs_quote(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          text="Act within 15 days of the breach.")
        self.assertEqual(rules(run(body)), [5])

    def test_unquoted_count_in_obligation_is_rule_5(self):
        body = obligation("RA 10173 Sec. 16", URL, text="Notify 100 or more individuals.")
        self.assertEqual(rules(run(body)), [5])

    def test_figure_needs_same_unit_in_quote(self):
        # The "20" in "SEC. 20." is a section number, not a deadline.
        body = obligation("RA 10173 Sec. 20", URL20,
                          text="Act within 20 days of the breach.",
                          quotes=[("RA 10173 Sec. 20", URL20, SEC20_HEAD)])
        self.assertEqual(rules(run(body)), [5])

    def test_figure_needs_same_kind_not_just_value(self):
        for text in ("Keep it 6 days.", "Keep it 6 years.", "Keep it 6%.", "Pay ₱6."):
            with self.subTest(text=text):
                self.assertEqual(self.check(text, self.MONTHS), [5])

    def test_figure_matches_parenthesised_number(self):
        for text in ("Keep traffic data for 6 months.",
                     "Keep traffic data for six (6) months.",
                     "Keep traffic data for 6 calendar months, once.",
                     "Keep traffic data for 6 Months.",
                     "Keep traffic data for 6.00 months."):
            with self.subTest(text=text):
                self.assertEqual(self.check(text, self.MONTHS), [])

    def test_figure_matches_by_value_not_spelling(self):
        for text in ("Fine of ₱500,000.", "Fine of P500,000.00.", "Fine of Php 500000.",
                     "Fine of PHP2,000,000."):
            with self.subTest(text=text):
                self.assertEqual(self.check(text, self.PESOS), [])

    def test_at_least_count_matches_the_spelled_out_quote(self):
        self.assertEqual(self.check("The maximum penalty applies when at least 100 "
                                    "persons are affected.", self.LEAST), [])

    def test_at_least_count_needs_the_same_number_in_the_quote(self):
        for text in ("The maximum penalty applies when at least 1,000 persons are hit.",
                     "The maximum penalty applies when at least 10 persons are hit."):
            with self.subTest(text=text):
                self.assertEqual(self.check(text, self.LEAST), [5])

    def test_figure_is_not_a_prefix_match(self):
        for text, quote in (("Keep it 60 months.", self.MONTHS),
                            ("Fine of ₱500.", self.PESOS)):
            with self.subTest(text=text):
                self.assertEqual(self.check(text, quote), [5])

    def test_figure_must_sit_in_a_quote_of_the_same_obligation(self):
        other = obligation("RA 10175 Sec. 13", URL13, quotes=[self.MONTHS])
        mine = obligation("RA 10173 Sec. 20", URL20, text="Keep it 6 months.")
        self.assertEqual(rules(run(other + mine, self.HEAD)), [5])

    def test_each_missing_figure_is_reported_once(self):
        body = obligation("RA 10173 Sec. 20", URL20,
                          text="Pay 5% within 15 days, or 5% again.")
        self.assertEqual(rules(run(body)), [5, 5])


class SummaryRulesTest(unittest.TestCase):
    """Rule 9: a Summary is short, holds no digit and holds no link."""

    def check(self, summary):
        return rules(run(obligation("RA 10173 Sec. 16", URL, summary=summary)))

    def test_summary_up_to_50_words_passes(self):
        self.assertEqual(self.check("word " * 50), [])

    def test_summary_over_50_words_is_rule_9(self):
        self.assertEqual(self.check("word " * 51), [9])

    def test_wrapped_summary_counts_every_line(self):
        # Rule 9 on the Summary line, then rule 8 for the wrap on the next line.
        self.assertEqual(self.check("word " * 30 + "\n  " + "word " * 21), [9, 8])

    def test_summary_with_a_figure_is_rule_9(self):
        self.assertEqual(self.check("Report a breach within 72 hours."), [9])
        self.assertEqual(self.check("Notify 100 or more individuals."), [9])

    def test_summary_with_any_digit_is_rule_9(self):
        # Thresholds and forms rule 5's figure pattern does not read.
        for summary in ("Not for users under 18.", "Report within 72h.",
                        "Open to 100+ users.", "Pay 5x the tax.", "Due in the 1st month."):
            with self.subTest(summary=summary):
                self.assertEqual(self.check(summary), [9])

    def test_summary_with_a_link_is_rule_9(self):
        summary = f"Keep data secure, see [the Act]({URL})."
        self.assertIn(9, rules(run(obligation("RA 10173 Sec. 16", URL, summary=summary))))

    def test_plain_summary_without_digits_passes(self):
        self.assertEqual(self.check("Report a breach within the period the Act sets."), [])

    def test_empty_or_blank_summary_is_rule_9(self):
        # A bare `- **Summary:**` bullet has the field, so rule 8 passes it.
        for summary in ("", "   ", "\t"):
            with self.subTest(summary=summary):
                self.assertEqual(self.check(summary), [9])

    def test_summary_text_on_the_wrapped_line_is_not_empty(self):
        # Only the wrap is reported (rule 8); the Summary is not called empty.
        self.assertEqual(self.check("\n  Keep personal information secure."), [8])

    def test_each_failing_summary_is_reported(self):
        body = (obligation("RA 10173 Sec. 16", URL, summary="word " * 51)
                + obligation("RA 10173 Sec. 16", URL, summary="Pay 5% of it."))
        self.assertEqual(rules(run(body)), [9, 9])


class CodeFieldRulesTest(unittest.TestCase):
    """Rules 10 to 12: the In code and Steps fields. Rule 8 requires In code (see
    ObligationShapeTest) and not Steps, which only an item with an outside-code duty
    has."""

    EVIDENCE = "a consent step before the first write of personal information"
    OUTSIDE = "none (outside code) — the registration is filed with the agency"
    RULE = "none (rule) — the Act states a penalty"
    LINK = "[the BIR site](https://www.bir.gov.ph/x)"
    STEPS = f"1. Open {LINK}. 2. File the form. (checked 2026-12-01)"

    def body(self, in_code=None, steps=None):
        return obligation("RA 10173 Sec. 16", URL, in_code=in_code, steps=steps)

    def check(self, in_code=None, steps=None):
        return rules(run(self.body(in_code, steps)))

    def test_in_code_and_steps_are_known_fields(self):
        for in_code, steps in ((self.EVIDENCE, None), (self.RULE, None),
                               (self.EVIDENCE, self.STEPS), (self.OUTSIDE, self.STEPS)):
            with self.subTest(in_code=in_code, steps=steps):
                self.assertEqual(self.check(in_code, steps), [])
        ob = parse_reference(self.body(self.EVIDENCE, self.STEPS)).obligations[0]
        self.assertEqual(list(ob.fields)[-3:], ["In code", "Steps", "Read"])

    def test_unknown_field_message_lists_the_new_fields(self):
        ref = parse_reference("### T\n- **Note:** x\n")
        for name in ("In code", "Steps"):
            self.assertIn(name, ref.shape[0][1])

    def test_duplicate_in_code_is_rule_8(self):
        body = self.body(self.EVIDENCE).replace(
            "- **Read:**", f"- **In code:** {self.EVIDENCE}\n- **Read:**")
        self.assertEqual(rules(run(body)), [8])

    def test_wrapped_in_code_fails_rule_8(self):
        # /compliance-suggest finds In code by its bullet line alone, so a wrap would
        # hide the rest of the hint from it.
        bullet = f"- **In code:** {self.EVIDENCE}\n"
        body = self.body(self.EVIDENCE).replace(bullet, bullet + "  and a stored record.\n")
        self.assertEqual(rules(run(body)), [8])

    def test_wrapped_steps_fails_rule_8(self):
        # Steps is copied to the developer word for word, so a wrap would cut it. The
        # date sits on the wrapped line: the joined text is valid, only the wrap fails.
        steps = f"1. Open {self.LINK}. 2. File the form."
        body = self.body(self.EVIDENCE, steps + " (checked 2026-12-01)").replace(
            " (checked 2026-12-01)", "\n  (checked 2026-12-01)")
        self.assertEqual(rules(run(body)), [8])

    def test_in_code_empty_fails_rule_10(self):
        for in_code in ("", "   "):
            with self.subTest(in_code=in_code):
                self.assertEqual(self.check(in_code), [10])

    def test_in_code_bad_none_prefix_fails_rule_10(self):
        for in_code in ("none — outside", "none", "none (outside code) —",
                        "none (rule)— why", "none (outside code) - why",
                        "none (outside code) – why", "None (rule) — why",
                        "none (rules) — why"):
            with self.subTest(in_code=in_code):
                self.assertEqual(self.check(in_code), [10])

    def test_evidence_that_only_resembles_none_passes(self):
        self.assertEqual(self.check("nonetheless a consent step is stored"), [])

    def test_outside_code_needs_steps_rule_11(self):
        self.assertEqual(self.check(self.OUTSIDE), [11])
        self.assertEqual(self.check(self.OUTSIDE, self.STEPS), [])

    def test_rule_item_with_steps_fails_rule_11(self):
        self.assertEqual(self.check(self.RULE, self.STEPS), [11])
        self.assertEqual(self.check(self.RULE), [])

    def test_evidence_item_may_have_steps(self):
        self.assertEqual(self.check(self.EVIDENCE, self.STEPS), [])
        self.assertEqual(self.check(self.EVIDENCE), [])

    def test_steps_host_suffix_rule_12(self):
        for url, expected in (
            ("https://www.bir.gov.ph/x", []),
            ("https://www.bir.gov.ph:8443/x", []),
            ("HTTPS://WWW.BIR.GOV.PH/x", []),
            ("https://bir.gov.ph.example.com/x", [12]),
            ("https://privacy.gov.ph.evil.org/x", [12]),
            ("https://evil.org/www.bir.gov.ph", [12]),
            ("https://www.bir.gov.ph@evil.org/x", [12]),
            ("https://evil.org\\x.gov.ph/x", [12]),  # a browser reads `\` as `/`
            ("https://evil.org%2F.gov.ph/x", [12]),
            # `\` ends the authority in a browser, so the `@` after it is path text;
            # urlparse still reads x.gov.ph as the host.
            ("https://evil.org\\x@x.gov.ph/x", [12]),
            ("https://evil.org\\@x.gov.ph/x", [12]),
            ("https://user@www.bir.gov.ph/x", [12]),  # userinfo has no place in a link
            ("https://notgov.ph/x", [12]),
            ("mailto:help@bir.gov.ph", [12]),
            # Only https: a Steps link may later be rendered as clickable HTML.
            ("javascript://x.gov.ph/", [12]),
            ("http://www.bir.gov.ph/x", [12]),
            ("https://[www.bir.gov.ph/x", [12]),  # urlparse raises ValueError on this
        ):
            with self.subTest(url=url):
                steps = f"1. Open [the site]({url}). (checked 2026-12-01)"
                self.assertEqual(self.check(self.OUTSIDE, steps), expected)

    def test_each_bad_steps_link_is_reported(self):
        steps = (f"1. Open {self.LINK}. 2. See [a](https://a.example.com/x) "
                 "and [b](https://b.example.com/x). (checked 2026-12-01)")
        self.assertEqual(self.check(self.OUTSIDE, steps), [12, 12])

    def test_steps_needs_checked_date_rule_12(self):
        for steps in (f"1. Open {self.LINK}.",
                      f"1. Open {self.LINK}. (checked)",
                      f"1. Open {self.LINK}. (checked 2026-12)",
                      f"1. Open {self.LINK}. (checked 2026-13-45)",
                      f"1. Open {self.LINK}. (checked 2026-12-01) then more.",
                      f"1. (checked 2026-12-01) Open {self.LINK}."):
            with self.subTest(steps=steps):
                self.assertEqual(self.check(self.OUTSIDE, steps), [12])

    def test_steps_without_link_fails_rule_12(self):
        steps = "1. Visit the BIR office. (checked 2026-12-01)"
        self.assertEqual(self.check(self.OUTSIDE, steps), [12])
        # An empty field has no link and no date; each is reported.
        self.assertEqual(self.check(self.OUTSIDE, ""), [12, 12])

    def test_problems_sit_on_the_first_line_of_the_field(self):
        for in_code, steps, field_name in (("", None, "In code"),
                                           (self.OUTSIDE, None, "In code"),
                                           (self.RULE, self.STEPS, "Steps"),
                                           (self.OUTSIDE, "1. Go. (checked 2026-12-01)", "Steps")):
            with self.subTest(in_code=in_code, steps=steps):
                ref = parse_reference(front() + self.body(in_code, steps))
                [problem] = check_reference("demo.md", ref, FIXTURE, {})
                self.assertEqual(problem.line,
                                 ref.obligations[0].field_lines[field_name][0])


class BareMentionAndWarningTest(unittest.TestCase):
    def test_bare_mention_fails(self):
        body = "Also see RA 10175.\n\n" + obligation("RA 10173 Sec. 16", URL)
        self.assertEqual(rules(run(body)), [6])

    def test_allowlisted_act_now_in_lexifina_warns(self):
        body = obligation("RA 8293 Sec. 172", ELIBRARY)
        head = front(sources=("RA 8293",))
        problems = run(body, head, {"RA 8293": ELIBRARY})
        self.assertEqual(len(problems), 1)
        self.assertEqual(problems[0].rule, 7)
        self.assertIs(problems[0].warning, True)
        self.assertEqual(problems[0].file, "demo.md")
        self.assertEqual(problems[0].line, 12)

    def test_allowlisted_act_missing_from_lexifina_does_not_warn(self):
        body = obligation("RA 7277 Sec. 1", ELIBRARY)
        head = front(sources=("RA 7277",))
        self.assertEqual(run(body, head, {"RA 7277": ELIBRARY}), [])

    def test_unused_allowlist_entries_do_not_warn(self):
        body = obligation("RA 10173 Sec. 16", URL)
        self.assertEqual(run(body, allowlist={"RA 8293": ELIBRARY}), [])


ELIB = "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2"
ALLOWLIST_TEXT = f"""\
Rows below are checked by the citation script.

| Key | URL | Why not in lexifina |
|---|---|---|
| RA 7277 | {ELIB}/3140 | Not in lexifina's record |
| RA 8293 | {ELIB}/4371 | Not in lexifina's record |
| IC Memorandum Circular 2023-01 | {ELIB}/96925 | IRR; lexifina holds statutes only |
"""


class LoadAllowlistTest(unittest.TestCase):
    def test_load_allowlist(self):
        self.assertEqual(load_allowlist(ALLOWLIST_TEXT), {
            "RA 7277": f"{ELIB}/3140",
            "RA 8293": f"{ELIB}/4371",
            "IC Memorandum Circular 2023-01": f"{ELIB}/96925",
        })

    def test_row_without_a_url_keeps_its_key_with_an_empty_url(self):
        text = "| Key | URL |\n|:--|--:|\n| RA 7277 |  | note |\n| RA 8293 |\n"
        self.assertEqual(load_allowlist(text), {"RA 7277": "", "RA 8293": ""})


def cli(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(argv))
    return code, out.getvalue(), err.getvalue()


class MainTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.allowlist = self.write("allowlist.md", ALLOWLIST_TEXT)

    def write(self, name, text):
        path = self.tmp / name
        path.write_text(text, encoding="utf-8")
        return str(path)

    def check(self, *files, allowlist=None):
        return cli("--lexifina", str(FIXTURE),
                   "--allowlist", allowlist or self.allowlist, *files)

    def clean_reference(self):
        # Why this way: a run with no file arguments falls back to the repo's real
        # skills/ph-dev-law/references/*.md, so a test that asserts the
        # file count or an exact output would break once those files exist.
        return self.write("demo.md", front() + obligation("RA 10173 Sec. 16", URL))

    def test_main_returns_0_when_clean(self):
        code, out, err = self.check(self.clean_reference())
        self.assertEqual(code, 0)
        # The fixture sits inside this repo, so a git lookup that walked up would
        # print this repo's sha; it is not a clone and must say so.
        self.assertEqual(out, "checked 1 file(s) against lexifina (no git HEAD)\n")
        self.assertEqual(err, "")

    def test_main_returns_1_on_problem(self):
        body = "Also see RA 10175.\n\n" + obligation("RA 10173 Sec. 16", URL)
        ref = self.write("demo.md", front() + body)
        code, out, _ = self.check(ref)
        self.assertEqual(code, 1)
        self.assertIn(f"{ref}:9: rule 6: ", out)
        self.assertIn("checked 1 file(s)", out)

    def test_warnings_alone_return_0(self):
        ref = self.write("demo.md", front(sources=("RA 8293",))
                         + obligation("RA 8293 Sec. 172", ELIBRARY))
        code, out, _ = self.check(ref)
        self.assertEqual(code, 0)
        self.assertIn(f"{ref}:12: warning: rule 7: ", out)

    def test_missing_file_is_a_problem(self):
        gone = str(self.tmp / "gone.md")
        code, out, _ = self.check(gone)
        self.assertEqual(code, 1)
        self.assertIn(f"{gone}:1: rule 0: file not found", out)
        self.assertIn("checked 1 file(s)", out)

    def test_allowlist_row_without_url_fails(self):
        allowlist = self.write(
            "empty-url.md", "| Key | URL | Why |\n|---|---|---|\n| RA 7277 |  | n |\n")
        code, out, _ = self.check(self.clean_reference(), allowlist=allowlist)
        self.assertEqual(code, 1)
        self.assertIn(f"{allowlist}:3: rule 3: ", out)
        self.assertIn("checked 1 file(s)", out)

    def test_main_returns_2_without_clone(self):
        no_data = self.tmp / "no-data"
        no_data.mkdir()
        for missing in (self.tmp / "no-clone", no_data):
            with self.subTest(missing=missing.name):
                code, out, err = cli("--lexifina", str(missing),
                                     "--allowlist", self.allowlist)
                self.assertEqual(code, 2)
                self.assertEqual(out, "")
                self.assertIn("git clone --depth 1 https://github.com/lexifina/"
                              "philippines-law ~/.cache/lexifina/philippines-law", err)

    def test_missing_allowlist_returns_2(self):
        code, out, err = self.check(allowlist=str(self.tmp / "nope.md"))
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("nope.md", err)

    @unittest.skipUnless(shutil.which("git"), "git is not installed")
    def test_prints_the_short_head_sha_of_a_git_clone(self):
        clone = self.tmp / "clone"
        # The whole fixture, so the clean reference's citation resolves in it.
        shutil.copytree(FIXTURE, clone)
        git = ["git", "-C", str(clone)]
        subprocess.run(git + ["init", "-q"], check=True)
        subprocess.run(git + ["-c", "user.name=t", "-c", "user.email=t@example.com",
                              "-c", "commit.gpgsign=false",
                              "commit", "-q", "--allow-empty", "-m", "x"], check=True)
        sha = subprocess.run(git + ["rev-parse", "--short", "HEAD"], check=True,
                             capture_output=True, text=True).stdout.strip()
        code, out, _ = cli("--lexifina", str(clone), "--allowlist", self.allowlist,
                           self.clean_reference())
        self.assertEqual(code, 0)
        self.assertEqual(out, f"checked 1 file(s) against lexifina {sha}\n")


class LinkShapeTest(unittest.TestCase):
    """Rule 8: once the parsed links are removed, no bracket or URL may remain."""

    PROBES = {
        "title after the url": '[x](https://example.org "t")',
        "bracket in the label": "[LawPhil [archived]](https://example.org)",
        "escaped bracket in the label": "[LawPhil \\] page](https://example.org)",
        "spaces inside the parentheses": "[x]( https://example.org )",
        "url on the next line": "[x](\n  https://example.org)",
        "autolink": "<https://example.org>",
        "bare url": "see https://example.org",
        "html anchor": '<a href="x">x</a>',
        "stray bracket before a link": f"x [ [NPC Circular 16-03]({ELIBRARY})",
    }

    def test_unparsed_links_and_brackets_are_rule_8(self):
        head = front(sources=("RA 10173", "NPC Circular 16-03"))
        allowed = {"NPC Circular 16-03": ELIBRARY}
        for name, read in self.PROBES.items():
            with self.subTest(probe=name):
                body = obligation("RA 10173 Sec. 16", URL, read=read)
                self.assertEqual(set(rules(run(body, head, allowed))), {8})

    def test_label_cannot_hold_a_bracket(self):
        # An open bracket before a link must not be swallowed into its label.
        ref = parse_reference("See [a [b](https://example.org).\n")
        self.assertEqual([c.label for c in ref.citations], ["b"])


class QuoteBlockTest(unittest.TestCase):
    """Rule 8: a quote sits inside an obligation, header and body at column 0."""

    GOOD = obligation("RA 10173 Sec. 20", URL20)
    HEAD = f"> Quote — [RA 10173 Sec. 20]({URL20})\n"
    BODY = "".join(f"> {row}\n" for row in QuoteRulesTest.LINES)

    def test_quote_inside_an_obligation_passes(self):
        self.assertEqual(rules(run(self.GOOD + "\n" + self.HEAD + self.BODY)), [])

    def test_quote_under_a_section_heading_is_rule_8(self):
        body = self.GOOD + "\n## Notes\n\n" + self.HEAD + self.BODY
        self.assertEqual(rules(run(body)), [8])

    def test_quote_before_the_first_obligation_is_rule_8(self):
        self.assertEqual(rules(run(self.HEAD + self.BODY + "\n" + self.GOOD)), [8])

    def test_indented_header_is_rule_8(self):
        body = self.GOOD + "\n " + self.HEAD + self.BODY
        self.assertEqual(rules(run(body)), [8])

    def test_bold_header_is_rule_8(self):
        head = f"> **Quote** — [RA 10173 Sec. 20]({URL20})\n"
        self.assertEqual(rules(run(self.GOOD + "\n" + head + self.BODY)), [8])

    def test_indented_body_line_is_rule_8(self):
        body = self.GOOD + "\n" + self.HEAD + self.BODY + "  > more words\n"
        self.assertEqual(rules(run(body)), [8])

    def test_unindented_lazy_line_after_a_body_is_rule_8(self):
        # Markdown folds this line into the quote; the checker would not see it.
        body = self.GOOD + "\n" + self.HEAD + self.BODY + "lazy words\n"
        self.assertEqual(rules(run(body)), [8])

    def test_lazy_line_after_a_stray_quote_is_rule_8_too(self):
        body = self.GOOD + "\n## Notes\n\n" + self.HEAD + self.BODY + "lazy words\n"
        self.assertEqual(rules(run(body)), [8, 8])  # the stray quote, the lazy line


class FieldBulletSpellingTest(unittest.TestCase):
    def test_bold_bullets_outside_an_obligation_are_rule_8(self):
        good = obligation("RA 10173 Sec. 16", URL)
        for bullet in ("+ **Cite:** x", "1. **Cite:** x", "1) **Cite:** x",
                       "- __Cite:__ x", "* __Cite__: x", "- **Cite**: x"):
            with self.subTest(bullet=bullet):
                self.assertEqual(rules(run(f"{bullet}\n\n" + good)), [8])


class ActSpellingTest(unittest.TestCase):
    GOOD = obligation("RA 10173 Sec. 16", URL)

    def test_more_spellings_are_bare_mentions(self):
        for text in ("R.A. No. 10173", "RA No. 10173", "Republic Act 10173",
                     "R.A 10173", "Rep. Act No. 10173", "RA-10173", "RA10173",
                     "RA\u202f10173", "RA\t10173", "P.D. 1", "PD No. 1",
                     "Presidential Decree No. 1", "E.O. 5", "Executive Order No. 5",
                     "Batas Pambansa Blg. 22", "B.P. Blg. 22",
                     "Commonwealth Act No. 146", "C.A. No. 146", "REPUBLIC ACT NO. 5"):
            with self.subTest(text=text):
                self.assertEqual(rules(run(f"See {text}.\n\n" + self.GOOD)), [6])

    def test_spelling_in_a_non_citation_label_is_bare(self):
        body = obligation("RA 10173 Sec. 16", URL,
                          read="[the order, E.O. 5](https://example.org)")
        self.assertEqual(rules(run(body)), [6])

    def test_words_without_a_number_are_not_mentions(self):
        prose = ("The Republic Act applies, as an executive order or a presidential "
                 "decree might. Made ca. 1990 under No. 5 of the plan; see the RA.")
        self.assertEqual(rules(run(prose + "\n\n" + self.GOOD)), [])


class OneActPerLabelTest(unittest.TestCase):
    def test_label_naming_a_second_act_fails_rule_1(self):
        for label in ("RA 10173 Sec. 16 (and RA 10175 Sec. 4)",
                      "RA 10173 Sec. 16 (Republic Act No. 10175)",
                      "RA 10173 Sec. 16 R.A. 10173"):
            with self.subTest(label=label):
                self.assertEqual(rules(run(obligation(label, URL))), [1])


class FrontMatterShapeTest(unittest.TestCase):
    BODY = obligation("RA 10173 Sec. 16", URL)
    KEYS = ("area: demo\nlast-checked: 2026-12-01\nreviewed-by: []\n"
            "sources:\n  - RA 10173\n")

    def test_front_matter_without_a_closing_line_is_rule_4(self):
        problems = run(self.BODY, "---\n" + self.KEYS)
        self.assertEqual(rules(problems), [4])
        self.assertIn("front matter not closed", problems[0].message)

    def test_a_line_that_is_not_yaml_of_the_allowed_shapes_is_rule_4(self):
        for extra in ("# a comment", "- RA 10173", "some words", "  key: value",
                      "area = demo"):
            with self.subTest(extra=extra):
                head = f"---\n{self.KEYS}{extra}\n---\n\n"
                self.assertEqual(rules(run(self.BODY, head)), [4])

    def test_allowed_front_matter_shapes_pass(self):
        head = f"---\n{self.KEYS}\ntitle: A title\nnotes:\n---\n\n"
        self.assertEqual(rules(run(self.BODY, head)), [])


if __name__ == "__main__":
    unittest.main()
