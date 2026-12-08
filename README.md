# philippine-dev-law

An agent skill for Philippine indie developers. Describe your app, or point the skill at your repo, and it shows which Philippine laws apply to it: a checklist of obligations, each citing the provisions behind it.

It gives information, not legal advice, and it never says an app is compliant, legal or safe.

## What it covers

It covers six areas of Philippine national law, and within each area selected provisions only:

| Area | Main laws |
|---|---|
| `personal-data` | Data Privacy Act, Republic Act (RA) 10173; its Implementing Rules and Regulations (IRR); circulars of the National Privacy Commission (NPC) |
| `user-content` | Cybercrime Prevention Act (RA 10175), Safe Spaces Act (RA 11313), Anti-Photo and Video Voyeurism Act (RA 9995), RA 11930 on online sexual abuse and exploitation of children, and the Supreme Court's *Disini* ruling on the cybercrime law |
| `online-selling` | Internet Transactions Act (RA 11967), Consumer Act (RA 7394), Electronic Commerce Act (RA 8792) |
| `payments` | National Payment Systems Act (RA 11127), Anti-Financial Account Scamming Act (RA 12010), Financial Products and Services Consumer Protection Act (RA 11765) |
| `business-tax` | Registration, invoicing and record-keeping duties only, under the Barangay Micro Business Enterprises Act (RA 9178), Revised Corporation Code (RA 11232), Ease of Paying Taxes Act (RA 11976), RA 12023 on value-added tax on digital services, and the Tax Code as first enacted (RA 8424). No tax rates, thresholds or computation. |
| `ip-licences` | Intellectual Property Code (RA 8293): copyright, trademarks, and keeping the licence and attribution notices of the code, fonts and assets you ship |

The files are in [`skills/ph-dev-law/references/`](skills/ph-dev-law/references/).

## Commands

- `/ph-dev-law` reads your description of the app, or your manifest files, and gives the checklist of obligations. It never reads your source code.
- `/compliance-suggest` is the step after it. It reads your code on your machine, one area of the checklist at a time, and for each item suggests a change to your code, gives the official steps for a duty carried out outside code, or says "Can't check" for a rule or a penalty. It never edits, creates or deletes a file.
- `/compliance-runbook` is for the day something goes wrong. Give it a situation in your own words, such as "data breach" or "we got a subpoena", and it gives one ordered page of the obligations that apply: for each, who it applies to, the duty and its deadlines, the official steps, what changes it, its citations and when to see a lawyer, copied word for word from the law files. It covers eight situations, such as a data breach or a police order; [`skills/compliance-runbook/situations.md`](skills/compliance-runbook/situations.md) lists them all and the obligations each page holds. It works on its own: you do not need to run `/ph-dev-law` first. It reads only the law files, never your code, and never edits, creates or deletes a file.

Your code, file contents and product description never go to the law database or to any other service the skill calls. The model provider behind your agent does see what your agent reads, as with any coding agent.

## Who it is for

Solo developers and small teams building an app, game, website or API for users in the Philippines, who want to know which laws to read before they go to a lawyer. It is not a substitute for a lawyer, and it does not check your product.

## Install

```bash
npx skills add Leir-bg/philippine-dev-law
```

Choose all three skills if it asks which to install: `compliance-suggest` and `compliance-runbook` read their law files from `ph-dev-law` beside them.

Or copy them by hand: copy the folders `skills/ph-dev-law/`, `skills/compliance-suggest/` and `skills/compliance-runbook/` into your project's `.claude/skills/` (this project only) or into `~/.claude/skills/` (all your projects). Keep the three folders side by side, because `compliance-suggest` and `compliance-runbook` read the law files in `../ph-dev-law/references/`.

If you installed the skill before it was renamed, remove the old `philippine-dev-law` folder from your skills folder.

Then ask your agent, for example: "Which Philippine laws apply to my app? Here is what it does: ..." or point it at your repo.

