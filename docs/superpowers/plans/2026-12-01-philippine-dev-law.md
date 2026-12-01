# philippine-dev-law Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a public Agent Skill that maps what an indie developer's product does to the Philippine laws that apply, with a cited checklist and verbatim quotes from lexifina, plus a citation check that fails on any unverifiable citation, quote or figure.

**Architecture:** One skill folder (`SKILL.md` routing + six reference files of cited obligations). One stdlib-only Python checker validates every reference file against a local shallow clone of `lexifina/philippines-law` and an allowlist of link-only sources; GitHub Actions runs it. A scenario runner drives headless `claude -p` to prove routing.

**Tech Stack:** Markdown (Agent Skills format), Python ≥ 3.9 standard library (`unittest`, `re`, `csv`, `pathlib`, `argparse`, `subprocess`), GitHub Actions, git.

**Spec:** `docs/superpowers/specs/2026-12-01-philippine-dev-law-design.md` (approved 2026-12-01). Read it before any task.

## Global Constraints

- Python ≥ 3.9, standard library only. No `requirements.txt`, `package.json` or other dependency file.
- Skill folder: `skills/philippine-dev-law/`. `SKILL.md` front matter: `name: philippine-dev-law`; `description` ≤ 1024 characters and contains "Philippine".
- Exactly six reference files in `skills/philippine-dev-law/references/`: `personal-data.md`, `online-selling.md`, `user-content.md`, `payments.md`, `business-tax.md`, `ip-licences.md`.
- Trait IDs, used verbatim (backticked) in the `SKILL.md` routing table and in every "Applies when" field: `personal-info`, `location`, `people-media`, `user-posts`, `minors`, `sells-online`, `moves-money`, `earns-income`, `third-party-assets`.
- Reference front matter keys, exactly: `area` (file name without `.md`), `last-checked` (YYYY-MM-DD), `reviewed-by` (`[]` in v1), `sources` (YAML list of act keys such as `RA 10173` or allowlist keys such as `NPC Circular 16-03`).
- Obligation section: `### <title>` then bullets `- **Obligation:**`, `- **Applies when:**`, `- **Cite:**`, `- **Agency:**`, `- **Changes:**`, `- **See a lawyer when:**`, `- **Read:**`, then zero or more quote blocks.
- Citation = markdown link `[<label>](<url>)`. Label starts with an act key `(RA|PD|EO|BP|CA) <number>`, optionally followed by ` Sec. <n>…` or ` Art. <n>…` (subsections like `Sec. 4(c)(4)` allowed), or starts with an allowlist key.
- lexifina URLs: file `https://github.com/lexifina/philippines-law/blob/main/<kind>/<year>/<number>/<sec|art>-<n>.md`; whole act `https://github.com/lexifina/philippines-law/tree/main/<kind>/<year>/<number>`. Section files are zero-padded inconsistently (`ra/2012/10173/sec-16.md`, `ra/2012/10175/sec-004.md`): compare section numbers as integers.
- lexifina tool path = `philippines/national/acts/` + repo path. Keyless REST: `GET https://global-law.lexifina.com/v1/read_law?path=<tool path>` for one; `POST` JSON `{"paths": [...]}` to the same URL for 2–20. Keyless limit: 10 calls/minute, 100/day per IP.
- Quote block: first line `> Quote — [<label>](<lexifina file url>)`, following lines `> <verbatim text>`, contiguous text, no ellipses. Matching ignores whitespace differences only. A lexifina file's first line (`# Section 16`) is not part of its text.
- Every act key in a reference file body (`\b(RA|PD|EO|BP|CA) \d+`) sits inside a citation link label.
- Figure = a digit run preceded by `₱`, `PHP` or `P`, or followed by `%`, `percent`, `day(s)`, `hour(s)`, `month(s)`, `year(s)` (optional "calendar"/"working"/"business" between). A figure in an Obligation line must appear in one of that obligation's quotes.
- Disclaimer line, exact: `Information, not legal advice. Law text from lexifina is as first enacted; known amendments are noted.`
- Research reads the local lexifina clone at `$LEXIFINA_DIR` (default `~/.cache/lexifina/philippines-law`), never the keyless API. Never copy lawphil.net text (CC BY-NC); read its amendment notes only.
- Commits stay local. No `git push`, `gh repo create`, or issue posting without the owner's explicit yes.
- `docs/upstream/lexifina-missing-acts.md` is committed as-is in Task 0. Posting it is the owner's step, not a task.

