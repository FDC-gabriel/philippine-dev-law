# Citation allowlist

Sources the reference files may cite by link only, because `scripts/check_citations.py` cannot resolve them in lexifina (an act lexifina does not hold, or a regulation, since lexifina holds statutes only). A citation label that starts with a Key below passes rule 1, and that Key must also be listed in the reference file's `sources`. Every row needs an official URL (a Supreme Court E-Library `showdocs` page or the issuing agency's own site); the checker fails a row without one (rule 3). When lexifina starts to hold an act, the checker warns (rule 7): cite it from lexifina and delete its row.

| Key | URL | Why not in lexifina |
|---|---|---|
| RA 7277 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/3140 | Not in lexifina's record; reported in lexifina/global-law#36 |
| RA 8293 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/4371 | Not in lexifina's record; reported in lexifina/global-law#36 |
| RA 10963 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/80559 | Not in lexifina's record; reported in lexifina/global-law#36 |
| RA 11765 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036 | Not in lexifina's record; reported in lexifina/global-law#36 |
| IC Memorandum Circular 2023-01 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96925 | IRR; lexifina holds statutes only |
| IC Memorandum Circular 2023-02 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96935 | IRR; lexifina holds statutes only |
| CDA Memorandum Circular 2023-14 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96961 | IRR; lexifina holds statutes only |
| RA 10173 IRR | https://privacy.gov.ph/implementing-rules-regulations-data-privacy-act-2012/ | IRR; lexifina holds statutes only |
| NPC Circular 16-03 | https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf | NPC issuance; lexifina holds statutes only |
| NPC Circular 2022-04 | https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf | NPC issuance; lexifina holds statutes only |
| NPC Circular 2023-04 | https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf | NPC issuance; lexifina holds statutes only |
| NPC Circular 2023-06 | https://privacy.gov.ph/wp-content/uploads/2024/03/NPC-Circular-Repeal-16-01-Signed.pdf | NPC issuance; lexifina holds statutes only |
| NPC Circular 2023-07 | https://privacy.gov.ph/wp-content/uploads/2024/01/NPC-Circular-No.-2023-07_Guidelines-on-Legitimate-Interest_13-December-2023.pdf | NPC issuance; lexifina holds statutes only |
| NPC Advisory 2024-01 | https://privacy.gov.ph/wp-content/uploads/2024/06/Published-NPC-Advisory-No.-2024-01-Contractual-Clauses-for-Cross-Border-Transfers_30May24.pdf | NPC issuance; lexifina holds statutes only |
| NPC Advisory 2024-03 | https://privacy.gov.ph/wp-content/uploads/2024/12/Advisory-2024.12.17-Guidelines-on-Child-Oriented-Transparency-w-SGD.pdf | NPC issuance; lexifina holds statutes only |
| pribado | https://github.com/reiinnprojects/pribado | Hand-off skill, not a law; rule 1 needs an allowlist key on every non-lexifina link label |
