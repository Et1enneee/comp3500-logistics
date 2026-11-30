# Software Requirements Specification — Warehouse Logistics

> **Owner:** Tang Yi Jie (requirements lead) · **Reviewer:** Chung Ngon Man (test and QA), Yang Ting Zhang (modelling) · **Approved:** Tang Yi Jie, 15 Nov 2026


Application v0.4.2, 12 November 2026. Requirements are stated with the criteria that decide whether they are met, and every requirement names the record that verifies it: 38 unit tests, 140 integration tests across 13 suites, 2 integrity checks, 26 browser acceptance checks, 13 use cases and 11 walked core operations.

## 1. Purpose and scope

This specification defines the behaviour and constraints of the warehouse logistics application for its users, implementers and assessors. The system covers one warehouse, a local deployment and simulated delivery.

The system boundary contains the Next.js 16.4.3 application on Node 24 with React 19, TypeScript 5, Prisma 6 and a local SQLite database; Customer, Staff, Driver and Admin interact with it as external actors. The primary stakeholders are the four roles; the operational stakeholders need an operable local deployment and consistent data. Multiple warehouses, payments, public self-registration, password recovery, OAuth and MFA, real carrier or GPS integration and hosted public deployment are outside the boundary by the planning decision of 9–11 October 2026, recorded in the [scope and SRS addendum](../closure/scope-and-srs-addendum.md).

## 2. Overall description

| Role | Responsibilities | Entry page |
|---|---|---|
| Customer | Create, cancel, track own orders and read notifications | [`/`](../../app/page.tsx), [`/orders`](../../app/orders/page.tsx) |
| Staff | Confirm, pick, ship, assign a driver, maintain inventory | [`/staff`](../../app/staff/page.tsx), [`/inventory`](../../app/inventory/page.tsx) |
| Driver | View assigned deliveries and simulate pickup and delivery | [`/driver`](../../app/driver/page.tsx) |
| Admin | Read and export operational reports | [`/admin`](../../app/admin/page.tsx) |

All four roles sign in at [`/login`](../../app/login/page.tsx). Runtime constraints: a single warehouse, a local server and SQLite database, fictional delivery addresses and simulated carrier events.

## 3. Functional requirements

### Customer

**FR-01 — Create orders with line items.** The system shall let an authenticated customer create an order from priced lines. **Priority: Must.** *Rationale: creation is the only customer write path.*
Criteria: the total is sum of unit price × quantity, computed on the server and snapshotted at creation; duplicate lines for one product merge; a non-positive, non-integer or unknown-product line is rejected with 400; available stock is checked at creation and not deducted; a successful creation answers 201 with a unique ORD number and state CREATED.
Verification: [`tests/foundation.integration.ts`](../../tests/foundation.integration.ts); browser checks 6 and 23. Status: implemented, verified 12 November 2026.

**FR-03 — Number and track orders.** The system shall number orders and shipments, record the owning user, and return order detail with a tracking history to the owner. **Priority: Must.** *Rationale: identifiers and owner-only reads make progress retrievable.*
Criteria: the order number (ORD) and the waybill number (LG) are unique and assigned inside the transaction that creates the record; a read by another customer answers 404 for both id and order number; the owner reads the timeline with events in ascending order.
Verification: [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts), [`tests/orders.integration.ts`](../../tests/orders.integration.ts); browser checks 7, 8, 11 and 13. Status: implemented, verified 12 November 2026.

**FR-05 — Record and read notifications.** The system shall record one notification per business event for its recipient and let that recipient read and mark them. **Priority: Must.** *Rationale: a state change becomes visible without a second read of the order page.*
Criteria: one notification per event, with the pair (orderId, type) unique so repeated or concurrent writes cannot multiply it; the list returns the caller's rows only with an unread count; marking another user's row answers 404; STAFF and ADMIN answer 403.
Verification: [`tests/notifications.integration.ts`](../../tests/notifications.integration.ts); browser check 14. Status: implemented, verified 12 November 2026.

### Staff

