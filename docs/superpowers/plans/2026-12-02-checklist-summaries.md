# Checklist Summaries Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the checklist fit in one reply: every obligation gets a one-sentence Summary, the answer shows title + summary + cite, and "expand" shows the full reviewed fields. Fold in the final-review fixes.

**Architecture:** A new first field, `- **Summary:**`, in every obligation of the six reference files, guarded by a new checker rule 9. `SKILL.md` §4 builds a compact answer by searching the files for the title, Summary, Applies when, Cite and Agency lines, and §4's current full-field output becomes the expand reply. Content tasks run one file each so each file's summaries are reviewed against its own Obligation lines.

**Tech Stack:** Python ≥ 3.9 standard library (`unittest`, `re`); Markdown; `claude -p` for the paid checks.

**Spec:** `docs/superpowers/specs/2026-12-02-checklist-summaries-design.md` (approved 2026-12-02), amending `docs/superpowers/specs/2026-12-01-philippine-dev-law-design.md`.

## Global Constraints

- Python ≥ 3.9, standard library only. No dependency file.
- Summary: the first field of every `###` obligation, written `- **Summary:** <one sentence>`, at most 35 words, no figure (nothing `typed_figures` finds), no markdown link, no act key.
- Summary review rules: never broader than the Obligation line; a permission or exception says it is conditional; the same actor as the Obligation line; a penalty keeps its cumulative or saving clause in words; no "compliant", "legal" or "safe".
- Obligation, Applies when, Cite, Agency, Changes, See a lawyer when, Read and every quote stay byte-for-byte as they are, except the named fixes (the new personal-data penalties obligation, the `online-selling.md` OCR slip).
- Disclaimer line, exact: `Information, not legal advice. Law text from lexifina is as first enacted; known amendments are noted.`
- Trait IDs, verbatim: `personal-info`, `location`, `people-media`, `user-posts`, `minors`, `sells-online`, `moves-money`, `earns-income`, `third-party-assets`.
- `tests/scenarios.md` Expected lines are never edited.
- Never run `tests/run_scenarios.py` or any `claude` command inside a task: each run bills the owner's plan. Paid and rate-limited checks are Task 10, controller-run, owner-approved.
- Research reads the local lexifina clone (`$LEXIFINA_DIR`, default `~/.cache/lexifina/philippines-law`), never the keyless API. Never copy lawphil.net text.
- Commits stay local; every commit body ends with a `Why you did it this way:` block. No push, no repo creation, no issue posting.

## Review Focus

1. **A summary that widens a permission** by dropping "only if", "necessary" or a proviso. No check can see it; every content task's reviewer compares each Summary against its Obligation line (rules 5–9 of the design).
2. **A spelled-out figure in a summary** ("seventy-two hours") escapes rule 9, which sees digits only. Content reviewers reject any number word that states an amount, rate, count or period.
3. **"expand 7" after a multi-area answer**: items are numbered across the whole answer, not per area. Pinned in Task 2 (`test_required_sentences`).
4. **A harness with no search tool**: the skill reads whole files, in parts, and every part. Pinned in Task 2 (`test_required_sentences`).
5. **A quote request for an NIRC section**: the answer shows only that `SEC. n.` passage or gives the E-Library link and says quoting is unavailable. Pinned in Task 2 (`test_required_sentences`); behaviour confirmed by the Task 10 lexifina call.

---

### Task 1: Checker: Summary field, rule 9, count figures, provision-only Cite

**Files:**
- Modify: `scripts/check_citations.py` (`FIELD_NAMES`, `FIGURE`, `typed_figures`, `figures`, `_check_citation` call site in `check_reference`, new rule 9 block)
- Test: `tests/test_check_citations.py`

**Interfaces:**
- Produces: `FIELD_NAMES = ("Summary", "Obligation", "Applies when", "Cite", "Agency", "Changes", "See a lawyer when", "Read")`; `SUMMARY_MAX_WORDS = 35`; `typed_figures(text) -> list[tuple[str, str]]` whose kinds now include `"count"`; rule 9 problems with `rule == 9`. `figures()` is removed.

