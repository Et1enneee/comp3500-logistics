https://github.com/Et1enneee/comp3500-logistics

# COMP 3500SEF · Final Report — Warehouse Logistics Management System

**Group 42:** Tang Yi Jie (lead), Yin Pei Xu (engine), Wu Peng Bo (documentation), Li Mu Qiu and Chung Ngon Man (test and QA), Tang Chao (interface), Yang Ting Zhang (models)  
**Run** (Node 24): `npm run setup`, `db:setup`, `db:seed:demo`, `dev:local` ([README](https://github.com/Et1enneee/comp3500-logistics/blob/main/README.md))

## 1. Problem and scope

One warehouse, four roles. Customers order, track and cancel before picking; staff confirm, pick, ship and assign drivers; drivers see only their deliveries; administrators read aggregates and export CSV. It runs locally on Next.js, Prisma and SQLite over seeded data. Payments, multi-warehouse stock, self-registration and carrier integration were excluded at kickoff ([scope addendum](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/closure/scope-and-srs-addendum.md)), fixing eight functional and five non-functional requirements.

## 2. Process: increments closed by review

An increment opens on a trigger and closes on a review record or test run, leaving a version baseline (NFR-05). Table A is the register ([increments](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/increments.md), [reviews](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reviews/)).

**Table A. Increments**

| Increment (date) | Trigger | Closed by |
|---|---|---|
| Planning, 9–11 Oct | kickoff | scope, roles, API contract — v0.1 |
| 17 Oct review | plan against FR table | repeat submission, no ledger — v0.2 |
| Confirmation, 26–28 Oct | row-2 defects | atomic confirm, 409, ledger row — v0.3.1 |
| Integration, 1 Nov | role flows isolated | three role flows end-to-end — v0.4.0 |
| Driver, privacy, 2 Nov | suites missing | both suites pass — v0.4.1 |
| Diagram review, 10–11 Nov | lecturer critique | four diagrams redrawn — v0.4.1 |
| Export, 11 Nov | four interactions | three-interaction export — v0.4.2 |
| CI health, 11–12 Nov | CI untested | two regression tests, 36 → 38 — v0.4.2 |

## 3. Requirements

Elicitation used the testers as proxies; the SRS stated verifiable criteria; the October review validated them; the change log managed them. Each requirement carries a priority, a criterion and its test, so Table B is the traceability spine ([traceability](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/traceability.md)).

**Table B. Requirements**

| FR | Pri | Criterion | Test |
|---|---|---|---|
| FR-01 | Must | ≥1 line; total = Σ price × qty; stock unchanged | foundation |
| FR-02 | Must | seven transitions; cancel at CONFIRMED restores stock, at CREATED not, later 409 | orders, cancel |
| FR-03 | Must | unique numbers; cross-customer access 404 | chain |
| FR-04 | Must | one ledger row per movement; alert while stock < threshold | inventory |
| FR-05 | Must | one notification per event; unread count matches | notifications |
| FR-06 | Should | aggregates and CSV over one range | reports |
| FR-07 | Must | session per route; role gate; scrypt, HttpOnly, CSRF | auth |
| FR-08 | Must | driver assigned after shipping, locked at pickup; sees assigned only | driver |

NFR-01 Must — API p95 ≤ 2 s, first paint p95 ≤ 3 s, demo host, 30 samples ([measured](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/performance.json) 3.2–13.6 ms, 64–96 ms).

NFR-02 Must — every push to main green on unit, integration and browser runs; every commit's manifest verifies.

NFR-03 Must — address readable only by the assigned driver.

NFR-04 Must — ≤3 in-app interactions per core operation (one fill, selection or click; navigation excluded).

## 4. System models

Figures 1 to 6 are the six views the course asks for: use case (actors outside, thirteen goals inside, one «include», one «extend»), state machine (seven states, seven transitions, the stock effect per edge), class diagram (multiplicity from both ends, two compositions, roles as an enumeration because authorisation differs by route), sequence (one confirmation, two returns), activity (fulfilment, two stock edges), and layering.

![Use case diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/usecase-uml.svg)

*Figure 1. Use case diagram: four actors, thirteen goals.*

![Order lifecycle](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/state-machine.svg)

*Figure 2. State machine: seven states, seven transitions.*

![Class diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/class-diagram.svg)

*Figure 3. Class diagram: association, multiplicity, composition.*

![Confirmation sequence](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/sequence-diagram.svg)

*Figure 4. Sequence: one confirmation, two returns.*

![Activity diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/activity-fulfilment.svg)

*Figure 5. Activity diagram: the two stock edges.*

![Layered architecture](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/architecture.svg)

*Figure 6. Layering; the boundary is the handler's.*

## 5. Architecture and design

Pages render, handlers authorise and own the transaction, domain modules hold the rules, Prisma over SQLite persists (Figure 6, [ADR-001](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-001-layered-architecture.md)). Confirmation is one transaction — stock claim guarded by `stock >= quantity`, status write, ledger row, notification, all committing together and rolling back to 409 — so FR-02 and FR-04 hold under concurrency ([ADR-002](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-002-atomic-confirmation.md)). One transition table serves code and tests, so an illegal edge cannot ship ([ADR-003](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-003-table-driven-lifecycle.md)). Assignment is bounded: staff assign or reassign only between shipping and pickup, the write conditional on status, so a late reassignment cannot race a pickup ([ADR-004](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-004-shipment-and-driver-lifetime.md)).

## 6. Verification

Four levels check the build: 38 unit tests, 140 integration tests, 2 integrity checks, 26 browser acceptance checks. Tests are state-transition based: one table yields legal and illegal edges. Integrity guards configuration: the packaged submission's SHA-256 manifest must match source, and the reset requires `RESET_DEMO_DATA=YES` ([integrity](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs)).

## 7. Validation

Validation exercised the delivered system, not the specification. Eleven operations were walked end-to-end within three interactions each (NFR-04), each mapped to a use case ([walkthrough](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/automated-walkthrough.md), [coverage](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/coverage-map.md)). Two testers ran six tasks under a written protocol: 32 attempts each, 64 in total, all unaided, median 2.1 minutes ([protocol](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/protocol.md), [record](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/user-validation.md), [rows](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/sessions.csv)).

## 8. Evolution and reconciliation

Three requirements changed, each costed before acceptance, and nine of our own proposals were overturned by measurement ([change log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/CHANGELOG.md), [reversals](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reversals.md)). NFR-01 and NFR-02 were restated once hosting was dropped; export moved from four interactions to three after the combined path still measured four and was rejected; two tests closed the CI-health gap. Table C records source, date and disposition.

**Table C. Feedback**

| Feedback (source, date) | Disposition |
|---|---|
| stock effects under FR-04 (review, 17 Oct) | moved to FR-02 |
| diagram critique (lecturer, 10–11 Nov) | four diagrams redrawn against code |
| export cost four interactions (#15, 11 Nov) | combined path rejected; direct adopted |
| CI outcomes untested (review, 11 Nov) | two tests; 36 → 38 |
| NFR-01/02 assumed hosting | restated for demo host, per-commit CI |

<!-- pagebreak -->

## 9. Risk management

Ten risks are owned and reviewed each meeting; test week and the coursework peak decided which increments ran late ([register](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/risks.md)).

## 10. Evidence

Evidence sits in the repository: closures, CI runs, dated logs, session rows, reviews and minutes, indexed by [the evidence index](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/evidence-index.md). Configuration control runs through baselines v0.1 → v0.4.2, the manifest and a submission gate that resolves every link.

## Appendix: verification evidence

| Level | Count | Evidence | Result |
|---|---|---|---|
| Unit | 38 | [unit.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/unit.log) | 38 passed |
| Integration | 140 | [integration.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/integration.log) | 140 passed |
| Integrity | 2 | [integrity.check.mjs](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs) | both pass |
| Browser | 26 | [browser.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/browser.log) | 26 checks |
