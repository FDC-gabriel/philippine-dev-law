"""Check the citations in the skill's reference files against lexifina."""

# Why this way: the hints below use `X | Y` unions such as `str | list[str]`
# and `Path | None`, which raise TypeError at import on Python 3.9 unless
# annotations stay unevaluated. Plain `list[str]` works there without this.
from __future__ import annotations

import argparse
import csv
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlparse

ACT_KEY = re.compile(r"\b(?:RA|PD|EO|BP|CA) \d+")

# Why this way: ACT_KEY is the canonical form a citation label starts with. Rule 6
# also reads the other ways an author names an act, so a mention cannot dodge the
# check by spelling: "Republic Act No. 10173", "R.A. 10173", "RA-10173", "ra 10173",
# a tab, a non-breaking space or a narrow one (an editor inserts them when it wraps a
# line), and the long names of decrees, orders and Batas Pambansa. A number must
# follow, so "the Republic Act" or "ca. 1990" is not a mention.
_SP = r"[ \t\u00a0\u202f]"
_ACT_NAME = (r"(?:(?:Republic|Commonwealth)" + _SP + r"+Act|Rep\.?" + _SP + r"*Act"
             r"|Presidential" + _SP + r"+Decree|Executive" + _SP + r"+Order"
             r"|Batas" + _SP + r"+Pambansa)")
MENTION = re.compile(
    r"\b(?:"
    r"(?:RA|PD|EO|BP|CA|R\.A\.?|P\.D\.?|E\.O\.?|B\.P\.?|C\.A\.?)"
    r"(?:" + _SP + r"*(?:(?:No|Blg)\.?" + _SP + r"*)?|-)"
    r"|" + _ACT_NAME + _SP + r"+(?:(?:No|Blg)\.?" + _SP + r"*)?"
    r")\d+",
    re.IGNORECASE,
)

# The nine fields every obligation has, once each, written `- **<Name>:**`.
# Summary comes first: it is the line a checklist reply lifts, and the other eight
# keep the order they always had. In code sits after See a lawyer when, where the
# README tells an author to put it.
# Why this way: In code is required now that all six reference files carry it. It
# stayed optional until then, because requiring it earlier would have failed every
# file that did not have it yet.
FIELD_NAMES = ("Summary", "Obligation", "Applies when", "Cite", "Agency", "Changes",
               "See a lawyer when", "In code", "Read")
# Why this way: the design caps a Summary at 50 words (Ruling 50) so the online
# store's checklist still fits one reply. 35 was the first cap; in the first two
# reference files 11 of 29 summaries narrowed a duty, actor or exception to fit it,
# nearly all at exactly 35 words. Rule 9 enforces the cap.
SUMMARY_MAX_WORDS = 50

# Why this way: Steps stays optional because only an item with a duty outside code
# has one; rules 11 and 12 decide where it must and must not appear.
OPTIONAL_FIELDS = ("Steps",)
# The two `In code:` values that name no evidence. The separator is a space, an em dash
# (U+2014) and a space; a value that starts with `none` and with neither fails rule 10.
IN_CODE_OUTSIDE = "none (outside code) — "
IN_CODE_RULE = "none (rule) — "
STEPS_CHECKED = re.compile(r"\(checked ([0-9]{4}-[0-9]{2}-[0-9]{2})\)\s*$")
OFFICIAL_HOST = ".gov.ph"

QUOTE_SHAPE = ("a quote is `> Quote — [label](url)` then `> text` lines, all from "
               "column 0, with nothing else on the header line")
QUOTE_OUTSIDE = "a quote belongs inside a ### obligation"

# Why this way: label and URL are matched together so a bare-mention scan can
# drop the whole link. Labels hold no bracket (a `[` before the link would be
# swallowed into its label, and a `]` would end it early) and URLs hold no `)` or
# space. Anything the pattern leaves behind is reported by rule 8.
LINK = re.compile(r"\[([^\[\]]+)\]\(([^)\s]+)\)")
# What must not remain on a line once its links are removed: a bracket, an HTML
# anchor or autolink, a bare URL.
UNPARSED = re.compile(r"[\[\]]|<a|<http|://", re.IGNORECASE)

FIELD = re.compile(r"^- \*\*([^*:]+):\*\*\s*(.*?)\s*$")
HEADING = re.compile(r"^(#{1,3}) (.*\S)\s*$")
# Why this way: em dash, en dash and hyphen all open a quote. Authors type
# whichever their editor gives them, and a header the parser skips would turn
# a quote into plain prose that no check ever sees.
QUOTE_HEAD = re.compile(r"^>\s*Quote [\u2014\u2013-] \[([^\[\]]+)\]\(([^)\s]+)\)\s*$")
# Why this way: a bold bullet in any spelling (`* **x**`, `+ **x**`, `1. **x**`,
# `- __x__`, `- **x**:`), so a field written slightly wrong is seen as a field gone
# wrong, not as prose.
FIELD_LIKE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\*\*|__)")
# Why this way: Markdown reads up to three spaces before `>` as a blockquote, so
# any such line that is not a parsed quote header or body is a quote the checker
# cannot see.
QUOTE_LINE = re.compile(r"^ {0,3}>")
LIST_ITEM = re.compile(r"^\s+-\s+(.*\S)\s*$")
FRONT_KEY = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*\S)?\s*$")