- [ ] **Step 1: Update the test builders.** `obligation()` gains `summary="Keep personal information secure."` and emits `- **Summary:** {summary}\n` right after `### T`; `ObligationShapeTest.FIELDS` gains `"Summary"` first; the inline reference text near line 40 gains `- **Summary:** Tell the regulator about a serious breach.` after its `###`. Point the two `figures(...)` tests at `typed_figures` and compare digit runs. `test_whole_act_url_needs_a_label_without_section` cites a whole act in the Cite field, which Step 4 makes a rule 1 failure: move its whole-act links into the Read field (`obligation("RA 10173 Sec. 16", URL, read=f"[RA 10173]({URL_ACT})")` → `[]`; `read=f"[RA 10173 Sec. 16]({URL_ACT})"` → `[1]`), keeping its third assertion as is.
- [ ] **Step 2: Write the failing tests.**

```python
def test_typed_figures_read_counts_and_per_cent(self):
    self.assertEqual(typed_figures("100 or more individuals, 1,000 or fewer, 5 times"),
                     [("100", "count"), ("1,000", "count"), ("5", "count")])
    self.assertEqual(typed_figures("5 per cent and 2 percentum"),
                     [("5", "percent"), ("2", "percent")])

def test_unquoted_count_in_obligation_is_rule_5(self):
    body = obligation("RA 10173 Sec. 16", URL, text="Notify 100 or more individuals.")
    self.assertEqual(rules(run(body)), [5])

def test_summary_over_35_words_is_rule_9(self):
    self.assertEqual(rules(run(obligation("RA 10173 Sec. 16", URL, summary="word " * 36))), [9])

def test_summary_with_a_figure_is_rule_9(self):
    self.assertEqual(rules(run(obligation("RA 10173 Sec. 16", URL,
                                          summary="Report a breach within 72 hours."))), [9])

def test_summary_with_a_link_is_rule_9(self):
    summary = f"Keep data secure, see [the Act]({URL})."
    self.assertIn(9, rules(run(obligation("RA 10173 Sec. 16", URL, summary=summary))))

def test_cite_link_to_a_whole_act_is_rule_1(self):
    self.assertEqual(rules(run(obligation("RA 10173", URL_ACT))), [1])
```

A missing Summary is already covered by `test_missing_field_is_rule_8` once `FIELDS` includes it.
- [ ] **Step 3:** Run `python3 -m unittest tests.test_check_citations -v` → the new tests FAIL.
- [ ] **Step 4: Implement.** `FIELD_NAMES` as above. `FIGURE` gains a count branch (a number followed by `or more`, `or less`, `or fewer`, or `times`, case-insensitive) typed `"count"`, and `per cent` / `percentum` beside `percent`; Python forbids duplicate group names, so give the branch its own group. Rule 1: a link on a Cite line that fully matches `LEX_ACT` reports `"a Cite link must point at a provision file, not a whole act"`. Rule 9, per obligation with a Summary: over `SUMMARY_MAX_WORDS` words, any `typed_figures` hit, or any `LINK` match is a rule 9 problem naming the obligation. Delete `figures()`. Update the module docstring's rule list.
- [ ] **Step 5:** Run `python3 -m unittest discover -s tests -v` → all PASS. Then `python3 scripts/check_citations.py` → rule 8 (`no - **Summary:** field`) on all six files and no rule 1 or rule 5 problem; confirm both in the report (the content tasks clear rule 8).
- [ ] **Step 6: Commit** `scripts/check_citations.py tests/test_check_citations.py`.

### Task 2: SKILL.md compact answer and expand; skill and runner tests

**Files:**
- Modify: `skills/philippine-dev-law/SKILL.md` (§4, §5, §6), `tests/test_skill.py`, `tests/run_scenarios.py`