**FR-02 — Enforce the lifecycle and release stock.** The system shall enforce the order lifecycle and manage the stock effect of each transition atomically. **Priority: Must.** *Rationale: a broken transition or stock invariant corrupts the order workflow (RK-02).*
Criteria: seven states — CREATED, CONFIRMED, PICKING, SHIPPED, IN_TRANSIT, DELIVERED, CANCELLED — with seven legal transitions (CREATED→CONFIRMED, CREATED→CANCELLED, CONFIRMED→PICKING, CONFIRMED→CANCELLED, PICKING→SHIPPED, SHIPPED→IN_TRANSIT, IN_TRANSIT→DELIVERED); CONFIRMED reserves available stock in one transaction and writes one ORDER_CONFIRM ledger row per product; cancellation from CREATED leaves stock untouched, from CONFIRMED restores it exactly once with one ORDER_CANCEL_RELEASE row per product; cancellation from PICKING or later and any illegal target answer 409 with no change; shipping deducts nothing further.
Verification: [`lib/constants.test.ts`](../../lib/constants.test.ts), [`tests/orders.integration.ts`](../../tests/orders.integration.ts), [`tests/cancel.integration.ts`](../../tests/cancel.integration.ts), [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts); browser checks 10 and 19. Status: implemented, verified 12 November 2026.

**FR-04 — Manage inventory, ledger and low-stock alerts.** The system shall show stock, record every movement and identify products below their threshold. **Priority: Must.** *Rationale: confirmation and replenishment depend on accurate stock.*
Criteria: the inventory list shows stock per product; a product is flagged while stock is strictly below its configured threshold; every movement writes exactly one ledger row (confirmation, cancellation release, replenishment) with delta, reason and operator; replenishment increments only and refuses delete or overwrite; CUSTOMER answers 403 on inventory and replenishment, ADMIN reads and answers 403 on replenishment.
Verification: [`tests/inventory.integration.ts`](../../tests/inventory.integration.ts); browser checks 20 and 21. Status: implemented, verified 12 November 2026.

### Driver

**FR-08 — Assign and deliver.** The system shall let staff assign a driver to a shipped order and let that driver advance pickup and delivery. **Priority: Must.** *Rationale: assignment and driver-side progress close the role-separated fulfilment chain.*
Criteria: the shipment carries one assigned driver, set by staff while the order is SHIPPED, and the assignment is fixed once pickup starts; the driver task list returns the caller's orders only; any other driver answers 404 and cannot advance the order; pickup and delivery move the order to IN_TRANSIT and DELIVERED.
Verification: [`tests/driver.integration.ts`](../../tests/driver.integration.ts), [`tests/driver-demo.integration.ts`](../../tests/driver-demo.integration.ts); browser checks 5 and 13. Status: implemented, verified 12 November 2026.

### Admin and all roles

**FR-06 — Report and export.** The system shall give an administrator aggregates over a date range and a CSV export of the same range. **Priority: Should.** *Rationale: reports support operational review while the transaction workflow stands alone.*
Criteria: aggregates and export share one GMT+8 range; cancelled orders appear in the status breakdown and are excluded from amounts; the CSV has fixed columns, neutralises values that begin with a spreadsheet formula prefix, and carries no personal data; an invalid range answers 400; CUSTOMER and STAFF answer 403.
Verification: [`tests/reports.integration.ts`](../../tests/reports.integration.ts); browser checks 15 and 16. Status: implemented, verified 12 November 2026.

**FR-07 — Authenticate and authorise.** The system shall authenticate every request and restrict routes by role and ownership. **Priority: Must.** *Rationale: a session and a role gate on every route keep each role inside its own records.*
Criteria: a session is required on every route, with a role gate per route; passwords are stored as scrypt hashes with a per-user salt; the session token is stored as its SHA-256 digest and carried in an HttpOnly SameSite cookie; writes require the CSRF header; missing session answers 401, a wrong role 403 and a foreign or missing record 404; after five failed sign-ins within ten minutes the account answers 429 on every further attempt, including attempts with rotated headers.
Verification: [`tests/auth.integration.ts`](../../tests/auth.integration.ts), [`tests/privacy.integration.ts`](../../tests/privacy.integration.ts), [`tests/address.integration.ts`](../../tests/address.integration.ts), [`lib/auth.test.ts`](../../lib/auth.test.ts); browser checks 4, 17, 18 and 26. Status: implemented, verified 12 November 2026.

## 4. Non-functional requirements

