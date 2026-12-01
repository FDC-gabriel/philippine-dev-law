"""Check the citations in the skill's reference files against lexifina."""

# Why this way: the dataclass hints below use `str | None` and `list[str]`,
# which fail at import on Python 3.9 unless annotations stay unevaluated.
from __future__ import annotations

import re
from dataclasses import dataclass, field

ACT_KEY = re.compile(r"\b(?:RA|PD|EO|BP|CA) \d+")

# Why this way: label and URL are matched together so a bare-mention scan can
# drop the whole link. Labels never hold `]` and URLs never hold `)` or spaces.
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

FIELD = re.compile(r"^- \*\*([^*:]+):\*\*\s*(.*?)\s*$")
HEADING = re.compile(r"^(#{1,3}) (.*\S)\s*$")
# Why this way: em dash, en dash and hyphen all open a quote. Authors type
# whichever their editor gives them, and a header the parser skips would turn
# a quote into plain prose that no check ever sees.
QUOTE_HEAD = re.compile(r"^>\s*Quote [\u2014\u2013-] \[([^\]]+)\]\(([^)\s]+)\)\s*$")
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


@dataclass
class Reference:
    front: dict[str, str | list[str]]
    obligations: list[Obligation]
    citations: list[Citation]
    bare_mentions: list[tuple[int, str]]
    # Why this way: a quote outside any obligation is kept, not dropped, so
    # the checker can still verify it and nothing in the file escapes unseen.
    stray_quotes: list[Quote] = field(default_factory=list)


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
    body_start = 0
    if lines[0] == "---" and "---" in lines[1:]:
        close = lines.index("---", 1)
        front = _parse_front(lines[1:close])
        body_start = close + 1

    citations: list[Citation] = []
    bare_mentions: list[tuple[int, str]] = []
    for i in range(body_start, len(lines)):
        for link in LINK.finditer(lines[i]):
            citations.append(Citation(link.group(1), link.group(2), i + 1))
        outside_links = LINK.sub(" ", lines[i])
        bare_mentions += [(i + 1, m.group(0)) for m in ACT_KEY.finditer(outside_links)]

    obligations: list[Obligation] = []
    stray_quotes: list[Quote] = []
    current: Obligation | None = None
    # The field a wrapped line would continue: set by a field bullet, cleared
    # by any other line, so only an indented line right after a bullet joins.
    open_field: str | None = None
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
            open_field = bullet.group(1)
            current.fields[open_field] = bullet.group(2)
        elif head:
            j = i + 1
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            quoted = [row[1:].strip() for row in lines[i + 1:j]]
            citation = Citation(head.group(1), head.group(2), i + 1)
            quote = Quote(citation, " ".join(quoted), i + 1)
            (current.quotes if current else stray_quotes).append(quote)
            open_field = None
            i = j
            continue
        elif current and open_field and _is_continuation(line):
            joined = current.fields[open_field] + " " + line.strip()
            current.fields[open_field] = joined.strip()
        else:
            open_field = None
        i += 1

    return Reference(front, obligations, citations, bare_mentions, stray_quotes)