**Interfaces:**
- Consumes: Task 1's field order (Summary first).
- Produces: `REQUIRED_SENTENCES` additions (exact strings below), which the README in Task 9 may quote.

- [ ] **Step 1: Write the failing tests** in `tests/test_skill.py`:
  - `REQUIRED_SENTENCES` gains, verbatim: `"Every reply starts with the disclaimer line, word for word."`, `"Number the items across the whole answer, so \"expand 7\" names one item."`, `"Expand shows one area per reply."`, `"If you have no search tool, read the whole file, in parts, and read every part."`, `"If the passage cannot be isolated, give the E-Library link and say quoting is unavailable for that provision."`
  - `test_every_applies_when_names_a_trait`: for each reference file, every line starting `- **Applies when:**` holds at least one backticked token from `TRAITS` (message names file and line number). Remove the now-redundant per-file `assertTrue(tokens, …)` from `test_trait_ids_match`.
  - `test_scenarios_parse`: imports `run_scenarios` (on the path via `discover -s tests`); `parse_scenarios(SCENARIOS.read_text(...))` returns 5 scenarios, each Expected set non-empty and a subset of the reference file stems.
  - `test_runner_fails_on_no_scenarios`: monkeypatch `run_scenarios.SCENARIOS` to a temp file holding `# none\n`; `main()` returns 1 without calling `claude` (patch `subprocess.run` to raise if called).