**NFR-01 — Performance.** **Priority: Must.** Conditions: production build on the local demo host with the seeded database, 30 samples per endpoint. Target: API p95 ≤ 2 s and first contentful paint p95 ≤ 3 s. Measured on 11 November 2026: API p95 3.2–13.6 ms, paint p95 64–96 ms. Verification: [`scripts/perf-probe.mjs`](../../scripts/perf-probe.mjs), [`evidence/performance.json`](../../evidence/performance.json). Status: met on the demo host.

**NFR-02 — CI health.** **Priority: Must.** Conditions: every baseline cut from `main`. Target: the baseline commit has a green unit, integration and browser run; a red run is fixed before the next baseline; every commit carries a source manifest that verifies against its own tree. Verification: [`ci.yml`](../../../.github/workflows/ci.yml), per-commit outcomes in [`evidence/availability/actions-history.json`](../../evidence/availability/actions-history.json), dated logs in [`evidence/test-logs/2026-11-12-regression/`](../../evidence/test-logs/2026-11-12-regression/). Status: green at every push head; 25 commits audited for manifest and digest, 30 November 2026.

**NFR-03 — Least privilege.** **Priority: Must.** Target: the delivery address is visible only to the assigned driver, and staff order views omit customer identity and address. Verification: [`tests/address.integration.ts`](../../tests/address.integration.ts), [`tests/privacy.integration.ts`](../../tests/privacy.integration.ts); browser check 17. Status: implemented, verified 12 November 2026.

**NFR-04 — Interaction budget.** **Priority: Must.** Conditions: the authenticated role starts on the relevant screen with a prepared fixture; login, navigation and error recovery are outside the count. Target: at most three in-app interactions — one fill, selection or click — per core operation. Measured: 11 core operations walked, all within budget. Verification: [`evidence/walkthrough/automated-walkthrough.md`](../../evidence/walkthrough/automated-walkthrough.md). Status: verified.

**NFR-05 — Process quality.** **Priority: Must.** Target: every increment closes on a recorded review or a recorded test run. Measured: 8 increments, each closed by a review record or a dated test run. Verification: [`process/increments.md`](../process/increments.md), [`closure/review-record.md`](../closure/review-record.md), [`evidence/availability/actions-history.json`](../../evidence/availability/actions-history.json). Status: met.

## 5. External interfaces

Role pages are listed in §2. The application exposes versioned HTTP routes for orders, status, driver assignment, shipments and tracking, inventory, notifications, reports and authentication under the [route tree](../../app/api/v1/). Request schemas, status codes and role rules are defined in the [HTTP contract](../contracts/api.md); the transition table is in the [state-machine contract](../contracts/state-machine.md); entities and relationships are in the [data model](../contracts/data-model.md).

## 6. Specification review

| Check | Conclusion and evidence |
|---|---|
| Validity | Each requirement states the behaviour a role depends on; user-level validation is recorded for six tasks and two testers in [`evidence/user-validation.md`](../../evidence/user-validation.md). |
| Consistency | The lifecycle in §3, the [state-machine contract](../contracts/state-machine.md) and [`lib/constants.ts`](../../lib/constants.ts) carry the same seven transitions. |
| Completeness | FR-01 to FR-08 and NFR-01 to NFR-05 cover the four role workflows inside the stated boundary; the excluded items are listed in §1. |
| Realism | The application runs locally on SQLite with simulated delivery, and the test suite exercises the shipped code. |
| Verifiability | Every requirement names a test, a measurement procedure or a dated run record. |

## 7. Document control

Version 2.2, 12 November 2026, aligned with application v0.4.2.

| Revision | Basis and change |
|---|---|
| 2.2, 12 November 2026 | Rebaselined on v0.4.2 with the final verification numbers: 38 unit tests, 140 integration tests across 13 suites, 2 integrity checks, 26 browser checks, 13 use cases, 11 walked operations. |
| 11 November 2026 | NFR-04 renamed the interaction budget and bounded to the 11 walked operations; FR-06 export simplified to three interactions (increment 7). |
| 10–11 November 2026 | NFR-01 restated for the local demo host with the measured p95 budgets; NFR-02 restated as per-commit CI health instead of an availability window. |
| 17 October 2026 | Requirements review: stock effects moved from FR-04 to FR-02, and the missing stock ledger became a condition of FR-02 and FR-04. |