## Example session

This is a real run, shortened on purpose. On 2026-12-02 the project's scenario runner (`tests/run_scenarios.py`) sent scenario 1 of [`tests/scenarios.md`](tests/scenarios.md), "Free hazard-report map app", to Claude Sonnet in headless Claude Code with the skill installed. The prompt told the model to treat every trait as confirmed, to ask no questions and not to write the checklist, so the reply below is the routing step only. In normal use the skill shows you the traits it inferred, asks you to confirm or correct them, and then writes the checklist.

Terms in the example: Republic Act (RA), software development kit (SDK), National Privacy Commission (NPC), Implementing Rules and Regulations (IRR).

The prompt the run sent:

```text
Use the ph-dev-law skill. The product: Free hazard-report map app: accounts, location, photos of incidents, user posts and comments, push alerts, a map SDK and open-source libraries, no ads or other income. Open to the general public, including users under 18. Treat every trait in this description as confirmed by the developer and do not ask questions. Do not write the checklist. End your reply with exactly one line: AREAS: followed by the reference file names you would load, without .md, comma-separated.
```

The reply, copied word for word, except that the skill's name in the prompt and the reply's first line are updated to current wording:

```text
Information, not legal advice. Law text is as first enacted; known amendments are noted.

I did not write the checklist, as you asked. This is the routing only, and I did not load or read the reference files. That means I did not check any `last-checked` dates.

**Traits used** (all confirmed by you, so I asked no questions):
- `personal-info` (confirmed): accounts, plus device identifiers for push alerts.
- `location` (confirmed): the map reports are tied to where the user is.
- `people-media` (confirmed): photos of incidents can capture people.
- `user-posts` (confirmed): user posts and comments.
- `minors` (confirmed): the app is open to the general public, including users under 18.
- `third-party-assets` (confirmed): the map SDK and open-source libraries.

**Traits absent:**
- `sells-online`, `moves-money` and `earns-income` are absent. You said there are no ads or other income, and no payments are described.
- `business-tax` is not loaded, because nothing in the description earns income.

**Not checked:**
- Whether the product meets any obligation.
- Areas not loaded: online selling, payments, and business registration and invoicing.
- National law outside the six areas, such as employment, accessibility, and telecom and SIM rules.
- City and provincial ordinances.
- Implementing rules and agency circulars. Each area covers selected provisions only.
- Amendments after the dates in each Changes field.

AREAS: personal-data, user-content, ip-licences
```

The three areas it routed to are the three that scenario 1 expects.

One obligation looks like this in its reference file. It is copied as stored from the first item in [`skills/ph-dev-law/references/personal-data.md`](skills/ph-dev-law/references/personal-data.md), the file the reply above routes to for `personal-info`. In that file two `> Quote` blocks follow it; they are left out here.

```markdown
### Meet a lawful-processing condition before processing personal information

- **Summary:** Personal information may be processed only if no law otherwise prohibits it and a listed condition exists, such as freely given, specific, informed and documented consent; every other condition has its own limits.
- **Obligation:** Personal information may be processed only if not otherwise prohibited by law and when at least one of these conditions exists: the data subject has given consent; the processing is necessary and related to the fulfillment of a contract with the data subject, or to taking steps at the data subject's request before entering into a contract; it is necessary for compliance with a legal obligation to which the controller is subject; it is necessary to protect vitally important interests of the data subject, including life and health; it is necessary to respond to a national emergency, to comply with the requirements of public order and safety, or to fulfill functions of public authority, which necessarily includes processing personal data to fulfill its mandate; or it is necessary for the legitimate interests pursued by the controller or by a third party or parties to whom the data is disclosed, except where those interests are overridden by fundamental rights and freedoms of the data subject which require protection under the Philippine Constitution; where consent is relied on, it is a freely given, specific, informed indication of will, evidenced by written, electronic or recorded means, and an agent specifically authorized by the data subject may give it on their behalf.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-12.md), [RA 10173 Sec. 3(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). The NPC's guidelines on consent and on legitimate interest are listed under Read. Implementing rules: [RA 10173 IRR Sec. 21](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you start processing personal information for a new purpose; before you rely on legitimate interests as the condition; when a user or the NPC disputes the condition you rely on.
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Guidelines on Consent (NPC Circular 2023-04)](https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf) · [Guidelines on Legitimate Interest (NPC Circular 2023-07)](https://privacy.gov.ph/wp-content/uploads/2024/01/NPC-Circular-No.-2023-07_Guidelines-on-Legitimate-Interest_13-December-2023.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)
```

