https://github.com/Et1enneee/comp3500-logistics

# COMP 3500SEF · Final Report — Warehouse Logistics Management System

**Group 42:** Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu  
**Run:** Node 24, `npm run setup`, `npm run db:setup`, `RESET_DEMO_DATA=YES npm run db:seed:demo`, `npm run dev:local` ([README](https://github.com/Et1enneee/comp3500-logistics/blob/main/README.md))

## 1. Scope

One warehouse, four roles. Customers create and track orders and cancel before picking; staff confirm, pick, ship and assign drivers; drivers see only their assigned deliveries; administrators read aggregates and export CSV. It runs locally on SQLite with seeded data: no hosting, no real personal data. Out of scope: multi-warehouse stock, payments, self-registration, carrier integration.

## 2. Development process

Development was incremental and review-gated: each increment opened on a trigger and closed on a review or test run (Table A). Keeping the trigger visible is what makes change legible.

**Table A. Increments**

| Increment (date) | Trigger | Closed by |
|---|---|---|
| Planning, 9–11 Oct | kickoff | scope, roles, API contract |
| Requirements review, 17 Oct | repeat submits; no ledger | defects logged |
| Confirmation, 26–28 Oct | stock ledger absent | atomic confirm; 409 on repeat |
| Integration, 1 Nov | role flows isolated | three role flows end-to-end |
| Driver and privacy, 2 Nov | driver, privacy tests missing | both suites pass |
| Export and CI, 11–12 Nov | export cost four interactions; CI untested | three-interaction export; two regression tests |

## 3. Requirements

Each functional requirement carries a priority, an observable criterion and its test; each non-functional one a condition, measure and target (Table B).

**Table B. Requirements**

| FR | Pri | Criterion | Test |
|---|---|---|---|
| FR-01 | Must | ≥1 line; total = Σ price × qty; stock unchanged | orders |
| FR-02 | Must | seven legal transitions; cancel at CONFIRMED restores stock, at CREATED does not; later 409 | orders, cancel |
| FR-03 | Must | unique order and tracking numbers; order records its customer | chain |
| FR-04 | Must | one ledger row per movement; low stock at threshold | inventory |
| FR-05 | Must | notification on state change; unread count matches | notifications |
| FR-06 | Should | date-filtered aggregates and CSV for the same range | reports |
| FR-07 | Must | session on every route; role gate per route | auth |
| FR-08 | Must | driver assigned at shipment; driver sees assigned only | driver |

NFR-01 Must — first paint p95 ≤ 1 s, API p95 ≤ 200 ms, demo host, 30 samples ([measured](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/performance.json) 64–96 and 3.2–13.6 ms).

NFR-02 Must — every commit green on unit, integration and browser runs.

NFR-03 Must — delivery address visible only to the assigned driver.

NFR-04 Must — ≤3 interactions per core operation (one fill, selection or click; navigation excluded).

## 4. System models

![Roles and use cases](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/docs/submission/figures/roles-usecases.svg)

*Figure 1. Thirteen use cases by role, with the browser check that exercises each.*

Figure 1 is also the coverage map for §7. Figure 2 is the lifecycle in `lib/constants.ts`: seven states, seven legal transitions, stock effect on the cancel edges; cancellation is a state, not a delete.

![Order lifecycle](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/state-machine.svg)

*Figure 2. Order lifecycle: seven states, seven legal transitions, each edge named.*

Figure 3 gives the persisted attributes: `Shipment.orderId` is unique (one shipment per order), `Order.deliveryAddress` holds the address and `Shipment.driverId` decides who may read it, `InventoryLog` carries the signed delta.

![Entities](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/docs/submission/figures/er-attributed.svg)

*Figure 3. Entities and the attributes that carry the requirements.*

Figure 4 is confirmation as one transaction: session check, stock claim, ledger, notification, commit or 409.

![Confirmation sequence](https://raw.githubusercontent.com/Et1enneee/comp3500-logistics/main/logistics/docs/diagrams/sequence-diagram.svg)

*Figure 4. Confirming an order: one transaction, then commit or 409.*

## 5. Implementation

Pages render; route handlers authorise and hold the transaction; Prisma over SQLite is the only persistence. That placement is what makes confirmation atomic: the status write, a stock claim guarded by `stock >= quantity`, the ledger row and the notification commit together, and a repeat submission or short stock rolls back to 409. Sessions store a SHA-256 token hash and the raw token lives only in an HttpOnly cookie beside a CSRF token. Assignment is one-way: `driverId` is set when the shipment is created and is never edited afterwards.

## 6. Verification

Verification checks the build against §3; validation (§7) exercises workflows. Three levels: 38 unit tests over the lifecycle table and totals, 140 integration tests over the API — each legal transition, both cancellations and their stock effects, role gates, address visibility, CSV — and 2 integrity checks comparing the packaged manifest with the source. Test design is state-transition based: legal and illegal transitions are asserted from one table, and suites are split by requirement area. Logs: integration `tests 140` / `pass 140`; unit `Tests 38 passed (38)` ([logs](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/test-logs/2026-11-12-regression/integration.log)).

## 7. Validation

Eleven operations were walked end-to-end, each within three interactions ([walkthrough](https://github.com/Et1enneee/comp3500-logistics/blob/main/logistics/evidence/walkthrough/automated-walkthrough.md)); Figure 1 gives the check ID per use case. The 26 checks are 20 operation checks (five operations once, three twice, three thrice) plus six cross-cutting: two each for validation errors, expired sessions, interface failures. Two testers ran 32 attempts each across six tasks, median 2.1 minutes per session; the six-task protocol, demo accounts and observer rules are written down and repeatable ([protocol](https://github.com/Et1enneee/comp3500-logistics/blob/main/docs/user-test/protocol.md)).

## 8. Evolution

Three requirements changed after the walkthrough (Table C). NFR-01 moved from a hosted budget to the local host when hosting was dropped; NFR-02 moved from a daily window to per-commit CI. Export moved from four interactions to three — two date fills and one click — after the combined filter-and-export path still measured four and was rejected rather than kept. Two regression tests followed the CI-health gap, taking the unit suite from 36 to 38.

## 9. Feedback and reconciliation

| Feedback (source, date) | Disposition |
|---|---|
| Stock effects filed under FR-04 (review, 17 Oct) | moved to FR-02 |
| Diagram critique (lecturer, 10–11 Nov) | diagrams redrawn; note in `diagrams/` |
| Export cost 4 interactions (#15, 11 Nov) | combined path rejected; direct path adopted |
| CI outcomes untested (review, 11 Nov) | two regression tests; 36 → 38 |
| NFR-01/02 assumed hosting (revision log) | restated for the local host and per-commit CI |

**Table C. Feedback.** Sources: whole-team reviews, test runs, walkthrough.

## 10. Evidence

Scope: one warehouse, local deployment, seeded data; validation ran in-team under that protocol. Evidence: this repository at the commit above; `evidence/test-logs/2026-11-12-regression/`, `evidence/test-logs/2026-11-11-browser/`, `evidence/performance.json`, `evidence/walkthrough/coverage-map.md`.