## Review Focus

1. **Vague description** ("a social app"): the skill asks the three always-asked questions before routing instead of guessing. Pinned in Task 10 (`test_required_sentences`).
2. **lexifina down or the 100/day limit hit mid-session:** the skill stops calling, gives E-Library/lawphil links, and says quoting is unavailable. Pinned in Task 10 (`test_required_sentences`).
3. **Subsection and padding:** `RA 10175 Sec. 4(c)(4)` resolves to `sec-004.md`; `RA 10173 Sec. 16` to `sec-16.md`; a label whose section differs from the URL's file fails. Pinned in Task 2.
4. **Quotes copied across lines or with extra spaces** still match; a quote with one changed word fails. Pinned in Task 2.
5. **Repo with no recognised manifest** (Go, Rust, plain HTML): the skill asks the traits directly. Pinned in Task 10 (`test_required_sentences`).

---

### Task 0: Repository and lexifina clone

**Files:** Create `.gitignore` (`__pycache__/`, `.DS_Store`). Existing: `docs/superpowers/specs/…`, `docs/superpowers/plans/…`, `docs/upstream/lexifina-missing-acts.md`.

- [ ] **Step 1:** `cd ~/Documents/philippine-dev-law && git init -b main`
- [ ] **Step 2:** `git add .gitignore docs && git commit` with a message whose body ends with a `Why you did it this way:` block. Expected: one commit on `main`.
- [ ] **Step 3:** Create the build worktree with superpowers:using-git-worktrees (branch `feat/v1`). All later tasks run there.
- [ ] **Step 4:** `git clone --depth 1 https://github.com/lexifina/philippines-law "${LEXIFINA_DIR:-$HOME/.cache/lexifina/philippines-law}"`. Expected: `ra/2012/10173/sec-16.md` exists in it.

### Task 1: Reference parser

**Files:** Create `scripts/check_citations.py`, `tests/test_check_citations.py`, `LICENSE` (MIT, copyright holder `FDC-gabriel`, year 2026).

**Interfaces — Produces:**
- `Citation(label: str, url: str, line: int)` (dataclass)
- `Quote(citation: Citation, text: str, line: int)` — `text` is the joined `> ` lines after the first.
- `Obligation(title: str, line: int, fields: dict[str, str], quotes: list[Quote])` — `fields` keys are the bold field names without colon (`"Obligation"`, `"Applies when"`, …).
- `Reference(front: dict[str, str | list[str]], obligations: list[Obligation], citations: list[Citation], bare_mentions: list[tuple[int, str]])`
- `parse_reference(text: str) -> Reference` — front matter between the first two `---` lines (flat `key: value`, `key: []`, and `key:` followed by `  - item` lines); citations from every `[label](url)` in the body; `bare_mentions` = act keys in the body outside any link label, as `(line, key)`.

- [ ] **Step 1: Write failing tests** in `tests/test_check_citations.py`, using a module-level `SAMPLE` reference string with front matter (`area: personal-data`, `last-checked: 2026-12-01`, `reviewed-by: []`, `sources:` list `RA 10173`), one obligation citing `[RA 10173 Sec. 16](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)`, one quote block, and the prose line `Also see RA 10175.`:
  - `test_parses_front_matter`: `front["area"] == "personal-data"`, `front["reviewed-by"] == []`, `front["sources"] == ["RA 10173"]`.
  - `test_finds_citations_with_lines`: the citation's `label`, `url` and 1-based `line` match.
  - `test_groups_fields_by_obligation`: one obligation; `fields["Cite"]` contains the link; `fields["Agency"] == "NPC"`.
  - `test_reads_quote_block`: one quote; `quote.citation.label == "RA 10173 Sec. 16"`; `quote.text` equals the two `>` lines joined with a space.
  - `test_reports_bare_act_mentions`: `bare_mentions == [(<line of the prose>, "RA 10175")]`; the act key inside the link label is not reported.
- [ ] **Step 2:** `python3 -m unittest tests.test_check_citations -v` → FAIL (`ModuleNotFoundError` or missing names). Tests import via `sys.path.insert(0, "scripts")`.
- [ ] **Step 3:** Implement the dataclasses and `parse_reference` in `scripts/check_citations.py`.
- [ ] **Step 4:** Same command → PASS (5 tests).
- [ ] **Step 5:** Commit `scripts/check_citations.py tests/test_check_citations.py LICENSE`.

### Task 2: Check rules