In a checklist the skill shows this item as a numbered checkbox: the `###` title, the Summary, and one line with the Cite links, the agency and the traits that made it apply. Say "expand" and the item's number to see its Obligation, Applies when, Changes and See a lawyer when fields as well, word for word. Neither view shows the Read links or the `> Quote` blocks: ask for the links, or for this provision's wording, which the skill fetches from the law database, a public record of Philippine law (see [NOTICE](NOTICE)).

## How it works

1. **Intake.** From your description, or from manifest-level files only in your repo (`package.json`, `app.json` or `app.config.*`, `AndroidManifest.xml`, `Info.plist`, `Podfile`, `pubspec.yaml`, `requirements.txt`). `/ph-dev-law` never reads source code. It shows the traits it inferred, each with the file that suggested it, and asks you to confirm or correct them. If the description does not settle them, it asks three questions: does it earn money in any way, does it collect any data about users (analytics and crash reports included), and could users be under 18?
2. **Routing.** Nine traits map to the six files; one trait can load several files. When a trait is uncertain, the skill includes its area and marks the trait "(uncertain)": no lawyer has reviewed the files, so hiding an area that may apply costs more than a few lines you can skip. `ip-licences` loads for almost every app, because almost every app ships third-party code.
3. **Checklist.** One reply. The first line is the disclaimer, then a warning for any loaded file whose `last-checked` date is more than 12 months old, then the traits used. Then one section per loaded file: the file's introduction, word for word, and its matching items, numbered across the whole answer. Each item copies the obligation's title, its one-sentence Summary, the citation links and the agency as written, and names the traits that made it apply. The skill builds the checklist by searching each file for those lines, not by reading it whole. The answer ends with a `Not checked:` line that names what it left out.
4. **Expand, on request.** Say "expand 7" for one item or "expand personal data" for one area. The skill shows each item's Obligation, Applies when, citation links, agency, Changes and See a lawyer when fields, word for word, one area per reply. That reply also opens with the disclaimer, and its `Not checked:` line names the areas not yet expanded.
5. **Quotes, on request.** One provision is one `GET` to the law database's keyless web API; several provisions go in one `POST`; if you have added the law database's Model Context Protocol (MCP) server, the skill uses that instead. It shows the text word for word with the law database's own caveats, then the file's note on later amendments. The law database keeps sections 18 onward of RA 8424, the National Internal Revenue Code (NIRC) as enacted, in one file, and its free service returns that file in pages with these sections far in, so the skill never fetches that file: for a provision linked to it, it gives the E-Library link, says quoting is unavailable for that provision, and names it in the `Not checked:` line. NIRC sections as amended by later Acts link to those Acts' own files and are quoted as usual. It sends the law database only legal search terms and citations, never your code, files or product description.

`scripts/check_citations.py` checks every citation. A citation to the law database (a link in a Cite field or a quote header, or one whose label starts with an act key) must resolve to the provision file, or the whole act's folder, that its label names, and a link to the law database in a Cite field must point at a provision file. Any other citation's label must start with a key that `citations/allowlist.md` lists with a URL, and the check reads nothing from that page. The check also fails when a quote is not word for word in the law database's text, a law is cited but missing from the file's `sources`, an Obligation sentence carries a figure that no quote under it contains (an amount, a percentage, a number of days, hours, months or years, or a count such as "100 or more"), or a Summary is empty, longer than 50 words, or holds a digit or a link. It cannot check what a link-only source says, that an Obligation sentence restates its provision well, or that a Summary is faithful to its Obligation sentence. That is why every item cites the provision, so you can read it yourself.

