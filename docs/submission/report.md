https://github.com/Et1enneee/comp3500-logistics

# COMP 3500SEF · Final Report — Warehouse Logistics Management System

**Group 42:** Tang Yi Jie (lead), Yin Pei Xu (engine), Wu Peng Bo (docs), Li Mu Qiu and Chung Ngon Man (QA), Tang Chao (UI), Yang Ting Zhang (models)
**Run:** `npm run setup`, `db:setup`, `db:seed:demo`, `dev:local` ([README](https://github.com/Et1enneee/comp3500-logistics/blob/main/README.md))

## 1. Problem and scope

One warehouse, four roles: customers order, track and cancel before picking; staff confirm, pick, ship and assign a driver; drivers see only their deliveries; administrators read aggregates and export CSV. It runs on Next.js, Prisma and SQLite. Payments, multi-warehouse stock, self-registration and carrier integration were out of scope at kickoff ([scope note](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/closure/scope-and-srs-addendum.md)); eight functional and five non-functional requirements follow. The course caps this report at 1000 words; depth sits in the evidence.

## 2. Process: increments closed by review

Development was incremental with a review gate: an increment opens on a trigger and closes on a review record or a test run (NFR-05). Table A is the register ([increments](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/increments.md), [reviews](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reviews/)); only behaviour-changing increments cut a baseline.

**Table A. Increments**

| Increment (date) | Trigger | Closed by |
|---|---|---|
| Planning, 9–11 Oct | kickoff | scope, roles, API — v0.1 |
| 17 Oct review | plan against FR table | repeat submit, no ledger — v0.2 |
| Confirmation, 26–28 Oct | row-2 defects | atomic confirm, 409, ledger — v0.3.1 |
| Integration, 1 Nov | role flows isolated | three role flows — v0.4.0 |
| Driver, privacy, 2 Nov | suites missing | both suites pass — v0.4.1 |
| Diagram review, 10–11 Nov | lecturer critique | redrawn, behaviour unchanged — v0.4.1 |
| Export, 11 Nov | four interactions | export in three — v0.4.2 |
| CI health, 11–12 Nov | CI untested | two regression tests, 36 → 38 — v0.4.2 |

## 3. Requirements engineering

Elicitation used the testers as proxies; the SRS stated verifiable criteria; October review validated them; the change log managed change. Each requirement carries a MoSCoW priority, a criterion and its test; Table B is the traceability spine ([traceability](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/traceability.md)).

**Table B. Requirements**

| FR | Pri | Criterion | Test |
|---|---|---|---|
| FR-01 | Must | ≥1 order line; total = Σ price × qty; stock unchanged | foundation |
| FR-02 | Must | seven transitions; cancel at CONFIRMED restocks, at CREATED not; a repeat returns 409, nothing changes | orders, cancel |
| FR-03 | Must | unique numbers; cross-customer access 404 | chain |
| FR-04 | Must | one ledger row per movement; alert while stock < threshold | inventory |
| FR-05 | Must | one notification per event; unread count matches | notifications |
| FR-06 | Should | aggregates and CSV over one range | reports |
| FR-07 | Must | session per route; role gate; scrypt, HttpOnly, CSRF | auth |
| FR-08 | Must | driver assigned after shipping, locked at pickup | driver |

NFR-01 Must — API p95 ≤ 2 s over 30 samples per endpoint (measured 3.2–13.6 ms); first paint p95 ≤ 3 s over 3 paints (64–96 ms), demo host ([performance](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/performance.json)).

NFR-02 Must — baselines from green runs only; a red run fixed before the next; every commit's manifest verified.

NFR-03 Must — delivery address readable only by the assigned driver.

NFR-04 Must — ≤3 in-app interactions per core operation; navigation excluded.

NFR-05 Must — an increment closes on a recorded review or test run.

## 4. System models

Six models; each caption states its claim.

![Use case diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/usecase-uml.svg)

*Figure 1. Four actors, thirteen goals; one «include», one «extend».*

![Order lifecycle](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/state-machine.svg)

*Figure 2. Seven states, seven transitions; stock moves on two edges.*

![Class diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/class-diagram.svg)

*Figure 3. Multiplicity both ends: one order owns 1..* items, one shipment 0..* events.*

![Confirmation sequence](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/sequence-diagram.svg)

*Figure 4. Confirmation commits once or returns 409.*

![Activity diagram](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/activity-fulfilment.svg)

*Figure 5. Fulfilment: two decisions, two cancellation edges.*

![Layered architecture](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/architecture.svg)

*Figure 6. Four layers; the boundary is the handler's.*

## 5. Architecture and design

Handlers authorise and own the transaction; domains hold the rules; Prisma persists (Figure 6, [ADR-001](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-001-layered-architecture.md)). Confirmation is one transaction — guarded claim, status write, ledger row, notification — committing together or rolling back to 409, so FR-02 and FR-04 hold under concurrency ([ADR-002](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-002-atomic-confirmation.md)), with one transition table serving code and tests ([ADR-003](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-003-table-driven-lifecycle.md)). Assignment is bounded to the shipping-to-pickup window ([ADR-004](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-004-shipment-and-driver-lifetime.md)). Sessions keep hashes, not tokens, and every route names its roles ([ADR-005](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/design/adr/ADR-005-authentication-design.md)).

## 6. Verification

Four levels run automatically on every push: 38 unit tests, 140 integration tests, 2 integrity checks and 26 Playwright browser checks — twenty operation checks over eleven operations (5 once, 3 twice, 3 thrice) plus six cross-cutting (validation errors, expired sessions, interface failures). Integration is state-transition based; integrity guards configuration — manifest match, guarded reset ([integrity](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs)).

## 7. Validation

Validation exercised the delivered system, not the specification, and ran in-team under a written protocol. Eleven operations were walked end to end, each within three interactions (NFR-04) and mapped to a use case ([walkthrough](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/automated-walkthrough.md), [coverage](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/coverage-map.md)). The two QA members, independent of the module authors, ran six tasks built from those operations: 32 attempts each, 64 total, all unaided, median 2.1 minutes per session and 24 seconds per attempt ([protocol](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/protocol.md), [record](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/user-validation.md), [rows](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/sessions.csv)). The sessions found export at four interactions; increment 7 closed it at three.

## 8. Evolution and change control

Three requirements changed after validation, each costed; nine of our own proposals were overturned by measurement ([reversals](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/reversals.md)), and Table C lists the five that changed a requirement. NFR-01 and NFR-02 were restated when hosting was dropped; validation measured export at four interactions, which increment 7 closed at three; two regression tests took the unit suite from 36 to 38 ([change log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/CHANGELOG.md)).

**Table C. Feedback**

| Feedback (source, date) | Disposition |
|---|---|
| stock effects under FR-04 (review, 17 Oct) | moved to FR-02 |
| diagram critique (lecturer, 10–11 Nov) | figures redrawn against code |
| export cost four interactions (#15, 11 Nov) | combined path rejected; direct adopted |
| CI outcomes untested (review, 11 Nov) | two tests; 36 → 38 |

## 9. Risk management

Ten risks carry probability, impact, mitigation, owner ([register](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/docs/process/risks.md)). RK-03 (24 November test week) and RK-06 (October peak) moved increments; test week carried acceptance only.

## 10. Evidence

Evidence: closures, logs, session rows, reviews, minutes, indexed by [the evidence index](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/evidence-index.md); baselines v0.1 → v0.4.2; a gate resolves links and checks the manifest.

## Appendix: verification evidence

| Level | Count | Evidence | Result |
|---|---|---|---|
| Unit | 38 | [unit.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/unit.log) | 38 pass |
| Integration | 140 | [integration.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/integration.log) | 140 pass |
| Integrity | 2 | [integrity.check.mjs](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/tests/integrity.check.mjs) | 2 pass |
| Browser | 26 | [browser.log](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/browser.log) | 26 checks |
