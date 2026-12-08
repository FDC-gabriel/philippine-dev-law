---
area: personal-data
last-checked: 2026-12-08
reviewed-by: []
sources:
  - RA 10173
  - RA 10173 IRR
  - NPC Circular 16-03
  - NPC Circular 2022-04
---

# Personal data

What [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173), the Data Privacy Act of 2012, its Implementing Rules and Regulations (IRR) and the National Privacy Commission (NPC) circulars require of a product that processes information identifying people. It loads for the traits `personal-info`, `location`, `people-media` and `minors`; the Act's text is quoted as first enacted, and no amending act was found in the law database's record (checked 2026-12-07) or on LawPhil's page for the Act (checked 2026-12-01).

### Meet a lawful-processing condition before processing personal information

- **Summary:** Personal information may be processed only if no law otherwise prohibits it and a listed condition exists, such as freely given, specific, informed and documented consent; every other condition has its own limits.
- **Obligation:** Personal information may be processed only if not otherwise prohibited by law and when at least one of these conditions exists: the data subject has given consent; the processing is necessary and related to the fulfillment of a contract with the data subject, or to taking steps at the data subject's request before entering into a contract; it is necessary for compliance with a legal obligation to which the controller is subject; it is necessary to protect vitally important interests of the data subject, including life and health; it is necessary to respond to a national emergency, to comply with the requirements of public order and safety, or to fulfill functions of public authority, which necessarily includes processing personal data to fulfill its mandate; or it is necessary for the legitimate interests pursued by the controller or by a third party or parties to whom the data is disclosed, except where those interests are overridden by fundamental rights and freedoms of the data subject which require protection under the Philippine Constitution; where consent is relied on, it is a freely given, specific, informed indication of will, evidenced by written, electronic or recorded means, and an agent specifically authorized by the data subject may give it on their behalf.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-12.md), [RA 10173 Sec. 3(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). The NPC's guidelines on consent and on legitimate interest are listed under Read. Implementing rules: [RA 10173 IRR Sec. 21](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you start processing personal information for a new purpose; before you rely on legitimate interests as the condition; when a user or the NPC disputes the condition you rely on.
- **In code:** before the first write of personal information, a recorded lawful basis for processing it: where consent is the basis relied on, an opt-in checkbox or screen at sign-up that says in plain words what the user agrees to and for which purpose, and a stored consent record with the time and the wording shown; where the basis is a contract with the user, a legal obligation, the user's vital interests, a function of public authority or the legitimate interests of the controller or of a third party, a note in the code or configuration naming that basis for each kind of personal information collected
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Guidelines on Consent (NPC Circular 2023-04)](https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf) · [Guidelines on Legitimate Interest (NPC Circular 2023-07)](https://privacy.gov.ph/wp-content/uploads/2024/01/NPC-Circular-No.-2023-07_Guidelines-on-Legitimate-Interest_13-December-2023.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 12](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-12.md)
> The processing of personal information shall be permitted only if not otherwise prohibited by law,
> and when at least one of the following conditions exists: (a) The data subject has given his or her
> consent; (b) The processing of personal information is necessary and is related to the fulfillment
> of a contract with the data subject or in order to take steps at the request of the data subject
> prior to entering into a contract; (c) The processing is necessary for compliance with a legal
> obligation to which the personal information controller is subject; (d) The processing is necessary
> to protect vitally important interests of the data subject, including life and health; (e) The
> processing is necessary in order to respond to national emergency, to comply with the requirements
> of public order and safety, or to fulfill functions of public authority which necessarily includes
> the processing of personal data for the fulfillment of its mandate; or (f) The processing is
> necessary for the purposes of the legitimate interests pursued by the personal information
> controller or by a third party or parties to whom the data is disclosed, except where such interests
> are overridden by fundamental rights and freedoms of the data subject which require protection under
> the Philippine Constitution.

> Quote — [RA 10173 Sec. 3(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
> Consent of the data subject refers to any freely given, specific, informed indication of will,
> whereby the data subject agrees to the collection and processing of personal information about
> and/or relating to him or her. Consent shall be evidenced by written, electronic or recorded means.
> It may also be given on behalf of the data subject by an agent specifically authorized by the data
> subject to do so.

### Follow the processing principles: declared purpose, accuracy, proportionality, limited retention

- **Summary:** The controller must ensure personal information is collected for declared, legitimate purposes, processed only compatibly with them, fairly and lawfully, accurate, adequate, not excessive, and retained and kept identifiable only on the Act's stated grounds.
- **Obligation:** The processing of personal information is allowed subject to compliance with the Act and other laws allowing disclosure of information to the public and to adherence to the principles of transparency, legitimate purpose and proportionality, and personal information must be: collected for specified and legitimate purposes determined and declared before, or as soon as reasonably practicable after, collection and later processed only in a way compatible with those purposes; processed fairly and lawfully; accurate, relevant and, where necessary for the purposes of the processing, kept up to date, with inaccurate or incomplete data rectified, supplemented, destroyed or its further processing restricted; adequate and not excessive in relation to the purposes; retained only for as long as necessary for the fulfillment of the purposes, for the establishment, exercise or defense of legal claims, for legitimate business purposes, or as provided by law; and kept in a form which permits identification of data subjects for no longer than necessary for the purposes, except that information collected for other purposes may be processed for historical, statistical or scientific purposes and, in cases laid down in law, stored for longer periods if those laws guarantee adequate safeguards; the controller must ensure that these principles are implemented.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-11.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 17-19](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you use collected data for a purpose you did not declare; before you set how long data is kept, including after an account is closed; when a user or the NPC disputes your stated purpose or retention.
- **In code:** for each field or kind of personal information collected, a purpose stated to the user before collection or as soon as reasonably practicable after it, collection limited to the fields that purpose needs, a way for users to correct or update their data, and a retention rule (a deletion or anonymization job, or a retention period in configuration) that removes the data, or stops it from identifying the person, once it is no longer needed for the purpose, for a legal claim, for a legitimate business purpose or as the law requires
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-11.md)
> The processing of personal information shall be allowed, subject to compliance with the requirements
> of this Act and other laws allowing disclosure of information to the public and adherence to the
> principles of transparency, legitimate purpose and proportionality.

> Quote — [RA 10173 Sec. 11](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-11.md)
> Collected for specified and legitimate purposes determined and declared before, or as soon as
> reasonably practicable after collection, and later processed in a way compatible with such declared,
> specified and legitimate purposes only; (b) Processed fairly and lawfully; (c) Accurate, relevant
> and, where necessary for purposes for which it is to be used the processing of personal information,
> kept up to date; inaccurate or incomplete data must be rectified, supplemented, destroyed or their
> further processing restricted; (d) Adequate and not excessive in relation to the purposes for which
> they are collected and processed; (e) Retained only for as long as necessary for the fulfillment of
> the purposes for which the data was obtained or for the establishment, exercise or defense of legal
> claims, or for legitimate business purposes, or as provided by law; and (f) Kept in a form which
> permits identification of data subjects for no longer than is necessary for the purposes for which
> the data were collected and processed: Provided, That personal information collected for other
> purposes may lie processed for historical, statistical or scientific purposes, and in cases laid
> down in law may be stored for longer periods: Provided, further, That adequate safeguards are
> guaranteed by said laws authorizing their processing. The personal information controller must
> ensure implementation of personal information processing principles set out herein.

### Process sensitive personal information only in the cases the Act allows

- **Summary:** Processing sensitive personal information (for example about health or age) or privileged information is prohibited except in the cases the Act lists; each case has its own conditions, so expand to read them.
- **Obligation:** The processing of sensitive personal information (information about race, ethnic origin, marital status, age, color, or religious, philosophical or political affiliations; about health, education, genetic or sexual life, or any proceeding for an offense committed or alleged, its disposal or the sentence of any court; issued by government agencies peculiar to an individual, including but not limited to social security numbers, previous or current health records, licenses or their denials, suspension or revocation, and tax returns; or specifically established by an executive order or an act of Congress to be kept classified) and of privileged information is prohibited except in these cases: consent specific to the purpose given before the processing or, for privileged information, consent given before processing by all parties to the exchange; processing provided for by existing laws and regulations that guarantee protection of the information, where those laws do not require consent; processing necessary to protect the life and health of the data subject or another person when the data subject is not legally or physically able to express consent before the processing; processing necessary to achieve the lawful and noncommercial objectives of public organizations and their associations, confined to the bona fide members of those organizations or associations, without transfer of the information to third parties and with the data subject's consent obtained before processing; processing necessary for medical treatment by a medical practitioner or medical treatment institution that ensures an adequate level of protection; or processing necessary to protect lawful rights and interests in court proceedings, to establish, exercise or defend legal claims, or when provided to government or public authority.
- **Applies when:** `personal-info`, `minors`: the product processes any category listed in Sec. 3(l), which names age.
- **Cite:** [RA 10173 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-13.md), [RA 10173 Sec. 3(l)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 22](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you process any category listed in Sec. 3(l), such as health data, government ID numbers or age; before you rely on a Sec. 13 case other than consent; when the NPC contacts you about sensitive personal information.
- **In code:** if the product processes sensitive personal information (race, ethnic origin, marital status, age, color, religious, philosophical or political affiliation; health, education, genetic or sexual life; offense proceedings; or government-issued identifiers such as social security numbers, licenses and tax returns): a consent step specific to that purpose, shown before the data is saved, with a stored consent record, and the sensitive fields marked as such in the data model; where the product relies on a law, medical treatment, protection of life and health, or legal claims instead of consent, a note naming that case
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Guidelines on Consent (NPC Circular 2023-04)](https://privacy.gov.ph/wp-content/uploads/2023/11/NPC-Circular-No.-2023-04_Guidelines-on-Consent_07Nov2023.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 13](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-13.md)
> The processing of sensitive personal information and privileged information shall be prohibited,
> except in the following cases: (a) The data subject has given his or her consent, specific to the
> purpose prior to the processing, or in the case of privileged information, all parties to the
> exchange have given their consent prior to processing; (b) The processing of the same is provided
> for by existing laws and regulations: Provided, That such regulatory enactments guarantee the
> protection of the sensitive personal information and the privileged information: Provided, further,
> That the consent of the data subjects are not required by law or regulation permitting the
> processing of the sensitive personal information or the privileged information; (c) The processing
> is necessary to protect the life and health of the data subject or another person, and the data
> subject is not legally or physically able to express his or her consent prior to the processing; (d)
> The processing is necessary to achieve the lawful and noncommercial objectives of public
> organizations and their associations: Provided, That such processing is only confined and related to
> the bona fide members of these organizations or their associations: Provided, further, That the
> sensitive personal information are not transferred to third parties: Provided, finally, That consent
> of the data subject was obtained prior to processing; (e) The processing is necessary for purposes
> of medical treatment, is carried out by a medical practitioner or a medical treatment institution,
> and an adequate level of protection of personal information is ensured; or (f) The processing
> concerns such personal information as is necessary for the protection of lawful rights and interests
> of natural or legal persons in court proceedings, or the establishment, exercise or defense of legal
> claims, or when provided to government or public authority.

> Quote — [RA 10173 Sec. 3(l)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-03.md)
> Sensitive personal information refers to personal information: (1) About an individual's race,
> ethnic origin, marital status, age, color, and religious, philosophical or political affiliations;
> (2) About an individual's health, education, genetic or sexual life of a person, or to any
> proceeding for any offense committed or alleged to have been committed by such person, the disposal
> of such proceedings, or the sentence of any court in such proceedings; (3) Issued by government
> agencies peculiar to an individual which includes, but not limited to, social security numbers,
> previous or cm-rent health records, licenses or its denials, suspension or revocation, and tax
> returns; and (4) Specifically established by an executive order or an act of Congress to be kept
> classified.

### Furnish data subjects the listed information before their data enters your processing system

- **Summary:** Data subjects are entitled to be informed of processing and furnished the listed details before their data enters the controller's system or at the next practical opportunity, subject to the Act's exceptions.
- **Obligation:** A data subject is entitled to be informed whether their personal information shall be, is being or has been processed, and to be furnished, before it enters the processing system of the controller or at the next practical opportunity (subject to the proviso to Sec. 16(b)), with: a description of the information to be entered; the purposes for which it is or is to be processed; the scope and method of processing; the recipients or classes of recipients to whom it is or may be disclosed; the methods used for automated access, if the data subject allows it, and the extent to which that access is authorized; the identity and contact details of the controller or its representative; the period for which it will be stored; and the existence of the data subject's rights to access and correction and to lodge a complaint before the NPC; information supplied or declared to the data subject on these matters may not be amended without prior notification of the data subject.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 16(a)-(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). [RA 10173 IRR Sec. 34](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) lists further items to be furnished, such as the basis of processing when it is not consent; read it for the full list.
- **See a lawyer when:** before you skip the notice by relying on the proviso to Sec. 16(b) (a subpoena, obvious purposes, a contract or service, employment or a legal obligation); before you change purposes, recipients or retention that users were told about; when the product is child-facing.
- **In code:** a privacy notice shown or linked before personal information is first entered, or at the next practical opportunity, that lists a description of the information collected, the purposes, the scope and method of processing, the recipients or classes of recipients, the methods of automated access and their extent, the identity and contact details of the controller, the period the data is stored, and the rights to access, to correction and to lodge a complaint with the National Privacy Commission (NPC), and a notice to users before any of those declared items change
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Guidelines on Child-Oriented Transparency (NPC Advisory 2024-03)](https://privacy.gov.ph/wp-content/uploads/2024/12/Advisory-2024.12.17-Guidelines-on-Child-Oriented-Transparency-w-SGD.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 16(a)-(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)
> The data subject is entitled to: (a) Be informed whether personal information pertaining to him or
> her shall be, are being or have been processed; (b) Be furnished the information indicated hereunder
> before the entry of his or her personal information into the processing system of the personal
> information controller, or at the next practical opportunity: (1) Description of the personal
> information to be entered into the system; (2) Purposes for which they are being or are to be
> processed; (3) Scope and method of the personal information processing; (4) The recipients or
> classes of recipients to whom they are or may be disclosed; (5) Methods utilized for automated
> access, if the same is allowed by the data subject, and the extent to which such access is
> authorized; (6) The identity and contact details of the personal information controller or its
> representative; (7) The period for which the information will be stored; and (8) The existence of
> their rights, i.e., to access, correction, as well as the right to lodge a complaint before the
> Commission. Any information supplied or declaration made to the data subject on these matters shall
> not be amended without prior notification of data subject: Provided, That the notification under
> subsection (b) shall not apply should the personal information be needed pursuant to a subpoena or
> when the collection and processing are for obvious purposes, including when it is necessary for the
> performance of or in relation to a contract or service or when necessary or desirable in the context
> of an employer-employee relationship, between the collector and the data subject, or when the
> information is being collected and processed as a result of legal obligation;

### Give data subjects reasonable access on demand and correct disputed inaccuracies

- **Summary:** Data subjects are entitled to reasonable access on demand to the listed details about their processed information; they may dispute an inaccuracy and have it corrected immediately unless the request is vexatious or otherwise unreasonable.
- **Obligation:** A data subject is entitled to reasonable access, upon demand, to the contents of their processed personal information, the sources from which it was obtained, the names and addresses of its recipients, the manner by which it was processed, the reasons for its disclosure to recipients, information on automated processes where the data will or is likely to be the sole basis for any decision significantly affecting the data subject, the date it was last accessed and modified, and the designation, name or identity and address of the controller; and to dispute an inaccuracy or error and have the controller correct it immediately and accordingly, unless the request is vexatious or otherwise unreasonable; where the information has been corrected, the controller must ensure the accessibility of both the new and the retracted information and their simultaneous receipt by recipients, and third parties who previously received the information must be informed of its inaccuracy and rectification upon the data subject's reasonable request.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product holds personal information about a person who can make a request.
- **Cite:** [RA 10173 Sec. 16(c)-(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 34](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** a request for access or correction arrives; before you refuse a request as vexatious or unreasonable; when the NPC forwards a complaint.
- **In code:** for a user whose personal information the product holds: a way to ask for access to it (a settings page, an export or a request form) that shows the contents of the data, its sources, the names and addresses of its recipients, how it was processed, the reasons for disclosing it to recipients, information on automated processes where the data is likely to be the sole basis of a decision significantly affecting the user, the date it was last accessed and modified, and the identity and address of the controller; and a way to dispute an inaccuracy and have it corrected (an edit form or a request) that keeps both the new and the retracted information and lets earlier recipients be told of the correction when the user asks
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 16(c)-(d)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)
> Reasonable access to, upon demand, the following: (1) Contents of his or her personal information
> that were processed; (2) Sources from which personal information were obtained; (3) Names and
> addresses of recipients of the personal information; (4) Manner by which such data were processed;
> (5) Reasons for the disclosure of the personal information to recipients; (6) Information on
> automated processes where the data will or likely to be made as the sole basis for any decision
> significantly affecting or will affect the data subject; (7) Date when his or her personal
> information concerning the data subject were last accessed and modified; and (8) The designation, or
> name or identity and address of the personal information controller; (d) Dispute the inaccuracy or
> error in the personal information and have the personal information controller correct it
> immediately and accordingly, unless the request is vexatious or otherwise unreasonable. If the
> personal information have been corrected, the personal information controller shall ensure the
> accessibility of both the new and the retracted information and the simultaneous receipt of the new
> and the retracted information by recipients thereof: Provided, That the third parties who have
> previously received such processed personal information shall he informed of its inaccuracy and its
> rectification upon reasonable request of the data subject;

### Let data subjects suspend, withdraw, block, remove or destroy their data, and take a copy

- **Summary:** Data subjects may suspend, withdraw or order blocking, removal or destruction of their data on substantial proof of listed grounds, and may obtain a copy of data processed electronically in a structured, commonly used format.
- **Obligation:** A data subject is entitled to suspend, withdraw or order the blocking, removal or destruction of their personal information from the controller's filing system upon discovery and substantial proof that it is incomplete, outdated, false, unlawfully obtained, used for unauthorized purposes or no longer necessary for the purposes for which it was collected, in which case the controller may notify third parties who previously received the information; and, where personal information is processed by electronic means and in a structured and commonly used format, the data subject has the right to obtain from the controller a copy of the data undergoing processing in an electronic or structured format that is commonly used and allows further use, and the NPC may specify that format and the technical standards, modalities and procedures for its transfer.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product holds personal information about a person who can make a request.
- **Cite:** [RA 10173 Sec. 16(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md), [RA 10173 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-18.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 34](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735), [RA 10173 IRR Sec. 36](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** a person demands removal of data you must keep for another law or a legal claim; when a person claims their data was unlawfully obtained or used for an unauthorized purpose; when the NPC specifies a portability format.
- **In code:** a way for a user to ask to suspend, withdraw, block, remove or destroy their personal information (an account-deletion or data-removal request, and a block flag that stops further processing) on the grounds the law lists: incomplete, outdated, false, unlawfully obtained, used for unauthorized purposes or no longer necessary for the purposes it was collected for; and an export of the user's data in an electronic or structured, commonly used format (for example JSON or CSV)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 16(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-16.md)
> Suspend, withdraw or order the blocking, removal or destruction of his or her personal information
> from the personal information controller's filing system upon discovery and substantial proof that
> the personal information are incomplete, outdated, false, unlawfully obtained, used for unauthorized
> purposes or are no longer necessary for the purposes for which they were collected. In this case,
> the personal information controller may notify third parties who have previously received such
> processed personal information;

> Quote — [RA 10173 Sec. 18](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-18.md)
> The data subject shall have the right, where personal information is processed by electronic means
> and in a structured and commonly used format, to obtain from the personal information controller a
> copy of data undergoing processing in an electronic or structured format, which is commonly used and
> allows for further use by the data subject. The Commission may specify the electronic format
> referred to above, as well as the technical standards, modalities and procedures for their transfer.

### Implement reasonable security measures

- **Summary:** A controller must implement reasonable and appropriate organizational, physical and technical measures and ensure its processors do too; its employees, agents and representatives involved in processing must keep non-public personal information strictly confidential, even after leaving or changing roles.
- **Obligation:** A personal information controller must implement reasonable and appropriate organizational, physical and technical measures intended to protect personal information against any accidental or unlawful destruction, alteration and disclosure and any other unlawful processing, and against natural dangers such as accidental loss or destruction and human dangers such as unlawful access, fraudulent misuse, unlawful destruction, alteration and contamination; the appropriate level of security must take into account the nature of the personal information, the risks represented by the processing, the size of the organization and complexity of its operations, current data privacy best practices and the cost of security implementation; subject to NPC guidelines, the measures must include safeguards to protect its computer network against accidental, unlawful or unauthorized usage or interference with or hindering of their functioning or availability, a security policy for the processing of personal information, a process for identifying and accessing reasonably foreseeable vulnerabilities in its computer networks and for taking preventive, corrective and mitigating action against security incidents that can lead to a security breach, and regular monitoring for security breaches with a process for taking the same action; the controller must further ensure that third parties processing personal information on its behalf implement these security measures; and its employees, agents or representatives involved in the processing must operate and hold personal information under strict confidentiality if it is not intended for public disclosure, an obligation that continues even after leaving the public service, transfer to another position or upon termination of employment or contractual relations.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes information that identifies a person.
- **Cite:** [RA 10173 Sec. 20(a)-(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Sec. 20(c) makes the measures subject to NPC guidelines; the NPC's circular on the security of personal data is listed under Read. Implementing rules: [RA 10173 IRR Sec. 25-29](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** before you store any sensitive personal information; when an intrusion or leak is suspected (see the breach duty); when a customer or the NPC asks for your security policies.
- **In code:** safeguards sized to the nature of the personal information, the risks of the processing, the size and complexity of the operation and the cost: access control so that only the staff and services that need personal information can read it, authentication on every route that returns it, encryption of personal information in transit and at rest, network safeguards (a firewall or an allow-list of what can reach the database), logging and alerts that detect unauthorized access or a breach, a routine for finding and fixing known vulnerabilities (dependency updates and patches), backups with a tested restore, and no personal information in logs, error messages, public storage or source control
- **Steps:** 1. Put the organizational measures in place: designate an individual to function as the data protection officer, compliance officer or otherwise be accountable for compliance; adopt data protection policies covering organizational, physical and technical safeguards and review and document them regularly; keep records of processing activities (purposes, data categories, recipients, data flows, retention limits, security measures and contact details); and use contracts that require processors to apply equivalent security (Section 26 of the Implementing Rules and Regulations (IRR) on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. Manage the people who handle personal data: select and supervise them, bind them to confidentiality that continues after they leave, and train them on privacy and security (Section 26, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. Apply the physical measures: monitor and limit access to the rooms, workstations or facilities where personal data is processed, and set policies for the transfer, removal, disposal and reuse of electronic media (Section 27, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 4. Adopt a security policy for processing personal data and regularly test, assess and evaluate the effectiveness of the technical measures (Section 28, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). The National Privacy Commission's (NPC) own process page is not linked here; read NPC Circular 2023-06 on the security of personal data, linked in this obligation's Read field, before relying on these steps. (checked 2026-12-08)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Security of Personal Data in the Government and the Private Sector (NPC Circular 2023-06)](https://privacy.gov.ph/wp-content/uploads/2024/03/NPC-Circular-Repeal-16-01-Signed.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 20(a)-(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
> The personal information controller must implement reasonable and appropriate organizational,
> physical and technical measures intended for the protection of personal information against any
> accidental or unlawful destruction, alteration and disclosure, as well as against any other unlawful
> processing. (b) The personal information controller shall implement reasonable and appropriate
> measures to protect personal information against natural dangers such as accidental loss or
> destruction, and human dangers such as unlawful access, fraudulent misuse, unlawful destruction,
> alteration and contamination.

> Quote — [RA 10173 Sec. 20(a)-(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
> The determination of the appropriate level of security under this section must take into account the
> nature of the personal information to be protected, the risks represented by the processing, the
> size of the organization and complexity of its operations, current data privacy best practices and
> the cost of security implementation. Subject to guidelines as the Commission may issue from time to
> time, the measures implemented must include: (1) Safeguards to protect its computer network against
> accidental, unlawful or unauthorized usage or interference with or hindering of their functioning or
> availability; (2) A security policy with respect to the processing of personal information; (3) A
> process for identifying and accessing reasonably foreseeable vulnerabilities in its computer
> networks, and for taking preventive, corrective and mitigating action against security incidents
> that can lead to a security breach; and (4) Regular monitoring for security breaches and a process
> for taking preventive, corrective and mitigating action against security incidents that can lead to
> a security breach. (d) The personal information controller must further ensure that third parties
> processing personal information on its behalf shall implement the security measures required by this
> provision.

> Quote — [RA 10173 Sec. 20(a)-(e)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
> The employees, agents or representatives of a personal information controller who are involved in
> the processing of personal information shall operate and hold personal information under strict
> confidentiality if the personal information are not intended for public disclosure. This obligation
> shall continue even after leaving the public service, transfer to another position or upon
> termination of employment or contractual relations.

### Notify the NPC and affected people of a qualifying breach

- **Summary:** A controller must promptly notify the NPC and affected people when sensitive personal information or data usable for identity fraud is reasonably believed acquired by an unauthorized person and the controller or NPC believes a real risk of serious harm likely; concealing such a breach, even by omission, is penalized.
- **Obligation:** A personal information controller must promptly notify the NPC and affected data subjects when sensitive personal information, or other information that may, under the circumstances, be used to enable identity fraud, is reasonably believed to have been acquired by an unauthorized person and the controller or the NPC believes that the unauthorized acquisition is likely to give rise to a real risk of serious harm to any affected data subject; the notification must at least describe the nature of the breach, the sensitive personal information possibly involved and the measures taken by the entity to address the breach, and may be delayed only to the extent necessary to determine the scope of the breach, to prevent further disclosures or to restore reasonable integrity to the information and communications system; in evaluating if notification is unwarranted the NPC may take into account the controller's compliance with Sec. 20 and good faith in the acquisition of the information, may, in its reasonable judgment, exempt a controller where notification would not be in the public interest or in the interests of the affected data subjects, and may authorize postponement where notification may hinder the progress of a criminal investigation related to a serious breach; concealing a breach involving sensitive personal information, intentionally or by omission, after having knowledge of the obligation to notify is penalized under Sec. 30.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product holds personal information and a breach of it is suspected or has happened.
- **Cite:** [RA 10173 Sec. 20(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md), [RA 10173 Sec. 30](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-30.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). The Act's text sets no fixed deadline, report form or procedure; see [RA 10173 IRR Sec. 38-42](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) (data breach notification) and [NPC Circular 16-03](https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf), which governs personal data breach management by its title; read the current rules there.
- **See a lawyer when:** an unauthorized acquisition of sensitive personal information, or of data usable for identity fraud, is suspected or confirmed, before you decide whether notification is required or whether to delay it; when the NPC contacts you about a breach.
- **In code:** for a product that holds personal information: a security incident log that records every incident and breach with its facts, its effects and the action taken, whether or not notification is needed; and, where sensitive personal information, or other information that may, under the circumstances, be used to enable identity fraud, is reasonably believed to have been acquired by an unauthorized person and that is likely to give rise to a real risk of serious harm to an affected data subject, a breach record that stores when the operator knew of the breach or reasonably believed it had occurred, which sensitive personal information or identity-fraud data may be involved and the measures taken, and a way to notify the affected users (an email or in-app notice) that says what happened, which sensitive personal information may be involved and what has been done about it, sent within 72 hours upon knowledge of, or reasonable belief that, a personal data breach requiring notification has occurred (Section 38 of the Implementing Rules and Regulations (IRR); the Act itself says promptly and sets no fixed deadline)
- **Steps:** 1. Decide whether the breach must be notified: the IRR says the National Privacy Commission (NPC) and the affected data subjects are notified when sensitive personal information, or other information that may enable identity fraud, is reasonably believed to have been acquired by an unauthorized person and that is likely to give rise to a real risk of serious harm to an affected data subject (Section 38 of the Implementing Rules and Regulations (IRR) on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. Notify within 72 hours: the IRR says the notice goes to the NPC and the affected data subjects within seventy-two (72) hours upon knowledge of, or reasonable belief that, a personal data breach requiring notification has occurred (Section 38, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. Notify with the contents the IRR requires, describing the nature of the breach, the personal data possibly involved and the measures taken to address it, with the steps taken to reduce the harm and the contact details of your representatives; delay only as needed to determine the scope of the breach, prevent further disclosures or restore system integrity (Sections 39 and 40, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). Submit a written or electronic report to the NPC, document every security incident and breach, including those that need no notification, and submit a general summary of the reports to the NPC annually (Section 41, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 4. Use the NPC's report templates: its Advisory 18-01 provides the annual security incident report (Annex A for a personal information controller), the notification to the NPC (Annex C) and the notification to data subjects (Annex D), says security incident reports are kept on the premises of the controller, and says that not submitting the required annual reports creates the presumption that no incident or breach occurred in the period ([NPC Advisory No. 18-01 on the E-Library](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/90575)). The NPC's own process page is not linked here; read NPC Circular 16-03 on personal data breach management, linked in this obligation's Read field, before relying on these steps. (checked 2026-12-08)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [NPC Circular 16-03 (Personal Data Breach Management)](https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf) · [RA 10173 IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) · [NPC's annotated IRR (as amended)](https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 20(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
> The personal information controller shall promptly notify the Commission and affected data subjects
> when sensitive personal information or other information that may, under the circumstances, be used
> to enable identity fraud are reasonably believed to have been acquired by an unauthorized person

> Quote — [RA 10173 Sec. 20(f)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-20.md)
> such unauthorized acquisition is likely to give rise to a real risk of serious harm to any affected
> data subject. The notification shall at least describe the nature of the breach, the sensitive
> personal information possibly involved, and the measures taken by the entity to address the breach.
> Notification may be delayed only to the extent necessary to determine the scope of the breach, to
> prevent further disclosures, or to restore reasonable integrity to the information and
> communications system. (1) In evaluating if notification is unwarranted, the Commission may take
> into account compliance by the personal information controller with this section and existence of
> good faith in the acquisition of personal information. (2) The Commission may exempt a personal
> information controller from notification where, in its reasonable judgment, such notification would
> not be in the public interest or in the interests of the affected data subjects. (3) The Commission
> may authorize postponement of notification where it may hinder the progress of a criminal
> investigation related to a serious breach.

> Quote — [RA 10173 Sec. 30](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-30.md)
> The penalty of imprisonment of one (1) year and six (6) months to five (5) years and a fine of not
> less than Five hundred thousand pesos (Php500,000.00) but not more than One million pesos
> (Php1,000,000.00) shall be imposed on persons who, after having knowledge of a security breach and
> of the obligation to notify the Commission pursuant to Section 20(f), intentionally or by omission
> conceals the fact of such security breach.

### Penalties under the Act

- **Summary:** Imprisonment and fines for acts like unauthorized processing or disclosure, or negligently giving access without authority, reaching an organization's officers who took part or by gross negligence allowed it; other liability and further penalties apply.
- **Obligation:** The Act sets imprisonment and a fine for each of the following acts, given below as the imprisonment range followed by the fine range (the penalty for concealing a security breach is in the obligation to notify of a breach). Sec. 25: processing personal information without the data subject's consent or without being authorized under the Act or any existing law carries 1 year to 3 years and ₱500,000 to ₱2,000,000, and for sensitive personal information 3 years to 6 years and ₱500,000 to ₱4,000,000. Sec. 26: through negligence providing access to personal information without being authorized under the Act or any existing law carries 1 year to 3 years and ₱500,000 to ₱2,000,000, and for sensitive personal information 3 years to 6 years and ₱500,000 to ₱4,000,000. Sec. 27: knowingly or negligently disposing of, discarding or abandoning an individual's personal information in an area accessible to the public, or otherwise placing it in its container for trash collection, carries 6 months to 2 years and ₱100,000 to ₱500,000, and for sensitive personal information 1 year to 3 years and ₱100,000 to ₱1,000,000. Sec. 28: processing personal information for purposes not authorized by the data subject, or otherwise authorized under the Act or under existing laws, carries 1 year and 6 months to 5 years and ₱500,000 to ₱1,000,000, and for sensitive personal information 2 years to 7 years and ₱500,000 to ₱2,000,000. Sec. 29: knowingly and unlawfully, or violating data confidentiality and security data systems, breaking in any way into any system where personal and sensitive personal information is stored carries 1 year to 3 years and ₱500,000 to ₱2,000,000. Sec. 31: a personal information controller or processor, or any of its officials, employees or agents, who with malice or in bad faith discloses unwarranted or false information relative to any personal or sensitive personal information obtained by them is subject to 1 year and 6 months to 5 years and ₱500,000 to ₱1,000,000. Sec. 32: a personal information controller or processor, or any of its officials, employees or agents, who without the data subject's consent discloses personal information to a third party, not covered by Sec. 31, is subject to 1 year to 3 years and ₱500,000 to ₱1,000,000, and for sensitive personal information 3 years to 5 years and ₱500,000 to ₱2,000,000. Sec. 33: any combination or series of the acts defined in Secs. 25 to 32 makes the person subject to 3 years to 6 years and ₱1,000,000 to ₱5,000,000. Sec. 34: if the offender is a corporation, partnership or any juridical person, the penalty is imposed on the responsible officers, as the case may be, who participated in, or by their gross negligence allowed, the commission of the crime, and the court may suspend or revoke any of its rights under the Act; an alien offender is, in addition to the penalties prescribed, deported without further proceedings after serving them; a public official or employee found guilty of acts penalized under Secs. 27 and 28 also suffers, in addition to the penalties prescribed, perpetual or temporary absolute disqualification from office, as the case may be. Sec. 35: the maximum penalty in the scale of penalties respectively provided for the preceding offenses is imposed when the personal information of at least 100 persons is harmed, affected or involved as the result of the above mentioned actions. Sec. 36: when the offender or the person responsible is a public officer, as defined in the Administrative Code of the Philippines, in the exercise of their duties, an accessory penalty of disqualification to occupy public office for a term double the term of the criminal penalty imposed is applied. The IRR adds that any natural or juridical person, or other body, involved in the processing of personal data who fails to comply with the Act, the IRR and the NPC's other issuances is liable and subject to the corresponding sanction, penalty or fine, without prejudice to any civil or criminal liability, as may be applicable; that in the case of criminal acts the NPC recommends the person who committed the unlawful act or omission for prosecution based on substantial evidence; and that violations of the Act, the IRR, and the NPC's other issuances and orders are, upon notice and hearing, subject to compliance and enforcement orders, cease and desist orders, a temporary or permanent ban on the processing of personal data, or payment of fines under a schedule the NPC is to publish.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product processes or stores information that identifies a person.
- **Cite:** [RA 10173 Sec. 25](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-25.md), [RA 10173 Sec. 26](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-26.md), [RA 10173 Sec. 27](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-27.md), [RA 10173 Sec. 28](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-28.md), [RA 10173 Sec. 29](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-29.md), [RA 10173 Sec. 31](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-31.md), [RA 10173 Sec. 32](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-32.md), [RA 10173 Sec. 33](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-33.md), [RA 10173 Sec. 34](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-34.md), [RA 10173 Sec. 35](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-35.md), [RA 10173 Sec. 36](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-36.md), [RA 10173 IRR Sec. 51](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735), [RA 10173 IRR Sec. 65](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). The IRR restates these penalties in [RA 10173 IRR Sec. 52-63](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735); read the current rules in NPC's annotated IRR (as amended) under Read.
- **See a lawyer when:** when you disclose personal information to a third party, give a person access to it or discard it; when the NPC, a prosecutor or the police contact you or an officer of your company about a possible offence; when a foreign national or a public official or employee is among those who run the processing; before you decide whether the large-scale threshold in the quoted text is reached.
- **In code:** none (rule) — it states the imprisonment and fines for unauthorized processing, negligent access, improper disposal, processing for unauthorized purposes, unlawful access, malicious disclosure and unauthorized disclosure, so there is nothing to do in code or to file
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [RA 10173 IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) · [NPC's annotated IRR (as amended)](https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 25](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-25.md)
> (a) The unauthorized processing of personal information shall be penalized by imprisonment ranging
> from one (1) year to three (3) years and a fine of not less than Five hundred thousand pesos
> (Php500,000.00) but not more than Two million pesos (Php2,000,000.00) shall be imposed on persons
> who process personal information without the consent of the data subject, or without being
> authorized under this Act or any existing law. (b) The unauthorized processing of personal sensitive
> information shall be penalized by imprisonment ranging from three (3) years to six (6) years and a
> fine of not less than Five hundred thousand pesos (Php500,000.00) but not more than Four million
> pesos (Php4,000,000.00) shall be imposed on persons who process personal information without the
> consent of the data subject, or without being authorized under this Act or any existing law.

> Quote — [RA 10173 Sec. 26](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-26.md)
> (a) Accessing personal information due to negligence shall be penalized by imprisonment ranging from
> one (1) year to three (3) years and a fine of not less than Five hundred thousand pesos
> (Php500,000.00) but not more than Two million pesos (Php2,000,000.00) shall be imposed on persons
> who, due to negligence, provided access to personal information without being authorized under this
> Act or any existing law. (b) Accessing sensitive personal information due to negligence shall be
> penalized by imprisonment ranging from three (3) years to six (6) years and a fine of not less than
> Five hundred thousand pesos (Php500,000.00) but not more than Four million pesos (Php4,000,000.00)
> shall be imposed on persons who, due to negligence, provided access to personal information without
> being authorized under this Act or any existing law.

> Quote — [RA 10173 Sec. 27](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-27.md)
> (a) The improper disposal of personal information shall be penalized by imprisonment ranging from
> six (6) months to two (2) years and a fine of not less than One hundred thousand pesos
> (Php100,000.00) but not more than Five hundred thousand pesos (Php500,000.00) shall be imposed on
> persons who knowingly or negligently dispose, discard or abandon the personal information of an
> individual in an area accessible to the public or has otherwise placed the personal information of
> an individual in its container for trash collection. b) The improper disposal of sensitive personal
> information shall be penalized by imprisonment ranging from one (1) year to three (3) years and a
> fine of not less than One hundred thousand pesos (Php100,000.00) but not more than One million pesos
> (Php1,000,000.00) shall be imposed on persons who knowingly or negligently dispose, discard or
> abandon the personal information of an individual in an area accessible to the public or has
> otherwise placed the personal information of an individual in its container for trash collection.

> Quote — [RA 10173 Sec. 28](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-28.md)
> The processing of personal information for unauthorized purposes shall be penalized by imprisonment
> ranging from one (1) year and six (6) months to five (5) years and a fine of not less than Five
> hundred thousand pesos (Php500,000.00) but not more than One million pesos (Php1,000,000.00) shall
> be imposed on persons processing personal information for purposes not authorized by the data
> subject, or otherwise authorized under this Act or under existing laws. The processing of sensitive
> personal information for unauthorized purposes shall be penalized by imprisonment ranging from two
> (2) years to seven (7) years and a fine of not less than Five hundred thousand pesos (Php500,000.00)
> but not more than Two million pesos (Php2,000,000.00) shall be imposed on persons processing
> sensitive personal information for purposes not authorized by the data subject, or otherwise
> authorized under this Act or under existing laws.

> Quote — [RA 10173 Sec. 29](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-29.md)
> The penalty of imprisonment ranging from one (1) year to three (3) years and a fine of not less than
> Five hundred thousand pesos (Php500,000.00) but not more than Two million pesos (Php2,000,000.00)
> shall be imposed on persons who knowingly and unlawfully, or violating data confidentiality and
> security data systems, breaks in any way into any system where personal and sensitive personal
> information is stored.

> Quote — [RA 10173 Sec. 31](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-31.md)
> Any personal information controller or personal information processor or any of its officials,
> employees or agents, who, with malice or in bad faith, discloses unwarranted or false information
> relative to any personal information or personal sensitive information obtained by him or her, shall
> be subject to imprisonment ranging from one (1) year and six (6) months to five (5) years and a fine
> of not less than Five hundred thousand pesos (Php500,000.00) but not more than One million pesos
> (Php1,000,000.00).

> Quote — [RA 10173 Sec. 32](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-32.md)
> (a) Any personal information controller or personal information processor or any of its officials,
> employees or agents, who discloses to a third party personal information not covered by the
> immediately preceding section without the consent of the data subject, shall he subject to
> imprisonment ranging from one (1) year to three (3) years and a fine of not less than Five hundred
> thousand pesos (Php500,000.00) but not more than One million pesos (Php1,000,000.00). (b) Any
> personal information controller or personal information processor or any of its officials, employees
> or agents, who discloses to a third party sensitive personal information not covered by the
> immediately preceding section without the consent of the data subject, shall be subject to
> imprisonment ranging from three (3) years to five (5) years and a fine of not less than Five hundred
> thousand pesos (Php500,000.00) but not more than Two million pesos (Php2,000,000.00).

> Quote — [RA 10173 Sec. 33](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-33.md)
> Any combination or series of acts as defined in Sections 25 to 32 shall make the person subject to
> imprisonment ranging from three (3) years to six (6) years and a fine of not less than One million
> pesos (Php1,000,000.00) but not more than Five million pesos (Php5,000,000.00).

> Quote — [RA 10173 Sec. 34](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-34.md)
> If the offender is a corporation, partnership or any juridical person, the penalty shall be imposed
> upon the responsible officers, as the case may be, who participated in, or by their gross
> negligence, allowed the commission of the crime. If the offender is a juridical person, the court
> may suspend or revoke any of its rights under this Act. If the offender is an alien, he or she
> shall, in addition to the penalties herein prescribed, be deported without further proceedings after
> serving the penalties prescribed. If the offender is a public official or employee and lie or she is
> found guilty of acts penalized under Sections 27 and 28 of this Act, he or she shall, in addition to
> the penalties prescribed herein, suffer perpetual or temporary absolute disqualification from
> office, as the case may be.

> Quote — [RA 10173 Sec. 35](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-35.md)
> The maximum penalty in the scale of penalties respectively provided for the preceding offenses shall
> be imposed when the personal information of at least one hundred (100) persons is harmed, affected
> or involved as the result of the above mentioned actions.

> Quote — [RA 10173 Sec. 36](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-36.md)
> When the offender or the person responsible for the offense is a public officer as defined in the
> Administrative Code of the Philippines in the exercise of his or her duties, an accessory penalty
> consisting in the disqualification to occupy public office for a term double the term of criminal
> penalty imposed shall he applied.

### Stay responsible for personal information you subcontract or transfer to a third party for processing

- **Summary:** A controller may subcontract processing only if it ensures proper safeguards for confidentiality, against unauthorized use and for compliance; it stays responsible for information under its control or custody, including information transferred to a third party for processing, and must use contractual or other reasonable means for comparable protection.
- **Obligation:** A personal information controller may subcontract the processing of personal information, provided it is responsible for ensuring that proper safeguards are in place to ensure the confidentiality of the personal information processed, prevent its use for unauthorized purposes, and generally comply with the requirements of the Act and other laws for processing of personal information, and the personal information processor must comply with all the requirements of the Act and other applicable laws; the controller is responsible for personal information under its control or custody, including information transferred to a third party for processing, whether domestically or internationally, subject to cross-border arrangement and cooperation, is accountable for complying with the Act, and must use contractual or other reasonable means to provide a comparable level of protection while the information is being processed by a third party.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: a third party processes the data for the product.
- **Cite:** [RA 10173 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-14.md), [RA 10173 Sec. 21, first paragraph and (a)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-21.md)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 43-45](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) (the contract or legal act with a processor) and [RA 10173 IRR Sec. 50](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735).
- **See a lawyer when:** a third-party service receives personal data from the product; when personal data is stored or processed outside the Philippines; when a vendor reports a breach to you.
- **In code:** none (outside code) — the contract or other legal act with each third party that processes personal information for you is signed on paper, not written in the app's code
- **Steps:** 1. Before you subcontract the processing of personal data, use contractual or other reasonable means to ensure safeguards for confidentiality, integrity and availability, to prevent use for unauthorized purposes and to comply with the Act and the Implementing Rules and Regulations (IRR) (Section 43 of the IRR on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. Put the processing under a contract or other legal act that binds the processor to you and sets out the subject-matter and duration of the processing, its nature and purpose, the type of personal data and categories of data subjects, your obligations and rights, and the geographic location of the processing (Section 44, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. The contract also requires the processor to process the personal data only on your documented instructions, to impose confidentiality on the persons it authorizes, to apply appropriate security measures, to engage another processor only on your prior instruction, to help you respond to data subjects' requests, at your choice to delete or return all personal data when the services end, to give you the information needed to show compliance and allow audits and inspections, and to tell you at once if it thinks an instruction infringes the rules (Section 44, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 4. You stay responsible for personal data you transfer to a processor or a third party, at home or abroad, and use contractual or other reasonable means to give it a comparable level of protection while it is processed (Section 50, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). The National Privacy Commission's (NPC) own process page is not linked here. The advisory linked in this obligation's Read field (NPC Advisory 2024-01, model contractual clauses for cross-border transfers) covers cross-border transfers only; read it if you send personal data abroad, and read the IRR sections cited above before relying on these steps. (checked 2026-12-08)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [Model Contractual Clauses for Cross-Border Transfers (NPC Advisory 2024-01)](https://privacy.gov.ph/wp-content/uploads/2024/06/Published-NPC-Advisory-No.-2024-01-Contractual-Clauses-for-Cross-Border-Transfers_30May24.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 14](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-14.md)
> A personal information controller may subcontract the processing of personal information: Provided,
> That the personal information controller shall be responsible for ensuring that proper safeguards
> are in place to ensure the confidentiality of the personal information processed, prevent its use
> for unauthorized purposes, and generally, comply with the requirements of this Act and other laws
> for processing of personal information. The personal information processor shall comply with all the
> requirements of this Act and other applicable laws.

> Quote — [RA 10173 Sec. 21, first paragraph and (a)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-21.md)
> Each personal information controller is responsible for personal information under its control or
> custody, including information that have been transferred to a third party for processing, whether
> domestically or internationally, subject to cross-border arrangement and cooperation. (a) The
> personal information controller is accountable for complying with the requirements of this Act and
> shall use contractual or other reasonable means to provide a comparable level of protection while
> the information are being processed by a third party.

### Designate the person accountable for compliance (data protection officer)

- **Summary:** A controller must designate an individual or individuals accountable for its compliance with the Act and make their identity known to any data subject on request; an NPC circular governs designating a data protection officer.
- **Obligation:** A personal information controller must designate an individual or individuals accountable for the organization's compliance with the Act and make their identity known to any data subject on request; NPC Circular 2022-04 governs the designation of a data protection officer (DPO), as its title states, and its current rules are at the link.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: any controller that processes information identifying a person.
- **Cite:** [RA 10173 Sec. 21(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-21.md), [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf)
- **Agency:** NPC
- **Changes:** none known (checked 2026-12-07). Implementing rules: [RA 10173 IRR Sec. 26](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735). [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf) governs the designation of a data protection officer by its title; read its current rules there.
- **See a lawyer when:** before you designate or replace the accountable person; when one person is to serve several companies; when the NPC asks for your DPO's details.
- **In code:** the name and contact details of the person accountable for the organization's compliance (a data protection officer) available to any data subject who asks: in the privacy notice, on a contact page or through a request form
- **Steps:** 1. Designate an individual or individuals to function as the data protection officer or compliance officer, or otherwise be accountable for ensuring compliance with applicable data privacy laws and regulations (Section 26 of the Implementing Rules and Regulations (IRR) on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. Make the identity of the designated individual or individuals known to a data subject upon request (Section 50, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. Whether you must register is decided by the registration rules of National Privacy Commission (NPC) Circular 2022-04, linked in this obligation's Changes field; for comparison, the 2016 text of the IRR says a registration states the name and contact details of the compliance or data protection officer and that they are updated immediately when they change (Section 47, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). The NPC's own process page is not linked here; read Circular 2022-04, linked in this obligation's Changes and Read fields, before relying on these steps. (checked 2026-12-08)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [NPC Circular 2022-04 (Registration of Personal Data Processing System, Notification Regarding Automated Decision-Making or Profiling, Designation of Data Protection Officer, and the National Privacy Commission Seal of Registration)](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf) · [RA 10173 IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) · [NPC's annotated IRR (as amended)](https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 21(b)](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-21.md)
> The personal information controller shall designate an individual or individuals who are accountable
> for the organization's compliance with this Act. The identity of the individual(s) so designated
> shall be made known to any data subject upon request.

### Register personal data processing systems with the NPC where its registration rules require

- **Summary:** The implementing rules provide that the NPC requires registration of certain processing systems, plus related notifications and reports; an NPC circular governs registration, and its current rules say who must register and how.
- **Obligation:** The IRR provides that the NPC requires registration of personal data processing systems operating in the country that involve accessing or requiring sensitive personal information of the volume it states, including the systems of contractors, and their personnel, entering into contracts with government agencies, notification of automated processing operations where the processing becomes the sole basis of decisions that would significantly affect the data subject, an annual report of the summary of documented security incidents and personal data breaches, and compliance with other requirements in NPC issuances; NPC Circular 2022-04 governs the registration of personal data processing systems, notification regarding automated decision-making or profiling and the designation of a data protection officer, as its title states, and its current rules say who must register and how.
- **Applies when:** `personal-info`, `location`, `people-media`, `minors`: the product's operator processes information that identifies a person; the registration rules decide who must register.
- **Cite:** [RA 10173 IRR Sec. 46](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735), [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf)
- **Agency:** NPC
- **Changes:** The IRR's registration rules are [RA 10173 IRR Sec. 46](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) and [RA 10173 IRR Sec. 47](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735); [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf) governs the registration of personal data processing systems by its title, so read its current rules there before relying on the IRR text.
- **See a lawyer when:** before you decide whether the NPC's registration rules cover you; before the product makes automated decisions about users or profiles them; when the NPC writes to you about registration.
- **In code:** none (outside code) — registering a personal data processing system, notifying automated decision-making and reporting security incidents are done with the National Privacy Commission (NPC), not in the app's code
- **Steps:** 1. Check who must register: the registration rules of National Privacy Commission (NPC) Circular 2022-04, linked in this obligation's Changes field, decide who must register and how, so read it before relying on anything below; for comparison, the 2016 text of the Implementing Rules and Regulations (IRR) says a personal information controller or processor that employs fewer than two hundred fifty (250) persons is not required to register unless its processing is likely to pose a risk to the rights and freedoms of data subjects, is not occasional, or includes sensitive personal information of at least one thousand (1,000) individuals (Section 47 on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. Register the processing system with the NPC: the 2016 IRR says the registration states contact details and representatives, the purposes, including any outsourcing, the categories of data subjects and of data, the recipients, any proposed cross-border transfers, the general privacy and security measures, a description of the system, governance and security policies, related certifications, and the contact details of the compliance or data protection officer, which are updated immediately on any change (Section 47, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. The 2016 IRR also has you notify the NPC of automated processing operations where the processing becomes the sole basis of decisions that would significantly affect the data subject, stating the purpose, the categories of data and of data subjects, the methods of consent, the recipients, the retention period, the processing logic and the decisions affected (Sections 46 and 48, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 4. The 2016 IRR has a general summary of the documented security incidents and personal data breaches submitted to the NPC annually (Sections 41 and 46, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). The NPC's own process page is not linked here; read Circular 2022-04, linked in this obligation's Changes and Read fields, before relying on these steps. (checked 2026-12-08)
- **Read:** [NPC Circular 2022-04 (Registration of Personal Data Processing System, Notification Regarding Automated Decision-Making or Profiling, Designation of Data Protection Officer, and the National Privacy Commission Seal of Registration)](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf) · [RA 10173 IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) · [NPC's annotated IRR (as amended)](https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf)

### Register the processing system under a government contract that may involve accessing or requiring sensitive personal information of the volume Sec. 24 states

- **Summary:** When a contract may involve accessing or requiring sensitive personal information from the Act's stated number of individuals or more, an agency must require the contractor and its employees to register their processing system with the NPC and comply with the Act as agencies and government employees do.
- **Obligation:** In entering into any contract that may involve accessing or requiring sensitive personal information from 1,000 or more individuals, an agency must require the contractor and its employees to register their personal information processing system with the NPC in accordance with the Act and to comply with the other provisions of the Act, including the immediately preceding section ([RA 10173 Sec. 23](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-23.md)), in the same manner as agencies and government employees comply with such requirements.
- **Applies when:** `personal-info`: the product is supplied under a contract with a government agency that may involve accessing or requiring sensitive personal information.
- **Cite:** [RA 10173 Sec. 24](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-24.md)
- **Agency:** NPC; the contracting government agency
- **Changes:** none known (checked 2026-12-07). The IRR's versions are [RA 10173 IRR Sec. 33](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735) and [RA 10173 IRR Sec. 46](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735); [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-2.pdf) governs the registration of personal data processing systems by its title; read its current rules there.
- **See a lawyer when:** before you bid for or accept a government contract that may involve accessing or requiring sensitive personal information; before you decide whether the contract's personal-data volume reaches the threshold in the quoted text.
- **In code:** none (outside code) — a contractor registers its personal data processing system with the National Privacy Commission (NPC) when a government contract calls for it, not in the app's code
- **Steps:** 1. Check the contract: the IRR says that when a government agency enters into a contract with a private service provider that may involve accessing or requiring sensitive personal information from one thousand (1,000) or more individuals, it requires the provider and its employees to register their personal data processing system with the National Privacy Commission (NPC) (Section 33 of the Implementing Rules and Regulations (IRR) on the [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 2. As the contractor, comply with the other provisions of the Act and the IRR in the same manner as a government agency and its employees do (Section 33, [E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). 3. Whether and how a registration is made is decided by the registration rules of NPC Circular 2022-04, linked in this obligation's Changes field; for comparison, the 2016 text of the IRR lists the NPC's registration of processing systems, the systems of contractors and their personnel entering into contracts with government agencies included, among the things the NPC requires (Section 46), and lists what a registration states in Section 47 ([E-Library page of the IRR](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/70735)). The NPC's own process page is not linked here; read Circular 2022-04, linked in this obligation's Changes field, before relying on these steps. (checked 2026-12-08)
- **Read:** [RA 10173](https://github.com/lexifina/philippines-law/tree/main/ra/2012/10173) · [LawPhil page](https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html)

> Quote — [RA 10173 Sec. 24](https://github.com/lexifina/philippines-law/blob/main/ra/2012/10173/sec-24.md)
> In entering into any contract that may involve accessing or requiring sensitive personal information
> from one thousand (1,000) or more individuals, an agency shall require a contractor and its
> employees to register their personal information processing system with the Commission in accordance
> with this Act and to comply with the other provisions of this Act including the immediately
> preceding section, in the same manner as agencies and government employees comply with such
> requirements.