**Files:** Modify `scripts/check_citations.py`, `tests/test_check_citations.py`. Create fixture `tests/fixtures/lexifina/` with `ra/2012/10173/sec-16.md`, `ra/2012/10173/sec-20.md`, `ra/2012/10175/sec-004.md` (copy the real files from the clone) and `data/laws.csv` (header line from the real file plus rows `ra-10173`, `ra-10175`, `ra-8293` copied or minimal).

**Interfaces — Consumes:** Task 1 names. **Produces:**
- `Problem(file: str, line: int, rule: int, message: str, warning: bool = False)`
- `normalise(text: str) -> str` — collapse every whitespace run to one space, strip.
- `figures(text: str) -> list[str]` — the digit runs matched by the Global Constraints figure definition.
- `resolve(citation: Citation, lexifina: Path) -> Path | None` — the lexifina file or act folder the URL names, or `None` when the URL is not a lexifina URL or the target is missing.
- `check_reference(name: str, ref: Reference, lexifina: Path, allowlist: dict[str, str]) -> list[Problem]`

Rules (`rule` numbers are spec §6.5's, plus 6 and 7):
1. A citation whose URL is not lexifina must have a label starting with an allowlist key; a lexifina URL must resolve, and its act number and integer section must equal the label's.
2. A quote's citation must be a lexifina file URL and `normalise(quote.text)` must be a substring of `normalise(<file text without its first line>)`.
3. Allowlist entries need a URL. Enforced in Task 3's `main`, not here.
4. Front matter has `area` (= `name` without `.md`), `last-checked` (YYYY-MM-DD), `reviewed-by` (list), `sources` (list); every cited act or allowlist key appears in `sources`.
5. Every figure in an obligation's `Obligation` field appears in one of its quotes' text.
6. Every `bare_mentions` entry is a problem.
7. Warning only: an allowlisted act key whose `ra-<n>`-style key is in lexifina's `data/laws.csv`.

- [ ] **Step 1: Write failing tests**, one per behaviour, each building a small reference string and asserting the exact `rule` numbers returned:
  - `test_resolves_padded_sections` (Sec. 16 → `sec-16.md`, Sec. 4(c)(4) → `sec-004.md`) → `[]`
  - `test_label_section_must_match_url` (label Sec. 20, URL `sec-16.md`) → `[1]`
  - `test_unknown_lexifina_file` (URL `sec-99.md`) → `[1]`
  - `test_non_lexifina_url_needs_allowlist` (`[RA 8293 Sec. 172](https://elibrary…)`, allowlist without `RA 8293`) → `[1]`; with it → `[]`
  - `test_quote_matches_across_lines` (sec-20 text split over three `>` lines with doubled spaces) → `[]`
  - `test_quote_with_changed_word_fails` → `[2]`
  - `test_front_matter_missing_key` (no `reviewed-by`) → `[4]`; `test_cited_act_missing_from_sources` → `[4]`
  - `test_figure_needs_quote` (Obligation says "within 15 days", no quote containing 15) → `[5]`
  - `test_bare_mention_fails` → `[6]`
  - `test_allowlisted_act_now_in_lexifina_warns` (`RA 8293` allowlisted, fixture csv has `ra-8293`) → one problem, `rule == 7`, `warning is True`
- [ ] **Step 2:** `python3 -m unittest tests.test_check_citations -v` → the new tests FAIL.
- [ ] **Step 3:** Implement `normalise`, `figures`, `resolve`, `check_reference`.
- [ ] **Step 4:** Same command → all PASS.
- [ ] **Step 5:** Commit.

### Task 3: CLI, allowlist, workflow

**Files:** Modify `scripts/check_citations.py`. Create `citations/allowlist.md`, `.github/workflows/citations.yml`. Test: `tests/test_check_citations.py`.

**Interfaces — Produces:**
- `load_allowlist(text: str) -> dict[str, str]` — rows `| <key> | <url> | <note> |` of a markdown table; header and separator rows skipped.
- `main(argv: list[str] | None = None) -> int` — `python3 scripts/check_citations.py [--lexifina DIR] [--allowlist FILE] [files…]`. `--allowlist` defaults to `citations/allowlist.md`. `--lexifina` defaults to `$LEXIFINA_DIR`, then `~/.cache/lexifina/philippines-law`. Default files: `skills/philippine-dev-law/references/*.md`. Reports an allowlist row with an empty URL as `citations/allowlist.md:<line>: rule 3: …`. Prints `<file>:<line>: rule <n>: <message>` per problem (`warning:` prefix for warnings), then `checked <n> file(s) against lexifina <short HEAD sha>`. Returns 1 if any non-warning problem, else 0. Exits 2 with a message naming the clone command if the lexifina dir is missing.

Initial `citations/allowlist.md` rows (official URLs verified 2026-12-01):

| Key | URL |
|---|---|
| RA 7277 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/3140 |
| RA 8293 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/4371 |
| RA 10963 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/80559 |
| RA 11765 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036 |
| IC Memorandum Circular 2023-01 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96925 |
| IC Memorandum Circular 2023-02 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96935 |
| CDA Memorandum Circular 2023-14 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96961 |

- [ ] **Step 1: Write failing tests:** `test_load_allowlist` (three-row table → three keys, URLs exact); `test_allowlist_row_without_url_fails` (`main` with an allowlist path argument `--allowlist <temp file>` whose row has an empty URL → returns 1, output contains `rule 3`); `test_main_returns_1_on_problem` and `test_main_returns_0_when_clean` (temp files, `--lexifina tests/fixtures/lexifina`); `test_main_returns_2_without_clone`.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement `load_allowlist`, `main`, `if __name__ == "__main__": sys.exit(main())`. Write the allowlist file.
- [ ] **Step 4:** Run → PASS. Also `python3 scripts/check_citations.py --lexifina "$LEXIFINA_DIR"` → `checked 0 file(s)…`, exit 0.
- [ ] **Step 5:** Write `.github/workflows/citations.yml`: triggers `pull_request`, `push` to `main`, `schedule` cron `0 3 * * 1`; steps: `actions/checkout@v4`, `git clone --depth 1 https://github.com/lexifina/philippines-law "$RUNNER_TEMP/lexifina"`, `python3 -m unittest discover -s tests -v`, `python3 scripts/check_citations.py --lexifina "$RUNNER_TEMP/lexifina"`. It cannot run until pushed; check the YAML parses with `ruby -ryaml -e 'YAML.load_file(ARGV[0])' .github/workflows/citations.yml` (Ruby ships with macOS) → no output, exit 0.
- [ ] **Step 6:** Commit.

### Tasks 4–9: Reference files (one task per file, same procedure)

**Procedure for each file** (`<area>` = the file's name without `.md`):

- [ ] **Step 1:** `python3 scripts/check_citations.py skills/philippine-dev-law/references/<area>.md` → fails (file missing).
- [ ] **Step 2: Research** in `$LEXIFINA_DIR`: read the act folders listed for the task; for each must-cover topic pick the provisions whose text states the duty. Find amendments: `grep -i "REPUBLIC ACT NO. <n>" $LEXIFINA_DIR/data/laws.csv` lists acts whose titles amend it; read lawphil's page for the act for amendment and Supreme Court notes (read only). Where an amending act in lexifina restates the section, cite the amending act's section (spec §6.3).
- [ ] **Step 3: Write** the file in the Global Constraints format. One `###` obligation per duty; 5–12 obligations per file. Every Obligation is one sentence restating the cited text; figures only inside quotes; "Changes" cites amendments or says `none known (checked <date>)`. Add any link-only source to `citations/allowlist.md` with its official URL (E-Library `showdocs` page or the agency's own site).
- [ ] **Step 4:** Same command → exit 0, no problems (warnings allowed only for rule 7).
- [ ] **Step 5: Self-check** against spec §3 anti-goals: no sentence says or implies the product is compliant, legal or safe; no figure outside a quote.
- [ ] **Step 6:** Commit the reference file and any allowlist change.

| Task | File | Traits in "Applies when" | lexifina acts | Link-only (allowlist) | Must cover |
|---|---|---|---|---|---|
| 4 | `personal-data.md` | `personal-info`, `location`, `people-media`, `minors` | RA 10173 | NPC circulars on breach management, registration, DPO | lawful criteria for processing; sensitive personal information; data subject rights; security measures; breach notification duty; outsourcing and transfers accountability; NPC registration/DPO (link-only). "Read" links point to `reiinnprojects/pribado` for PIA and notice drafts. |
| 5 | `online-selling.md` | `sells-online` | RA 11967, RA 7394, RA 8792 | RA 11765; RA 11967 IRR | online merchant duties and information to disclose; e-marketplace duties; prohibited online sales acts; consumer product information and deceptive acts; legal recognition of e-documents, e-signatures and online contracts |
| 6 | `user-content.md` | `user-posts`, `people-media`, `minors` | RA 10175, RA 11313, RA 9995, RA 11930 | *Disini v. Secretary of Justice*, G.R. No. 203335 (2014) | cyber libel and who is liable (with the Disini ruling in "Changes" for the struck-down and limited sections); online gender-based sexual harassment; sharing photos or videos of people without consent; duties of internet intermediaries and platforms under RA 11930 |
| 7 | `payments.md` | `moves-money` | RA 11127, RA 12010 | RA 11765 and its IRRs (IC MC 2023-01, IC MC 2023-02, CDA MC 2023-14; BSP and SEC IRRs if found); BSP circulars | operator of a payment system and BSP registration; duties under the anti-scamming act (institutions, money mules); RA 11765 consumer duties by regulator (link-only, with which regulator applies) |
| 8 | `business-tax.md` | `earns-income` | RA 9178, RA 11232, RA 11976, RA 12023, RA 8424 (as enacted) | RA 10963; BIR issuances; DTI business-name registration | registration duties (DTI/SEC/BIR); BMBE registration; one-person corporation option; invoicing and record-keeping after RA 11976; VAT on digital services under RA 12023. No rates or thresholds; "Read" links point to `openaccountants/openaccountants` (`philippines-vat`, `ph-income-tax`). |
| 9 | `ip-licences.md` | `third-party-assets` | — | RA 8293 (all citations link to `showdocs/2/4371`) | copyright arises without registration; economic rights and infringement; fair use limits; keeping licence and attribution notices of third-party code, fonts and assets; trademark use of others' names and logos. No quotes (no lexifina text). |

### Task 10: SKILL.md

**Files:** Create `skills/philippine-dev-law/SKILL.md`, `tests/test_skill.py`.

**Interfaces — Consumes:** the six reference files and their "Applies when" trait IDs.

- [ ] **Step 1: Write failing tests** in `tests/test_skill.py`:
  - `test_front_matter`: `name: philippine-dev-law`; description ≤ 1024 characters and contains "Philippine".
  - `test_routing_table_files_exist`: every `references/<x>.md` named in `SKILL.md` exists, and all six are named.
  - `test_trait_ids_match`: the set of backticked trait IDs in the routing table equals the Global Constraints set, and every ID in any "Applies when" field is in it.
  - `test_required_sentences`: `SKILL.md` contains each of these verbatim (one `subTest` per string): `Does it earn money in any way?`, `Does it collect any data about users, including analytics or crash reports?`, `Could users be under 18?`, the Global Constraints disclaimer line, `quoting is unavailable`, `If no manifest file is recognised, ask for the traits directly.`, `Never say or imply that the product is compliant, legal or safe.`
- [ ] **Step 2:** `python3 -m unittest tests.test_skill -v` → FAIL.
- [ ] **Step 3: Write `SKILL.md`** (under 300 lines) with the sections of spec §6.2 in order: intake (manifest list from §6.2 step 1, then the no-manifest sentence), always-asked traits and the include-when-uncertain rule, routing table (trait ID → files, rows from spec §6.2), answer format (disclaimer line first, checklist shape), quoting (single `GET …/v1/read_law?path=`, batch `POST {"paths": [...]}` up to 20, MCP `read_law` when available; show lexifina's caveats verbatim; allowlisted citations get links, not quotes), rules (the never-compliant sentence, the six rules of spec §6.2, fallback with `quoting is unavailable`, 12-month `last-checked` warning), hand-offs (pribado, openaccountants).
- [ ] **Step 4:** Same command → PASS.
- [ ] **Step 5:** Commit.

### Task 11: Scenarios and runner

**Files:** Create `tests/scenarios.md`, `tests/run_scenarios.py`. (No unit test file: the real run in Step 3 exercises both parsers, and a parse bug shows as a FAIL. Cut in the plan's scope pass.)

**Interfaces — Produces:**
- `parse_scenarios(text: str) -> list[tuple[str, str, set[str]]]` — `(name, description, expected areas)` from `## <n>. <name>` sections with a `Description:` paragraph and an `Expected: a, b, c` line.
- `parse_areas(reply: str) -> set[str] | None` — from the last line starting `AREAS:`.
- `main() -> int` — for each scenario: temp dir with `.claude/skills/philippine-dev-law` symlinked to the skill folder; runs `claude -p <prompt> --model sonnet` there; prints `PASS`/`FAIL <name>: expected … got …`; returns 1 on any FAIL.

Prompt, exact: `Use the philippine-dev-law skill. The product: <description> Treat every trait in this description as confirmed by the developer and do not ask questions. Do not write the checklist. End your reply with exactly one line: AREAS: followed by the reference file names you would load, without .md, comma-separated.`

`tests/scenarios.md` holds spec §6.6's five scenarios: descriptions verbatim from the spec, `Expected:` lines from the bold area sets.

- [ ] **Step 1:** Write `tests/scenarios.md`. `python3 -c "import sys; sys.path.insert(0,'tests'); import run_scenarios as r; s=r.parse_scenarios(open('tests/scenarios.md').read()); assert len(s)==5 and s[3][2]=={'online-selling','business-tax','ip-licences'}"` → fails (module missing).
- [ ] **Step 2:** Implement the three functions in `tests/run_scenarios.py`. Same command → exit 0.
- [ ] **Step 3: Real run** (background; about 5 headless sessions): `python3 tests/run_scenarios.py` → five `PASS` lines, exit 0. On a FAIL, fix `SKILL.md` routing wording (never the scenario's expected set) and rerun.
- [ ] **Step 4:** Commit.

### Task 12: README and full verification

**Files:** Create `README.md`. (No README test: cut in the plan's scope pass; the reviewer reads the copy.)

- [ ] **Step 1: Write `README.md`** with spec §6.7's sections in order; it includes `npx skills add FDC-gabriel/philippine-dev-law`, the disclaimer line, and how a lawyer gets added to `reviewed-by`. The example session uses scenario 1 and its real output from Task 11's run.
- [ ] **Step 2:** Full verification, all from the worktree root:
  - `python3 -m unittest discover -s tests -v` → all PASS
  - `python3 scripts/check_citations.py` → `checked 6 file(s)…`, exit 0
  - `python3 tests/run_scenarios.py` → five `PASS`, exit 0
- [ ] **Step 3:** Commit. Stop: pushing, creating the GitHub repo and posting the lexifina issue wait for the owner.

---

```
/goal In the philippine-dev-law worktree, the transcript shows `python3 -m unittest discover -s tests -v` passing, `python3 scripts/check_citations.py` printing "checked 6 file(s)" and exiting 0, and `python3 tests/run_scenarios.py` printing five PASS lines and exiting 0; no scenario's Expected line was edited after Task 11 Step 1; nothing pushed, no GitHub repo created and no issue posted without my explicit yes; or stop after 40 turns.
```

## Why you did it this way

- **Python stdlib checker:** the check is the one piece of real code, and the spec forbids new dependencies. Python 3 is on macOS (Homebrew here) and on every GitHub runner; `unittest` needs nothing installed.
- **Citations as markdown links:** one form serves three readers. Developers click it, agents read the label, and the checker parses both halves. The label-versus-URL comparison (rule 1) catches the likeliest slip, a right act with the wrong section.
- **Local lexifina clone, not the API:** keyless access is 100 calls a day; research for six files plus a CI run on every change would blow through it. The clone is CC0, offline and deterministic, and the same path serves research, tests (via a copied fixture) and CI.
- **Integer section comparison:** lexifina pads section files differently per act (`sec-16.md` in RA 10173, `sec-004.md` in RA 10175, checked 2026-12-01), so string matching would fail on real data.
- **POST for batched quotes:** `GET read_law` with `paths` rejected every query-string form tried; `POST` JSON with `paths` returned two provisions in one call (checked 2026-12-01). One call per batch keeps a developer's session inside the limit.
- **References before SKILL.md:** `SKILL.md`'s tests check that the routing table and the trait IDs match the real files, so the files must exist first. The trait-ID list in Global Constraints is what lets six separate tasks agree on it.
- **Headless scenario runner:** `claude` 2.1.326 is installed here, so routing can be tested for real instead of by reading `SKILL.md`. The prompt tells it not to ask questions so runs are repeatable, and the /goal forbids editing expected sets so a FAIL is fixed in the skill, not the test.
- **Content tasks as one procedure plus a table:** the six files differ only in laws and topics, so the steps are written once. Provision choice stays with the builder, as the spec says; the "Must cover" column fixes the topics the spec's anti-goals depend on.
- **Left out:** a `skills` CLI install test (the repo must be public first), automated GitHub Actions run (needs a push), and posting the lexifina issue. All three are owner steps after the build.
- **Would invalidate this plan:** lexifina renaming its folder layout or blob URLs, `claude -p` no longer loading project skills from `.claude/skills/`, or GitHub's raw/blob URL scheme changing.
