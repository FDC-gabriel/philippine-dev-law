---
area: payments
last-checked: 2026-12-08
reviewed-by: []
sources:
  - RA 11127
  - RA 12010
  - RA 11765
  - RA 11930
  - RA 10173
  - RA 10175
  - RA 7653
  - RA 9160
  - RA 1405
  - RA 6426
  - RA 8367
  - BSP MORPS
  - BSP Circular 1160
  - IC Memorandum Circular 2023-01
  - IC Memorandum Circular 2023-02
  - CDA Memorandum Circular 2023-14
---

# Payments

What [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127), the National Payment Systems Act, [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010), the Anti-Financial Account Scamming Act (AFASA), and [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765), the Financial Products and Services Consumer Protection Act, require of a product that moves money: registration with and oversight by the Bangko Sentral ng Pilipinas (BSP), the duties and offenses under the anti-scamming act, and the consumer duties of financial service providers, with the financial regulator that enforces each (the BSP, the Securities and Exchange Commission (SEC), the Insurance Commission (IC) or the Cooperative Development Authority (CDA)) and the implementing rules and regulations (IRR) that each regulator issues. It loads for the trait `moves-money`; the text of [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127), [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) and [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) is quoted as first enacted; no amending act was found in the law database's record (checked 2026-12-07) or on LawPhil's page for [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127) or [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) (checked 2026-12-01), and none in the law database's record for [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) (checked 2026-12-07). The last obligation restates a duty of payment system providers from [RA 11930 Sec. 9(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md), which a product that loads only this file would not otherwise see.

### Operators and participants of payment systems: operators register with the BSP, and participants submit the reports the BSP requires and are subject to the Monetary Board's directives