@dataclass
class Citation:
    label: str
    url: str
    line: int


@dataclass
class Quote:
    citation: Citation
    text: str
    line: int


@dataclass
class Obligation:
    title: str
    line: int
    fields: dict[str, str]
    quotes: list[Quote]
    # Why this way: every line each field covers (bullets and wrapped lines, over
    # all bullets of that name). Rules 1 and 4 ask "is this link in the Cite
    # field?" by line number, because re-reading the joined field text misparses
    # an unclosed `[` and loses a second Cite bullet.
    field_lines: dict[str, list[int]] = field(default_factory=dict)


@dataclass
class Reference:
    front: dict[str, str | list[str]]
    obligations: list[Obligation]
    citations: list[Citation]
    bare_mentions: list[tuple[int, str]]
    # Why this way: a quote outside any obligation is kept, not dropped, so
    # the checker can still verify it and nothing in the file escapes unseen.
    stray_quotes: list[Quote] = field(default_factory=list)
    # Rule 8 findings the parser sees while it reads lines: (line, message).
    shape: list[tuple[int, str]] = field(default_factory=list)
    # Rule 4 findings on the front matter's own lines: (line, message).
    front_shape: list[tuple[int, str]] = field(default_factory=list)


def _parse_front(lines: list[str]) -> dict[str, str | list[str]]:
    front: dict[str, str | list[str]] = {}
    key = None
    for raw in lines:
        item = LIST_ITEM.match(raw)
        if item and key is not None and isinstance(front[key], list):
            front[key].append(item.group(1))
            continue
        pair = FRONT_KEY.match(raw)
        if pair:
            key, value = pair.group(1), pair.group(2)
            # `key:` with nothing after it opens a list; `key: []` is the empty one.
            front[key] = value if value and value != "[]" else []
    return front


def _is_continuation(line: str) -> bool:
    """An indented, non-blank line that is not a bullet, heading or quote."""
    body = line.strip()
    return (
        line[:1] in (" ", "\t")
        and bool(body)
        and not FIELD.match(body)
        and not HEADING.match(body)
        and not body.startswith(">")
    )