## Limits

- **Not legal advice.** Every reply opens with this line: `Information, not legal advice. Law text is as first enacted; known amendments are noted.` No lawyer has reviewed these files (`reviewed-by` is empty in every one), and a language model helped write them. The skill never says a product is compliant, legal or safe. A short checklist means no loaded item matched your traits, not that the product is fine.
- **Summaries leave detail out.** A checklist item's Summary is one sentence with no figures, and it leaves out detail such as conditions, exceptions, amounts and deadlines. Expand an item to read its full Obligation line. Some amounts and deadlines are only in the cited provision, so read that before you act.
- **Text as first enacted.** The law database holds each law as first enacted. Each item's Changes field names the amendments known to the file and cites them, but the skill does not merge them into the text. Where the law database holds an amending act that restates a section, the item cites that act's section.
- **Five laws are cited by link only.** For these the skill gives an official link and what the file says the law requires, not a quote:
  - RA 9150, which amends the Intellectual Property Code
  - RA 10951
  - Act No. 3815, the Revised Penal Code
  - Act No. 3883, the Business Name Law, and Act No. 4147, which amends it

  Three of the five (RA 9150, RA 10951 and Act No. 4147) were missing from the law database's record when the files were last checked. For Act No. 3815 and Act No. 3883, the law database has the text but this project's citation check does not read it, so they are linked too. RA 8293, RA 10963 (TRAIN, the Tax Reform for Acceleration and Inclusion Act) and RA 11765 were missing from the law database's record earlier. They were reported in [an upstream issue](https://github.com/lexifina/global-law/issues/36), with RA 7277, the Magna Carta for Disabled Persons, which no file cites. The law database added all four by 2026-12-04. The files now quote RA 8293, RA 10963 and RA 11765 from the law database, and RA 10372, which amends RA 8293. When the law database holds an act that a file cites by link, the check warns, and that file can switch to quotes. The warning covers only RA, Presidential Decree (PD), Executive Order (EO), Batas Pambansa (BP) and Commonwealth Act (CA) keys, so it never fires for an Act No. law such as Act No. 4147.
- **Implementing rules and circulars are linked, not quoted.** The law database holds statutes only, so IRRs, agency circulars and court decisions come as links. Each area covers selected provisions, not every implementing rule or agency circular.
- **National law only, six areas only.** City and provincial ordinances are not covered; local business permits and local taxes come from them. Other national law, such as employment, accessibility and telecom law, is not covered either.
- **English only.**
- **Keyless quoting limits.** Quoting uses the law database without a key: 10 calls a minute and 100 a day for each IP (Internet Protocol) address. The skill batches provisions, up to twenty to a call, to stay inside them. When a limit or an outage stops it, it stops calling, gives the Supreme Court E-Library and LawPhil links, and says quoting is unavailable.
- **Files age.** All six reference files were last checked on 2026-12-08. After 12 months the skill warns that their Changes notes may be out of date.

## Credits

- The Supreme Court E-Library, the official publisher most of the link-only citations point to, and LawPhil, whose amendment notes were read to find what changed a provision.

No LawPhil text is copied; this repo only links to it.

Third-party attribution for the law text the skill quotes is in [NOTICE](NOTICE).

## Contributing

To add or fix an obligation:

1. Clone the law database once, so the check can read it offline: `git clone --depth 1 https://github.com/lexifina/philippines-law ~/.cache/lexifina/philippines-law` (or set `LEXIFINA_DIR` to another folder).
2. Edit a file in `skills/ph-dev-law/references/`. Each obligation is a `###` heading followed by these bullets in this order: `- **Summary:**`, `- **Obligation:**`, `- **Applies when:**`, `- **Cite:**`, `- **Agency:**`, `- **Changes:**`, `- **See a lawyer when:**`, `- **In code:**`, `- **Steps:**`, `- **Read:**`. `- **Steps:**` is only for the items step 5 names; every other bullet is required. A quote goes after them: `> Quote — [label](law database file URL)`, then `> ` lines copied word for word from that law database file. Copy an existing obligation and change it. If you rename an obligation's `###` heading, rename it in `skills/compliance-runbook/situations.md` too: that file lists obligations by exact heading, and the unit tests fail until it matches.
3. Follow these rules. The citation check enforces the first three, the unit tests enforce the fourth, and the last three rely on review:
   - Name a law only inside a citation link whose label starts with the law's key, such as `[RA 10173 Sec. 16](...)`. A link to a law database provision file names that section in its label, and the section must match the file in the URL. A link to a whole act's folder, such as `[RA 10173](...)` in a Read field, names no section, and a Cite field may not use one. The check finds a bare RA, PD, EO, BP or CA number in its usual spellings, such as `Republic Act No. 10173` or `R.A. 10173`; it does not catch a bare Act No. number or a law named only by its title, so review must.
   - A figure may appear in the Obligation sentence only if a quote under it contains it: an amount, a percentage (`%` or "per cent"), a number of days, hours, months or years, or a count such as "100 or more" or "5 times".
   - List every law you cite in the file's `sources` front matter. A source the check cannot find in the law database gets a row in `citations/allowlist.md` with a URL: a law not in the law database, an implementing rule, circular or court decision, and any Act No. law, because the check resolves only RA, PD, EO, BP and CA keys in the law database (that is why Act No. 3815 and Act No. 3883 have rows although the law database holds them). The URL should be an official one: a Supreme Court E-Library page or the issuing agency's own site. The check fails a row with no URL; a reviewer checks the rest.
   - Every "Applies when" names at least one trait ID from the routing table in `SKILL.md`, in backticks. The checklist shows those IDs as the reason an item applies.
   - Restate what the provision says, no more.
   - Never copy text from lawphil.net. Its licence is non-commercial (Creative Commons Attribution-NonCommercial), so read it and link it.
   - Never write a sentence that says or implies a product is compliant, legal or safe.
4. Write the Summary once the Obligation line is final; it goes first, above the Obligation line. It is the one sentence the checklist shows in place of that line, so it must never read broader than that line. Keep the Summary, Applies when, Cite, Agency and See a lawyer when fields each on one line: the skills' searches read only that line, so the check (rule 8) fails a wrapped one. The check (rule 9) fails a Summary that is empty, longer than 50 words, or holds a digit or a link; a bare act number fails rule 6, as it does anywhere else. The check counts words by spaces, so a hyphenated compound counts as one word. That is fine for ordinary English or the statute's own terms (third-party, e-wallet), but a join made only to fit the limit is a review finding. Review checks the rest:
   - It is one sentence.
   - It holds no number written in words either ("seventy-two hours"); the check catches digits only. Multiplier and frequency words such as "doubled" or "annually" are fine.
   - It is never broader than the Obligation line. It may leave detail out, but it never widens a permission or narrows a duty.
   - A permission or exception says it is conditional: "only if…", "only in the cases the Act lists", "with conditions".
   - It names the same actor as the Obligation line: the controller, the platform, the seller.
   - A penalty keeps the Obligation line's cumulative or saving clause in words, such as "on top of other liability".
   - It is plain English a developer can act on, without "compliant", "legal" or "safe".