- **Summary:** Payment system operators, including anyone clearing or settling payments or maintaining a payment platform, must register with the BSP, later starters as the Monetary Board prescribes; participants other than end-users must submit BSP-required reports and follow Monetary Board directives it finds necessary for safety, efficiency, reliability or the public interest.
- **Obligation:** All operators of payment systems as defined in the Act must register with the Bangko Sentral ng Pilipinas (BSP), and operators that commence business or operations after the Act took effect must register in such manner and within such reasonable period as the Monetary Board prescribes; an operator is any person who provides clearing or settlement services in a payment system, or defines, prescribes, designs, controls or maintains the operational framework for the system, a payment system is the set of payment instruments, processes, procedures and participants that ensures the circulation of money or movement of funds, and under the BSP's rules a person that must register is one that maintains the platform that enables payments or fund transfers, whether the source and destination accounts are maintained with the same or different institutions, operates the system or network that enables payments or fund transfers to be made through the use of a payment instrument, provides a system that processes payments on behalf of any person or the government, or performs such other activities similar to these as the Monetary Board may determine; and the BSP may require participants of payment systems, meaning the operator, issuer, service provider or any person involved in the payment system other than the end-user, to submit reports on their operations and provide information for statistical policy development, supervisory and regulatory purposes, and the Monetary Board may issue directives and orders to any participant whenever it determines this necessary to ensure the safety, efficiency or reliability of a payment system or in the interest of the public.
- **Applies when:** `moves-money`: the product maintains a platform that enables payments or fund transfers, operates a system or network that enables them through a payment instrument, or processes payments on behalf of any person or the government (the functions in [BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf), whose [BSP MORPS Appendix 502-1](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) gives as an example owning or operating a computer application system that enables payments or fund transfers), provides clearing or settlement services in a payment system, or takes part in one as an operator, issuer, service provider or other participant.
- **Cite:** [RA 11127 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-010.md), [RA 11127 Sec. 4(l)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md), [RA 11127 Sec. 4(p)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md), [RA 11127 Sec. 4(m)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md), [RA 11127 Sec. 6(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), [RA 11127 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), [BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)
- **Agency:** BSP; the Monetary Board
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 11127 Sec. 21](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-021.md) has the BSP promulgate them, and the BSP's rules on who must register, how and when are in [BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) of its Manual of Regulations for Payment Systems; read the current text there.
- **See a lawyer when:** before you decide whether your product is an operator of a payment system; before you start operating or offering a payment system; when the BSP asks about your registration or tells you to register; when the BSP or the Monetary Board orders you to submit a report or follow a directive.
- **In code:** none (outside code) — operators register with the Bangko Sentral ng Pilipinas (BSP) and participants submit the reports the BSP requires, not in the app's code
- **Steps:** 1. Check whether you are an operator of a payment system: the Manual of Regulations for Payment Systems (MORPS) of the Bangko Sentral ng Pilipinas (BSP) covers a person that maintains the platform that enables payments or fund transfers, operates the system or network that enables them through a payment instrument, or provides a system that processes payments on behalf of any person or the government, and points to its Appendix 502-1 for examples ([BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 2. Apply with the BSP's Application for Registration (OPS Form 1, Appendix 502-2), signed by the president, chief executive officer or a senior officer holding an equivalent position, together with the business plan and a copy of the business registration or permit ([BSP MORPS Secs. 502.3 and 502.5](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)); the BSP's registration site says online registration is not available at this time, and tells applicants to email the completed Form 1 with the requested documents to ops-registration@bsp.gov.ph, and banks and e-money wallet issuers that operate payment systems to send their notification to psod-notification@bsp.gov.ph ([BSP registration site notice](https://ops.bsp.gov.ph)). 3. Register within one month from the start of operations, except where registration is required before operations begin (where a regulator or government agency requires BSP action first, or where you offer remittance services or similar money service business activities); the BSP may ask for more documents, and when it issues the Certificate of Registration you pay a fee of ₱20,000, or ₱1,000 for a replacement certificate ([BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 4. A bank or an electronic money issuer registers by notification instead: it describes its existing business as an operator, its business model and its target markets, signed by the president, chief executive officer or a senior officer of equivalent position, within one month from the start of its operations as an operator, and the memorandum exempts it from the registration fee ([BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf); [BSP Memorandum M-2019-023](https://www.bsp.gov.ph/Regulations/Issuances/2019/m023.pdf)). 5. After registering, a registered operator other than a bank or an electronic money issuer gives the BSP notice within five business days of: the start of operations (where it had to register first), a change of ownership or control that gives any person at least 20% of the voting shares or the ability to elect or be elected as a director, the suspension or revocation of a permit, licence or other authority issued by another government agency (with bi-weekly status updates after that), a change in the key officers or representatives authorized to communicate with the BSP, and a change of registered or business name ([BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 6. Submit the reports the BSP requires: the MORPS says the BSP requires participants of payment systems to submit periodic and ad hoc reports, and that the report categories, signatories, frequencies, deadlines and manner of submission for operators are set in a separate BSP issuance ([BSP MORPS Secs. 101.6 and 103.7](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). (checked 2026-12-08)
- **Read:** [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html) · the BSP's registration rules and their examples of registrable activities: [BSP MORPS Sec. 502](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf), [BSP MORPS Appendix 502-1](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) · the definitions of issuer and service provider: [RA 11127 Sec. 4(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md), [RA 11127 Sec. 4(r)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md) · the BSP's oversight and what follows from operating without its authority or registration: [RA 11127 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-005.md), [RA 11127 Sec. 6(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), [RA 11127 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)

> Quote — [RA 11127 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-010.md)
> SEC. 10. Registration of Payment. System Operators. -Within six (6) months from the effectivity of
> this Act, all operators of payment systems as defined under Section 4 of this Act shall register
> with the Bangko Sentral. Operators of payment systems, which shall commence business or operations
> subsequent to the effectivity of this Act, shall register with the Bangko Sentral in such manner and
> within such reasonable period as may be prescribed by the Monetary Board.

> Quote — [RA 11127 Sec. 4(l)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md)
> (l) Operator - any person who provides clearing or settlement services in a payment system, or
> defines. prescribes, designs, controls or maintains the operational framework for the system;

> Quote — [RA 11127 Sec. 4(p)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md)
> (p) Payment system - the set of payment instruments, processes, procedures and participants that
> ensures the circulation of money or movement of funds:

> Quote — [RA 11127 Sec. 4(m)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md)
> (m) Participant — the operator, issuer, service provider, or any person involved in the payment
> system other than the end-user;

> Quote — [RA 11127 Sec. 6(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md)
> (e) Issue, through the Monetary Board, directives and orders to any participant of a payment system
> whenever the Monetary Board has determined that it is necessary to ensure the safety, efficiency or
> reliability of a payment system or it is in the interest of the public to do so.

> Quote — [RA 11127 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md)
> (f) Require participants of payment systems to submit reports on their operations and provide
> information for statistical policy development, supervisory and regulatory purposes.

### Designated payment systems: the BSP's designation, the operator's prior authority and the operator's responsibility

- **Summary:** For a payment system the BSP designates for actual or potential systemic risk or public interest, participants must comply with the Act within a reasonable period, and operators need prior BSP authority and are primarily responsible for its safety, efficiency, reliability, with selection, monitoring and self-regulation processes under BSP review.
- **Obligation:** The Bangko Sentral ng Pilipinas (BSP) may designate a payment system if it determines that the system poses or has the potential to pose a systemic risk or that designation is necessary to protect the public interest; its determination is conclusive and the designation is effective until revoked; on designating a system, the BSP requires the participants, meaning the operator, issuer, service provider or any person involved in the payment system other than the end-user, to comply, within a reasonable period, with the Act and its implementing rules and regulations, giving due consideration to the orderly transition of the system's operations; no person or entity may act as an operator of a designated payment system without the BSP's prior authority, and the Monetary Board decides whether one is doing so and may, through the appropriate department of the BSP, examine, inspect or investigate the books and records of that person or entity; and the operator of a designated payment system is primarily responsible for the maintenance and operation of a safe, efficient and reliable payment system in accordance with rules and regulations, including a process, subject to BSP review, for selection, monitoring and self-regulation.
- **Applies when:** `moves-money`: the product operates, or takes part in, a payment system that the BSP has designated.
- **Cite:** [RA 11127 Sec. 4(m)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md), [RA 11127 Sec. 6(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), [RA 11127 Sec. 6(b)(2)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), [RA 11127 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-014.md)
- **Agency:** BSP; the Monetary Board
- **Changes:** none known (checked 2026-12-07). The BSP's rules for payment systems are compiled in its Manual of Regulations for Payment Systems, [BSP MORPS](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf); this file does not restate them.
- **See a lawyer when:** when the BSP designates a payment system you operate or take part in; before you act as the operator of a designated payment system.
- **In code:** for the operator of a payment system the Bangko Sentral ng Pilipinas (BSP) has designated: controls that keep the system safe, efficient and reliable, such as monitoring and alerts on payment processing, security controls on the system, and backups with a tested recovery or contingency routine so that processing commitments complete on time (the BSP's Manual of Regulations for Payment Systems asks the operator for a high degree of security and operational reliability and for contingency arrangements to ensure timely completion of processing commitments), and a process for selecting and monitoring participants and for self-regulating the system, documented where the BSP can review it
- **Steps:** 1. Find out whether the Bangko Sentral ng Pilipinas (BSP) has designated the payment system you operate or take part in: its Manual of Regulations for Payment Systems (MORPS) says the BSP reviews the system's profile and, once it approves a designation, notifies the participants, with a transitory provision for meeting the requirements where applicable, and informs the public ([BSP MORPS Sec. 101.8](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 2. If you operate a designated payment system, the MORPS sets as minimum requirements that the operator is a registered operator of a payment system under its Section 502 and secures prior authority from the BSP to be an operator of a designated payment system (an operator of a system that is later designated secures that authority too), secures a certificate of authority from the Monetary Board before registering its articles of incorporation and by-laws, or obtaining a license to do business in the Philippines, with the Securities and Exchange Commission, and is a stock corporation, licensed to do business in the Philippines if it is a foreign entity ([BSP MORPS Sec. 101.10](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 3. Obtain the Monetary Board's prior approval for any change in ownership or control, directly or indirectly, of more than ten percent (10%) of the voting stock of the operator, and the BSP's approval before a significant modification of its business model ([BSP MORPS Sec. 101.10](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). (checked 2026-12-08)
- **Read:** [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html) · the rest of the Act on designated payment systems, which this file does not restate: what the BSP considers in granting the authority in [RA 11127 Sec. 6(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), the accreditation of payment system management bodies in [RA 11127 Sec. 6(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), the Monetary Board's rules in [RA 11127 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), the annual fee in [RA 11127 Sec. 6(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md), the organization of operators of designated payment systems in [RA 11127 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-011.md), the certificate of authority needed to register their articles of incorporation and by-laws in [RA 11127 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-012.md), and acquisition of substantial shareholdings in [RA 11127 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-013.md)

> Quote — [RA 11127 Sec. 4(m)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-004.md)
> (m) Participant — the operator, issuer, service provider, or any person involved in the payment
> system other than the end-user;

> Quote — [RA 11127 Sec. 6(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md)
> (a) Designate a payment system if it determines the payment system as posing or having the potential
> to pose a systemic risk or the designation is necessary to protect the public interest. (1) Any such
> determination by the Bangko Sentral shall be conclusive. The designation of a payment system by the
> Bangko Sentral shall be effective until revoked. The Bangko Sentral may revoke such designation if
> it finds that the designated payment system no longer poses any systemic risk or it is no longer in
> the public interest that the system be designated. (2) Should the Bangko Sentral designate a payment
> system, it shall require the participants of the designated payment system to comply, within a
> reasonable period, with the provisions of this Act. and its implementing rules and regulations. The
> Bangko Sentral shall give due consideration to the orderly transition of the operations of the newly
> designated payment system to ensure that it operates in a safe, efficient and reliable manner.

> Quote — [RA 11127 Sec. 6(b)(2)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-006.md)
> (2) No person or entity shall be allowed to act as an operator of a designated payment system
> without prior authority from the Bangko Sentral. The determination of whether a person or entity is
> acting as an operator of a designated payment system without Bangko Sentral authority shall be made
> by the Monetary Board. To resolve such issue, the Monetary Board may. through the appropriate
> department of the Bangko Sentral, examine, inspect or investigate the books and records of such
> person or entity.

> Quote — [RA 11127 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-014.md)
> SEC. 14. Responsibilities of the Operator of the Designated Payment System. - The operator of the
> designated payment system shall be primarily responsible for the maintenance and operation of a
> safe, efficient, and reliable payment system in accordance with rules and regulations. This includes
> the development of a process, which shall be subject to Bangko Sentral review, for the selection,
> monitoring and self-regulation.

### Settlement finality, written notice of a participant's or an operator's insolvency, and netting

- **Summary:** Payment system settlement under agreed procedures is final and irrevocable, but funds proven not owed become the payee's debt; on stay or insolvency orders, participants must notify the operator, and operators their participants and the BSP, in writing that day; the operator must immediately stop pending orders involving that participant.
- **Obligation:** Notwithstanding the provisions of existing laws to the contrary, settlement effected in accordance with the agreed procedures of a payment system is final and irrevocable and not subject to reversal for any reason whatsoever, but if it is shown and established that the funds so paid and transferred were not legally due, the settlement remains and the amount becomes a new monetary obligation owed by the payee to the person who caused the payment; a participant of a payment system must notify the operator in writing, on the day it receives the order or resolution of the court or quasi-judicial agency, upon the issuance of a stay order or the declaration of its insolvency, bankruptcy, rehabilitation or placement under receivership or liquidation, and on receiving that notice the operator must immediately stop the processing of any pending payment order involving that participant; the operator must likewise notify in writing its participants and the Bangko Sentral ng Pilipinas (BSP), on the day it receives the order or resolution, upon the issuance of a stay order or the declaration of its own insolvency, bankruptcy, rehabilitation or placement under liquidation; and, notwithstanding contrary existing laws, when the operator receives the participant's notice it may net all payment orders received before the notice in accordance with the agreed procedures of the payment system, and the insolvency, bankruptcy, rehabilitation, receivership or liquidation proceedings recognize that netting as valid.
- **Applies when:** `moves-money`: the product settles payments in a payment system, or takes part in one as an operator or other participant.
- **Cite:** [RA 11127 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-015.md), [RA 11127 Sec. 16 (both paragraphs)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-016.md), [RA 11127 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-018.md)
- **Agency:** BSP, which oversees payment systems ([RA 11127 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-005.md))
- **Changes:** none known (checked 2026-12-07).
- **See a lawyer when:** before you design refunds, chargebacks or reversals of a transfer that has settled; before you demand repayment of funds paid in error; when a stay order or an insolvency, bankruptcy, rehabilitation, receivership or liquidation order is issued against you or a participant you deal with; before you pause or resume payment orders because of such a notice.
- **In code:** for an operator of a payment system that settles payments between participants: a settled payment recorded as final, with no feature that reverses it (a payment later shown not to be legally due is recorded as a new amount the payee owes to the person who caused the payment, not as a reversal); a status on each participant that, once the operator records a notice of a stay order or of the participant's insolvency, bankruptcy, rehabilitation, receivership or liquidation, immediately stops the processing of every pending payment order involving that participant; and, where the operator nets, netting that covers only the payment orders received before that notice
- **Steps:** 1. A participant gives the operator written notice, on the day it receives the order or resolution of the court or quasi-judicial agency, of a stay order or of its insolvency, bankruptcy, rehabilitation or placement under receivership or liquidation; on receiving the notice the operator immediately stops processing any pending payment order involving that participant (Section 16 of the National Payment Systems Act on the [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396)). 2. The operator gives its participants and the Bangko Sentral ng Pilipinas (BSP) written notice, on the day it receives the order or resolution, of a stay order or of its own insolvency, bankruptcy, rehabilitation or placement under liquidation; the Act names no form or channel for these notices beyond that they are in writing (Section 16, [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396)). 3. When the operator receives a participant's notice it may net all the payment orders received before the notice, in line with the payment system's agreed procedures, and the insolvency, bankruptcy, rehabilitation, receivership or liquidation proceedings recognize that netting as valid (Section 18, [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396)). (checked 2026-12-08)
- **Read:** [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html) · the BSP's oversight of payment systems: [RA 11127 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-005.md)

> Quote — [RA 11127 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-015.md)
> SEC. 15. Finality of Settlement. - Notwithstanding the provisions of existing laws to the contrary,
> settlement effected in accordance with the agreed procedures of a payment system shall be final and
> irrevocable and shall not be subject to reversal for any reason whatsoever: Provided, That, if it is
> shown and established that any such fund so paid and transferred was not legally due, the settlement
> shall remain and such amount shall constitute a new monetary obligation owed by the payee to the
> person who caused the payment.

> Quote — [RA 11127 Sec. 16 (both paragraphs)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-016.md)
> SEC. 16. Notification, in Case of Insolvency of Participant in a Payment System. - The participant
> of a payment system shall notify in writing the operator of such payment system upon the issuance of
> a stay order or the declaration of insolvency, bankruptcy, rehabilitation or placement under
> receivership or liquidation of the participant on the day of the receipt of the order or resolution
> issued by the court or quasi-judicial agency. Upon receipt by the operator of such notice, the
> operator shall immediately stop the processing of any pending payment order involving said
> participant. The operator of a payment system shall notify in writing its participants and the
> Bangko Sentral upon the issuance of a stay order or the declaration of its insolvency, bankruptcy,
> rehabilitation or placement under liquidation on the day of the receipt of the order or resolution
> issued by the court or quasi-judicial agency.

> Quote — [RA 11127 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-018.md)
> SEC. 18. Netting. - Notwithstanding the provisions of existing laws to the contrary, when an
> operator receives from the participant a notice pursuant to Section 16, the operator may effect the
> netting of all payment orders received before such notice in accordance with the agreed procedures
> of the payment system. The insolvency, bankruptcy, rehabilitation, receivership or liquidation
> proceedings shall recognize any such netting as valid.

### Sanctions under the Act: Monetary Board fines, cease and desist, revocation or cancellation, and the penalty of fine or imprisonment

- **Summary:** Besides other penalties, designated payment systems' participants, directors and officers face Monetary Board fines for violations and, if persisting in cited practices or violations, BSP cease and desist orders; unauthorized operators face fines, and operators face revocation, cancellation or suspension on specified grounds; willful violators face fine, imprisonment or both.
- **Obligation:** Without prejudice to the penalties and sanctions in Sec. 20, the Monetary Board may fine participants of a designated payment system, their directors and officers, and any person or entity it determines is acting as an operator without the requisite authority from the Bangko Sentral ng Pilipinas (BSP), for violating the Act, the Monetary Board's rules or an order or instruction of the BSP Governor, within the bounds Sec. 19(a) sets for each transactional violation and for each day of a continuing violation, plus an additional fine when profit is gained or loss is avoided; even while an administrative proceeding is pending, the BSP may order a participant of a designated payment system, and its directors and officers concerned, that persists in a cited practice or violation to cease and desist and to take immediate action to correct it, the order being immediately effective upon service on the respondents; the Monetary Board may revoke the certificate of authority of an operator of a designated payment system on the grounds in Sec. 19(d), cancel the registration of an operator of a payment system if it finds that the system operates to facilitate fraud and other transactions contrary to law, good morals and public policy, and suspend or revoke an operator's certificate of authority or registration on the basis of the suspension or revocation of its permits or licenses issued by other government agencies; and whenever any person or entity willfully violates the Act, or a rule, regulation, directive or order duly promulgated by the Monetary Board under it, the person or persons responsible are punished by a fine of not less than ₱200,000 or more than ₱2,000,000 or by imprisonment of not less than 2 years nor more than 10 years, or both, at the discretion of the court.
- **Applies when:** `moves-money`: the product operates, or takes part in, a payment system.
- **Cite:** [RA 11127 Sec. 19(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md), [RA 11127 Sec. 19(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md), [RA 11127 Sec. 19(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md), [RA 11127 Sec. 19(e) (with the closing paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md), [RA 11127 Sec. 20](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-020.md)
- **Agency:** BSP and its Monetary Board for the administrative sanctions; the court for the penalty of fine or imprisonment
- **Changes:** none known (checked 2026-12-07).
- **See a lawyer when:** before you operate or offer a payment system; when the BSP or the Monetary Board alleges a violation, issues an order or instruction to you, or begins an examination.
- **In code:** none (rule) — it states the Monetary Board's fines, the cease and desist orders, the revocation or cancellation of authority and the penalty of fine or imprisonment under the Act, so there is nothing to do in code or to file
- **Read:** [RA 11127](https://github.com/lexifina/philippines-law/tree/main/ra/2018/11127) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/86396) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2018/ra_11127_2018.html) · the peso maximums for the fines are in the quote of [RA 11127 Sec. 19(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md) · the Monetary Board's power to suspend, disqualify or remove directors and officers of the operator of a designated payment system: [RA 11127 Sec. 19(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)

> Quote — [RA 11127 Sec. 19(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)
> (a) Without, prejudice to the penalties and sanctions provided in Section 20 of this Act, the
> Monetary Board may. at its discretion, impose upon any participant of a designated payment system,
> its directors and officers, including any person or entity determined by the Monetary Board to be
> acting as an operator without the requisite authority from the Bangko Sentral, for violations of
> this Act or rules and regulations issued by the Monetary Board or any order or instruction of the
> Governor of the Bangko Sentral, fines in amounts as may be determined by the Monetary Board to be
> appropriate, but not to exceed One million pesos (P 1,000,000.00) for each transactional violation
> or One hundred thousand pesos (P100.000.00) a day for each continuing violation, depending on the
> nature and gravity of the violation or irregularity: Provided, That, in case profit is gained or
> loss is avoided as a result of the violation, an additional fine of no less than the profit gained
> or loss avoided but no more than three (3) times the profit gained or loss avoided may be imposed.

> Quote — [RA 11127 Sec. 19(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)
> (c) Notwithstanding the institution or pendency of an administrative proceeding, if the participant
> of a designated payment system and its directors and its officers concerned continue with or
> otherwise persist in the commission of the cited practice or violation, the Bangko Sentral may issue
> an order requiring such participant and its directors and officers concerned to cease and desist
> from the cited practice or violation, and may further order that immediate action be taken to
> correct the conditions resulting from such practice or violation. The cease and desist order shall
> be immediately effective upon service on the respondents.

> Quote — [RA 11127 Sec. 19(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)
> (d) The revocation of the certificate of authority of an operator of a designated payment system may
> be ordered by the Monetary Board on the following grounds: (1) The operator committed a violation of
> or has not complied with the provisions of this Act or the rules and regulations on orders and
> instructions issued by the Monetary Board or any order or instruction of the Governor of the Bangko
> Sentral, involving acts or violations which amount to fraud or expose its participants or the public
> to material loss or damage; or (2) The operator committed a violation of or has not complied with
> the provisions of this Act or the rules and regulations or orders and instructions issued by the
> Monetary Board or any order or instruction of the Governor of the Bangko Sentral, or failed to
> implement the rules of the payment system or a cease and desist order issued by the Bangko Sentral.
> and such violation or failure has been determined by the Monetary Board to be a threat to the
> safety, efficiency or reliability of the payment system or poses a risk to the stability of the
> monetary and financial system.

> Quote — [RA 11127 Sec. 19(e) (with the closing paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-019.md)
> (e) The cancellation of the registration of any operator of a payment system may be ordered by the
> Monetary Board, if it finds that the payment system operates to facilitate fraud and other
> transactions contrary to law, good morals and public policy. The Monetary Board may also order the
> suspension or revocation of the certificate of authority or the registration with the Bangko Sentral
> of an operator of a payment system on the basis of the suspension or revocation of its permits or
> licenses issued by other government agencies.

> Quote — [RA 11127 Sec. 20](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-020.md)
> SEC. 20. Other Penalties and Sanctions. - Whenever any person or entity willfully violates this Act,
> rule or regulation, directives or orders duly promulgated by the Monetary Board pursuant hereto, the
> person or persons responsible for such violation shall be punished by a fine of not less than Two
> hundred thousand pesos (P200,000.00) or more than Two million pesos (P2,000,000.00) or by
> imprisonment of not less than two (2) years nor more than ten (10) years, or both, at the discretion
> of the court.

### Institutions: protect access to clients' Financial Accounts with adequate, proportionate risk management systems and controls, and restitution when they fail

- **Summary:** BSP-supervised Institutions must guard clients' Financial Account access, e-wallets included, with adequate, proportionate risk management systems and controls; those the BSP finds adequate are not liable for losses from the Act's scamming offenses; Institutions failing to employ them or use the highest diligence owe Account Owners restitution, besides other liability.
- **Obligation:** Institutions, meaning banks, non-banks, other financial institutions and payments and financial services providers under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP), must ensure that access to their clients' Financial Accounts, which include e-wallets, is protected by adequate risk management systems and controls such as multi-factor authentication, fraud management systems and other Account Owner enrollment and verification processes, proportionate and commensurate to the nature, size and complexity of their operations; Institutions that the BSP determines are compliant with the requirements of adequate risk management systems and controls are not liable for any loss or damage arising from the offenses under Sections 4 and 5 of the Act; and, without prejudice to other liabilities under existing laws and consistent with BSP rules and regulations, Institutions are liable for restitution of funds to the Account Owners for failure to employ adequate risk management systems and controls, or failure to exercise the highest degree of diligence in preventing loss or damage arising from those offenses, and conviction is not a prerequisite to restitution.
- **Applies when:** `moves-money`: the product is, or is run by, an Institution ([RA 12010 Sec. 3(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)) that gives clients access to Financial Accounts ([RA 12010 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)), including e-wallets.
- **Cite:** [RA 12010 Sec. 6](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-006.md), [RA 12010 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md), [RA 12010 Sec. 3(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)
- **Agency:** BSP
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 12010 Sec. 23](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-023.md) has the BSP promulgate them in coordination with other agencies; this file does not restate them.
- **See a lawyer when:** before you decide how your product enrolls and verifies Account Owners; before you decide which controls protect access to a Financial Account; when a client claims a loss arising from an offense under Section 4 or 5 of the Act.
- **In code:** for an Institution (a bank, non-bank, other financial institution or payments and financial services provider under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP)) that gives clients access to Financial Accounts, e-wallets included: controls on that access, proportionate to the nature, size and complexity of the operation, such as multi-factor authentication at sign-in and on actions that move money, a fraud management system that flags unusual transactions, and an enrollment step that verifies the Account Owner's identity before an account is opened
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the definitions of fraud management systems and multi-factor authentication: [RA 12010 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md), [RA 12010 Sec. 3(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md) · the offenses the controls guard against: [RA 12010 Sec. 4](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md), [RA 12010 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-005.md) · the BSP's rule on financial account protection and security for BSP-supervised institutions: [BSP MORPS Sec. 1105.3](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)

> Quote — [RA 12010 Sec. 6](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-006.md)
> SEC. 6. Responsibility to Protect Access to Client's Financial Account. - Institutions shall ensure
> that access to their clients' Financial Account is protected by adequate risk management systems and
> controls such as MFAs, FMS, and other Account Owner enrollment and verification processes: Provided,
> That such risk management systems and controls are proportionate and commensurate to the nature,
> size, and complexity of their operations. Institutions that are determined by the BSP to be
> compliant with the requirements of adequate risk management systems and controls shall not be liable
> for any loss or damage arising from the offenses under Section 4 and 5 of this Act. Without
> prejudice to other liabilities under existing laws and consistent with BSP rules and regulations,
> Institutions shall be liable for restitution of funds to the Account Owners for failure to employ
> adequate risk management systems and controls, or failure to exercise the highest degree of
> diligence in preventing loss or damage arising from the offenses under Section 4 and 5. Conviction
> shall not be a prerequisite to the restitution of funds.

> Quote — [RA 12010 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)
> (d) Financial Account refers to an account used to avail of products or services offered by
> Institutions such as: (1) An interest or non-interest-bearing deposit, trust, investment, or credit
> card account; (2) Other transaction account maintained with a bank, non-bank, or financial
> institution; (3) E-wallet; and (4) Any other account used to avail of financial products or services
> defined under Section 3(c) of Republic Act No. 11765, or the "Financial Products and Services
> Consumer Protection Act".

> Quote — [RA 12010 Sec. 3(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)
> (f) Institutions refers to banks, non-banks, other financial institutions, payments and financial
> services providers under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP);

### Institutions: the authority to temporarily hold the funds of a disputed transaction, the notice to the BSP, and liability for failing to hold and for holding improperly

- **Summary:** Institutions reasonably suspecting transactions on listed grounds may hold the funds within the BSP's capped period, which a court may extend, and must promptly notify the BSP; holds per BSP rules shield them and staff; failing required holds means liability for losses; improper or overlong holds, administrative and other liability.
- **Obligation:** Institutions have the authority to temporarily hold the funds subject of a disputed transaction within the period the Bangko Sentral ng Pilipinas (BSP) prescribes, which may not exceed 30 calendar days unless a court of competent jurisdiction extends it, and must promptly notify the BSP whenever they do; a transaction is disputed if the Institution, based on information from another Institution, a complaint from an aggrieved party or a finding under its own fraud management systems, has reasonable ground to believe that it appears unusual, without clear economic purpose, from an unknown or illegal source or unlawful activity, or facilitated through social engineering schemes, and where the belief arises from its own finding the Institution must perform the acts legally warranted to preserve the integrity of the Financial Account; BSP rules set the circumstances under which Institutions are required to exercise this authority, and no administrative, criminal or civil liability is imposed on an Institution or its directors, trustees, officers and employees for holding funds in accordance with BSP rules and regulations; an Institution that fails to hold funds as the Act and BSP rules require is liable for loss or damage arising from the failure, including restitution of the disputed funds to the Account Owner; and an Institution that holds funds beyond the allowable period, or improperly, is subject to administrative action under the New Central Bank Act, as amended, without prejudice to liabilities under existing laws.
- **Applies when:** `moves-money`: the product is, or is run by, an Institution ([RA 12010 Sec. 3(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)) that holds or transfers funds between Financial Accounts, including e-wallets.
- **Cite:** [RA 12010 Sec. 7](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-007.md), [RA 12010 Sec. 9](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-009.md), [RA 12010 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-010.md)
- **Agency:** BSP
- **Changes:** none known (checked 2026-12-07). Implementing rules: the last paragraph of [RA 12010 Sec. 7](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-007.md) has the BSP issue rules on the circumstances in which Institutions must hold funds, the grounds for, procedure and period of holding, the notice to the BSP, verification and validation, the release of the funds and other actions during the holding, and [BSP MORPS Sec. 1105](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) of the BSP's Manual of Regulations for Payment Systems covers the temporary holding of funds subject of disputed transactions and the coordinated verification process for BSP-supervised institutions; this file does not restate them.
- **See a lawyer when:** before you hold, or decline to hold, the funds of a disputed transaction; before you set what your product tells an Account Owner when funds are held; when a client or another Institution claims you held funds improperly or failed to hold them.
- **In code:** for an Institution (a bank, non-bank, other financial institution or payments and financial services provider under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP)) that holds or transfers funds between Financial Accounts, e-wallets included: a way to put a temporary hold on the funds of a disputed transaction (one that a complaint, information from another Institution or the Institution's own fraud management system shows to be unusual, without clear economic purpose, from an unknown or illegal source or unlawful activity, or facilitated through social engineering schemes), a hold status that keeps the held amount from being withdrawn, a record of each hold with its ground, its start and its end, an end no more than 30 calendar days after the start unless a court of competent jurisdiction extended it (the BSP prescribes the period within that cap), the release of the funds under the BSP's rules, and a record that the BSP was notified
- **Steps:** 1. Notify the Bangko Sentral ng Pilipinas (BSP) promptly whenever you hold funds: under the BSP's Manual of Regulations for Payment Systems (MORPS) each BSP-supervised institution reports every temporary holding in a Report on Temporarily-Held Funds (THF) ([BSP MORPS Sec. 1105.20 and Appendix 1105-3](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 2. Submit the THF Report on the 15th of each month for the previous month, using the BSP's Data Entry Template and Control Prooflist; no report is due for a month in which no funds were held, and not submitting is taken as a declaration that none were held; the files are emailed to AFASAReport@bsp.gov.ph from an email address registered with the BSP's Department of Supervisory Analytics, and a submission that gets no automatic acknowledgement counts as unsubmitted ([BSP MORPS Appendix 1105-3](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 3. Update the status of funds reported as ongoing in the next report, changing it to released and filling in the date and time of release, and keep the reference number of the earlier report ([BSP MORPS Appendix 1105-3](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 4. Within thirty (30) calendar days from the end of each year, an institution that initiated or effected a holding executes and submits to the appropriate BSP department a notarized certification on the adequate risk management systems and controls the BSP prescribes ([BSP MORPS Sec. 1105.21](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). (checked 2026-12-08)
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the New Central Bank Act: [RA 7653](https://github.com/lexifina/philippines-law/tree/main/ra/1993/7653) · the BSP's rules: [BSP MORPS Sec. 1105](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)

> Quote — [RA 12010 Sec. 7](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-007.md)
> SEC. 7. Temporary Holding of Funds Subject of a Disputed Transaction. - Institutions shall have the
> authority to temporarily hold the funds subject of a disputed transaction within the period
> prescribed by the BSP, which shall not exceed thirty (30) calendar days, unless otherwise extended
> by a court of competent jurisdiction: Provided, That Institutions shall promptly notify the BSP
> whenever it temporarily holds the funds subject of a disputed transaction. A transaction shall be
> considered disputed if the Institution, based on information obtained from another Institution, a
> complaint, from an aggrieved party, or a finding under its own FMS, has reasonable ground to believe
> that such transaction appears to be: (a) Unusual; (b) Without clear economic purpose; (c) From an
> unknown or illegal source, or unlawful activity; or (d) Facilitated through social engineering
> schemes. Where such belief arises from a finding under its won FMS, the Institution shall perform
> acts as may be legally warranted to preserve the integrity of the Financial Account. No
> administrative, criminal, or civil liability shall be imposed, against an Institution or its
> directors, trustees, officers, and employees for holding funds subject of a disputed transaction
> when done in accordance with BSP rules and regulations. The BSP shall issue rules and regulations
> on: the circumstances under which Institutions are required to exercise such authority to avoid
> probable fraud; the grounds for, procedure, and period of holding funds; the period wherein the
> Institutions should notify the BSP whenever it holds funds; the verification and validation process;
> the release of funds subject of a disputed transaction; and other actions that may be undertaken by
> the Institutions and Account Owners during the period of temporary holding of funds.

> Quote — [RA 12010 Sec. 9](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-009.md)
> SEC. 9. Liability for Failure to Temporarily Hold Funds. - An Institution that fails to temporarily
> hold funds subject of a disputed transaction, as required under this Act and relevant BSP rules and
> regulations, shall be liable for loss or damage arising from such failure, including the restitution
> of the disputed funds to the Account Owner.

> Quote — [RA 12010 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-010.md)
> SEC. 10. Liability for Improper Holding of Funds. - Without prejudice to liabilities under existing
> laws, an Institution that holds funds subject of a disputed transaction beyond the allowable period,
> or improperly holds funds, as provided in this Act and relevant BSP rules and regulations, shall be
> subjected to administrative action under Republic Act No. 7653, otherwise known as "The New Central
> Bank Act", as amended.

### Coordinated verification of a disputed transaction and BSP investigation of Financial Accounts: the carve-outs from the secrecy and data privacy laws, protection for Institutions that comply, and the ban on disclosing the information

- **Summary:** Institutions and Account Owners involved must coordinate verification of disputed transactions on a complaint, another Institution's report or fraud detection; listed secrecy and privacy laws do not apply to it or BSP-investigated accounts; disclosing such information for other purposes, or knowingly or willfully obstructing or delaying the BSP, is punished.
- **Obligation:** On receipt of a complaint or information from another Institution, or on detection through fraud management systems, the Institutions and Account Owners involved must initiate a coordinated verification process to validate the disputed transaction, regardless of whether the funds remain in the banking system or not; the Bangko Sentral ng Pilipinas (BSP), through a duly authorized officer or body, has the authority to investigate and inquire into Financial Accounts that may be involved in a prohibited act or offense under Sections 4 and 5 of the Act; the provisions of [RA 1405](https://github.com/lexifina/philippines-law/tree/main/ra/1955/1405), as amended, [RA 6426](https://github.com/lexifina/philippines-law/tree/main/ra/1972/6426), as amended, [RA 8367](https://github.com/lexifina/philippines-law/tree/main/ra/1997/8367) and [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) do not apply during the coordinated verification process of a disputed transaction, or to Financial Accounts subject of the BSP's investigation; no court below the Court of Appeals may enjoin the BSP from exercising its authority to investigate and inquire, and the information gathered may be used for the enforcement of the Act and in the implementation of relevant provisions of [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765); an Institution, or any of its directors, officers or employees, is held free and harmless from any accountability or liability for any act done in compliance with a BSP order for an inquiry or investigation; unless existing laws otherwise allow, directors, trustees, officers or employees of an Institution, government officials or employees, and other persons who obtained information on a Financial Account subject of a BSP inquiry or investigation must not disclose it for purposes other than those in Sections 12 and 14 of the Act; and knowingly or willfully obstructing, impeding, frustrating or delaying the BSP's inquiry and investigation, or making that prohibited disclosure, is punished under Sec. 16(f) and (g) of the Act.
- **Applies when:** `moves-money`: the product is, or is run by, an Institution ([RA 12010 Sec. 3(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)), or its user is an Account Owner ([RA 12010 Sec. 3(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)) involved in a disputed transaction, or its operator holds information on a Financial Account that the BSP is inquiring into or investigating.
- **Cite:** [RA 12010 Sec. 8](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-008.md), [RA 12010 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-012.md), [RA 12010 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-015.md), [RA 12010 Sec. 16(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
- **Agency:** BSP; the Regional Trial Court has jurisdiction over a violation of the Act ([RA 12010 Sec. 21](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-021.md))
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 12010 Sec. 23](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-023.md) has the BSP promulgate them in coordination with other agencies, and [BSP MORPS Sec. 1105](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) of the BSP's Manual of Regulations for Payment Systems covers the temporary holding of funds subject of disputed transactions and the coordinated verification process for BSP-supervised institutions; this file does not restate them.
- **See a lawyer when:** before you decide which personal data you share with another Institution or an Account Owner during a coordinated verification; before you decide how your product answers a complaint about a disputed transaction; when you receive an order or request from the BSP, the National Bureau of Investigation or the Philippine National Police about a Financial Account; before you disclose information on a Financial Account that the BSP is inquiring into or investigating; before you decide which personal data you provide in response to a BSP order.
- **In code:** for an Institution (a bank, non-bank, other financial institution or payments and financial services provider under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP)): a case record for each disputed transaction, opened on a complaint, on information from another Institution or on a fraud management system finding, with the date and time the trigger was received, the transaction reference, the accounts and the amount involved, the verification steps taken and their outcome, a way to notify the affected account owners and to share the details needed to verify the transaction with the other Institution and the Account Owner involved, and access to information on a Financial Account that the BSP is inquiring into or investigating limited to authorized staff, with no export or sharing for any purpose other than those in Sections 12 and 14 of the Act
- **Steps:** 1. Subscribe to and follow the industry protocol: the Manual of Regulations for Payment Systems (MORPS) of the Bangko Sentral ng Pilipinas (BSP) has BSP-supervised institutions together set up an industry protocol for the temporary holding of disputed funds and the coordinated verification of disputed transactions, subscribe to it and adhere to it ([BSP MORPS Sec. 1105.4](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 2. Once a verification starts, trace, verify and validate the disputed transaction, which may include sharing with the other institutions involved the account owners' names, addresses and contact details, the date and time of the transaction, the amount, the unique transaction reference numbers, the account information and the reasons the transaction is likely to be legitimate or not, and communicating with account owners, authorized agents and third-party service providers ([BSP MORPS Secs. 1105.15 and 1105.17](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 3. Notify your own affected account owners at the time and in the manner the industry protocol and your disclosure policies set, and complete the verification within the 30-calendar-day holding period if funds were held (unless a court extends it), or within 30 calendar days if none were held, extendable for meritorious reasons to no more than 60 calendar days in total ([BSP MORPS Sec. 1105.15](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)). 4. Handle information shared during the verification securely, confined to the scope of the process ([BSP MORPS Sec. 1105.18](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)), and do not disclose information on a Financial Account that the BSP is inquiring into or investigating for purposes other than those in Sections 12 and 14 of the Anti-Financial Account Scamming Act, unless existing laws allow it (Section 15, [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690)). (checked 2026-12-08)
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the Account Owner definition: [RA 12010 Sec. 3(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md) · the BSP's authority to apply for cybercrime warrants and issue the related orders, and to request the help of the National Bureau of Investigation and the Philippine National Police: [RA 12010 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-013.md) (the Chapter IV duties of service providers under [RA 10175](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10175) to preserve and disclose data are in the user-content reference file) · the BSP's rules on sharing the information gathered with law enforcement: [RA 12010 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-014.md) · the personal-data reference file and [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · the BSP's rules: [BSP MORPS Sec. 1105](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)

> Quote — [RA 12010 Sec. 8](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-008.md)
> SEC. 8. Coordinated Verification of a Disputed Transaction. - Upon receipt of a complaint, an
> information from another Institution, or detection through FMS, the Institutions and Account Owners
> involved shall initiate a coordinated verification process to validate the disputed transaction,
> regardless of whether the funds remain in the banking system or not. The provisions of Republic Act
> No. 1405, as amended; Republic Act No. 6426, or the "Foreign Currency Deposit Act of the
> Philippines", as amended; Republic Act No. 8367, or the "Revised Non-Stock Savings and Loan
> Association Act of 1997"; and Republic Act No. 10173, or the "Data Privacy Act of 2012" shall not
> apply during the coordinated verification process of a disputed transaction.

> Quote — [RA 12010 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-012.md)
> SEC. 12. Investigation and Inquiry into Financial Accounts. - The BSP shall have the authority to
> investigate and inquire into Financial Accounts which may be involved in the commission of a
> prohibited act or offense under Sections 4 and 5 hereof. The provisions of Republic Act No. 1405, as
> amended; Republic Act No. 6426, as amended; Republic Act No. 8367; and Republic Act No. 10173 shall
> not apply to Financial Accounts subject of BSP's investigation. Any of the information gathered from
> the investigation or inquiry of a Financial Account by the BSP pursuant to this section may be used
> for the enforcement of this Act and in the implementation of relevant provisions of Republic Act No.
> 11765. The authority to investigate and inquire into Financial Accounts under this section shall be
> exercised by a duly authorized officer or body from the BSP. No court below the Court of Appeals
> shall have jurisdiction to enjoin the BSP from exercising its authority to investigate and inquire
> into any Financial Account under this Act. An Institution, or any of its directors, officers, or
> employees, shall be held free and harmless from any accountability or liability for any act done in
> compliance with an order from the BSP for an inquiry or investigation of a Financial Account.

> Quote — [RA 12010 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-015.md)
> SEC. 15. Prohibition on the Disclosure of Information of a Financial Account. - Unless otherwise
> allowed under existing laws, directors, trustees, officers, or employees of an Institution,
> government officials or employees, or other persons who obtained information on the Financial
> Account subject of BSP's inquiry or investigation under this Act, shall be prohibited from
> disclosing such information on the Financial Account for purposes other than those mentioned in
> Section 12 and 14 hereof.

> Quote — [RA 12010 Sec. 16(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (f) A person found guilty of knowingly or willfully obstructing, impending, frustrating, or delaying
> the inquiry and investigation of the BSP as provided under Section 12 shall be penalized with
> imprisonment of not less than one (1) year but not more than five (5) years, or a fine of not less
> than Fifty thousand pesos (P50,000.00) but not exceeding Two hundred thousand pesos (P200,000.00),
> or both, at the discretion of the court.

> Quote — [RA 12010 Sec. 16(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (g) An official, employee, or agent of an Institution, the govenrment, or any person who obtained
> information on the Financial Account subject of BSP's inquiry or investigation who shall commit the
> prohibited act under Section 15 shall be penalized with imprisonment of not less than one (1) year
> but not more than five (5) years, or a fine of not less than Fifty thousand pesos (P50,000.00) but
> not exceeding Two hundred thousand pesos (P200,000.00), or both, at the discretion of the court.

### Money muling and the other account offenses in Sec. 5, with their penalties, and malicious reporting

- **Summary:** Money muling is punishable: using or lending a Financial Account, among other acts, to receive or move known proceeds of crimes or social engineering; so are false-identity opening, account buying or selling, willful aiding or attempting, and malicious or bad-faith completely unwarranted or false reports causing holds, besides other liability.
- **Obligation:** A person who performs any of these acts for the purpose of obtaining, receiving, depositing, transferring or withdrawing proceeds that are known to be derived from crimes, offenses or social engineering schemes is a money mule and commits Financial Account scamming: using, borrowing or allowing the use of a Financial Account; opening one under a fictitious name or using the identity or identification documents of another; buying, renting, selling or lending one; or recruiting, enlisting, contracting, hiring, utilizing or inducing any person to do any of these; money muling is penalized with imprisonment of not less than 6 years but not more than 8 years, or a fine of at least ₱100,000 but not exceeding ₱500,000, or both, at the discretion of the court, and for the acts in Sec. 4(a), items (1) to (4), the court also orders the closure of the Financial Account involved in the transaction and forfeiture in accordance with Article 45 of the Revised Penal Code, without prejudice to Sec. 17; Sec. 5 also makes it an offense to willfully aid or abet or attempt any offense under Sec. 4, to open a Financial Account under a fictitious name or using the identity or identification documents of another, and to buy or sell a Financial Account, penalized with imprisonment of not less than 4 years but not more than 6 years, or a fine of at least ₱100,000 but not exceeding ₱200,000, or both, at the discretion of the court, and for the offenses in Sec. 5(c) or (d) the court also orders the closure of the Financial Account; for a juridical person the fine is doubled, within the cap Sec. 16(h) sets, without prejudice to the criminal liability of the responsible officer who committed the prohibited acts or other offenses under the Act, and these penalties are without prejudice to the civil liability, administrative sanctions and prosecution under other laws in Sec. 17 to 19; and any person who, with malice or in bad faith, reports or files completely unwarranted or false information that results in the temporary holding of funds is punished under Sec. 16(e).
- **Applies when:** `moves-money`: the product opens, holds or moves money in Financial Accounts ([RA 12010 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)), including e-wallets, or lets users report or dispute transactions.
- **Cite:** [RA 12010 Sec. 4(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md), [RA 12010 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-005.md), [RA 12010 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-011.md), [RA 12010 Sec. 16(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md), [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md), [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
- **Agency:** BSP; the Regional Trial Court has jurisdiction over a violation of the Act ([RA 12010 Sec. 21](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-021.md))
- **Changes:** none known (checked 2026-12-07).
- **See a lawyer when:** before you decide how accounts are opened and verified; before you build a feature that lets one user operate or receive funds through another person's account; when you learn that an account on your product received proceeds of a crime or scheme; before you build a feature that lets users report a transaction; when you are accused of, or learn of, an offense under the Act involving your product or its users.
- **In code:** none (rule) — it states the offenses of money muling and of aiding, abetting or attempting an account offense, the penalty for malicious reporting and the penalty for each, so there is nothing to do in code or to file
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the penalties for obstructing the BSP's inquiry and for prohibited disclosure: [RA 12010 Sec. 16(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md) · immunity of trafficked persons from criminal liability: [RA 12010 Sec. 20](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-020.md)

> Quote — [RA 12010 Sec. 4(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md)
> (a) Money Muling Activities. - A person performing any of the followings acts for the purpose of
> obtaining, receiving, depositing, transferring, or withdrawing proceeds that are known to be derived
> from crimes, offenses, or social engineering schemes shall be considered as a money mule: (1) Using,
> borrowing or allowing the use of a Financial Account; (2) Opening a Financial Account under a
> fictitious name or using the identity or identification documents of another; (3) Buying or renting
> a Financial Account; (4) Selling or lending a Financial Account; or (5) Recruiting, enlisting,
> contracting, hiring, utilizing, or inducing any person to perform the acts mentioned in items 1 to 4
> of this subsection.

> Quote — [RA 12010 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-005.md)
> SEC. 5. Other Offenses. - The following shall also constitute as offenses under this Act: (a)
> Willfully aiding or abetting in the commission of any of the offenses enumerated under Section 4;
> (b) Willfully attempting to commit any of the offenses enumerated under Section 4; (c) Opening a
> Financial Account under a fictitious name or using the identity or identification documents of
> another; or (d) Buying or selling a Financial Account.

> Quote — [RA 12010 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-011.md)
> SEC. 11. Malicious Reporting. - Any person who, with malice or in bad faith, reports or files
> completely unwarranted or false information that results in the temporary holding of funds shall be
> punished under Section 16(e) of this Act.

> Quote — [RA 12010 Sec. 16(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (a) A person found guilty of the prohibited acts under Section 4(a) shall be penalized with
> imprisonment of not less than six (6) years but not more than eight (8) years, or a fine of at least
> One hundred thousand pesos (P100,000.00) but not exceeding Five hundred thousand pesos
> (P500,000.00), or both, at the discretion of the court. In addition, if the prohibited act falls
> under Section 4(a), items (1) to (4), the court shall also order the closure of the Financial
> Account involved in the transaction and forfeiture in accordance with Article 45 of the Revised
> Penal Code, without prejudice to Section 17 of this Act.

> Quote — [RA 12010 Sec. 16(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (d) A person found guilty of other offenses enumerated in Section 5 shall be penalized with
> imprisonment of not less four (4) years but not more than six (6) years, or a fine of at least One
> hundred thousand pesos (P100,000.00) but not exceeding Two hundred thousand pesos (P200,000.00), or
> both, at the discretion of the court. In addition, if the prohibited act falls under Section 5(c) or
> (d), the court shall also order the closure of the Financial Account.

> Quote — [RA 12010 Sec. 16(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (e) A person found guilty of reporting or filing completely unwarranted or false information that
> resulted in the temporary holding of funds under Section 11 shall be penalized with imprisonment of
> not less than one (1) year but not more than five (5) years, or a fine of not less than Fifty
> thousand pesos (P50,000.00) but not exceeding Two hundred thousand pesos (P200,000.00), or both, at
> the discretion of the court.

> Quote — [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (h) When an offender is a juridical person, the fine to be imposed shall be double the amount of the
> corresponding penalty but shall not exceed Ten million pesos (P10,000,000.00). The liability imposed
> on the juridical person shall be without prejudice to the criminal liability of the responsible
> officer who committed the prohibited acts or other offenses under this Act.

> Quote — [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md)
> SEC. 17. Civil Liability in Case of Conviction. - A conviction for violation of this Act shall carry
> with it civil liability, which may include restitution for the damage done in favor of the aggrieved
> party of any unwarranted benefit derived from such violation. Independent of a criminal case, all
> properties, tools, instruments and/or any other non-liquid assets used for the commission of the
> acts prohibited in Sections 4 and 5 of this Act shall be subject to civil forfeiture, upon finding
> of probable cause, in accordance with rules of procedure to be formulated by the Supreme Court:
> Provided, That in cases of economic sabotage as defined in Section 4(c), the rules shall include a
> summary procedure for the release of a portion of such assets during the pendency of the
> proceedings, for operational support and victim protection, including victims of human trafficking
> involved in the commission of prohibited acts and other offenses in this Act.

> Quote — [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md)
> SEC. 18. Administrative Sanctions. - Without prejudice to the criminal and civil liabilities
> prescribed under this Act, the administrative sanctions specified in Republic Act No. 7653, as
> amended, shall be imposed upon the Institution, its directors, officers, trustees, employees, or
> agents, for violation of this Act or any related rules, regulations, orders or instructions of the
> BSP.

> Quote — [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
> SEC. 19. Criminal Liability Under Other Laws. - Prosecution under this Act shall be without
> prejudice to prosecution for any violation of the Revised Penal Code, as amended, or special laws
> such as Republic Act No. 8484, or the "Access Devices Regulation Act of 1998", as amended; Republic
> Act No. 9160, or the "Anti-Money Laundering Act of 2001", as amended; and Republic Act No. 10175.

### Social engineering schemes and economic sabotage, with their penalties

- **Summary:** Obtaining sensitive identifying information through deception or fraud, giving unauthorized access and control of a Financial Account, is a social engineering scheme; it and money muling become economic sabotage if done by a conspiring group, against several victims, by mass mailer or human trafficking; both are punishable, besides other liability.
- **Obligation:** A person who obtains the sensitive identifying information of another person, which is any information that can be used to access an individual's Financial Accounts such as usernames, passwords, bank account details, credit card and e-wallet information and other electronic credentials, and other confidential and personal information, through deception or fraud, resulting in unauthorized access and control over that person's Financial Account, by misrepresenting oneself as acting on behalf of an Institution or making false representations to solicit it, or by using electronic communications to obtain it, commits a social engineering scheme; and the prohibited acts of money muling and social engineering are economic sabotage when committed by a group of 3 or more persons conspiring or confederating with one another, against 3 or more persons individually or as a group, using a mass mailer, which is a service or software used to send electronic communications to an aggregate of 50 or more recipients, or through human trafficking; a social engineering scheme is penalized with imprisonment of not less than 10 years but not more than 12 years, or a fine of at least ₱500,000 but not exceeding ₱1,000,000, or both, at the discretion of the court, and with imprisonment of not less than 12 years but not more than 14 years, or a fine of at least ₱1,000,000 but not exceeding ₱2,000,000, or both, at the discretion of the court, if the target or victim is a senior citizen at the time the offense was committed; economic sabotage is penalized with life imprisonment, or a fine of not less than ₱1,000,000 but not exceeding ₱5,000,000, or both, at the discretion of the court; and for a juridical person the fine is doubled, within the cap Sec. 16(h) sets, without prejudice to the criminal liability of the responsible officer who committed the prohibited acts or other offenses under the Act, and these penalties are without prejudice to the civil liability, administrative sanctions and prosecution under other laws in Sec. 17 to 19.
- **Applies when:** `moves-money`: the product sends messages to users or others about their Financial Accounts, handles credentials, or sends electronic communications in bulk.
- **Cite:** [RA 12010 Sec. 4(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md), [RA 12010 Sec. 4(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md), [RA 12010 Sec. 3(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md), [RA 12010 Sec. 3(i)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md), [RA 12010 Sec. 16(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md), [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md), [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
- **Agency:** BSP; the Regional Trial Court has jurisdiction over a violation of the Act ([RA 12010 Sec. 21](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-021.md))
- **Changes:** none known (checked 2026-12-07).
- **See a lawyer when:** before you send bulk messages that ask users for credentials or account details; before you build a message or flow that speaks on behalf of a bank or other Institution; when you learn that your product was used to obtain a user's credentials by deception.
- **In code:** none (rule) — it defines social engineering schemes and economic sabotage and states their penalties, so there is nothing to do in code or to file
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the definition of electronic communications: [RA 12010 Sec. 3(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)

> Quote — [RA 12010 Sec. 4(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md)
> (b) Social Engineering Schemes. - A social engineering scheme is committed by a person who obtains
> sensitive identifying information of another person, through deception or fraud, resulting in
> unauthorized access and control over the person's Financial Account, by performing any of the
> following acts: (1) Misrepresenting oneself as acting on behalf of an Institution, or making false
> representations to solicit another person's sensitive identifying information; or (2) Using
> electronic communications to obtain another person's sensitive identifying information.

> Quote — [RA 12010 Sec. 4(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-004.md)
> (c) Economic Sabotage. - The prohibited acts under Section 4(a) and (b) shall be considered as
> economic sabotage when committed under any of the following circumstances: (1) By a group of three
> (3) or more persons conspiring or confederating with one another; (2) Against three (3) or more
> persons individually or as a group; (3) Using a mass mailer; or (4) Through human trafficking.

> Quote — [RA 12010 Sec. 3(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)
> (g) Mass mailer refers to a services or software used to send electronic communications to an
> aggregate of fifty (50) or more recipients;

> Quote — [RA 12010 Sec. 3(i)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-003.md)
> (i) Sensitive identifying information refers to any information that can be used to access an
> individual's Financial Accounts such as usernames, passwords, bank account details, credit card, and
> e-wallet information among other electronic credentials, and other confidential and personal
> information.

> Quote — [RA 12010 Sec. 16(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (b) A person found guilty of any of the prohibited acts enumerated under Section 4(b) shall be
> penalized with imprisonment of not less than ten (10) years but not more than twelve (12) years, or
> a fine of at least Five hundred thousand pesos (P500,000.00) but not exceeding One million pesos
> (P1,000,000.00), or both, at the discretion of the court: Provided, That the penalty of not less
> than twelve (12) years but not more than fourteen (14) years of imprisonment, or a fine of at least
> One million pesos (P1,000,000.00) but not more exceeding Two million pesos (P2,000,000.00), or both,
> at the discretion of the court, shall be imposed if the target or victim of the acts enumerated in
> Section 4(b) is a senior citizen at the time the offense was committed.

> Quote — [RA 12010 Sec. 16(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (c) A person found guilty of any of the prohibited acts involving economic sabotage enumerated under
> Section 4(c) shall be penalized with life imprisonment, or a fine of not less than One million pesos
> (P1,000,000.00) but not exceeding Five million pesos (P5,000,000.00), or both, at the discretion of
> the court.

> Quote — [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (h) When an offender is a juridical person, the fine to be imposed shall be double the amount of the
> corresponding penalty but shall not exceed Ten million pesos (P10,000,000.00). The liability imposed
> on the juridical person shall be without prejudice to the criminal liability of the responsible
> officer who committed the prohibited acts or other offenses under this Act.

> Quote — [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md)
> SEC. 17. Civil Liability in Case of Conviction. - A conviction for violation of this Act shall carry
> with it civil liability, which may include restitution for the damage done in favor of the aggrieved
> party of any unwarranted benefit derived from such violation. Independent of a criminal case, all
> properties, tools, instruments and/or any other non-liquid assets used for the commission of the
> acts prohibited in Sections 4 and 5 of this Act shall be subject to civil forfeiture, upon finding
> of probable cause, in accordance with rules of procedure to be formulated by the Supreme Court:
> Provided, That in cases of economic sabotage as defined in Section 4(c), the rules shall include a
> summary procedure for the release of a portion of such assets during the pendency of the
> proceedings, for operational support and victim protection, including victims of human trafficking
> involved in the commission of prohibited acts and other offenses in this Act.

> Quote — [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md)
> SEC. 18. Administrative Sanctions. - Without prejudice to the criminal and civil liabilities
> prescribed under this Act, the administrative sanctions specified in Republic Act No. 7653, as
> amended, shall be imposed upon the Institution, its directors, officers, trustees, employees, or
> agents, for violation of this Act or any related rules, regulations, orders or instructions of the
> BSP.

> Quote — [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
> SEC. 19. Criminal Liability Under Other Laws. - Prosecution under this Act shall be without
> prejudice to prosecution for any violation of the Revised Penal Code, as amended, or special laws
> such as Republic Act No. 8484, or the "Access Devices Regulation Act of 1998", as amended; Republic
> Act No. 9160, or the "Anti-Money Laundering Act of 2001", as amended; and Republic Act No. 10175.

### Juridical persons, civil liability, forfeiture, administrative sanctions and prosecution under other laws

- **Summary:** Juridical offenders' fines double within a cap, besides their responsible officers' criminal liability; conviction carries civil liability; non-liquid assets used in listed offenses face civil forfeiture on probable cause, independent of criminal proceedings; Institutions, their directors, staff and agents face administrative sanctions for violations; prosecution under other laws stays open.
- **Obligation:** When the offender is a juridical person, the fine is double the amount of the corresponding penalty but does not exceed ₱10,000,000, and that liability is without prejudice to the criminal liability of the responsible officer who committed the prohibited acts or other offenses; a conviction for violating the Act carries civil liability, which may include restitution for the damage done in favor of the aggrieved party of any unwarranted benefit derived from the violation; independent of a criminal case, all properties, tools, instruments and other non-liquid assets used for the prohibited acts and offenses in Sections 4 and 5 are subject to civil forfeiture upon a finding of probable cause, in accordance with rules of procedure the Supreme Court formulates, and for economic sabotage those rules include a summary procedure for releasing a portion of such assets during the proceedings for operational support and victim protection, including victims of human trafficking involved in the prohibited acts and other offenses; without prejudice to the criminal and civil liabilities under the Act, the administrative sanctions in the New Central Bank Act, as amended, are imposed on the Institution, its directors, officers, trustees, employees or agents for violating the Act or related rules, regulations, orders or instructions of the Bangko Sentral ng Pilipinas (BSP); and prosecution under the Act is without prejudice to prosecution for any violation of the Revised Penal Code, as amended, or of special laws such as the Access Devices Regulation Act of 1998, as amended, the Anti-Money Laundering Act of 2001, as amended, and the Cybercrime Prevention Act of 2012.
- **Applies when:** `moves-money`: the product opens, holds or moves money in Financial Accounts, including e-wallets.
- **Cite:** [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md), [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md), [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md), [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
- **Agency:** BSP for the administrative sanctions; the courts for civil liability and forfeiture
- **Changes:** none known (checked 2026-12-07).
- **See a lawyer when:** when a client claims restitution for a loss arising from an offense under the Act; when your assets, tools or instruments are subject of a forfeiture claim or of a BSP administrative action; before you respond to a prosecution that cites the Act together with another law.
- **In code:** none (rule) — it states the fine for a juridical person, civil liability, forfeiture, administrative sanctions and prosecution under other laws, so there is nothing to do in code or to file
- **Read:** [RA 12010](https://github.com/lexifina/philippines-law/tree/main/ra/2024/12010) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/97690) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2024/ra_12010_2024.html) · the New Central Bank Act: [RA 7653](https://github.com/lexifina/philippines-law/tree/main/ra/1993/7653) · the Anti-Money Laundering Act: [RA 9160](https://github.com/lexifina/philippines-law/tree/main/ra/2001/9160) · the Cybercrime Prevention Act: [RA 10175](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10175) · the added penalty for a government official or employee: [RA 12010 Sec. 16(i)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)

> Quote — [RA 12010 Sec. 16(h)](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-016.md)
> (h) When an offender is a juridical person, the fine to be imposed shall be double the amount of the
> corresponding penalty but shall not exceed Ten million pesos (P10,000,000.00). The liability imposed
> on the juridical person shall be without prejudice to the criminal liability of the responsible
> officer who committed the prohibited acts or other offenses under this Act.

> Quote — [RA 12010 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-017.md)
> SEC. 17. Civil Liability in Case of Conviction. - A conviction for violation of this Act shall carry
> with it civil liability, which may include restitution for the damage done in favor of the aggrieved
> party of any unwarranted benefit derived from such violation. Independent of a criminal case, all
> properties, tools, instruments and/or any other non-liquid assets used for the commission of the
> acts prohibited in Sections 4 and 5 of this Act shall be subject to civil forfeiture, upon finding
> of probable cause, in accordance with rules of procedure to be formulated by the Supreme Court:
> Provided, That in cases of economic sabotage as defined in Section 4(c), the rules shall include a
> summary procedure for the release of a portion of such assets during the pendency of the
> proceedings, for operational support and victim protection, including victims of human trafficking
> involved in the commission of prohibited acts and other offenses in this Act.

> Quote — [RA 12010 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-018.md)
> SEC. 18. Administrative Sanctions. - Without prejudice to the criminal and civil liabilities
> prescribed under this Act, the administrative sanctions specified in Republic Act No. 7653, as
> amended, shall be imposed upon the Institution, its directors, officers, trustees, employees, or
> agents, for violation of this Act or any related rules, regulations, orders or instructions of the
> BSP.

> Quote — [RA 12010 Sec. 19](https://github.com/lexifina/philippines-law/blob/main/ra/2024/12010/sec-019.md)
> SEC. 19. Criminal Liability Under Other Laws. - Prosecution under this Act shall be without
> prejudice to prosecution for any violation of the Revised Penal Code, as amended, or special laws
> such as Republic Act No. 8484, or the "Access Devices Regulation Act of 1998", as amended; Republic
> Act No. 9160, or the "Anti-Money Laundering Act of 2001", as amended; and Republic Act No. 10175.

### Financial regulators: the BSP, SEC and IC enforce the Act on providers under their jurisdiction, the CDA only for cooperatives, and each regulator issues its own rules

- **Summary:** The consumer protection Act covers all financial products or services, payments, remittances and digital ones included, that providers offer or market; the BSP, SEC and IC enforce it on providers under their jurisdiction, the CDA only for cooperatives not under the IC or BSP; each regulator sets its own rules.
- **Obligation:** The Financial Products and Services Consumer Protection Act applies to all financial products or services offered or marketed by any financial service provider, meaning a person providing financial products or services under the jurisdiction of the financial regulators, which are the Bangko Sentral ng Pilipinas (BSP), the Securities and Exchange Commission (SEC), the Insurance Commission (IC) and the Cooperative Development Authority (CDA), and the term includes investment advisers as defined in Sec. 7 of the Act; financial products or services include payments, remittances and digital financial products or services; the BSP, SEC and IC enforce the Act on the financial service providers under their jurisdiction by virtue of their respective charters, special laws and amendments, and the CDA is an implementing agency only for cooperatives offering financial products or services, except insurance cooperatives, which are under the IC, and cooperative banks and other BSP-supervised cooperative financial institutions, which are under the BSP; and each financial regulator has the authority to formulate its own standards and rules for applying the Act to specific financial products or services within its jurisdiction, to determine the reasonableness of interest charges or fees which a financial service provider may demand, collect or receive for any service or product offered to a financial consumer, and to issue its own rules of procedure concerning administrative actions arising from the Act, and the financial regulators prepare the necessary rules and regulations to implement the Act.
- **Applies when:** `moves-money`: the product offers or markets payments, remittances or other financial products or services as, or through, a person under the jurisdiction of the BSP, SEC, IC or CDA.
- **Cite:** [RA 11765 Sec. 3(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md), [RA 11765 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md), [RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md), [RA 11765 Sec. 4](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-004.md), [RA 11765 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-005.md), [RA 11765 Sec. 6(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), [RA 11765 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-018.md)
- **Agency:** BSP, SEC, IC or CDA, according to which has jurisdiction over the provider; the BSP oversees payment systems ([RA 11127 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-005.md))
- **Changes:** none known (checked 2026-12-07). Implementing rules, one set per regulator, none restated here: [BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf), the BSP's regulations on financial consumer protection to implement the Act; [IC Memorandum Circular 2023-01](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96925), amended in its Sections 5 and 6 by [IC Memorandum Circular 2023-02](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96935); [CDA Memorandum Circular 2023-14](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96961); [RA 11765 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-018.md) has the financial regulators, the SEC included, prepare the necessary implementing rules, and this file found no SEC issuance it could open by script and does not name one.
- **See a lawyer when:** before you decide which regulator's rules govern your product; before you market a payment or remittance product to the public; when a regulator contacts you about a consumer complaint or an examination.
- **In code:** none (rule) — it states which financial regulators enforce the Act and the power each has to issue its own rules, so there is nothing to do in code or to file
- **Read:** [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html) · the SEC's own site: [SEC website (not checked: blocks scripts)](https://www.sec.gov.ph/fcpa/laws-and-implementing-rules/) · the BSP's rules: [BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf), and [BSP MORPS Sec. 1103](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf) on operators of payment systems engaged in merchant payment acceptance activities · the BSP's oversight of payment systems: [RA 11127 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2018/11127/sec-005.md)

> Quote — [RA 11765 Sec. 3(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)
> (c) Financial product or service refers to financial products or services which are developed or
> marketed by a financial service provider which may include, but are not limited to, savings,
> deposits, credit, insurance, pre-need and health maintenance organization (HMO) products,
> securities, investments, payments, remittances and other similar products and services. This also
> includes digital financial products or services which pertain to the broad range of financial
> services accessed and delivered through digital channels;

> Quote — [RA 11765 Sec. 3(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)
> (d) Financial regulators refer to the Bangko Sentral ng Pilipinas (BSP), Securities and Exchange
> Commission (SEC), Insurance Commission (IC), and the Cooperative Development Authority (CDA);

> Quote — [RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)
> (e) Financial service provider refers to a person, natural or juridical, which provides financial
> products or services that are under the jurisdiction of financial regulators as defined in this
> Act. This term shall include Investment Advisers as defined under Section 7 of this Act;

> Quote — [RA 11765 Sec. 4](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-004.md)
> SEC. 4. Scope and Coverage. - This Act applies to all financial products or services offered or
> marketed by any financial service provider.

> Quote — [RA 11765 Sec. 5](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-005.md)
> SEC. 5. Financial Regulators. - The BSP, SEC, and IC shall enforce the provisions of this Act on
> all financial service providers under their jurisdiction by virtue of their respective charters,
> special laws and amendments thereto. The CDA shall be considered an implementing govenrment agency
> of this Act only with respect to cooperative offering financial products or services, such as but
> not limited to, savings and credit, except insurance cooperatives which shall be under the
> jurisdiction of the IC, and cooperative banks and other BSP-supervised cooperative financial
> institutions, which shall be under the jurisdiction of the BSP.

> Quote — [RA 11765 Sec. 6(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (a) Rulemaking. - Financial regulators shall have the authority to formulate their own standard
> and rules for the application of the provisions of this Act to specific financial products or
> services within their jurisdiction guided by internationally accepted standards and practices.
> Financial regulators may also determine reasonableness of interest charges or fees which a
> financial service provider may demand, collect, or receive for any service or product offered to a
> financial consumer. Likewise, they may issue their respective rules of procedure concerning
> administrative actions arising from the implementation of this Act.

> Quote — [RA 11765 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-018.md)
> SEC. 18. Implementing Rules and Regulations. - The financial regulators shall prepare the
> necessary rules and regulations to implement the provisions of this Act within one (1) year from
> its effectivity.

### Financial service providers: disclosure, pricing and advertising, and fair and respectful treatment of clients

- **Summary:** Among other duties, a financial service provider must disclose terms and pricing clearly before contracting and on changes, show its consumer assistance contact, regulated status and regulator in ads, answer for marketing statements, not discriminate on listed grounds, except as necessary for risk assessment, and not use abusive collection practices.
- **Obligation:** A financial service provider must adopt disclosure principles in its communications and contracts with financial consumers, using clear and concise language so that all information concerning the product or service is understood by the target clients, and giving updated and accurate information such as pricing or any cost associated with it, which should be made in a consistent manner to facilitate a comparison between similar financial products or services across the industry; it must give sufficient product disclosure before contracting, to give the client enough basis and time for review, and must provide the client with any change in terms or conditions; its advertising materials must give the contact information of its consumer assistance unit, disclose that it is regulated and identify the relevant financial regulator; it is legally responsible for all statements in the marketing and sales materials it produces relative to its financial products or services, and must make disclosure of information on them available to the public through printed materials, mass media, websites or digital platforms; it must have internal policies and procedures for setting prices that take into consideration, among others, the principle of responsible pricing; and, while it has the right to select its clients, it must not discriminate against clients on the basis of race, age, financial capacity, ethnicity, origin, gender, disability, health condition, sexual orientation, religious affiliation or political affiliation, though it may provide distinction, as necessary, when making a risk assessment on a specific financial product or service, and it is prohibited from employing abusive collection or debt recovery practices against its financial consumers.
- **Applies when:** `moves-money`: the product offers or markets payments, remittances or other financial products or services as, or through, a financial service provider ([RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)).
- **Cite:** [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md), [RA 11765 Sec. 8(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
- **Agency:** BSP, SEC, IC or CDA, according to which has jurisdiction over the provider (see the previous obligation)
- **Changes:** none known (checked 2026-12-07). Each regulator's implementing rules are listed in the previous obligation; read the current rules there.
- **See a lawyer when:** before you publish pricing, fees or advertising for a payment or remittance product; before you change the terms and conditions of a product that users already hold; before you decide whom your product accepts or refuses as a client; before you set how your product collects amounts owed.
- **In code:** for a financial service provider (a person providing financial products or services, payments and remittances included, under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP), the Securities and Exchange Commission (SEC), the Insurance Commission (IC) or the Cooperative Development Authority (CDA)): product disclosure in clear, concise language shown before the client contracts, with the price or any cost of the product stated the same way across similar products, a notice to the client of any change in terms or conditions, advertising materials that show the contact information of the provider's consumer assistance unit, say that the provider is regulated and name the financial regulator, and no client-acceptance rule that refuses a client on race, age, financial capacity, ethnicity, origin, gender, disability, health condition, sexual orientation, religious affiliation or political affiliation (a distinction made when assessing the risk of a specific product or service is allowed)
- **Steps:** 1. Set prices under written internal policies and procedures: for a provider the Bangko Sentral ng Pilipinas (BSP) supervises, BSP Circular 1160 says to establish and follow internal policies and procedures for setting prices based on, among others, the principle of responsible pricing, with pricing procedures and documentation that give the rationale for why and how prices were set ([BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf)). 2. The circular adds that pricing procedures must consider publicly available information on competitive pricing (except for tailor-fit or pioneering products or services), the cost of providing the product or service and its affordability to clients, and that the reasons for setting each price are documented ([BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf)). 3. The circular also has the type and amount of fees, charges and interests and the standard terms and conditions made available before contracting through various channels, all digital channels included, and has clients notified of any change to the terms and conditions at least sixty (60) days before it takes effect, by public notice, with individual notices within the same period where the change pertains to or results in fees to be paid or charged to the client, unless the BSP directs the change to take effect immediately or other laws provide otherwise ([BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf)). (checked 2026-12-08)
- **Read:** [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html) · the rest of Sec. 8, which this file does not restate: [RA 11765 Sec. 8(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md) on board and senior management oversight and [RA 11765 Sec. 8(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md) on product design and delivery, cooling-off and pre-payment of loans · bundling of products and training of staff: [RA 11765 Sec. 9](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-009.md), [RA 11765 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-010.md)

> Quote — [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> (c) Transparency, Disclosure, and responsible Pricing. - Financial service providers must ensure
> that they adopt disclosure principles in their communications and their contracts with financial
> consumers, including the use of clear and concise language to ensure that all information
> concerning the financial product or service is understood by the target clients. This shall also
> include updated and accurate disclosure of information such as pricing or any cost associated with
> the product or service, and should be made in a consistent manner to facilitate a comparison
> between similar financial products or services across the industry.

> Quote — [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Sufficient product disclosure must be provided before the contracting of the financial product or
> service to give the client enough basis and time for review. Any change in the terms or conditions
> of a financial product or service shall be provided to the client.

> Quote — [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> In their advertising materials, financial service providers shall disclose the contact information
> of their consumer assistance unit providing consumer assistance and handling financial consumer
> complaints. Financial service providers shall also disclose that they are regulated and the
> advertising materials must identify the relevant financial regulator.

> Quote — [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Financial service providers are legally responsible for all statements made in the marketing and
> sales materials that they produce relative to their financial products or services. Disclosure of
> information on financial products or services shall be made available to the public by the
> financial service provider through printed materials, mass media, websites or digital platforms.

> Quote — [RA 11765 Sec. 8(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Financial service providers must have internal policies and procedures for setting prices for
> their products and services that take into consideration, among others, the principle of
> responsible pricing.

> Quote — [RA 11765 Sec. 8(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> (d) Fair and Respectful Treatment of Clients. - Financial service providers shall have the right
> to select their clients: Provided, That they shall not discriminate against clients on the basis
> of race, age, financial capacity, ethnicity, origin, gender, disability, health condition, sexual
> orientation, religious affiliation, or political affiliation: Provided, further, That financial
> service providers may provide distinction, as necessary, when making a risk assessment on a
> specific financial product or service.

> Quote — [RA 11765 Sec. 8(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Financial Service providers are prohibited from employing abusive collection or debt recovery
> practices against their financial consumers.

### Financial service providers: client data, a consumer assistance mechanism for complaints, information security, and no waiver of client rights

- **Summary:** Among other duties, a provider must protect client data, letting clients correct it, refuse sharing and request removal; run a free assistance mechanism for complaints, inquiries and requests, suspending interest, fees and charges, or similar accommodations, on disputed or unauthorized transactions pending final report; waivers of listed rights are unenforceable.
- **Obligation:** A financial service provider must respect the privacy and protect the data of its clients, who have the right to review their data so that inaccurate or deficient data is corrected or amended, to refuse the sharing of their information with a third party, and to request removal of their data from the provider's system if they no longer wish to use its services; it must establish a single consumer assistance mechanism for free assistance to financial consumers on financial transactions concerns, covering complaints, inquiries and requests, give clear information on the actions taken or to be taken on them and, for an alleged disputed amount or unauthorized transactions, suspend the imposition of interest, fees and charges, or provide similar reasonable accommodations, pending the result of its final investigation report, while financial consumers unsatisfied with its handling may elevate their concerns to the financial regulator that has jurisdiction over it; it must adopt and implement information security standards to ensure the safety and protection of the confidentiality, integrity, availability, authenticity and non-repudiation of the client's information and financial transactions and to ensure the data privacy of its clients, and the financial regulators prescribe the minimum information security standards for compliance by all financial service providers; and no provision of a contract for a financial product or service is lawful or enforceable if it waives or otherwise deprives a client of a legal right to sue the provider, receive information, have complaints addressed and resolved, or have non-public client data protected.
- **Applies when:** `moves-money`: the product offers or markets payments, remittances or other financial products or services as, or through, a financial service provider ([RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)).
- **Cite:** [RA 11765 Sec. 8(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md), [RA 11765 Sec. 8(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md), [RA 11765 Sec. 8(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md), [RA 11765 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-012.md)
- **Agency:** BSP, SEC, IC or CDA, according to which has jurisdiction over the provider (see the regulators obligation above)
- **Changes:** none known (checked 2026-12-07). Each regulator's implementing rules are listed in the regulators obligation above; read the current rules there. [RA 11765 Sec. 8(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md) also has the financial regulators issue regulations, consistent with the Data Privacy Act and in coordination with the National Privacy Commission, governing the disclosure of client data to a third party.
- **See a lawyer when:** before you write the terms of service or user agreement for a payment or remittance product; before you set how your product handles a complaint about a disputed or unauthorized transaction; before you decide which information security standards your product follows; before you share client data with a third party.
- **In code:** for a financial service provider (a person providing financial products or services, payments and remittances included, under the jurisdiction of the Bangko Sentral ng Pilipinas (BSP), the Securities and Exchange Commission (SEC), the Insurance Commission (IC) or the Cooperative Development Authority (CDA)): one consumer assistance channel where a client can send a complaint, inquiry or request free of charge (a form, a chat or an email address shown in the app) with a record of each case and of the actions taken and a way to tell the client what was done; for a disputed amount or an unauthorized transaction, a stop on interest, fees and charges, or a similar reasonable accommodation, until the final investigation report is out; client controls to review and correct their data, to refuse the sharing of their information with a third party and to request removal of their data; information security controls for the confidentiality, integrity, availability, authenticity and non-repudiation of client information and transactions; and terms and conditions with no clause that waives the client's right to sue the provider, to receive information, to have complaints addressed and resolved, or to have non-public client data protected
- **Steps:** 1. Set up a single consumer assistance mechanism that gives free assistance on complaints, inquiries and requests: for a provider the Bangko Sentral ng Pilipinas (BSP) supervises, BSP Circular 1160 calls it the Financial Consumer Protection Assistance Mechanism (FCPAM), the first-level recourse, with simplified requirements and procedures, the detailed steps of the complaints-handling process with a flow chart showing the end-to-end process and the turn-around time for each step, adequate manpower and resources, and information given to consumers on the status and final resolution of their complaints, inquiries or requests ([BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf)). 2. Tell clients how to escalate: the circular says a consumer dissatisfied with the handling may escalate to the BSP's Consumer Assistance Mechanism, and that reporting the concern to the institution's own mechanism first is a condition for filing with the BSP ([BSP Circular 1160](https://www.bsp.gov.ph/Regulations/Issuances/2022/1160.pdf)). 3. The BSP's how-to-file page says a consumer escalates through the BSP Online Buddy (BOB) chatbot, reached from the BSP website or the BSP's Facebook page, or, with no access to BOB, by emailing a filled-in Complaint/Inquiry/Reply (CIR) form to consumeraffairs@bsp.gov.ph with proof of the consumer's use of the institution's own mechanism; it directs complaints about financing and lending companies, online lending apps and their collection agencies to the Securities and Exchange Commission (SEC), through the SEC's I-Message Mo portal ([BSP page on how to file a complaint against a BSP-supervised institution](https://www.bsp.gov.ph/Inclusive%20Finance/How-to-file-a-complaint-with-BSP-CAM-Sep2025.pdf)). (checked 2026-12-08)
- **Read:** [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html) · the data privacy reference file and [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · the BSP's consumer redress mechanism standards for account-to-account electronic fund transfers: [BSP MORPS Sec. 1104](https://www.bsp.gov.ph/Regulations/MORPS/MORPS.pdf)

> Quote — [RA 11765 Sec. 8(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> (e) Privacy and Protection of Client Data. - Each financial service provider must respect the
> privacy and protect the data of their clients. Consistent with the provisions of Republic Act No.
> 10173, otherwise known as the "Data Privacy Act of 2012", the financial regulators shall issue
> regulations in coordination with the National Privacy Commission, governing the disclosure of
> client data to a third party.

> Quote — [RA 11765 Sec. 8(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Clients have the right to review their data to ensure that inaccurate or deficient data is
> corrected or amended, refuse the sharing of their information to a third party and request the
> removal of their data from the service provider's system if they no longer wish to use the
> provider's services.

> Quote — [RA 11765 Sec. 8(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> (f) Financial Consumer Protection Assistance Mechanism. - Each financial service provider must
> establish a single consumer assistance mechanism for free assistance to financial consumers on
> financial transactions concerns. This shall include handling of complaints, inquiries and
> requests.

> Quote — [RA 11765 Sec. 8(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> A financial service provider must provide clear information on the actions taken or to be taken on
> a complaint, inquiry or request from a financial consumer. In the case of alleged disputed amount
> or unauthorized transactions, a financial service provider, pending the result of its final
> investigation report, shall suspend the imposition of interest, fees and charges, or provide
> similar reasonable accommodations to the financial consumer.

> Quote — [RA 11765 Sec. 8(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> Financial consumers who are unsatisfied with the financial service provider's handling of their
> complaints, inquiries and requests, may elevate their concerns to the financial regulator which
> has jurisdiction over the financial service provider concerned.

> Quote — [RA 11765 Sec. 8(g)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-008.md)
> (g) Information Security Standards. - Financial service providers shall adopt and implement
> information security standards to ensure the safety and protection of the confidentiality,
> integrity, availability, authenticity, and non-repudiation of the client's information and
> financial transactions and to ensure the data privacy of their clients. The financial regulators
> shall prescribe the minimum information security standards for compliance by all financial service
> providers.

> Quote — [RA 11765 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-012.md)
> SEC. 12. No Waiver of Rights. - No provision of a contract for a financial product or service
> shall be lawful or enforceable if such provision waives or otherwise deprives a client of a legal
> right to sue the financial service provider, receive information, have their complaints addressed
> and resolved, or have their non-public client data protected.

### Supervision of financial service providers: examinations and reports, enforcement actions, and adjudication of civil claims

- **Summary:** Supervised providers must allow regulator examinations during business hours on request; they, their third-party agents and service providers must submit required reports; enforcement includes cease and desist orders without prior hearing on specified grounds, final without a timely hearing request; BSP and SEC adjudicate consumers' capped, purely civil money claims.
- **Obligation:** A supervised financial service provider must afford its financial regulator full opportunity, at any time during business hours when requested, to examine its records and review its systems and procedures, and the regulator may require the provider and its third-party agents and service providers to submit reports or documents as needed; a regulator may take enforcement actions against its supervised providers for noncompliance with the Act and other existing laws pertinent to its jurisdiction and authority, among them restricting excessive or unreasonable interests, fees or charges, disqualifying or suspending the provider's directors, trustees, officers or employees responsible for violations of the Act, its implementing rules or the regulators' orders, imposing fines, suspension, or penalties for any noncompliance with or breach of the Act, its implementing rules or the regulators' orders, accounting and disgorgement of profits obtained or losses avoided as a result of a violation, including reasonable interest, ordered in addition to a fine, suspending a provider's operation in relation to a particular product or service when, in its judgment, based on findings, the provider is violating the Act and its implementing rules, and issuing without prior hearing a cease and desist order against an act or practice that, in its judgment and unless restrained, amounts to fraud or a violation of the Act and those rules or may unjustly cause grave or irreparable injury or prejudice to financial consumers, which becomes final unless the provider asks for a summary hearing within the period Sec. 6(d)(4) sets; and a regulator adjudicates actions as provided under existing laws, and the Bangko Sentral ng Pilipinas (BSP) and the Securities and Exchange Commission (SEC) in particular adjudicate actions arising from or in connection with financial transactions that are purely civil in nature, where the financial consumer's claim is solely for payment or reimbursement of a sum of money up to the ceiling Sec. 6(f) sets, by final and executory decisions that a court may restrain or set aside only on a petition for certiorari for grave abuse of discretion or lack or excess of jurisdiction, filed within the period Sec. 6(f) sets, and may order the payment or reimbursement of the money, issue subpoenas duces tecum, summon witnesses, when appropriate order the examination, search and seizure of all documents, and books of accounts of any entity or person under investigation as may be necessary for the proper disposition of the cases before them, and punish for contempt, both directly and indirectly, in accordance with the Rules of Court.
- **Applies when:** `moves-money`: the product is, or is run by, a financial service provider ([RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)) that a financial regulator supervises, or uses third-party agents or service providers to market or transact.
- **Cite:** [RA 11765 Sec. 6(b) (third paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), [RA 11765 Sec. 6(c) (first paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), [RA 11765 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
- **Agency:** BSP, SEC, IC or CDA, according to which has jurisdiction over the provider (see the regulators obligation above); the BSP and the SEC for the adjudication of civil claims; the courts for certiorari
- **Changes:** none known (checked 2026-12-07). Each regulator's implementing rules are listed in the regulators obligation above; read the current rules there.
- **See a lawyer when:** when a regulator asks to examine your records, systems or procedures, or asks you for reports or documents; when a regulator issues a cease and desist order or suspends a product against you; when a financial consumer files a complaint or a civil claim against you with the BSP or the SEC.
- **In code:** none (outside code) — a regulator's examination of a provider's records, systems and procedures and its requests for reports are handled with the regulator, not in the app's code
- **Steps:** 1. When your financial regulator asks, afford it full opportunity to examine your records and review your systems and procedures at any time during business hours; the Act also lets the regulator compel the production of the books, documents and records it considers necessary (Section 6(b) of the Financial Products and Services Consumer Protection Act on the [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036)). 2. Submit the reports or documents the regulator requires, as needed, of you and of your third-party agents and service providers (Section 6(c), [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036)). 3. If a regulator issues a cease and desist order without a prior hearing, you may ask for a summary hearing within five (5) calendar days from receiving the order, and if you do not the order becomes final (Section 6(d)(4), [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036)). 4. If a financial consumer brings a purely civil claim before the Bangko Sentral ng Pilipinas (BSP) or the Securities and Exchange Commission (SEC) solely for payment or reimbursement of a sum of money not exceeding ₱10,000,000, the decision is final and executory and a court may restrain or set it aside only on a petition for certiorari for grave abuse of discretion or lack or excess of jurisdiction, filed within ten (10) days from receipt of the decision, and for the BSP and the SEC the petition may be filed with the Court of Appeals (Section 6(f), [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036)). (checked 2026-12-08)
- **Read:** [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html) · the rest of Sec. 6, which this file does not restate: oaths and the production of records in examinations in [RA 11765 Sec. 6(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), data from other government agencies in [RA 11765 Sec. 6(c)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md), and consumer redress or complaints handling in [RA 11765 Sec. 6(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)

> Quote — [RA 11765 Sec. 6(b) (third paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> The supervised financial service provider shall afford to its respective financial regulator full
> opportunity to examine its records, and review its systems and procedures, at any time during
> business hours when requested to do so by the financial regulator.

> Quote — [RA 11765 Sec. 6(c) (first paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (c) Market Monitoring. - Financial regulators shall have the authority to require their respective
> supervised financial service providers and their third party agents/service providers to submit
> reports or documents, as needed.

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (d) Enforcement. - Financial regulators shall have the authority to impose enforcement actions on
> their respective supervised financial service providers for noncompliance with this Act and other
> existing laws pertinent to the jurisdiction and authority of the respective financial regulators.
> Such enforcement actions may include the following:

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (1) Restriction on the ability of the supervised financial service provider to continue to collect
> excessive or unreasonable interests, fees or charges, including all other interests, fees and
> charges covered under Republic Act No. 10870, otherwise known as the "Philippine Credit Card
> Industry Regulation Law";

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (2) Disqualification and/or suspension of directors, trustees, officers, or employees of the
> supervised financial service provider responsible for violations of the provisions of this Act,
> its implementing rules and regulations (IRR), or orders of the financial regulators;

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (3) Imposition of fines, suspension, or penalties for any noncompliance with or breach of this
> Act, its IRR, or the orders of the financial regulators;

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (4) Issuance of a cease and desist order to the financial service provider without the necessity
> of a prior hearing if in the financial regulator's judgment, the act or practice, unless
> restrained, amounts to fraud or a violation of the provisions of this Act and its IRR, or may
> unjustly cause grave or irreparable injury or prejudice to financial consumers. The financial
> service provider shall be afforded an opportunity to defend its act or practice in a summary
> hearing before the financial regulator or its designated body, upon request made by the financial
> service provider within five (5) calendar days from its receipt of the order. If no such hearing
> is requested within the said period, the order shall be final. If a hearing is requested by the
> financial service provider, the proceedings shall be conducted summarily without adhering to the
> technical rules of evidence, and all issues shall be determined primarily on the basis of records,
> after which the financial regulator may either reconsider or finalize and execute its order;

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (5) Suspension of operation of any supervised financial service provider in relation toa
> particular financial product or service when in the financial regulator's judgment, based on
> findings, the financial service provider is operating in violation of the provisions of this Act,
> and its IRR; and

> Quote — [RA 11765 Sec. 6(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (6) In any proceedings in which the financial regulators may impose a penalty for noncompliance
> with or breach of this Act and other existing laws under their jurisdiction, the financial
> regulators, in addition to the imposed fine, may enter an order requiring accounting and
> disgorgement of profits obtained, or losses avoided, as a result of a violation of this Act and
> other existing laws, including reasonable interest. The financial regulators are authorized to
> adopt rules, regulations, and orders concerning the creation and operation of a disgorgement fund,
> payment to financial consumers, rate of interest, period of accrual, and such other matters as
> deemed appropriate to implement this provision.

> Quote — [RA 11765 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> (f) Adjudication. - Financial regulators shall have the authority to adjudicate all actions as
> provided under existing laws.

> Quote — [RA 11765 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> The BSP and SEC shall have the authority to adjudicate actions arising from or in connection with
> financial transactions that are purely civil in nature, and the claim or relief prayed for by the
> financial consumer id solely for payment or reimbursement of sum of money not exceeding the amount
> of Ten million pesos (P10,000,000.00). The decision of the financial regulators in the
> adjudication shall be final and executory, and may not be restrained or set aside by the court
> except on petition for certiorari on the ground of grave abuse of discretion, or lack or excess of
> jurisdiction of the financial regulators. The petition for certiorari may only be filed within ten
> (10) days from receipt by the aggrieved party of the decision: Provided, That in the case of BSP
> and SEC, the aggrieved party may file the petition with the Court of Appeals. The adjudicatory
> power shall be exercised by the Head of the concerned financial regulator or a duly authorized
> officer or body: Provided, That in the case of BSP and SEC, the decision of the authorized officer
> or body is not appealable to the Monetary Board or to the Commission en banc, respectively.

> Quote — [RA 11765 Sec. 6(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-006.md)
> The BSP and SEC may order the payment or reimbursement of money which is subject to the action
> filed before them. In the exercise of their adjudicatory powers, they shall have the power to
> issue subpoena duces tecum and summon witnesses to appear in their proceedings and when
> appropriate, order the examination, search and seizure of all documents, and books of accounts of
> any entity or person under investigation as may be necessary for the proper disposition of the
> cases before them. Further, the BSP and SEC shall have the authority to punish for contempt, both
> directly and indirectly, in accordance with the pertinent provisions of and penalties prescribed
> by the Rules of Court.

### Penalties, administrative sanctions and independent civil actions under the Financial Products and Services Consumer Protection Act, and responsibility for representatives and third-party service providers

- **Summary:** Willfully violating the Act or regulators' issuances brings imprisonment, fine or both, reaching responsible directors and staff; regulators may sue for consumers; any violation also brings administrative sanctions on providers, their directors, staff and agents; providers answer for them, and solidarily for accredited third-party service providers, in marketing and transacting.
- **Obligation:** A person who willfully violates the Act, or the rules, regulations, orders or instructions that the financial regulators issue to implement it, is punished by imprisonment, a fine, or both, at the discretion of the court, and where a corporation or juridical entity commits the violation the directors, officers, employees or other officers directly responsible are held liable; without prejudice to the enforcement actions in Sec. 6(d) and the criminal sanctions in Sec. 15, the administrative sanctions in the charters of the financial regulators apply to a financial service provider and its directors, trustees, officers, employees or agents for violating the Act or related rules, regulations, orders or instructions, a further fine tied to profit gained or loss avoided may also be imposed, and the provider's authority to operate in relation to a particular product or service may be suspended or cancelled; a regulator, consistent with public interest and protection of financial consumers, may institute an independent civil action on behalf of aggrieved financial consumers for violations of the Act and its implementing rules, and a civil penalty it obtains or settles is added, on its motion, to a disgorgement fund or other fund for the benefit of the aggrieved financial consumers; and a financial service provider is responsible for the acts or omissions of its directors, trustees, officers, employees or agents in marketing and transacting with financial consumers, and is solidarily liable with accredited third-party service providers for their acts or omissions in marketing and transacting, which may include, but are not limited to, debt collection.
- **Applies when:** `moves-money`: the product is, or is run by, a financial service provider ([RA 11765 Sec. 3(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-003.md)), or uses third-party agents or service providers to market or transact.
- **Cite:** [RA 11765 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-015.md), [RA 11765 Sec. 16 (financial service providers)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-016.md), [RA 11765 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-013.md), [RA 11765 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-017.md)
- **Agency:** BSP, SEC, IC or CDA, according to which has jurisdiction over the provider (see the regulators obligation above); the courts for the penalty of imprisonment or fine
- **Changes:** none known (checked 2026-12-07). Each regulator's implementing rules are listed in the regulators obligation above; read the current rules there.
- **See a lawyer when:** when a regulator alleges a violation of the Act or of its rules, orders or instructions; before you hire or accredit a third party to market, transact or collect debts for you; when a financial consumer claims against you for what a director, officer, employee, agent or third-party service provider did; when a regulator sues on a consumer's behalf.
- **In code:** none (rule) — it states the imprisonment and fines, the administrative sanctions, the independent civil actions and the provider's responsibility for its representatives and third-party service providers, so there is nothing to do in code or to file
- **Read:** [RA 11765](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11765) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95036) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11765_2022.html) · investment fraud, its administrative sanctions and the prescription of actions: [RA 11765 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-011.md), [RA 11765 Sec. 16](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-016.md), [RA 11765 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-014.md)

> Quote — [RA 11765 Sec. 15](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-015.md)
> SEC. 15. Penalties. - Any persons who willfully violates this Act or the rules, regulations,
> orders, or instructions issued by the financial regulators to implement this Act, shall be
> punished by imprisonment of not less than one (1) year, but not more than five (5) years, or by a
> fine of not less than Fifty thousand pesos (P50,000.00) but not more than Two million pesos
> (P2,000,000.00), or both, at the discretion of the court: Provided, That if the violation is
> committed by a corporation or a juridical entity, the directors, officers, employees, or other
> officers who are directly responsible for such violation shall be held liable thereto.

> Quote — [RA 11765 Sec. 16 (financial service providers)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-016.md)
> SEC. 16. Administrative Sanctions. - Without prejudice to the enforcement actions prescribed under
> Section 6(d) of this Act and the criminal sanctions provided under Section 15 of this Act, the
> administrative sanctions of the respective charters of the financial regulators shall be made
> applicable to a financial service provider, its directors, trustees, officers, employees or agents
> for violation of this Act or any related rules, regulations, orders or instructions of financial
> regulators

> Quote — [RA 11765 Sec. 16 (financial service providers)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-016.md)
> Provided, further, That in case profit is gained or loss is avoided as a result of the violation
> of this Act or investment fraud, a fine not more than three (3) times the profit gained or loss
> avoided may also be imposed by the financial regulator

> Quote — [RA 11765 Sec. 16 (financial service providers)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-016.md)
> Provided, finally, That in addition to the administrative sanctions that may be imposed, the
> authority of the financial service provider to operate in relation t a particular financial
> product or service may be suspended or cancelled by the financial regulator.

> Quote — [RA 11765 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-013.md)
> SEC. 13. Liability of a Financial Service Provider on the Acts or Omission of its Authorized
> Representatives. - The financial service provider shall be responsible for the acts or omissions
> of its directors, trustees, officers, employees, or agents in marketing and transacting with
> financial consumers for its financial products or services. The financial service provider shall
> be solidarily liable with accredited third-party service providers for their acts or omissions in
> marketing and transacting, which may include, but not limited to, debt collection, with financial
> consumers for its financial products and services.

> Quote — [RA 11765 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-017.md)
> SEC. 17. Independent Civil Action. - A financial regulator, consistent with public interest and
> protection of financial consumers, is authorized to institute an independent civil action ob
> behalf of aggrieved financial consumers for violations of this Act and its IRR.

> Quote — [RA 11765 Sec. 17](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11765/sec-017.md)
> If any of theses proceedings, the financial regulators obtain a civil penalty against any person
> or entity, or such person or entity agrees to settle such civil penalty, the amount of such civil
> penalty shall on the motion of the financial regulators, be added to and become part of a
> disgorgement fund or other fund established for the benefit of the aggrieved financial consumer.

### Duties of payment system providers under the Anti-OSAEC and Anti-CSAEM Act: any person with direct knowledge reports OSAEC and CSAEM financial activity within 24 hours and 5 days; financial documents on a court order; identification at money transfer and remittance centers

- **Summary:** Among other duties, anyone with direct knowledge of OSAEC or CSAEM financial activity must report suspected related activity or suspicious transactions to DOJ-OOC and AMLC; money transfer and remittance centers must require government ID; violators, and owners, managers, partners, directors and officers complicit or failing to prevent violations, are punished.
- **Obligation:** In addition to the duties specified for internet intermediaries as applicable to internet payment system providers (PSPs), any person who has direct knowledge of any online sexual abuse or exploitation of children (OSAEC) and child sexual abuse or exploitation materials (CSAEM) financial activity has the duty to report any suspected OSAEC and CSAEM-related activity or suspicious transaction to the Department of Justice-Office of Cybercrime (DOJ-OOC) within 24 hours and also to the Anti-Money Laundering Council (AMLC) within 5 days from discovery thereof; law enforcement agencies investigating violations of the Act may require financial intermediaries, internet PSPs, and other financial facilitators to provide financial documents and information upon order of any competent court when it has been established that there is reasonable ground to believe that the transactions to be examined involve prohibited activities under the Act; violations under Sections 4 and 5 of the Act are considered "unlawful activity" under the Anti-Money Laundering Act of 2001, as amended, and are punishable under that Act; money transfer and remittance centers must require individuals transacting with them to present valid government identification cards; and a person found guilty of violating Sec. 9 is punished under Sec. 10 of the Act and, when the offender is a juridical person, the penalty is imposed upon the owner, manager, partner, member of the board of directors and/or any responsible officer of an enterprise who participated in the commission of the crime or knowingly permitted or failed to prevent its commission, and in addition the corporation is fined a minimum of 10% but not more than 30% of its net worth and its license or permit to operate may be revoked.
- **Applies when:** `moves-money`: the product is a payment system provider, an entity engaged in any monetary transaction ([RA 11930 Sec. 3(w)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-003.md)), including an internet payment system provider; the reporting duty binds any person with direct knowledge of the financial activity. Internet payment system providers are internet intermediaries ([RA 11930 Sec. 3(p)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-003.md), item (5)), whose Sec. 9(a) duties ([RA 11930 Sec. 9(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md)) are in the user-content reference file for products that load it; the Sec. 9(c) duty and the penalty for violating Sec. 9 ([RA 11930 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-010.md)) are restated here so a product that only moves money still sees them.
- **Cite:** [RA 11930 Sec. 9(c) (first paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md), [RA 11930 Sec. 9(c) (second paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md), [RA 11930 Sec. 9(c) (fourth paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md), [RA 11930 Sec. 9(c) (fifth paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md), [RA 11930 Sec. 10 (Sec. 9 paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-010.md), [RA 11930 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-011.md)
- **Agency:** DOJ-OOC and the AMLC, to which the reports go; the competent court that orders production of financial documents
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 11930 Sec. 41](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-041.md) provides for them; this file does not restate them.
- **See a lawyer when:** before you build a process for reporting suspicious transactions to the DOJ-OOC and the AMLC; when you learn of financial activity that may relate to OSAEC or CSAEM; when you receive a court order for financial documents; before you decide what identification your product requires from the people who send or receive money through it; when you receive a notice, a subpoena or a charge that refers to Sec. 9 or Sec. 10.
- **In code:** for a payment system provider, including an internet payment system provider, and for any person with direct knowledge of online sexual abuse or exploitation of children (OSAEC) and child sexual abuse or exploitation materials (CSAEM) financial activity: a way to flag a suspected OSAEC or CSAEM-related activity or transaction with the time it was discovered, and a report status for each of the two reports (to the Department of Justice-Office of Cybercrime (DOJ-OOC) within 24 hours, and to the Anti-Money Laundering Council (AMLC) within 5 days from discovery); a way to export the financial documents and information on a transaction when a competent court orders it; and, for a money transfer or remittance center, a step that requires the individual to present a valid government identification card before the transfer or remittance goes through, with a record that one was presented
- **Steps:** 1. Report any suspected online sexual abuse or exploitation of children (OSAEC) or child sexual abuse or exploitation materials (CSAEM) related activity or suspicious transaction to the Department of Justice-Office of Cybercrime (DOJ-OOC) within 24 hours, and also to the Anti-Money Laundering Council (AMLC) within 5 days from discovery: the Act puts this duty on any person who has direct knowledge of the financial activity (Section 9(c) of the Anti-OSAEC and Anti-CSAEM Act on the [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95572)). The Act names no form or channel for these reports, and no Department of Justice or AMLC page describing the process is linked here; read Section 9(c) of the Act, linked in this step, before relying on it. 2. Provide financial documents and information when a competent court orders it: law enforcement agencies investigating violations of the Act may require financial intermediaries, internet payment system providers and other financial facilitators to provide them, once it is established that there is reasonable ground to believe that the transactions to be examined involve prohibited activities under the Act (Section 9(c), [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95572)). 3. A money transfer or remittance center must require individuals transacting with it to present valid government identification cards, and the Act has the Department of the Interior and Local Government and the AMLC promulgate the rules that implement this (Section 9(c), [E-Library page of the Act](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95572)). (checked 2026-12-08)
- **Read:** [RA 11930](https://github.com/lexifina/philippines-law/tree/main/ra/2022/11930) · [E-Library page](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/95572) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2022/ra_11930_2022.html) · payment system provider and internet intermediary definitions: [RA 11930 Sec. 3(w)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-003.md), [RA 11930 Sec. 3(p)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-003.md) · the duties of internet intermediaries, which include internet payment system providers, are in the user-content reference file: [RA 11930 Sec. 9(a)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md) · the penalty and forfeiture sections: [RA 11930 Sec. 10](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-010.md), [RA 11930 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-013.md) · the rest of the section, including law enforcement inquiry into deposits and the rule-making by the Department of the Interior and Local Government and the AMLC: [RA 11930 Sec. 9](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md) · the Anti-Money Laundering Act: [RA 9160](https://github.com/lexifina/philippines-law/tree/main/ra/2001/9160)

> Quote — [RA 11930 Sec. 9(c) (first paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md)
> (c) Duties of PSPs. In addition to the duties specified for internet intermediaries as applicable to
> internet PSPs, any person who has direct knowledge of any OSAEC and CSAEM financial activity shall
> have the duty to report any suspected OSAEC and CSAEM-related activity or suspicious transaction to
> the DOJ-OOC within twenty-four (24) hours and they shall also have the duty to report to the
> Anti-Money Laundering Council (AMLC), within five (5) days from discovery thereof.

> Quote — [RA 11930 Sec. 9(c) (second paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md)
> Law enforcement agencies investigating violations of this Act may require financial intermediaries,
> internet PSPs, and other financial facilitators to provide financial documents and information upon
> order of any competent court when it has been established that there is reasonable ground to believe
> that the transactions to be examined involve prohibited activities under this Act.

> Quote — [RA 11930 Sec. 9(c) (fourth paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md)
> Violations under Sections 4 and 5 of this Act shall be considered as "unlawful activity" under
> Section 3 (i) of Republic Act No. 9160, otherwise known as the "Anti-Money Laundering Act of 2001,"
> as amended, and shall be punishable under the said Act.

> Quote — [RA 11930 Sec. 9(c) (fifth paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-009.md)
> Money transfer and remittance centers shall require individuals transacting with them to present
> valid government identification cards.

> Quote — [RA 11930 Sec. 3(w)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-003.md)
> (w) Payment system provider (PSP) refers to an entity engaged in any monetary transaction which
> includes banks, fiat or digital money service businesses including cryptocurrencies, credit card
> companies and other financial institutions;

> Quote — [RA 11930 Sec. 10 (Sec. 9 paragraph)](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-010.md)
> Any person found guilty of violating Section 9 of this Act shall suffer the penalty of prision mayor
> in its medium period and a fine of not less than One million two hundred thousand pesos
> (P1,200,000.00) but not more than Two million pesos (P2,000,000.00) for the first offense. In case
> of subsequent offense, the penalty shall be a fine of not less than Two million pesos
> (P2,000,000.00) but not more than Three million pesos (P3,000,000.00) and revocation of its license
> or franchise to operate and the immediate closure of the establishment, when applicable.

> Quote — [RA 11930 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2022/11930/sec-011.md)
> SECTION 11. Juridical Persons. — If the offender is a juridical person, the penalty shall be imposed
> upon the owner, manager, partner, member of the board of directors and/or any responsible officer of
> an enterprise who participated in the commission of the crime or shall have knowingly permitted or
> failed to prevent its commission. In addition, the corporation shall be fined a minimum of ten
> percent (10%) but not more than thirty percent (30%) of its net worth and its respective license or
> permit to operate may be revoked.
