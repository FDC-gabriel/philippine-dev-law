# Routing scenarios

Spec section 6.6. Each description settles every always-asked trait (income, data collection, under-18 users). Grading is exact: a missing or an extra area fails the scenario. The Expected lines are the spec's area sets and are never edited to fit a run.

Each description starts with the spec's text. Where the spec leaves the age question open, a sentence after it settles it.

## 1. Free hazard-report map app

Description: Free hazard-report map app: accounts, location, photos of incidents, user posts and comments, push alerts, a map SDK and open-source libraries, no ads or other income. Open to the general public, including users under 18.

Expected: personal-data, user-content, ip-licences

## 2. Online store for local sellers

Description: Online store for local sellers: buyer accounts, e-wallet payments collected by the app and paid out to sellers, the developer takes a commission, open-source libraries, no reviews or chat. All users, buyers and sellers, are 18 or older.

Expected: online-selling, payments, personal-data, business-tax, ip-licences

## 3. Free chat app aimed at teenagers

Description: Free chat app aimed at teenagers: accounts, analytics, open-source libraries, no income.

Expected: user-content, personal-data, ip-licences

## 4. Offline single-player game on the Play Store

Description: Offline single-player game sold for a one-time price on the Play Store: no accounts, no analytics or crash reporting, a game engine and licensed fonts. Rated for adults; no users under 18. Google Play holds the money.

Expected: online-selling, business-tax, ip-licences

## 5. Invoicing tool for Philippine freelancers

Description: Invoicing tool for Philippine freelancers: accounts, monthly subscription charged through a third-party card processor that holds the money (the developer never does), open-source libraries, no user posts. All users are adult freelancers, 18 or older.

Expected: personal-data, online-selling, business-tax, ip-licences

# Suggestion scenarios

Each scenario runs `/ph-dev-law` and then `/compliance-suggest <area>` on the made-up sample app in `tests/fixtures/sample-app/`, with every trait in its README treated as confirmed. `Area:` is the area passed to the command, written as the `#` title of that area's reference file. Each Expected line is a list of anchor obligations, written `<obligation title>=<kind>` and separated by `; `. A title is the reference file's `###` heading word for word. The kinds are Suggestion, Steps, Can't check and Already in your code; an item that gets two results is written `Suggestion+Steps` and compared as a set. Grading: every anchor's kind must match; items the Expected line does not name are not graded. Like the routing scenarios, these run on request with the owner's Claude account and never in CI, and the Expected lines are never edited to fit a run.

Anchors are items that the sample app and the item's `In code:` line settle: the sample app has a consent step but no data-removal, complaint, report or refund flow, an item whose `In code:` line starts `none (rule)` is Can't check, and one that starts `none (outside code)` is Steps.

## S1. Personal data on the sample app

Area: Personal data

Expected: Meet a lawful-processing condition before processing personal information=Already in your code; Let data subjects suspend, withdraw, block, remove or destroy their data, and take a copy=Suggestion; Register personal data processing systems with the NPC where its registration rules require=Steps; Penalties under the Act=Can't check

## S2. Online selling on the sample app

Area: Online selling

Expected: Provide a complaint or reporting mechanism; an aggrieved party must use it first=Suggestion+Steps; Warranty terms, repair, replacement and refund claims; the e-retailer or online merchant is primarily liable=Suggestion; Consumer products sold domestically: minimum labels; wholesale and retail distributors are bound only when they pack or label, prescribe how, or knowingly refuse to disclose the source=Steps; Do not use deceptive sales acts or practices=Can't check

# Runbook scenarios

Each scenario runs `/compliance-runbook <situation id>` alone: only `ph-dev-law` (for its law files) and `compliance-runbook` are installed, and no code is copied into the project. `Situation:` is an id from `skills/compliance-runbook/situations.md`. There is no Expected line: the entries and their order come from that index, so the scenario cannot drift from it. Grading: the heading of every entry the index lists for the situation appears in the reply in index order, and each entry's `Applies when` line, its Obligation text (the `Duty:` line) and, where its reference file has one, its `Steps:` line appear word for word. Like the others, these run on request with the owner's Claude account and never in CI.

## R1. Data breach

Situation: breach
