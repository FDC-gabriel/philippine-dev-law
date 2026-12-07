# philippine-dev-law — design

Amended 2026-12-02 by 2026-12-02-checklist-summaries-design.md.

Date: 2026-12-01 · Status: draft for approval · Owner: FDC-gabriel

## 1. Intent

A free, open-source agent skill, published on GitHub, that tells an indie developer which Philippine laws touch the software they are building, what each law requires, and where the exact text is.

It serves developers who:

- have no access to legal documents or a lawyer,
- have no time to read statutes, or
- do not know which legal questions to ask in the first place.

A developer describes the product (or points the skill at the repo). The skill maps what the product *does* (collects location, hosts user posts, takes payments) to the laws involved, gives a cited checklist, and quotes the exact provision on request from a public-domain source. It spots issues; it never interprets beyond the cited text and never says a product is compliant.

Why now: the only Philippine-law MCP server listed for developers (Ansvar's) is dead, and the existing Philippine legal skills target lawyers, bar students, Chinese-speaking businesses, privacy paperwork or tax. None start from "what am I building".

## 2. Users

Anyone building software in the Philippines or for users in the Philippines: solo developers, small studios, students shipping their first app. English-speaking. Using an AI coding agent that reads Agent Skills (Claude Code, Codex, Cursor and similar).

## 3. Goals, non-goals, anti-goals

**Goals**

1. Route a product description to the right legal areas with no legal vocabulary needed from the developer.
2. For each area, give a checklist of obligations, each with a citation, the agency involved, known amendments or court rulings, and when to see a lawyer.
3. Quote any cited lexifina-held provision verbatim, on request, with its source path and lexifina's own caveats.
4. Make "cite-only" enforceable: a check that fails when a citation does not resolve or a quote does not match the source.
5. Installable in one command: `npx skills add FDC-gabriel/philippine-dev-law`.

**Non-goals (v1)**

- City and provincial ordinances (Cebu, Manila, etc.).
- Case law beyond short landmark notes inside an obligation (e.g. *Disini v. Secretary of Justice*, 2014).
- Employment and hiring, accessibility, telecom/SIM rules. Considered; out of v1.
- Filipino, Cebuano or other language versions.
- Our own copy or index of law text. No scraper.
- Privacy paperwork (PIA, privacy notice drafts) and tax computation: handed off to existing skills.

**Anti-goals** (a failure even if everything technically works)

- The skill says or implies "you are compliant", "this is legal", or "you are safe".
- A section number, penalty, deadline or quote that is not in a cited source.
- Text presented as current law when the source holds it only as first enacted, without saying so.
- Developer code, user data or product descriptions sent to a third party.

## 4. Constraints

- **No lawyer review.** Decided by the owner. Content is cite-only: every statement points to a provision; no practice commentary ("in practice the NPC expects…").
- **Law text source: lexifina** ([lexifina/philippines-law](https://github.com/lexifina/philippines-law), part of lexifina/global-law). Laws are public domain (RA 8293 Sec. 176); lexifina's arrangement is CC0. Copied from the Official Gazette and the Supreme Court E-Library.
- **lexifina limits, checked 2026-12-01:**
  - Text is "as first published; later amendments are not applied". Only 3 of 18,396 laws carry more than one version.
  - Missing from the record: RA 8293 (IP Code), RA 7277 (Magna Carta for Disabled Persons), RA 11765 (Financial Products and Services Consumer Protection Act), RA 10963 (TRAIN). No IRRs, no NPC/BIR/BSP issuances.
  - Keyless access (hosted MCP `https://global-law.lexifina.com/mcp`, REST `https://global-law.lexifina.com/v1/<tool>`): 10 calls a minute, 100 a day per IP address, one at a time. `read_law` accepts several `paths` in one call.
  - lexifina is five weeks old (repo created 2026-10-28) and has 2 stars.
- **lawphil.net** is CC BY-NC 4.0. We link to it; we never copy its text into the repo.
- **officialgazette.gov.ph** blocks scripts (Cloudflare 403). Link only; never bypass.
- **Reachable for amendment research, checked 2026-12-01:** lawphil.net and elibrary.judiciary.gov.ph answer scripts with HTTP 200; lexifina's keyless `/v1/find_provision` and `/v1/read_law` work as documented in §6.2. Hand-off targets exist: `reiinnprojects/pribado` and `openaccountants/openaccountants` (skills `philippines-vat`, `ph-income-tax`).
- **Agent Skills format:** `SKILL.md` with `name` and `description` front matter; supporting files loaded on demand.

## 5. Approaches

| | Approach | Trade-off | Outcome |
|---|---|---|---|
| A | Guide skill + lexifina for verbatim text | Depends on a young third party for quotes; guide still works without it | **Picked by owner** |
| B | Contribute a developer mode to an existing skill (pribado, goodtreefaith/philippine-legal-skill) | Least code, but those are privacy-only or lawyer-oriented, ≤1 star; developer routing would be a bolt-on | Rejected |
| C | Scrape lawphil into our own index | Re-builds what lexifina gives under CC0; lawphil's CC BY-NC conflicts with developers building paid apps; 12k pages to maintain | Rejected |

**Gap handling** (owner's decision): the four laws lexifina lacks are cited with an E-Library or lawphil link and never quoted. We report them upstream as one lexifina issue rather than scraping them. Unmerged amendments are handled in our guide text (each obligation says what amended or struck down the provision), because no scrape fixes that: the sources publish each act as passed.

## 6. Design

### 6.1 Repo layout

```
philippine-dev-law/
├── README.md
├── LICENSE                         # MIT
├── skills/philippine-dev-law/
│   ├── SKILL.md                    # intake, routing table, output format, rules
│   └── references/
│       ├── personal-data.md
│       ├── online-selling.md
│       ├── user-content.md
│       ├── payments.md
│       ├── business-tax.md
│       └── ip-licences.md
├── citations/allowlist.md          # citations lexifina cannot resolve, each with a URL
├── scripts/check-citations.*       # the citation check (language: builder's call)
├── tests/scenarios.md              # product descriptions → expected areas
├── .github/workflows/citations.yml
└── docs/
    ├── superpowers/specs/          # this file
    └── upstream/lexifina-missing-acts.md   # draft of the upstream issue
```

### 6.2 What the skill does at run time (`SKILL.md`)

1. **Intake.** Take the developer's description. If pointed at a repo, read only manifest-level files (e.g. `package.json`, `app.json`/`app.config.*`, `AndroidManifest.xml`, `Info.plist`, `Podfile`, `pubspec.yaml`, `requirements.txt`) to infer traits: permissions (location, camera, contacts), payment SDKs, auth providers, analytics, chat/upload features. Show the inferred traits as a list and ask the developer to confirm or correct before routing.
2. **Route.** A table in `SKILL.md` maps traits to reference files. One trait can load several files.

   | Trait | Loads |
   |---|---|
   | Collects personal info (accounts, names, emails, phone numbers, device IDs, analytics) | personal-data |
   | Uses location | personal-data |
   | Captures or hosts photos/videos of people | personal-data, user-content |
   | Hosts user posts, comments, chat, uploads | user-content |
   | Users may be under 18, or the product is child-facing | user-content, personal-data |
   | Sells goods or services online, subscriptions, in-app purchases | online-selling |
   | Moves money: wallets, transfers, payment processing, stored value | payments, online-selling |
   | Earns income from the product (any of the above, ads, donations) | business-tax |
   | Ships third-party code, fonts, assets, or uses others' names/logos | ip-licences |

   The builder may refine trait wording; the area set is fixed for v1.

   **Always-asked traits.** If the description or manifests do not settle them, ask before routing: Does it earn money in any way? Does it collect any data about users, including analytics or crash reports? Could users be under 18? "Ships third-party code, fonts, assets" is assumed yes for any software with dependencies, so ip-licences loads for virtually every app.

   **When a trait is uncertain, include its area.** Over-including costs the developer a few lines they can skip, because each obligation's "Applies when" says when it does not apply. Under-including hides an area that may legally apply, and with no lawyer review nothing else would catch it.
3. **Answer.** One reply holds a compact checklist: the disclaimer line, a stale-file warning if any, the traits used, one section per loaded area, hand-offs, then the `Not checked:` line, always last. Each section opens with the file's intro paragraph, word for word, then lists the obligations whose "Applies when" names a confirmed or uncertain trait, numbered across the whole answer:

   ```
   Information, not legal advice. Law text from lexifina is as first enacted; known amendments are noted.

   ## Personal data — loaded for: personal-info, location
   <the file's intro paragraph, word for word>

   - [ ] 1. **<obligation title: the file's ### heading>**
         <Summary, word for word>
         Cite: RA 10173 Sec. 16 · Agency: NPC · applies because: personal-info
   …
   Say "expand <n>" or "expand <area name>" for the full text and when to see a lawyer.
   ```

   The skill builds each section by searching the file for the `###` titles and the Summary, Applies when, Cite and Agency lines, not by reading it whole. **Expand:** "expand <n>" or "expand <area name>" shows the item's Obligation, Applies when (in full), Cite, Agency, Changes and See a lawyer when, word for word, one area per reply; the Read links and quotes stay on request. Every reply, expand and quote-only replies included, starts with the disclaimer line and ends with `Not checked:`, which in an expand reply also names the loaded areas not yet expanded.
4. **Quote on request.** When the developer asks for the wording, call lexifina: the MCP tool `read_law` if the developer has the lexifina MCP added, otherwise `curl` the keyless REST equivalent (`/v1/find_provision`, `/v1/read_law`). Show the text verbatim with its lexifina path, the "as first enacted" caveat lexifina returns, and the amendments note from the reference file. Batch several provisions into one `read_law` call (`paths`). For allowlisted citations, give the link instead of a quote.
5. **Hand-offs.** For a privacy gap review, Privacy Impact Assessment or privacy notice draft, point to `reiinnprojects/pribado`. For tax rates, filing and computation, point to the `openaccountants` Philippine skills (`philippines-vat`, `ph-income-tax`). Suggest; never require them.

**Rules `SKILL.md` must state:**

- Never say or imply the product is compliant, legal or safe. The closing line of every answer names what was *not* checked.
- Every obligation has a citation. Quotes come only from lexifina's `read_law` output, never from memory. Non-lexifina sources are cited by number and URL, and described, not quoted.
- If a citation cannot be resolved, say so. Never guess a section number, penalty, deadline or amount.
- Send lexifina only legal search terms and citations. Never send code, file contents, user data or the product description.
- On a lexifina rate-limit or outage, stop calling, give the lawphil/E-Library links, and say quoting is unavailable.
- If a reference file's `last-checked` date is more than 12 months old, say so at the top of the answer.

### 6.3 Reference file format

Front matter:

```yaml
area: personal-data
last-checked: 2026-12-01
reviewed-by: []          # Philippine lawyers who reviewed this file; empty in v1
sources:                 # every law this file cites
  - RA 10173
  - NPC Circular 16-03
```

Body: one section per obligation, each with these fields, in a fixed machine-readable citation form the check can parse (exact syntax is the builder's call, but one form only):

- **Summary** (first): one sentence the compact answer shows in place of the Obligation line. The check enforces: not empty, at most 50 words, no figure, no link (and no bare act key, as anywhere). Review enforces: one sentence; never broader than the Obligation line (it may leave detail out, but never widens a permission or narrows a duty); a permission or exception says it is conditional; the same actor as the Obligation line; a penalty keeps the line's cumulative or saving clause in words; plain English, with no "compliant", "legal" or "safe". A hyphenated compound counts as one word when it is ordinary English or the statute's own term; a join made only to fit the cap is a review finding.
- **Obligation:** one plain-English sentence restating what the cited text requires. No interpretation beyond it. For an amended provision, restate the **latest text that can be cited from lexifina**: where an amending act in lexifina restates the section ("is hereby amended to read as follows"), cite that amending act's section, not the original. Where the latest change is in a link-only source (e.g. RA 10963), state only what the last lexifina-citable text requires, and add "amended by <act>; read the current text at <link>". Never merge amendments by inference.
- **Figures rule:** a peso amount, percentage, rate, threshold, or number of days appears in an Obligation only inside a tagged quote from lexifina that contains it. Figures from link-only sources are never stated; the link stands in for them.
- **Applies when:** which traits trigger it.
- **Cite:** one or more citations.
- **Quote** (optional): a short verbatim excerpt, tagged with its citation, taken from lexifina only.
- **Agency:** who enforces it (NPC, DTI, BIR, SEC, BSP, DICT/CICC, PNP-ACG, NBI…).
- **Changes:** amending acts, implementing rules, or court rulings that changed or struck down the provision, each cited; "none known" with the date checked otherwise. Amendment knowledge comes from reading lawphil's and the E-Library's amendment notes; their text is not copied.
- **See a lawyer when:** concrete triggers (a breach happened, a regulator wrote, minors' data at scale…).
- **Read:** links (lexifina path, E-Library, lawphil, agency page).

### 6.4 v1 coverage

| File | Core laws (lexifina-held) | Cited by link only (allowlist) |
|---|---|---|
| personal-data | RA 10173 Data Privacy Act | NPC circulars and advisories (e.g. breach management, registration) |
| online-selling | RA 11967 Internet Transactions Act, RA 7394 Consumer Act, RA 8792 E-Commerce Act | RA 11765; DTI issuances |
| user-content | RA 10175 Cybercrime Prevention Act, RA 11313 Safe Spaces Act, RA 9995 Anti-Photo and Video Voyeurism Act, RA 11930 Anti-OSAEC Act | *Disini v. Secretary of Justice* (2014) |
| payments | RA 11127 National Payment Systems Act, RA 12010 Anti-Financial Account Scamming Act | RA 11765 (E-Library `showdocs/2/95036`). Sec. 18 has each "financial regulator" (BSP, SEC, IC, CDA, per Sec. 3(d)) issue its own IRR; found 2026-12-01: Insurance Commission MC 2023-01 (`showdocs/2/96925`), its amendment MC 2023-02 (`showdocs/2/96935`), CDA MC 2023-14 (`showdocs/2/96961`). BSP and SEC IRRs and BSP circulars still to find |
| business-tax | RA 9178 BMBE Act, RA 11232 Revised Corporation Code, RA 12023 (VAT on digital services), RA 11976 Ease of Paying Taxes Act, RA 8424 Tax Code (as enacted) | RA 10963 TRAIN; BIR issuances; DTI business-name registration |

business-tax covers registration, invoicing and record-keeping duties only. Tax rates, thresholds and computation are out of scope and handed to openaccountants, which also keeps most figures out of the file (see the §6.3 figures rule).
| ip-licences | — | RA 8293 IP Code (whole file is link-only until lexifina holds it) |

Which provisions inside each law become obligations is left to the builder, within §6.2's rules.

### 6.5 Citation check

A script plus a GitHub Actions workflow. It fails the build when:

1. a citation in `references/*.md` does not resolve to a lexifina provision file **and** is not in `citations/allowlist.md`; a link in a Cite field that points at a whole act's folder, not a provision file, also fails;
2. a tagged quote does not appear verbatim (whitespace-normalised) in the cited provision's lexifina text;
3. an allowlist entry has no URL;
4. a reference file lacks `area`, `last-checked`, `reviewed-by` or `sources`, or cites a law missing from its `sources`;
5. an Obligation line contains a figure (peso amount, percentage, including one written "per cent", rate, threshold, day count, or a count such as "n or more", "n or less", "n or fewer" or "n times") that does not appear in a tagged quote attached to that obligation (the §6.3 figures rule).

It also reports (warning, not failure) an allowlisted citation that lexifina now resolves, so it can come off the allowlist once the upstream issue is fixed. The checker numbers that warning rule 7, and adds rule 6 (an act named outside a citation link), rule 8 (each obligation has its eight fields, each once, in shape) and rule 9 (the §6.3 Summary: not empty, at most 50 words, no figure by rule 5's pattern, no link).

Resolution must use lexifina's git repository (raw files or a shallow/sparse clone, e.g. `data/paths.json` to find an act's folder), **not** the keyless API: 100 calls a day per IP would not cover the check. Standard library only; no new dependencies. Runs on every pull request and weekly on a schedule (lexifina updates catch-up).

### 6.6 Scenarios

`tests/scenarios.md` lists product descriptions written to settle every always-asked trait, and the **exact** set of areas each must route to. Grading is exact: a missing area or an extra area fails the scenario. The "not" lists below are for the reader; they follow from the exact set.

1. Free hazard-report map app: accounts, location, photos of incidents, user posts and comments, push alerts, a map SDK and open-source libraries, no ads or other income → **personal-data, user-content, ip-licences**. Not online-selling, payments, business-tax.
2. Online store for local sellers: buyer accounts, e-wallet payments collected by the app and paid out to sellers, the developer takes a commission, open-source libraries, no reviews or chat → **online-selling, payments, personal-data, business-tax, ip-licences**. Not user-content.
3. Free chat app aimed at teenagers: accounts, analytics, open-source libraries, no income → **user-content, personal-data, ip-licences**. Not online-selling, payments, business-tax.
4. Offline single-player game sold for a one-time price on the Play Store: no accounts, no analytics or crash reporting, a game engine and licensed fonts → **online-selling, business-tax, ip-licences**. Not personal-data, user-content, payments.
5. Invoicing tool for Philippine freelancers: accounts, monthly subscription charged through a third-party card processor that holds the money (the developer never does), open-source libraries, no user posts → **personal-data, online-selling, business-tax, ip-licences**. Not user-content, payments.

Verification: run the skill on each scenario in Claude Code, answer its trait-confirmation step with the scenario's own facts, and record the areas it routes to; all five must match exactly. The builder may automate this with the skill-creator eval tooling if cheap.

### 6.7 README

Plain English, short. Sections: what it is; who it is for; install (`npx skills add FDC-gabriel/philippine-dev-law`, plus manual copy); one example session; how it works (routing → checklist → lexifina quotes); limits (not legal advice, as-enacted text, the four missing laws, no ordinances, keyless lexifina limits); credits (lexifina, pribado, openaccountants); contributing (how to add an obligation; how a Philippine lawyer can review a file and be added to `reviewed-by`); licence.

### 6.8 Upstream issue

Draft at `docs/upstream/lexifina-missing-acts.md`, shaped to lexifina's `CONTRIBUTING.md` and its "Missing jurisdiction or law" issue form in `lexifina/global-law`: lists RA 7277, RA 8293, RA 10963, RA 11765 as absent from `data/laws.csv`, names the official publisher (Supreme Court E-Library) with a page per act, and says a model helped. lexifina's contributing rules require the reporter to check every source personally, so the owner opens each official page, fills the links not yet verified, and posts it through the web form. Posting is public and happens only with the owner's explicit yes. Not a build step: the build does not wait on it.

## 7. Decided by the owner

- Build it as a public GitHub skill for indie developers (§1–2).
- Both guide and verbatim retrieval (§6.2).
- Approach A, guide + lexifina (§5).
- No lawyer review; cite-only (§4).
- Gaps: links plus one upstream issue, no scraping (§5).

## 8. Calls made in this design (owner can override)

- Name `philippine-dev-law` for repo and skill (carries "philippine" for registry search), under `FDC-gabriel`.
- MIT licence (matches pribado and goodtreefaith; its no-warranty clause suits a legal-information tool).
- English only; national law only; six areas (§6.4).
- Repo reading limited to manifest-level files, with the developer confirming traits.
- Citation check against lexifina's git data, not its API.
- 12-month staleness warning per reference file.
- Always-asked traits, and "include the area when a trait is uncertain" (§6.2). ip-licences loads for virtually every app.
- Amended provisions: cite the latest lexifina-citable text (often the amending act's section); never merge amendments by inference (§6.3).
- Figures appear only inside lexifina quotes, enforced by the check (§6.3, §6.5 rule 5). business-tax is limited to registration and record duties.
- Scenario grading is exact (§6.6).

## 9. Left to the builder

- Exact trait wording and any extra trait rows that map onto the six areas.
- Which provisions become obligations, and their wording, within §6.2's rules.
- Citation syntax (one form), quote-tag syntax, and the script's language (stdlib only).
- Whether scenario checks are manual or automated.
- README example session.

## 10. Done when

- `skills/philippine-dev-law/SKILL.md` and all six reference files exist with complete front matter.
- The citation check exits 0 locally and in GitHub Actions.
- All five scenarios route to exactly their expected areas (§6.6).
- The README covers §6.7.
- `docs/upstream/lexifina-missing-acts.md` is drafted.
- Nothing is pushed to GitHub, and no issue is posted, without the owner's explicit yes.

```
/goal In ~/Documents/philippine-dev-law, the transcript shows the citation check command exiting 0 and a recorded run of all five scenarios in tests/scenarios.md routing to exactly their expected areas; SKILL.md and the six references/*.md files exist with area, last-checked, reviewed-by and sources front matter; no quote in references/ comes from anywhere but lexifina; nothing pushed to GitHub and no issue posted without my explicit yes; or stop after 40 turns.
```

## Why you did it this way

- **Routing on traits, not law names:** developers know what their app does, not which statutes apply. A fixed six-area set keeps v1 finishable while covering what indie products commonly do.
- **lexifina over scraping:** public-domain text with a CC0 arrangement and a keyless API beats maintaining a lawphil scrape under CC BY-NC, which would conflict with developers building paid apps.
- **Amendments in our text:** lexifina holds laws as first enacted, and no source publishes merged text, so the guide's "Changes" field is where the skill adds value over raw retrieval.
- **Enforceable cite-only:** with no lawyer, the citation check is what stops an invented section or a misquote from shipping. It resolves against lexifina's git data because the keyless API's 100 calls a day would starve CI.
- **Include when uncertain:** without a lawyer, routing is the one place a legal area can silently vanish. An extra area costs the developer a skim; a missing one costs them an obligation they never hear about.
- **Latest citable text, figures only in quotes:** most Philippine amending acts restate the whole amended section, so citing the amending act gives current wording without anyone merging amendments by judgement. Peso amounts and deadlines are where a wrong value hurts most, so they only appear where the check can match them against lexifina.
- **Exact scenario grading:** the builder check found the first scenario list contradicted the routing table. Writing each scenario to settle every always-asked trait, then grading exactly, makes both over- and under-routing visible.
- **Hand-offs:** pribado already does privacy paperwork and openaccountants does tax with named accountants; openaccountants is AGPL, so linking is also the licence-safe option.
- **Repo reading limited to manifests, plus confirmation:** enough to infer permissions and SDKs without reading business logic, and the developer catches wrong inferences before they shape the checklist.
- **Assumptions that would invalidate this design:** lexifina's keyless access or CC0 terms change; lexifina disappears (the guide still works, quoting stops); the Agent Skills format changes incompatibly.