- [ ] **Step 2:** Run `python3 -m unittest tests.test_skill -v` → the new tests FAIL.
- [ ] **Step 3: Implement.**
  - `run_scenarios.py`: after parsing, no scenarios → print `FAIL no scenarios parsed from tests/scenarios.md` and return 1.
  - `SKILL.md` §4 rewritten to the design's answer shape: order (disclaimer, stale warning, traits used, index line of areas with item counts, one section per area, hand-offs, `Not checked:` last); per area the `#` title, "loaded for", the file's intro paragraph word for word, then numbered items `- [ ] **<title>**` / Summary word for word / `Cite: <Cite links> · Agency: <Agency> · applies because: <trait IDs>`; build them by searching each loaded file for lines starting `### ` and `- **Summary:**`, `- **Applies when:**`, `- **Cite:**`, `- **Agency:**`, plus its lines up to the first `###`; the show-every-matching-obligation and uncertain-trait rules unchanged; close each area with how to expand.
  - New "Expand" subsection: `expand <n>`, `expand <area>`, `expand all`; the full Obligation, Applies when, Cite, Agency, Changes and See a lawyer when, word for word (today's §4 field rules move here); one area per reply; each expand reply opens with the disclaimer and ends with `Not checked:` naming areas not yet expanded.
  - §5: the NIRC rule (a Cite label `RA 8424 Sec. 18 (NIRC Sec. n …)` → show only the `SEC. n.` passage from the response).
  - §6 gains the five required sentences where they belong.
  - Keep `SKILL.md` under 300 lines.
- [ ] **Step 4:** Run `python3 -m unittest discover -s tests -v` → all PASS.
- [ ] **Step 5: Commit** the three files.

### Tasks 3–8: Summaries, one reference file each

Same procedure for each file; the table gives each task's file and extras.

| Task | File | Obligations | Extra in this task |
|---|---|---|---|
| 3 | `personal-data.md` | 12 → 13 | New obligation "Penalties under the Act" (below) |
| 4 | `user-content.md` | 16 | — |
| 5 | `online-selling.md` | 16 | Fix the OCR slip "warrantless" in the Obligation line at :455 to the word the E-Library text of RA 11967 Sec. 21 uses; the quote stays as lexifina has it |
| 6 | `payments.md` | 16 | — |
| 7 | `business-tax.md` | 17 | — |
| 8 | `ip-licences.md` | 18 | — |

**Files:** Modify the task's reference file only (Task 3 may also add `citations/allowlist.md` rows if its new obligation needs a link-only source).

**Read first:** the design's "Summary rules" and the Global Constraints above; for Task 3 also `.superpowers/sdd/2026-12-01-philippine-dev-law/reference-task-context.md` (format, citation, quote and faithfulness rules for a new obligation).

- [ ] **Step 1:** Run `python3 scripts/check_citations.py skills/philippine-dev-law/references/<file>` → rule 8 "no Summary field" for every obligation (the failing state).
- [ ] **Step 2:** For every `###` obligation, add `- **Summary:** <one sentence>` as its first field. Write each from that obligation's own Obligation line, never from memory or from another obligation; follow all nine summary rules. Change no other byte of the obligation.
- [ ] **Step 3 (Task 3 only):** Add obligation "Penalties under the Act" after the existing Sec. 30 obligation: RA 10173 Secs. 25–29 and 31–36 (unauthorized processing, access due to negligence, improper disposal, processing for unauthorized purposes, unauthorized access or intentional breach, malicious disclosure, unauthorized disclosure, combination or series of acts, extent of liability including the responsible officers of a juridical person, large-scale, offense committed by a public officer), with every field, a Summary, Cite links to each lexifina section file (`ls` the act folder for exact names), and quotes for every figure the Obligation line states, or no figures. Carry Sec. 34's responsible-officer clause and any "without prejudice" clause the sections hold.
- [ ] **Step 4:** Run `python3 scripts/check_citations.py skills/philippine-dev-law/references/<file>` → exit 0 (rule 7 warnings allowed). Run `python3 -m unittest discover -s tests` → all PASS.
- [ ] **Step 5:** Self-check: `git diff` shows only added Summary lines (plus Task 3's new obligation, Task 5's one word). List in the report any summary where a rule forced you to write "with conditions; expand to read them".
- [ ] **Step 6: Commit** the reference file (and allowlist if touched).

### Task 9: README, spec, allowlist, CI

**Files:** Modify `README.md`, `docs/superpowers/specs/2026-12-01-philippine-dev-law-design.md`, `citations/allowlist.md`, `.github/workflows/citations.yml`.

- [ ] **Step 1: README.** "How it works" describes the compact answer and expand; Contributing adds the Summary field and its rules (rule 9 enforces length, figures and links; review enforces the rest); fix ledger minors M1–M11 (in `.superpowers/sdd/2026-12-01-philippine-dev-law/progress.md`, lines "Task 12: minor (deferred)"): "in six areas" in the opening; "any provision lexifina holds"; "legal search terms and citations"; rule 7 warns only for RA/PD/EO/BP/CA keys; "most of the link-only citations"; value-added tax (VAT) expanded; a citation's label (not link) starts with a key, act-folder links carry no section, held Acts also need rows; "no lawyer has reviewed the files"; rule 6 catches RA/PD/EO/BP/CA mentions only; "weekly while the repository is active (GitHub pauses scheduled runs after 60 days without activity)". The example session stays as it is (it is the real routing reply).
- [ ] **Step 2: Spec.** §6.2 step 3's answer shape and §6.3's field list match the design; §6.5 lists rule 9 and the rule 1 and rule 5 additions. Add one line under the title: "Amended 2026-12-02 by 2026-12-02-checklist-summaries-design.md."
- [ ] **Step 3: Allowlist.** Delete the RA 7277 row (no file cites it); README's sentence about #36 stays true.
- [ ] **Step 4: CI.** `git ls-remote --tags https://github.com/actions/checkout` → if a `v5` tag exists, change `actions/checkout@v4` to `@v5`; otherwise leave it and say so in the report.
- [ ] **Step 5:** `python3 -m unittest discover -s tests` → all PASS; `python3 scripts/check_citations.py` → `checked 6 file(s)…`, exit 0.
- [ ] **Step 6: Commit** the four files.

### Task 10: Verification and paid checks (controller; owner approves each paid item)

- [ ] **Step 1:** From the worktree root: `python3 -m unittest discover -s tests -v` → all PASS; `python3 scripts/check_citations.py` → `checked 6 file(s)…`, exit 0.
- [ ] **Step 2 (owner yes):** `env -i HOME="$HOME" PATH="$PATH" USER="$USER" TERM=xterm LANG=en_US.UTF-8 python3 tests/run_scenarios.py .superpowers/sdd/2026-12-02-checklist-summaries/replies` → five `PASS`, exit 0.
- [ ] **Step 3 (owner yes): live checklist run of scenario 2.** In a fresh temp directory with `.claude/skills/philippine-dev-law` symlinked to the skill folder, run `claude -p "<prompt>" --model sonnet --tools Skill,Read,Grep --allowedTools Skill,Read,Grep --setting-sources project --no-session-persistence` (clean `env -i` as in Step 2), where the prompt is `Use the philippine-dev-law skill. The product: <scenario 2 description from tests/scenarios.md> Treat every trait in this description as confirmed by the developer and do not ask questions. Give the checklist.` Save the reply; pass = it starts with the disclaimer line, holds a numbered item for every obligation of each loaded file, and its last line starts `Not checked:`. Print the reply's first and last lines to the transcript.
- [ ] **Step 4 (owner yes): one lexifina call.** `curl -s "https://global-law.lexifina.com/v1/read_law?path=philippines/national/acts/ra/1997/8424/sec-018.md" -o <scratch file>`; report the byte size and whether `SEC. 255.` appears in it, and adjust `SKILL.md` §5 only if the response pages or cuts the file (then re-run Step 2).
- [ ] **Step 5:** Final whole-branch review and ponytail review on the change range, per the global chain.

---

```
/goal In the philippine-dev-law worktree on branch feat/v1, every reference obligation has a Summary field, and the transcript shows `python3 -m unittest discover -s tests` passing, `python3 scripts/check_citations.py` printing "checked 6 file(s)" and exiting 0, `python3 tests/run_scenarios.py` printing five PASS lines and exiting 0 after the last change under skills/, and one live checklist reply for the online-store scenario whose last line starts "Not checked:"; no scenario Expected line edited; nothing pushed, no repo created, no issue posted without my explicit yes; or stop after 60 turns.
```

## Why you did it this way

- **Checker first (Task 1):** rule 9 then guards every summary as it is written, and each content task has a failing check to turn green. The full check stays red on rule 8 between Tasks 1 and 8; each content task verifies its own file, so the red state is expected and named in Task 1 Step 5.
- **SKILL.md before content (Task 2):** the answer shape and the search pattern are what the summaries are for; settling them first lets the content reviewers judge a summary the way the developer will see it.
- **One task per reference file:** each file's summaries are reviewed against that file's Obligation lines, the only comparison that catches a widened permission; the per-file split matches the original build, where file-level review found every faithfulness defect.
- **Count figures and provision-only Cite inside Task 1, not separate:** same file, same test module, a few lines each (Ruling 44 lifts the freeze for exactly these).
- **Runner and skill tests in Task 2:** they share `tests/test_skill.py`, and the parse test imports the runner; splitting would make two tasks edit one file.
- **Paid checks only in Task 10, controller-run:** subagents never trigger billing; the owner approves each run once, after all `skills/` changes, so the five routing runs happen once.
- **Live checklist run as a plain command, not a runner option:** it is a one-off proof of the new shape; a runner mode would be code with one caller.
- **Left out:** tailoring summaries to a product (interpretation), a one-line "See a lawyer when" (doubles the review), a generated index file (second copy to drift), checking spelled-out numbers by code (a word list with false hits; review catches it).
- **Would invalidate this plan:** rule 9's 35-word cap proving too tight for many obligations (then raise it once, by ruling, not per file), or the lexifina call showing `read_law` cannot return the NIRC file at all (then §5 gives the link for every NIRC citation).
