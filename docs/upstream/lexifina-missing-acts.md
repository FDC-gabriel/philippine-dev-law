<!--
Draft issue for lexifina. NOT posted. Post only with the owner's explicit yes.

Where: https://github.com/lexifina/global-law/issues/new/choose → "Missing jurisdiction or law"
(YAML issue form, adds the `coverage` label). Paste each section below into the matching field.
Why global-law and not philippines-law: CONTRIBUTING.md routes "Ask for a jurisdiction that is missing"
here and says "If you are not sure, open an issue here"; the form's own description covers "a ... body
of law that is not here, or is thin". philippines-law has no issue forms of its own.

Before posting (CONTRIBUTING.md, "AI-assisted work is welcome ... you have checked every line and
source yourself, and you say that a model helped"):
  [x] Find the E-Library pages (owner found them via E-Library search, 2026-12-01).
  [ ] Open each link in the table yourself and confirm it is the act named.
      (Claude confirmed on 2026-12-01 that all four return HTTP 200 and open on the right act number and date.)
  [ ] Re-run the check in "Anything else" if more than a few days have passed.
  [ ] Delete this comment block.
-->

**Title:** Philippines: four Republic Acts missing from philippines/national/acts (RA 7277, 8293, 10963, 11765)

---

**Jurisdiction**

Philippines, national acts (`philippines/national/acts`): four Republic Acts are not in the record.

---

**Official publisher**

Supreme Court E-Library, https://elibrary.judiciary.gov.ph (the corpus's own source for the neighbouring acts).

| Act | Title | E-Library page |
|---|---|---|
| RA 7277 | Magna Carta for Disabled Persons (March 24, 1992) | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/3140 |
| RA 8293 | Intellectual Property Code of the Philippines (June 6, 1997) | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/4371 |
| RA 10963 | Tax Reform for Acceleration and Inclusion (TRAIN) Act (December 19, 2017) | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/80559 |
| RA 11765 | Financial Products and Services Consumer Protection Act (May 6, 2022) | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036 |

---

**Anything else**

Checked on 2026-12-01 against tree `48f6b38d4cb4`:

- None of the four has a row in `data/laws.csv` (`ra-7277`, `ra-8293`, `ra-10963`, `ra-11765`).
- Acts that amend two of them are in the record: RA 9502 amends RA 8293, and RA 10070 amends RA 7277.
- `find_provision` with `query=Intellectual Property Code` and `jurisdiction=philippines` returns 9 results, none of them RA 8293.
- All four E-Library pages above answer scripts with HTTP 200, in the same `showdocs/2/` collection the record already cites for their neighbours (e.g. RA 7276 at `showdocs/2/3139`, RA 7278 at `showdocs/2/3141`). The gap looks like ingestion rather than access.

Context: we cite the record from an open-source guide that tells developers which Philippine laws apply to their software. These four come up for intellectual property, accessibility, tax and financial consumer protection.

A model helped find the gaps and draft this issue. I checked the official pages and the record myself.