def parse_reference(text: str) -> Reference:
    # Why this way: split on \r?\n only. str.splitlines() also breaks on form
    # feeds and U+2028, which would shift the line numbers an editor shows.
    lines = re.split(r"\r?\n", text)

    front: dict[str, str | list[str]] = {}
    front_shape: list[tuple[int, str]] = []
    body_start = 0
    if lines[0] == "---" and "---" in lines[1:]:
        close = lines.index("---", 1)
        front = _parse_front(lines[1:close])
        for n, raw in enumerate(lines[1:close], 2):
            if raw.strip() and not FRONT_KEY.match(raw) and not LIST_ITEM.match(raw):
                front_shape.append((n, "front matter line is not `key: value`, "
                                       "`key: []`, `key:` or an indented `- item`"))
        body_start = close + 1
    elif lines[0] == "---":
        # Why this way: with no closing line there is no body to read, and the file
        # as a whole would be judged as front matter. One report, nothing more.
        front = _parse_front(lines[1:])
        front_shape.append((1, "front matter not closed: no closing --- line"))
        body_start = len(lines)

    citations: list[Citation] = []
    mentions: list[tuple[int, str]] = []
    for i in range(body_start, len(lines)):
        for link in LINK.finditer(lines[i]):
            citations.append(Citation(link.group(1), link.group(2), i + 1))
        outside_links = LINK.sub(" ", lines[i])
        mentions += [(i + 1, m.group(0)) for m in MENTION.finditer(outside_links)]

    shape: list[tuple[int, str]] = []
    # 1-based lines of quote bodies: law text, so no rule 6 and no link-shape check.
    body_lines: set[int] = set()
    obligations: list[Obligation] = []
    stray_quotes: list[Quote] = []
    current: Obligation | None = None
    # The field a wrapped line would continue: set by a field bullet, cleared
    # by any other line, so only an indented line right after a bullet joins.
    open_field: str | None = None
    # The line right after a quote block: Markdown would fold it into the quote.
    lazy_at = -1
    i = body_start
    while i < len(lines):
        line = lines[i]
        heading = HEADING.match(line)
        bullet = FIELD.match(line)
        head = QUOTE_HEAD.match(line)
        if heading:
            # Any heading above level 3 ends the obligation, so later sections
            # cannot add fields or quotes to it.
            current = None
            open_field = None
            if len(heading.group(1)) == 3:
                current = Obligation(heading.group(2), i + 1, {}, [])
                obligations.append(current)
        elif current and bullet:
            open_field, value = bullet.group(1), bullet.group(2)
            if open_field not in FIELD_NAMES + OPTIONAL_FIELDS:
                shape.append((i + 1, f"unknown field {open_field!r}; the fields are "
                                     + ", ".join(FIELD_NAMES + OPTIONAL_FIELDS)))
            elif open_field in current.fields:
                shape.append((i + 1, f"field {open_field!r} appears more than once"))
            # Why this way: a repeated field is joined, not overwritten, so every
            # figure and link in it is still checked while rule 8 reports it.
            if open_field in current.fields:
                value = f"{current.fields[open_field]} {value}".strip()
            current.fields[open_field] = value
            current.field_lines.setdefault(open_field, []).append(i + 1)
        elif head:
            j = i + 1
            # Why this way: a quote body stops at the next quote header, so
            # two blocks written back to back stay two quotes, not one.
            while (j < len(lines) and lines[j].startswith(">")
                   and not QUOTE_HEAD.match(lines[j])):
                j += 1
            quoted = [row[1:].strip() for row in lines[i + 1:j]]
            citation = Citation(head.group(1), head.group(2), i + 1)
            quote = Quote(citation, " ".join(quoted), i + 1)
            (current.quotes if current else stray_quotes).append(quote)
            if current is None:
                # Kept in stray_quotes so rule 2 still reads it, and reported here.
                shape.append((i + 1, QUOTE_OUTSIDE))
            body_lines.update(range(i + 2, j + 1))
            open_field = None
            lazy_at = j
            i = j
            continue
        elif current and open_field and _is_continuation(line):
            joined = current.fields[open_field] + " " + line.strip()
            current.fields[open_field] = joined.strip()
            current.field_lines[open_field].append(i + 1)
            # Why this way: SKILL.md builds the checklist by searching for the first
            # four of these field bullets, and /compliance-suggest searches In code,
            # Steps and See a lawyer when the same way; a search returns only the
            # bullet's own line. A wrapped Summary would reach the agent as a permission
            # with its condition cut off, a wrapped Cite as a citation with links
            # missing, a wrapped In code as a hint without its condition, a wrapped
            # Steps (which is copied to the developer word for word) as steps without
            # their checked date, and a wrapped See a lawyer when (also copied word for
            # word) as a trigger cut short, though every rule here passes the joined
            # text. Obligation, Changes and Read are read from the whole ### block on
            # expand, so they may wrap. The report sits on the continuation line, not on
            # a field_lines count, which would also fire on a repeated bullet that the
            # duplicate report covers.
            if open_field in ("Summary", "Applies when", "Cite", "Agency", "In code",
                              "Steps", "See a lawyer when"):
                shape.append((i + 1, f"keep {open_field} on one line: a search reads "
                                     "only the bullet's own line"))
        else:
            open_field = None
            if QUOTE_LINE.match(line):
                # One report for the run, whose lines are quote text too and so
                # get no further reports.
                shape.append((i + 1, QUOTE_SHAPE))
                j = i + 1
                while (j < len(lines) and QUOTE_LINE.match(lines[j])
                       and not QUOTE_HEAD.match(lines[j])):
                    j += 1
                body_lines.update(range(i + 2, j + 1))
                lazy_at = j
                i = j
                continue
            if current is None and FIELD_LIKE.match(line):
                shape.append((i + 1, "a field bullet belongs under a ### obligation"))
            elif i == lazy_at and line.strip():
                shape.append((i + 1, "a line right after a quote is part of that "
                                     "quote in Markdown; leave a blank line"))
            elif current is not None and line.strip():
                shape.append((i + 1, "inside an obligation a line must be a field "
                                     "bullet, an indented line continuing the field "
                                     "above it, or part of a quote"))
        i += 1

    for i in range(body_start, len(lines)):
        # Why this way: LINK matches one well-formed link on one line, so a link the
        # author broke (a title after the URL, spaces inside the parentheses, a split
        # over two lines, an autolink) is never parsed, and its label could hide a
        # bad citation. Whatever the pattern leaves behind is the sign.
        if i + 1 not in body_lines and UNPARSED.search(LINK.sub(" ", lines[i])):
            shape.append((i + 1, "unparsed link or bracket: write a link as "
                                 "[label](url) on one line, with no bracket in the "
                                 "label and no space in the url"))
    bare_mentions = [m for m in mentions if m[0] not in body_lines]
    return Reference(front, obligations, citations, bare_mentions, stray_quotes,
                     shape, front_shape)


