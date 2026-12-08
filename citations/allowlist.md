# Citation allowlist

Sources the reference files may cite by link only, because `scripts/check_citations.py` cannot resolve them in the law database (an act it does not hold, or a regulation, since the law database holds statutes only). A citation label that starts with a Key below passes rule 1, and that Key must also be listed in the reference file's `sources`. Every row needs an official URL (a Supreme Court E-Library `showdocs` page or the issuing agency's own site); the checker fails a row without one (rule 3). When the law database starts to hold an act, the checker warns (rule 7): cite it from the law database and delete its row.

| Key | URL | Why linked, not quoted |
|---|---|---|
| RA 9150 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/7344 | Not in the law database's record; amends Secs. 112-114 and 116-120 of RA 8293 |
| IC Memorandum Circular 2023-01 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96925 | IRR; the law database holds statutes only |
| IC Memorandum Circular 2023-02 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96935 | IRR; the law database holds statutes only |
| CDA Memorandum Circular 2023-14 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96961 | IRR; the law database holds statutes only |
| RA 10173 IRR | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735 | IRR; the law database holds statutes only |
| RA 11967 IRR | https://www.dti.gov.ph/sdm_downloads/implementing-rules-regulations-of-the-internet-transactions-act-of-2023 | IRR; the law database holds statutes only |
| RA 8792 IRR | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/40847 | IRR; the law database holds statutes only |
| NPC Circular 16-03 | https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf | NPC issuance; the law database holds statutes only |
| NPC Circular 2022-04 | https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf | NPC issuance; the law database holds statutes only |
| Disini v. Secretary of Justice | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/56650 | Court decision (G.R. No. 203335); the law database holds statutes only |
| Revised Penal Code | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/28/20426 | Act No. 3815: the law database holds it under act/1932/3815, but the citation checker resolves only RA, PD, EO, BP and CA keys |
| Act No. 3883 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/28/19436 | Business Name Law: the law database holds it under act/1931/3883, but the citation checker resolves only RA, PD, EO, BP and CA keys |
| Act No. 4147 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/28/15363 | Amends Sec. 1 of Act No. 3883; not in the law database's record, and the citation checker resolves only RA, PD, EO, BP and CA keys |
| RA 10951 | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/78880 | Not in the law database's record |
| BSP MORPS | https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf | BSP Manual of Regulations for Payment Systems (implements RA 11127); the law database holds statutes only |
| BSP Circular 1160 | https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf | BSP IRR of RA 11765 (Regulations on Financial Consumer Protection); the law database holds statutes only |
