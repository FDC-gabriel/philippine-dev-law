# Checklist summaries: short design

Date: 2026-12-02. Size: small change (short design doc, owner approves before any code). Amends the spec `2026-12-01-philippine-dev-law-design.md` §6.2 step 3 and §6.3, and folds in the fixes from the final whole-branch reviews of feat/v1 (ledger: `.superpowers/sdd/2026-12-01-philippine-dev-law/progress.md`).

## Intent

The checklist is the skill's main output, and today it cannot be delivered. `SKILL.md` §4 copies six fields of every matching obligation word for word, and the Obligation lines grew to an average of 167–344 words per file (max 467) through the faithfulness reviews. The online-store scenario would need about 34,000 words in one reply: past what one reply can hold, so it gets cut off or paraphrased, and the closing `Not checked:` line, the main safeguard, is lost. No run has ever produced a checklist, because the routing runner tells the model not to write one.

The owner wants a checklist a developer can read in one reply, with the full reviewed text one request away.

## Goals

- One reply holds the whole checklist for every spec scenario, ending with `Not checked:`.
- Each item reads at a glance: its title, a one-sentence summary, then cite, agency and trait.
- The full reviewed fields stay unchanged and appear word for word on request.
- Building the checklist does not require reading whole reference files.

## Non-goals

- Shortening or rewriting the existing Obligation lines. They passed review; they stay.
- Tailoring a summary to the developer's product. A summary is fixed text in the reference file, the same for everyone.
- A one-line "See a lawyer when". It stays behind expand, in full.

## Anti-goals (a failure even if it works)

- A summary that reads broader than its Obligation line: a permission without its condition, a duty narrower than the text, a penalty that reads as the whole sanction. That is the error the faithfulness reviews existed to stop.
- A figure in a summary: no amount, rate, threshold or count of days, hours, months or years.
- A checklist that reads as complete or as compliance.

## Approaches considered

1. **One area per reply, word for word.** Keeps the reviewed text in front of the developer. Rejected by the owner: up to 9–10k words per reply, five replies for the online store, and no overview.
2. **Titles only, full text on request.** Fast to scan. Rejected: titles were written to name a duty, not to carry it alone, so the developer would see the shortest, least qualified text.
3. **Title plus a one-sentence summary, full text on request.** Picked by the owner. Matches the spec's original one-sentence item. Cost: 95 new summaries, each reviewed against its Obligation line.

How the compact view is built:

- (a) Read each loaded file whole. Rejected: about 494 KB (~125k tokens) for the online store, and `business-tax.md` (153 KB) is over one Read call.
- (b) A generated index file. Rejected: a second copy of the content that can drift, plus a build script and a sync test.
- (c) **Search each loaded file for the compact field lines.** Picked: a platform search tool (Claude Code's Grep, or `grep` in a shell) pulls only the `###` titles and the Summary, Applies when, Cite and Agency lines, about 73k characters for the online store. The reference file stays the single source.

## The design

### Reference files: a new Summary field

Each `###` obligation gains one field, placed first:

```markdown
### <title>

- **Summary:** <one sentence>
- **Obligation:** …(unchanged)
- **Applies when:** …
- **Cite:** …
- **Agency:** …
- **Changes:** …
- **See a lawyer when:** …
- **Read:** …
```

Summary rules. The checker enforces 1–4; the reviewer enforces 5–9:

1. Exactly one Summary per obligation (rule 8 counts eight fields).
2. Not empty, at most 50 words (checker; raised from 35 by Ruling 50 after the first two files' reviews); one sentence (review: counting sentences misfires on "Sec." and "No.").
3. No figures at all (rule 5's figure pattern must find nothing in it).
4. No links and no act key (the cite sits beside it; rule 6 already bans bare act keys).
5. Never broader than the Obligation line. A summary may leave detail out; it never widens a permission or narrows a duty.
6. A permission or exception says it is conditional ("only if…", "only in the cases the Act lists", "with conditions").
7. The same actor as the Obligation line (controller, platform, seller…).
8. A penalty summary keeps the Obligation line's cumulative or saving clause in words ("on top of other liability").
9. Plain English the developer can act on; no "compliant", "legal" or "safe".

### SKILL.md §4: the answer

One reply, in this order: the disclaimer line, the stale-file warning if any, the traits used, then one section per loaded area, then hand-offs, then `Not checked:`, always last.

Each area section:

```text
## Personal data — loaded for: personal-info, location
<the file's intro paragraph, word for word>

- [ ] **Meet a lawful-processing condition before processing personal information**
      <Summary, word for word>
      Cite: <the Cite field's links> · Agency: <Agency> · applies because: personal-info
…
Say "expand 2" or "expand personal data" for the full text and when to see a lawyer.
```

- Items are numbered across the whole answer so "expand 7" is unambiguous.
- "applies because" lists the trait IDs from Applies when. The full Applies when text moves to expand (this replaces Ruling 35's full-text rule for the compact view; expand keeps it).
- The file's intro paragraph is shown, because several carry scope caveats (no tax rates; the IP Code as first enacted).
- Build the section by searching the file for lines starting `### ` and `- **Summary:**`, `- **Applies when:**`, `- **Cite:**`, `- **Agency:**`, plus reading the file's lines up to its first `###`. Read the whole file only if no search tool is available, and then read every part of it.
- The routing, uncertain-trait and show-every-matching-obligation rules are unchanged.

### Expand

"expand <n>" and "expand <area>" show the full Obligation, Applies when, Cite, Agency, Changes and See a lawyer when, word for word, as §4 does today. One area per reply. Each reply opens with the disclaimer and ends with `Not checked:`, which names any areas still to expand. Read and quotes stay on request.

### Every reply

Every reply the skill writes, including quote-only and expand replies, starts with the disclaimer line word for word (fixes the shortened disclaimers in scenario replies 4 and 5).

### Other fixes from the final reviews

Decided by controller rulings; listed here so the plan covers them:

- **personal-data.md penalties:** add one obligation, "Penalties under the Act", for RA 10173 Secs. 25–29 and 31–36, with Sec. 34's responsible-officer clause, its quotes and its Summary. Today Sec. 30 reads as the Act's only penalty.
- **Quoting the tax code:** lexifina files National Internal Revenue Code (NIRC) Secs. 18 onward in one 499 KB file (`ra/1997/8424/sec-018.md`, cited 25 times). `SKILL.md` §5: when a Cite label names an NIRC section in parentheses, show only that `SEC. n.` passage from the response; if it cannot be isolated, give the E-Library link and say quoting is unavailable for that provision. Report the one-file layout upstream: the owner's call. **Amended by Ruling 56 (2026-12-07):** a live call showed lexifina's free `read_law` serves this file in pages of about 40k characters, with the cited sections about 12 pages in, so `SKILL.md` §5 now never fetches it: it gives the E-Library link and says quoting is unavailable for that provision.
- **Checker (Ruling 44 lifts the freeze for these):** rule 5 also sees threshold counts ("n or more/less/fewer", "n times") and "per cent"; a Cite link to a whole act fails rule 1; delete the test-only `figures()` helper.
- **Tests:** every obligation's Applies when names a trait (per obligation, not per file); `parse_scenarios` gets a free unit test (five scenarios, every Expected area a real file); `run_scenarios.py` fails when no scenario parses.
- **Content and data:** fix the OCR slip "warrantless" at `online-selling.md:455` after checking E-Library; delete the unused RA 7277 allowlist row. **Amended by Ruling 52 (2026-12-02):** the E-Library copy of RA 11967 Sec. 26 prints "warrantless" too, so it is the official text, not an OCR slip; the line stays unchanged.
- **CI:** the README says the weekly run stops after 60 days without repo activity. (The `actions/checkout` bump was cut in the plan's ponytail pass: wait for GitHub's warning.)
- **README:** the new answer shape and expand; the deferred wording fixes (M1–M11 in the ledger: "in six areas", "any provision lexifina holds", the checker's real reach, "no lawyer has reviewed").
- **Spec:** amend §6.2 step 3 and §6.3 to this design.

### Not changed

The six areas, the routing table, the nine traits, the scenarios and their Expected lines, the quote procedure (apart from the NIRC rule, which Rulings 56 and 57 made "never fetch the one-file Code, link it"), and the disclaimer text.

## Constraints

Python ≥ 3.9 and standard library only. No new files beyond tests. No push, repo creation or issue posting without the owner's yes. Paid or rate-limited checks (Claude runs, lexifina calls) only with the owner's yes, asked when the build is done.

## Left to the builder

- Summary wording, within the nine rules, one task per reference file, each reviewed against its Obligation lines.
- Exact search pattern and wording in `SKILL.md`.
- Whether rule 8's field list grows in place or Summary gets its own check, as long as rules 1–4 fail closed with a clear message.

## Verification

- Unit tests and the citation check pass; the check prints `checked 6 file(s)`.
- With the owner's yes: the five routing scenarios re-run to five PASS (`skills/` changes); one live checklist run of scenario 2 whose reply holds every loaded area's items and ends with a `Not checked:` line; one lexifina call on the NIRC file to confirm the passage rule.

```
/goal In the philippine-dev-law worktree on branch feat/v1, every reference obligation has a Summary field, and the transcript shows `python3 -m unittest discover -s tests` passing, `python3 scripts/check_citations.py` printing "checked 6 file(s)" and exiting 0, `python3 tests/run_scenarios.py` printing five PASS lines and exiting 0 after the last change under skills/, and one live checklist reply for the online-store scenario whose last line starts "Not checked:"; no scenario Expected line edited; nothing pushed, no repo created, no issue posted without my explicit yes; or stop after 60 turns.
```

## Why you did it this way

- **Summary as a new field, not a rewrite of Obligation:** the Obligation lines passed up to five review rounds each. Keeping them unchanged as the expand text means the summaries add risk only in what they leave out, and the reviewer checks one direction: never broader than the line beside it.
- **Summary placed first:** it is what the developer reads first and what the search pulls; placing it first keeps the expand order (Obligation onward) unchanged.
- **No figures in summaries:** the checker cannot judge whether a sentence is faithful, but it can tell whether it holds a number. Banning figures makes the riskiest error class mechanical to catch, and figures stay available one expand away, backed by quotes.
- **50-word cap (first set at 35):** titles run about 10–15 words; a summary capped at 50 keeps an item near 80 words with its cite line, so the online store's 79 items stay near 6.5k words, still well inside one reply. The first cap, 35, was raised by Ruling 50: in the first two files 11 of 29 summaries narrowed a duty, actor or exception, nearly all at exactly 35 words, and the reviewers' own fixes needed every word.
- **Search over an index file:** a platform search tool already ships with every agent harness the skill targets, so no build step and no second copy to drift; reading whole files is the fallback, not the path.
- **Trait IDs instead of full Applies when in the compact view:** the compact view is over-inclusive by design (every item matching a confirmed or uncertain trait), so the developer loses nothing safety-relevant; the scope text that lets them rule an item out comes with expand. This narrows Ruling 35 to the expand view, said here so it is not changed silently.
- **Review fixes folded in:** they touch the same files (`SKILL.md`, `personal-data.md`, the checker, the README), and each paid scenario re-run should cover all `SKILL.md` changes at once.
- **Would invalidate this design:** a harness without any search tool and with a small context (the fallback then reads whole files), or summaries that cannot honour rule 5 for a given obligation, in which case that summary names the duty and says "with conditions; expand to read them".
