# Ponytail debt

Shortcuts taken on purpose, each marked with a `shortcut:` comment in the code. Every row names the limit and the trigger to revisit it. Harvested 2026-12-07 at the end of the checklist-summaries change (branch feat/v1). Work postponed by choice, rather than shortcuts, lives in the build ledgers, not here.

## scripts/check_citations.py

- `scripts/check_citations.py:318`, rule 5 reads a range such as "10-15 days" as its last number only. ceiling: only 15 is checked against the quotes. upgrade: when a reference needs a range in an Obligation line.
- `scripts/check_citations.py:328`, rule 5 reads a count only after "or more", "or less", "or fewer", "times" and "at least". ceiling: "twice" and other count wordings are not read. upgrade: when a reference states a threshold another way.
- `scripts/check_citations.py:586`, rule 9 bans digits in a Summary but not number words, and counts words by whitespace. ceiling: "seventy-two hours" passes (a review item); "and/or" counts as one word. upgrade: if a number word slips past review, or if word counting matters at the cap.
- `scripts/check_citations.py:689`, rule 3 fails only an empty allowlist URL. ceiling: a placeholder such as "TBD" passes. upgrade: to a URL-shape check if one ever slips through review.

4 markers, 0 with no trigger.