5. Write the `In code:` line on every obligation, and the `Steps:` line where it applies. Keep each on one line, as with the Summary: a search reads only the bullet's own line, so the check (rule 8) fails a wrapped one, and an obligation with no `In code:` line. `In code:` takes exactly one of three forms:
   - A description of the evidence a developer would find in code, such as "a consent step before the first write of personal information".
   - `none (outside code) — <why>` for a duty carried out with an agency or on paper. It needs a `Steps:` line.
   - `none (rule) — <why>` for an item that states a penalty, a remedy, a rule or a prohibition. It takes no `Steps:` line.

   The separator is a space, an em dash and a space. `Steps:` is numbered steps on one line, `1. … 2. …`, each with an official link, ending `(checked YYYY-MM-DD)`. An evidence item may also have a `Steps:` line when part of the duty sits outside code. The check enforces three rules. Rule 10 fails an `In code:` that is empty, or that starts with `none` but not with one of the two forms above and a reason. Rule 11 fails a `none (outside code)` item with no `Steps:` line, and a `none (rule)` item with one. Rule 12 fails a `Steps:` line with no link, with a link whose host does not end in `.gov.ph`, or that does not end with a real `(checked YYYY-MM-DD)` date.

   Write the `In code:` line so that `/compliance-suggest` reads it correctly. The skill never reads Applies when, so a condition that narrows who the duty applies to must open the line or the clause as `for …:`, `where …:` or `if …:`. A choice between alternatives is written as lead text ending in a colon, followed by `where` branches, one for each alternative. `Steps:` text is copied word for word into every developer's reply, so write it for the developer, with every fact taken from the linked page.
6. Run both checks before you open a pull request (Python 3.9 or later, standard library only):

   ```bash
   python3 -m unittest discover -s tests
   python3 scripts/check_citations.py
   ```

   GitHub Actions runs both on every pull request, and weekly while the repository is active: in a public repository, GitHub disables scheduled workflows when no repository activity has occurred in 60 days, and the weekly run stays off until someone selects Enable workflow on the workflow's page in the Actions tab.
7. If you change the routing in `SKILL.md`, the five routing scenarios in `tests/scenarios.md` must still route to exactly the areas listed in their Expected lines. `python3 tests/run_scenarios.py` runs eight scenarios through headless Claude Code, on your own Claude account: the five routing ones, two suggestion scenarios (S1, S2) that run both skills on the sample app in `tests/fixtures/sample-app/` and can take up to 20 minutes each, and one runbook scenario (R1) that runs `/compliance-runbook breach` with no code and checks that every entry of the index appears in order, with its `Applies when` line, its duty (the `Obligation` text) and its `Steps:` line copied word for word. Rerun them after you change `skills/compliance-suggest/SKILL.md`, or the `In code:` or `Steps:` line of an item an Expected line names. Rerun R1 after you change `skills/compliance-runbook/SKILL.md` or `situations.md`, or the `Applies when`, `Obligation` or `Steps:` line of an entry the breach situation lists. `python3 tests/run_scenarios.py --only suggestion` runs just S1 and S2, and `--only runbook` runs just R1. On Windows without symlink permission the runner copies the skill folders instead. When you run it from inside Claude Code or the Claude desktop app, add `--clean-env`: it drops every `CLAUDE*` and `ANTHROPIC*` variable, `ANTHROPIC_API_KEY` and `CLAUDE_CONFIG_DIR` included, so the run uses your default CLI login; make sure that login is fresh (run `claude`, then `/login`). Do not edit an Expected line to make a run pass.

**Lawyer review.** If you are a Philippine lawyer, you can review one file. Read it against the provisions it cites, then open a pull request that adds yourself to that file's `reviewed-by` list with your name and the date you reviewed it:

```yaml
reviewed-by:
  - Your Name (reviewed YYYY-MM-DD)
```

A review covers that file as of that commit. Later edits are not covered by it. Corrections to a file are pull requests too.

## Licence

MIT. See [LICENSE](LICENSE). It covers the files in this repository, and its no-warranty clause matters for a tool like this: the skill is provided as is. The law text the skill fetches comes from the law database under its own terms; see [NOTICE](NOTICE).