@dataclass
class Problem:
    file: str
    line: int
    rule: int
    message: str
    warning: bool = False


LEXIFINA_URL = "https://github.com/lexifina/philippines-law/"
_ACT_FOLDER = r"(?P<kind>[a-z]+)/(?P<year>[0-9]{4})/(?P<number>[0-9]+)"
LEX_FILE = re.compile(
    re.escape(LEXIFINA_URL) + r"blob/main/" + _ACT_FOLDER
    + r"/(?P<part>sec|art)-(?P<n>[0-9]+)\.md"
)
LEX_ACT = re.compile(re.escape(LEXIFINA_URL) + r"tree/main/" + _ACT_FOLDER + "/?")
LABEL = re.compile(r"(RA|PD|EO|BP|CA) ([0-9]+)\b(?: (Sec|Art)\. ([0-9]+))?")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

NUMBER = r"[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?"
# Why this way: the P and Php prefixes need a non-letter before them, or "SEP5"
# would read as a peso amount; statute text writes "Php500,000.00", so Php is
# case-insensitive while a bare P stays capital. The optional ")" lets the
# statute style "seventy-two (72) hours" read as 72 hours. Units match
# case-insensitively. shortcut: a range such as "10-15 days" yields only 15,
# upgrade if a reference needs ranges in its Obligation line.
# Why this way: a threshold such as "100 or more individuals" or "5 times" is a
# figure a wrong Obligation line can invent as easily as a deadline, so it is typed
# "count" and needs the same number in a quote. The two number groups differ because
# Python forbids a repeated group name: `count` is the number of a percent or unit
# figure, `tally` the number of this kind, `least` the number after "at least".
# "per cent" and "percentum" are how statutes write percent. "at least" skips up to
# three words so "at least one hundred (100) persons" reads as 100; it yields to a
# percent or unit after the number, so "at least two (2) years" stays years, and
# `(?!,?[0-9])` stops "1,000" from being cut to "1". shortcut: only "or more", "or
# less", "or fewer", "times" and "at least" mark a count, so "twice" is not read,
# upgrade when a reference states a threshold that way.
FIGURE = re.compile(
    rf"(?:₱\s*|(?<![A-Za-z])(?:(?i:php)\s*|P))(?P<amount>{NUMBER})"
    rf"|(?P<count>{NUMBER})\)?[\s-]*(?:(?P<percent>%|(?i:per\s*cent(?:um)?\b))"
    r"|(?i:(?:(?:calendar|working|business)\s+)?(?P<unit>day|hour|month|year)s?\b))"
    rf"|(?P<tally>{NUMBER})\)?\s+(?i:or\s+(?:more|less|fewer)\b|times\b)"
    rf"|(?i:at\s+least)\s+(?:[a-z-]+\s+){{0,3}}\(?(?P<least>{NUMBER})(?!,?[0-9])"
    r"(?!\)?[\s-]*(?:%|(?i:per\s*cent|(?:(?:calendar|working|business)\s+)?"
    r"(?:day|hour|month|year)s?\b)))"
)


def normalise(text: str) -> str:
    return " ".join(text.split())


def typed_figures(text: str) -> list[tuple[str, str]]:
    """Each figure as (digit run, kind): currency, percent, count, day, hour, month
    or year."""
    found = []
    for m in FIGURE.finditer(text):
        if m["amount"]:
            found.append((m["amount"], "currency"))
        elif m["tally"] or m["least"]:
            found.append((m["tally"] or m["least"], "count"))
        else:
            found.append((m["count"], "percent" if m["percent"] else m["unit"].lower()))
    return found


# Why this way: a number is one token however it is punctuated ("500,000.00"),
# so a quote cut at the comma in "Php500,000.00" counts as splitting it.
TOKEN = re.compile(r"[^\W_]+(?:[.,][0-9]+)*")


def verbatim_in(quote: str, law: str) -> bool:
    """True when quote sits in law without starting or ending inside a token."""
    # Why this way: a plain substring test lets a quote cut from "Php500,000.00"
    # as "(Php500", or from "(15) days" as "5) days", back a figure the law does
    # not state. The edges must fall on token boundaries at some occurrence.
    inside = {p for m in TOKEN.finditer(law) for p in range(m.start() + 1, m.end())}
    start = law.find(quote)
    while start != -1:
        if start not in inside and start + len(quote) not in inside:
            return True
        start = law.find(quote, start + 1)
    return False


def _value(number: str) -> Decimal:
    return Decimal(number.replace(",", ""))


