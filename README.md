# philippine-dev-law

An Agent Skill for developers. Tell it what your app does and it shows which Philippine national laws touch it, as a checklist where every line cites the provision it restates. It gives information, not legal advice, and it never says a product is compliant, legal or safe.

## What it is

An Agent Skill is a folder of instructions and reference files that a coding agent reads. This one takes a description of your product, or a look at your repo's manifest files, and works out what the product does: accounts, location, photos, user posts, payments, income, third-party code. It then loads the reference files for the areas that matter and shows a checklist. Each item says what the law requires, when it applies, which provision it restates, which agency enforces it, which amendments are known, and when to see a lawyer.

Ask for the exact wording of any provision and the skill fetches it from [lexifina](https://github.com/lexifina/philippines-law), a public record of Philippine law, and shows it word for word.

It covers six areas of Philippine national law, and within each area selected provisions only:

| Area | Main laws |
|---|---|
| `personal-data` | Data Privacy Act, Republic Act (RA) 10173; its Implementing Rules and Regulations (IRR); circulars of the National Privacy Commission (NPC) |
| `user-content` | Cybercrime Prevention Act (RA 10175), Safe Spaces Act (RA 11313), Anti-Photo and Video Voyeurism Act (RA 9995), RA 11930 on online sexual abuse and exploitation of children, and the Supreme Court's *Disini* ruling on the cybercrime law |
| `online-selling` | Internet Transactions Act (RA 11967), Consumer Act (RA 7394), Electronic Commerce Act (RA 8792) |
| `payments` | National Payment Systems Act (RA 11127), Anti-Financial Account Scamming Act (RA 12010), Financial Products and Services Consumer Protection Act (RA 11765) |
| `business-tax` | Registration, invoicing and record-keeping duties only, under the Barangay Micro Business Enterprises Act (RA 9178), Revised Corporation Code (RA 11232), Ease of Paying Taxes Act (RA 11976), RA 12023 on value-added tax on digital services, and the Tax Code as first enacted (RA 8424). No tax rates, thresholds or computation. |
| `ip-licences` | Intellectual Property Code (RA 8293): copyright, trademarks, and keeping the licence and attribution notices of the code, fonts and assets you ship |

The files are in [`skills/philippine-dev-law/references/`](skills/philippine-dev-law/references/).

## Who it is for

Solo developers and small teams building an app, game, website or API for users in the Philippines, who want to know which laws to read before they go to a lawyer. It is not a substitute for a lawyer, and it does not check your product. It was tested with Claude Code only.

## Install

```bash
npx skills add FDC-gabriel/philippine-dev-law
```

Or copy it by hand: copy the folder `skills/philippine-dev-law/` into your project's `.claude/skills/` (this project only) or into `~/.claude/skills/` (all your projects).

Then ask your agent, for example: "Which Philippine laws apply to my app? Here is what it does: ..." or point it at your repo.

## Example session

This is a real run, shortened on purpose. On 2026-12-02 the project's scenario runner (`tests/run_scenarios.py`) sent scenario 1 of [`tests/scenarios.md`](tests/scenarios.md), "Free hazard-report map app", to Claude Sonnet in headless Claude Code with the skill installed. The prompt told the model to treat every trait as confirmed, to ask no questions and not to write the checklist, so the reply below is the routing step only. In normal use the skill shows you the traits it inferred, asks you to confirm or correct them, and then writes the checklist.

Terms in the example: Republic Act (RA), software development kit (SDK), National Privacy Commission (NPC), Implementing Rules and Regulations (IRR).

The prompt the run sent:

```text
Use the philippine-dev-law skill. The product: Free hazard-report map app: accounts, location, photos of incidents, user posts and comments, push alerts, a map SDK and open-source libraries, no ads or other income. Open to the general public, including users under 18. Treat every trait in this description as confirmed by the developer and do not ask questions. Do not write the checklist. End your reply with exactly one line: AREAS: followed by the reference file names you would load, without .md, comma-separated.
```

The reply, copied word for word:

```text
Information, not legal advice. Law text from lexifina is as first enacted; known amendments are noted.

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

One checklist item looks like this. It is copied as stored from the first item in [`skills/philippine-dev-law/references/personal-data.md`](skills/philippine-dev-law/references/personal-data.md), the file the reply above routes to for `personal-info`. In that file two `> Quote` blocks follow it; they are left out here.

```markdown
### Meet a lawful-processing condition before processing personal information

- **Obligation:** Personal information may be processed only if not otherwise prohibited by law and when at least one of these conditions exists: the data subject has given consent; the processing is necessary and related to the fulfillment of a contract with the data subject, or to taking steps at the data subject's request before entering into a contract; it is necessary for compliance with a legal obligation to which the controller is subject; it is necessary to protect vitally important interests of the data subject, including life and health; it is necessary to respond to a national emergency, to comply with the requirements of public order and safety, or to fulfill functions of public authority, which necessarily includes processing personal data to fulfill its mandate; or it is necessary for the legitimate interests pursued by the controller or by a third party or parties to whom the data is disclosed, except where those interests are overridden by fundamental rights and freedoms of the data subject which require protection under the Philippine Constitution; where consent is relied on, it is a freely given, specific, informed indication of will, evidenced by written, electronic or recorded means, and an agent specifically authorized by the data subject may give it on their behalf.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-12.md), [RA 10173 Sec. 3(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-01). The NPC's guidelines on consent and on legitimate interest are listed under Read. Implementing rules: [RA 10173 IRR Sec. 21](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you start processing personal information for a new purpose; before you rely on legitimate interests as the condition; when a user or the NPC disputes the condition you rely on.
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Guidelines on Consent (NPC Circular 2023-04)](https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf) · [Guidelines on Legitimate Interest (NPC Circular 2023-07)](https://privacy.gov.ph/wp-content/uploads/2024/01/NPC-Circular-No.-2023-07_Guidelines-on-Legitimate-Interest_13-December-2023.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)
```

In an answer the skill lays an item out as a checkbox with these fields, without the Read links and the `> Quote` blocks, and shows the provision's wording from lexifina when you ask for it.

## How it works

1. **Intake.** From your description, or from manifest-level files only in your repo (`package.json`, `app.json` or `app.config.*`, `AndroidManifest.xml`, `Info.plist`, `Podfile`, `pubspec.yaml`, `requirements.txt`). It never reads source code. It shows the traits it inferred, each with the file that suggested it, and asks you to confirm or correct them. If the description does not settle them, it asks three questions: does it earn money in any way, does it collect any data about users (analytics and crash reports included), and could users be under 18?
2. **Routing.** Nine traits map to the six files; one trait can load several files. When a trait is uncertain, the skill includes its area and marks the trait "(uncertain)": no lawyer reviews the files, so hiding an area that may apply costs more than a few lines you can skip. `ip-licences` loads for almost every app, because almost every app ships third-party code.
3. **Checklist.** The first line is the disclaimer. Then one section per loaded file. Each item copies the file's fields as written: the obligation, when it applies, the citation links, the agency, the known changes and when to see a lawyer. A file whose `last-checked` date is more than 12 months old gets a warning at the top. The answer ends with a `Not checked:` line that names what it left out.
4. **Quotes from lexifina, on request.** One provision is one `GET` to lexifina's keyless web API; several provisions go in one `POST`; if you have added lexifina's Model Context Protocol (MCP) server, the skill uses that instead. It shows the text word for word with lexifina's own caveats, then the file's note on later amendments. It sends lexifina only citation paths, never your code, files or product description.
5. **Hand-offs.** It suggests [pribado](https://github.com/reiinnprojects/pribado) for a privacy gap review, a Privacy Impact Assessment or a privacy notice, and [openaccountants](https://github.com/openaccountants/openaccountants) for tax rates, filing and computation. It never requires either.

`scripts/check_citations.py` checks every citation. A lexifina link must resolve to the provision its label names. Any other link must start with a key that `citations/allowlist.md` lists with a URL, and the check reads nothing from that page. The check also fails when a quote is not word for word in lexifina's text, a law is cited but missing from the file's `sources`, or an Obligation sentence carries a figure (an amount, a percentage, a number of days) that no quote under it contains. It cannot check what a link-only source says, or that an Obligation sentence summarises its provision well. That is why every item cites the provision, so you can read it yourself.

## Limits

- **Not legal advice.** Every answer opens with this line: `Information, not legal advice. Law text from lexifina is as first enacted; known amendments are noted.` No lawyer has reviewed these files (`reviewed-by` is empty in every one), and a language model helped write them. The skill never says a product is compliant, legal or safe. A short checklist means no loaded item matched your traits, not that the product is fine.
- **Text as first enacted.** lexifina holds each law as first enacted. Each item's Changes field names the amendments known to the file and cites them, but the skill does not merge them into the text. Where lexifina holds an amending act that restates a section, the item cites that act's section.
- **Nine laws are cited by link only.** For these the skill gives an official link and what the file says the law requires, not a quote:
  - RA 8293, the Intellectual Property Code, and RA 9150 and RA 10372, which amend it
  - RA 10951
  - RA 10963, the Tax Reform for Acceleration and Inclusion (TRAIN) Act
  - RA 11765, the Financial Products and Services Consumer Protection Act
  - Act No. 3815, the Revised Penal Code
  - Act No. 3883, the Business Name Law, and Act No. 4147, which amends it

  Seven of the nine are missing from lexifina's record. Three of those (RA 8293, RA 10963 and RA 11765) are reported upstream in [lexifina/global-law#36](https://github.com/lexifina/global-law/issues/36), which also reports RA 7277, the Magna Carta for Disabled Persons; no file cites RA 7277 yet. For Act No. 3815 and Act No. 3883, lexifina has the text but this project's citation check does not read it, so they are linked too. If lexifina later holds one of the missing laws, the check warns, and that file can switch to quotes.
- **Implementing rules and circulars are linked, not quoted.** lexifina holds statutes only, so IRRs, agency circulars and court decisions come as links. Each area covers selected provisions, not every implementing rule or agency circular.
- **National law only, six areas only.** City and provincial ordinances are not covered; local business permits and local taxes come from them. Other national law, such as employment, accessibility and telecom law, is not covered either.
- **English only.**
- **lexifina's keyless limits.** Quoting uses lexifina without a key: 10 calls a minute and 100 a day for each IP (Internet Protocol) address. The skill batches provisions, up to twenty to a call, to stay inside them. When a limit or an outage stops it, it stops calling, gives the Supreme Court E-Library and LawPhil links, and says quoting is unavailable.
- **Files age.** The reference files were last checked on 2026-12-01. After 12 months the skill warns that their Changes notes may be out of date.

## Credits

- [lexifina](https://github.com/lexifina/philippines-law): Philippine law as a git history with one file per provision, and the free keyless API that serves it. Every quote the skill shows comes from it. The law text is public domain, and lexifina dedicates its own arrangement and tools to the public domain under CC0 (Creative Commons Zero); see its LICENSE.
- [pribado](https://github.com/reiinnprojects/pribado): a privacy skill for RA 10173. This skill hands off to it for privacy gap reviews and notices.
- [openaccountants](https://github.com/openaccountants/openaccountants): Philippine VAT and income-tax skills. This skill hands off to them for rates, filing and computation.
- The Supreme Court E-Library, the official publisher the link-only citations point to, and LawPhil, whose amendment notes were read to find what changed a provision.

Nothing is copied from pribado or openaccountants, and no LawPhil text is copied; this repo links to all three.

## Contributing

To add or fix an obligation:

1. Clone lexifina once, so the check can read it offline: `git clone --depth 1 https://github.com/lexifina/philippines-law ~/.cache/lexifina/philippines-law` (or set `LEXIFINA_DIR` to another folder).
2. Edit a file in `skills/philippine-dev-law/references/`. Each obligation is a `###` heading followed by these bullets in this order: `- **Obligation:**`, `- **Applies when:**`, `- **Cite:**`, `- **Agency:**`, `- **Changes:**`, `- **See a lawyer when:**`, `- **Read:**`. A quote goes after them: `> Quote — [label](lexifina file URL)`, then `> ` lines copied word for word from that lexifina file. Copy an existing obligation and change it.
3. Follow these rules. The citation check enforces the first three, the unit tests enforce the fourth, and the last three rely on review:
   - Name a law only inside a citation link whose label starts with the law's key and section, such as `[RA 10173 Sec. 16](...)`. The section in the label must match the file in the URL.
   - A figure (an amount, a percentage, a number of days) may appear in the Obligation sentence only if a quote under it contains it.
   - List every law you cite in the file's `sources` front matter. A law lexifina does not hold gets a row in `citations/allowlist.md` with a URL, which should be an official one: a Supreme Court E-Library page or the issuing agency's own site. The check fails a row with no URL; a reviewer checks the rest.
   - "Applies when" uses the trait IDs from the routing table in `SKILL.md`.
   - Restate what the provision says, no more.
   - Never copy text from lawphil.net. Its licence is non-commercial (Creative Commons Attribution-NonCommercial), so read it and link it.
   - Never write a sentence that says or implies a product is compliant, legal or safe.
4. Run both checks before you open a pull request (Python 3.9 or later, standard library only):

   ```bash
   python3 -m unittest discover -s tests
   python3 scripts/check_citations.py
   ```

   GitHub Actions runs both on every pull request and every week.
5. If you change the routing in `SKILL.md`, the five scenarios in `tests/scenarios.md` must still route to exactly the areas listed in their Expected lines. `python3 tests/run_scenarios.py` runs them through headless Claude Code and uses your own Claude account. Do not edit an Expected line to make a run pass.

**Lawyer review.** If you are a Philippine lawyer, you can review one file. Read it against the provisions it cites, then open a pull request that adds yourself to that file's `reviewed-by` list with your name and the date you reviewed it:

```yaml
reviewed-by:
  - Your Name (reviewed YYYY-MM-DD)
```

A review covers that file as of that commit. Later edits are not covered by it. Corrections to a file are pull requests too.

## Licence

MIT. See [LICENSE](LICENSE). It covers the files in this repository, and its no-warranty clause matters for a tool like this: the skill is provided as is. The law text the skill fetches comes from lexifina under lexifina's own terms.
