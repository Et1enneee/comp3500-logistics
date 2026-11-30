https://github.com/Et1enneee/comp3500-logistics

# COMP 3500SEF · Final Report — Warehouse Logistics Management System

**Group 42:** Tang Yi Jie (lead), Yin Pei Xu (engine), Wu Peng Bo (docs), Li Mu Qiu and Chung Ngon Man (QA), Tang Chao (UI), Yang Ting Zhang (models)
**Run:** `npm run setup`, `db:setup`, `db:seed:demo`, `dev:local` ([README](https://github.com/Et1enneee/comp3500-logistics/blob/main/README.md))

## 1. Problem and scope

One warehouse, four roles. Customers order, track and cancel before picking; staff confirm, pick, ship, assign drivers; drivers see only their deliveries; administrators read aggregates and export CSV. It runs on Next.js, Prisma and SQLite over seeded data. Payments, multi-warehouse stock, self-registration and carrier integration were excluded at kickoff ([scope note](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/closure/scope-and-srs-addendum.md)), fixing eight functional and five non-functional requirements.

## 2. Process: increments closed by review

Development was incremental with a review gate: an increment opens on a trigger and closes only on a review record or test run, each closure cutting a version baseline (NFR-05). Table A is the register ([increments](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/increments.md), [reviews](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reviews/)).

**Table A. Increments**

| Increment (date) | Trigger | Closed by |
|---|---|---|
| Planning, 9–11 Oct | kickoff | scope, roles, API contract — v0.1 |
| 17 Oct review | plan against FR table | repeat submit, no ledger — v0.2 |
| Confirmation, 26–28 Oct | row-2 defects | atomic confirm, 409, ledger — v0.3.1 |
| Integration, 1 Nov | role flows isolated | three role flows — v0.4.0 |
| Driver, privacy, 2 Nov | suites missing | both suites pass — v0.4.1 |
| Diagram review, 10–11 Nov | lecturer critique | figures redrawn against code — v0.4.1 |
| Export, 11 Nov | four interactions | three-interaction export — v0.4.2 |
| CI health, 11–12 Nov | CI untested | two regression tests, 36 → 38 — v0.4.2 |

## 3. Requirements engineering

Elicitation used the testers as proxies; the SRS stated verifiable criteria; the October review validated them; the change log managed change. Each requirement carries a priority, a criterion and its test; Table B is the traceability spine ([traceability](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/traceability.md)).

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

NFR-02 Must — baselines cut only from green runs, a red run fixed before the next, every commit's manifest verified.

NFR-03 Must — delivery address readable only by the assigned driver.

NFR-04 Must — ≤3 in-app interactions per core operation (one fill, selection or click; navigation excluded).

NFR-05 Must — every increment closes on a recorded review or test run.

## 4. System models

Six views: who acts (Figure 1: four actors, thirteen goals, one «include», one «extend»), what changes (Figure 2: seven states, seven transitions, stock effect per edge), what holds the data (Figure 3: multiplicity from both ends, two compositions), what one request does (Figure 4), how work flows (Figure 5), layering (Figure 6).

![Use case diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/usecase-uml.svg)

*Figure 1. Use case: four actors, thirteen goals.*

![Order lifecycle](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/state-machine.svg)

*Figure 2. State machine: seven states, seven transitions.*

![Class diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/class-diagram.svg)

*Figure 3. Class diagram: associations, multiplicity.*

![Confirmation sequence](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/sequence-diagram.svg)

*Figure 4. Sequence: one confirmation, two returns.*

![Activity diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/activity-fulfilment.svg)

*Figure 5. Activity: the two stock edges.*

![Layered architecture](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/architecture.svg)

*Figure 6. Layering; the boundary is the handler's.*

## 5. Architecture and design

Pages render, handlers authorise and own the transaction, domains hold the rules, Prisma over SQLite persists (Figure 6, [ADR-001](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-001-layered-architecture.md)). Confirmation is one transaction — guarded stock claim, status write, ledger row per item, notification — committing together or rolling back to 409, so FR-02 and FR-04 hold under concurrency ([ADR-002](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-002-atomic-confirmation.md)), with one transition table serving code and tests ([ADR-003](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-003-table-driven-lifecycle.md)). Assignment is bounded: staff assign or reassign only between shipping and pickup, so a reassignment cannot race a pickup ([ADR-004](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-004-shipment-and-driver-lifetime.md)). Sessions hold a scrypt hash and a SHA-256 token in an HttpOnly cookie beside a CSRF token; every route names its roles ([ADR-005](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-005-authentication-design.md)).

## 6. Verification

Four levels run automatically on every push: 38 unit tests, 140 integration tests, 2 integrity checks and 26 Playwright browser checks — twenty operations, six cross-cutting (validation errors, expired sessions, interface failures). Integration tests are state-transition based; integrity guards configuration — manifest match, guarded reset ([integrity](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs)).

## 7. Validation

Validation exercised the delivered system, not the specification. Eleven operations were walked end-to-end within three interactions each (NFR-04), each mapped to a use case ([walkthrough](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/automated-walkthrough.md), [coverage](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/coverage-map.md)). Two testers ran six tasks under a written protocol: 32 attempts each, 64 total, all unaided, median 2.1 minutes ([protocol](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/protocol.md), [record](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/user-validation.md), [rows](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/sessions.csv)).

## 8. Evolution and change control

Three requirements changed after validation, each costed; nine of our own proposals were overturned by measurement ([change log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/CHANGELOG.md), [reversals](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reversals.md)). NFR-01 and NFR-02 were restated when hosting was dropped; export moved from four interactions to three after the combined control still measured four; two regression tests closed the CI-health gap.

**Table C. Feedback**

| Feedback (source, date) | Disposition |
|---|---|
| stock effects under FR-04 (review, 17 Oct) | moved to FR-02 |
| diagram critique (lecturer, 10–11 Nov) | figures redrawn against code |
| export cost four interactions (#15, 11 Nov) | combined path rejected; direct adopted |
| CI outcomes untested (review, 11 Nov) | two tests; 36 → 38 |
| NFR-01/02 assumed hosting | restated for demo host, baseline-level CI |

## 9. Risk management

Ten risks are owned and reviewed each meeting with probability, impact, mitigation, owner; test week and the October peak decided which increments ran late ([register](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/risks.md)).

## 10. Evidence

Evidence in the repository: closures, CI runs, logs, session rows, reviews, minutes, indexed by [the evidence index](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/evidence-index.md); configuration control through baselines v0.1 → v0.4.2 and a gate resolving every link.

## Appendix: verification evidence

| Level | Count | Evidence | Result |
|---|---|---|---|
| Unit | 38 | [unit.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/unit.log) | 38 passed |
| Integration | 140 | [integration.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/integration.log) | 140 passed |
| Integrity | 2 | [integrity.check.mjs](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs) | both pass |
| Browser | 26 | [browser.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/browser.log) | 26 checks |