def resolve(citation: Citation, lexifina: Path) -> Path | None:
    file = LEX_FILE.fullmatch(citation.url)
    if file:
        # Why this way: the file name must match the URL to the letter. lexifina
        # pads section numbers inconsistently (sec-16, sec-004), and a URL that
        # only matches by integer (sec-4) is a 404 on GitHub while the check
        # passes. Integers are compared only between label and URL.
        path = lexifina / file["kind"] / file["year"] / file["number"]
        path /= f"{file['part']}-{file['n']}.md"
        return path if path.is_file() else None
    act = LEX_ACT.fullmatch(citation.url)
    if act:
        folder = lexifina / act["kind"] / act["year"] / act["number"]
        return folder if folder.is_dir() else None
    return None


def _allowlist_key(label: str, allowlist: dict[str, str]) -> str | None:
    # Why this way: (?!\w) keeps "RA 8293" from claiming the label "RA 82930
    # Sec. 1", and the longest hit wins so "IC Circular 2023-01-A" is not read
    # as its prefix "IC Circular 2023-01" (which the sources list would lack).
    hits = [k for k in allowlist if re.match(re.escape(k) + r"(?!\w)", label)]
    return max(hits, key=len, default=None)


def _check_citation(
    cite: Citation, lexifina: Path, allowlist: dict[str, str]
) -> tuple[str | None, str | None]:
    """Rule 1 for one citation: its act or allowlist key, and the problem if any."""
    if not cite.url.startswith(LEXIFINA_URL):
        key = _allowlist_key(cite.label, allowlist)
        if key:
            return key, None
        return None, (f"{cite.label!r} is not a lexifina link and its label "
                      "starts with no allowlist key")
    label = LABEL.match(cite.label)
    key = f"{label[1]} {label[2]}" if label else None
    if resolve(cite, lexifina) is None:
        return key, f"{cite.url} is not a file or act folder in lexifina"
    if label is None:
        return None, f"label {cite.label!r} must start with an act key such as RA 10173"
    file = LEX_FILE.fullmatch(cite.url)
    url = file or LEX_ACT.fullmatch(cite.url)
    url_section = (file["part"], int(file["n"])) if file else None
    label_section = (label[3].lower(), int(label[4])) if label[3] else None
    if (label[1].lower(), int(label[2]), label_section) != (
        url["kind"], int(url["number"]), url_section
    ):
        return key, f"label {cite.label!r} does not match its URL {cite.url}"
    return key, None


def _is_date(value: object) -> bool:
    if not isinstance(value, str) or not DATE.fullmatch(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _in_code_form(in_code: str) -> str | None:
    """The `none (...) — ` prefix the value starts with and has text after, or None."""
    for prefix in (IN_CODE_OUTSIDE, IN_CODE_RULE):
        if in_code.startswith(prefix) and in_code[len(prefix):].strip():
            return prefix
    return None


def _host(url: str) -> str:
    """The host a browser would contact, lower-cased; "" when the scheme is not https,
    the URL has no host, or its authority is not a plain host with an optional port."""
    try:
        parsed = urlparse(url)
    except ValueError:  # urlparse raises on an unclosed `[`, which LINK lets through
        return ""
    # Why this way: a Steps link may later be rendered as clickable HTML, and
    # "javascript://x.gov.ph/" has a .gov.ph authority; every official link is https.
    if parsed.scheme != "https":
        return ""
    # Why this way: urlparse ends the authority only at `/?#` and `.hostname` keeps
    # what follows the last `@`, but a browser also ends it at `\` in http and https
    # URLs, so "https://evil.org\x@x.gov.ph/x" is host x.gov.ph here and evil.org
    # there. The whole authority must be a plain host and an optional port: that
    # rejects `\` anywhere in it, and userinfo, which an official link has no use for.
    if not re.fullmatch(r"[a-z0-9.-]+(:[0-9]+)?", parsed.netloc, re.IGNORECASE):
        return ""
    return parsed.hostname or ""


def _lexifina_keys(lexifina: Path) -> set[str]:
    with (lexifina / "data" / "laws.csv").open(newline="", encoding="utf-8") as f:
        return {row["key"] for row in csv.DictReader(f)}


def check_reference(
    name: str, ref: Reference, lexifina: Path, allowlist: dict[str, str]
) -> list[Problem]:
    problems: list[Problem] = []

    def report(line: int, rule: int, message: str, warning: bool = False) -> None:
        problems.append(Problem(name, line, rule, message, warning))

    quotes = [q for ob in ref.obligations for q in ob.quotes] + ref.stray_quotes

    # Why this way: a Read or prose link such as [pribado](https://github.com/...)
    # points at a tool or a source page; it is not a citation and must not need an
    # allowlist row or a sources entry. A link is a citation when it sits in a Cite
    # field or a quote header (those stay strict, whatever the label), or when its
    # label starts with an act key or an allowlist key. Membership is by line, from
    # the lines the parser says each Cite bullet and its wrapped lines cover.
    cite_lines = {n for ob in ref.obligations for n in ob.field_lines.get("Cite", [])}
    strict_lines = cite_lines | {q.line for q in quotes}

    # Rule 1, and the keys rules 4 and 7 need.
    cited: dict[str, int] = {}
    # Why this way: the parser drops whole links before it looks for bare act keys,
    # so "[see RA 10173](https://example.org)" would hide its key from rule 6. Here
    # the allowlist is known: a label that starts with no act key or allowlist key
    # does not cite what it mentions, so each act key inside it is a bare mention.
    in_label: list[tuple[int, str]] = []
    for cite in ref.citations:
        names_a_source = (ACT_KEY.match(cite.label)
                          or _allowlist_key(cite.label, allowlist))
        if not names_a_source:
            in_label += [(cite.line, m.group(0)) for m in MENTION.finditer(cite.label)]
        elif ACT_KEY.match(cite.label) and len(MENTION.findall(cite.label)) > 1:
            # Why this way: the key, section and URL checks read one act from the
            # label's start, so a second act named later in it is never verified.
            report(cite.line, 1, f"label {cite.label!r} names more than one act; "
                                 "cite each act with its own label")
        if cite.line not in strict_lines and not names_a_source:
            continue
        key, message = _check_citation(cite, lexifina, allowlist)
        # Why this way: a Cite link is what a reader opens to check the claim, and a
        # whole act is not a provision. The act key still counts for rule 4, so only
        # the message is replaced; a quote header with a whole-act URL is rule 2's.
        if cite.line in cite_lines and LEX_ACT.fullmatch(cite.url):
            message = "a Cite link must point at a provision file, not a whole act"
        if message:
            report(cite.line, 1, message)
        # Why this way: a key is kept even when rule 1 failed on the citation,
        # so one run also shows a sources gap instead of hiding it until the fix.
        if key:
            cited.setdefault(key, cite.line)

    # Rule 2, over obligation quotes and stray quotes alike.
    for quote in quotes:
        if not LEX_FILE.fullmatch(quote.citation.url):
            report(quote.line, 2, "a quote must cite a lexifina provision file")
            continue
        path = resolve(quote.citation, lexifina)
        # Why this way: a quote header is also a citation, so rule 1 has
        # already reported its dead link; a second rule 2 would repeat it.
        if path is None:
            continue
        text = normalise(quote.text)
        # Why this way: "" is a substring of any text, so an empty quote would
        # pass the match below and prove nothing.
        if not text:
            report(quote.line, 2, "quote has no text")
            continue
        # Why this way: the file's first line is its "# Section 16" title, not law text.
        law = normalise(path.read_text(encoding="utf-8").partition("\n")[2])
        if not verbatim_in(text, law):
            where = path.relative_to(lexifina)
            report(quote.line, 2, f"quote is not verbatim text of {where} "
                                  "(or it starts or ends inside a word or number)")

    # Rule 4. Why this way: `name` may carry a directory, so the area is its stem.
    for line, message in ref.front_shape:
        report(line, 4, message)
    area = Path(name).stem
    if ref.front.get("area") != area:
        report(1, 4, f"front matter needs area: {area}")
    if not _is_date(ref.front.get("last-checked")):
        report(1, 4, "front matter needs last-checked: YYYY-MM-DD")
    for key in ("reviewed-by", "sources"):
        if not isinstance(ref.front.get(key), list):
            report(1, 4, f"front matter needs {key} as a list")
    sources = ref.front.get("sources")
    for key, line in cited.items():
        # Why this way: the isinstance guard stops `sources: RA 10173` (a str)
        # from passing as a substring test.
        if not isinstance(sources, list) or key not in sources:
            report(line, 4, f"{key} is cited but not in sources in the front matter")

    # Rule 5. Why this way: a figure matches on value AND kind. Value alone let
    # the "20" of "SEC. 20." back "within 20 days", and money and deadlines are
    # where a wrong figure hurts most. Values compare as Decimals, so "20.00"
    # or "1000" finds "20" or "1,000", while "2" does not find "20".
    for ob in ref.obligations:
        quoted = {(_value(d), kind) for q in ob.quotes for d, kind in typed_figures(q.text)}
        for digits, kind in dict.fromkeys(typed_figures(ob.fields.get("Obligation", ""))):
            if (_value(digits), kind) not in quoted:
                report(ob.line, 5, f"figure {digits} ({kind}) in the Obligation line "
                                   "is in no quote of this obligation")

    # Rule 6.
    for line, key in ref.bare_mentions:
        report(line, 6, f"{key} is mentioned without a citation link")
    for line, key in in_label:
        report(line, 6, f"{key} sits in a link label that does not start with an "
                        "act key, so that link is not a citation of it")

    # Rule 7, warning only. Why this way: it covers allowlisted acts this file
    # cites, so the warning points at a line to fix and does not repeat for
    # every reference file; the csv is read only when there is one to check.
    allowed = {k: n for k, n in cited.items() if k in allowlist and ACT_KEY.fullmatch(k)}
    if allowed:
        known = _lexifina_keys(lexifina)
        for key, line in allowed.items():
            if key.lower().replace(" ", "-") in known:
                report(line, 7, f"{key} is in lexifina now; cite it there and "
                                "drop it from the allowlist", warning=True)

    # Rule 8. The parser reported the line-level findings; the rest are per obligation.
    for line, message in ref.shape:
        report(line, 8, message)
    for ob in ref.obligations:
        for wanted in FIELD_NAMES:
            if wanted not in ob.fields:
                report(ob.line, 8, f"obligation {ob.title!r} has no - **{wanted}:** field")
        cite_at = ob.field_lines.get("Cite", [])
        if cite_at and not any(c.line in cite_at for c in ref.citations):
            report(cite_at[0], 8, "the Cite field holds no link")

    # Rule 9. Why this way: a Summary is what a developer reads in place of the
    # Obligation line, so it must carry nothing that could drift from the quotes: no
    # digit, no link (the Cite field sits beside it). Any digit fails, not rule 5's
    # FIGURE pattern, which misses "under 18", "within 72h", "100+" and "1st month".
    # Rule 6 already bans a bare act key. shortcut: a number word ("seventy-two
    # hours") passes, so it stays a review item, upgrade if one slips past review;
    # words are whitespace-separated tokens, so "and/or" counts as one, upgrade if a
    # Summary games the cap that way.
    for ob in ref.obligations:
        summary = ob.fields.get("Summary")
        if summary is None:
            continue
        at = ob.field_lines["Summary"][0]
        # Why this way: rule 8 only asks that the bullet exists, so `- **Summary:**`
        # with nothing after it would pass every other check here.
        if not summary:
            report(at, 9, f"the Summary of obligation {ob.title!r} is empty")
        words = len(summary.split())
        if words > SUMMARY_MAX_WORDS:
            report(at, 9, f"the Summary of obligation {ob.title!r} is {words} words; "
                          f"keep it to {SUMMARY_MAX_WORDS} or fewer")
        if re.search(r"[0-9]", summary):
            report(at, 9, f"the Summary of obligation {ob.title!r} holds a digit; "
                          "leave numbers to the Obligation line and its quote")
        if LINK.search(summary):
            report(at, 9, f"the Summary of obligation {ob.title!r} holds a link; "
                          "links belong in Cite and Read")

    # Rule 10: an In code field is not empty, and a value that starts with `none` is
    # one of the two prefixed forms with a reason after it. Why this way: `none` is
    # matched in any case and as a whole word, so "None (rule) — x" is a misspelt
    # form and not evidence that would slip past rule 11, while "nonetheless" is evidence.
    for ob in ref.obligations:
        in_code = ob.fields.get("In code")
        if in_code is None:
            continue
        at = ob.field_lines["In code"][0]
        if not in_code:
            report(at, 10, f"the In code of obligation {ob.title!r} is empty")
        elif re.match(r"none\b", in_code, re.IGNORECASE) and not _in_code_form(in_code):
            report(at, 10, f"the In code of obligation {ob.title!r} starts with 'none' "
                           f"but not with `{IN_CODE_OUTSIDE}<why>` or `{IN_CODE_RULE}<why>`")

    # Rule 11: Steps is on every `none (outside code)` item and on no `none (rule)` item.
    for ob in ref.obligations:
        form = _in_code_form(ob.fields.get("In code", ""))
        if form == IN_CODE_OUTSIDE and "Steps" not in ob.fields:
            report(ob.field_lines["In code"][0], 11,
                   f"obligation {ob.title!r} is {IN_CODE_OUTSIDE.strip()} and needs a "
                   "- **Steps:** field")
        if form == IN_CODE_RULE and "Steps" in ob.fields:
            report(ob.field_lines["Steps"][0], 11,
                   f"obligation {ob.title!r} is {IN_CODE_RULE.strip()} and takes no "
                   "- **Steps:** field")

    # Rule 12: a Steps field has a link, every link is on an official host, and the
    # field ends with its check date. Why this way: the host is parsed, not searched
    # for, because "https://bir.gov.ph.example.com/x" and "https://evil.org/x.gov.ph"
    # both contain ".gov.ph" and only the host decides where a reader lands. The date
    # must be a real one, so "(checked 2026-13-45)" fails, as `last-checked` does in
    # rule 4.
    for ob in ref.obligations:
        steps = ob.fields.get("Steps")
        if steps is None:
            continue
        at = ob.field_lines["Steps"][0]
        links = LINK.findall(steps)
        if not links:
            report(at, 12, f"the Steps of obligation {ob.title!r} hold no link")
        for _, url in links:
            if not _host(url).endswith(OFFICIAL_HOST):
                report(at, 12, f"the Steps of obligation {ob.title!r} link to {url}, "
                               f"whose host does not end in {OFFICIAL_HOST}")
        checked = STEPS_CHECKED.search(steps)
        if not (checked and _is_date(checked[1])):
            report(at, 12, f"the Steps of obligation {ob.title!r} must end with "
                           "(checked YYYY-MM-DD) and a real date")

    # Why this way: line order is the order an editor reads a file, so the CLI
    # can print this list as it is.
    return sorted(problems, key=lambda p: (p.line, p.rule))


_SEPARATOR = re.compile(r":?-+:?")


def _allowlist_rows(text: str) -> list[tuple[int, str, str]]:
    """The table's data rows as (line, key, url); header and separator rows are dropped."""
    table = []
    for n, raw in enumerate(re.split(r"\r?\n", text), 1):
        row = raw.strip()
        if row.startswith("|"):
            table.append((n, [cell.strip() for cell in row.strip("|").split("|")]))
    separator = [all(_SEPARATOR.fullmatch(cell) for cell in cells) for _, cells in table]
    rows = []
    for i, (n, cells) in enumerate(table):
        # A header is the row right above a separator, whatever its words.
        header = i + 1 < len(table) and separator[i + 1]
        if separator[i] or header or not cells[0]:
            continue
        # A row cut short after its key has no URL; rule 3 reports it.
        rows.append((n, cells[0], cells[1] if len(cells) > 1 else ""))
    return rows


def load_allowlist(text: str) -> dict[str, str]:
    return {key: url for _, key, url in _allowlist_rows(text)}


DEFAULT_LEXIFINA = "~/.cache/lexifina/philippines-law"
CLONE_COMMAND = (f"git clone --depth 1 https://github.com/lexifina/philippines-law "
                 f"{DEFAULT_LEXIFINA}")
REFERENCES = "skills/ph-dev-law/references"


def _head(lexifina: Path) -> str | None:
    """Short sha of the clone's HEAD, or None when it is not a git clone."""
    # Why this way: git looks in parent directories for a repository, so the test
    # fixture inside this repo would report this repo's sha. A clone has its own
    # .git; no .git here means no HEAD of lexifina's to name.
    if not (lexifina / ".git").exists():
        return None
    try:
        done = subprocess.run(
            ["git", "-C", str(lexifina), "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return done.stdout.strip() or None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, epilog="Run it from the repository root.")
    parser.add_argument("files", nargs="*", type=Path, metavar="file",
                        help=f"reference files (default: {REFERENCES}/*.md)")
    parser.add_argument(
        "--lexifina", type=Path,
        default=Path(os.environ.get("LEXIFINA_DIR") or DEFAULT_LEXIFINA),
        help=f"lexifina clone (default: $LEXIFINA_DIR, then {DEFAULT_LEXIFINA})")
    parser.add_argument("--allowlist", type=Path, default=Path("citations/allowlist.md"))
    args = parser.parse_args(argv)

    lexifina = args.lexifina.expanduser()
    # Why this way: without a clone, rule 1 reports every lexifina link as dead (the
    # author fixes links that are fine) and rule 7 raises FileNotFoundError on
    # data/laws.csv. One check up front, one message naming the fix.
    if not (lexifina / "data" / "laws.csv").is_file():
        print(f"lexifina clone not found at {lexifina} (it needs data/laws.csv).\n"
              f"Clone it with:\n  {CLONE_COMMAND}", file=sys.stderr)
        return 2
    if not args.allowlist.is_file():
        print(f"allowlist not found: {args.allowlist}", file=sys.stderr)
        return 2

    text = args.allowlist.read_text(encoding="utf-8")
    # shortcut: only an empty URL fails rule 3; a placeholder such as "TBD" passes,
    # upgrade to a URL-shape check if one ever slips through review.
    problems = [
        Problem(str(args.allowlist), n, 3, f"allowlist entry {key!r} has no URL")
        for n, key, url in _allowlist_rows(text) if not url
    ]
    allowlist = load_allowlist(text)

    files = args.files or sorted(Path(REFERENCES).glob("*.md"))
    for path in files:
        if not path.is_file():
            problems.append(Problem(str(path), 1, 0, "file not found"))
            continue
        ref = parse_reference(path.read_text(encoding="utf-8"))
        problems += check_reference(str(path), ref, lexifina, allowlist)

    for p in problems:
        # warning: comes after file:line: so editors still jump to the line.
        kind = "warning: " if p.warning else ""
        print(f"{p.file}:{p.line}: {kind}rule {p.rule}: {p.message}")
    head = _head(lexifina) or "(no git HEAD)"
    print(f"checked {len(files)} file(s) against lexifina {head}")
    return 1 if any(not p.warning for p in problems) else 0


if __name__ == "__main__":
    sys.exit(main())
