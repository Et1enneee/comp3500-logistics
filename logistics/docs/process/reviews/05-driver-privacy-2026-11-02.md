# Increment 5 review — Driver and privacy

| Field | Value |
|---|---|
| Increment | 5 — Driver and privacy, 2 November 2026 |
| Record date | 2026-11-02 |
| Version reviewed | v0.4.1 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — driver and privacy suites green; both recorded gaps closed |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Driver task and assignment behaviour | `logistics/lib/driver-api.ts` |
| Shipment creation and status advance | `logistics/lib/shipment-api.ts`, `logistics/lib/order-api.ts` |
| Address handling | `logistics/lib/delivery-address.ts` |
| Schema fields | `logistics/prisma/schema.prisma` (`Shipment.driverId`, `Order.deliveryAddress`, `Role.DRIVER`) |
| Driver suite | `logistics/tests/driver.integration.ts` |
| Privacy and address suites | `logistics/tests/privacy.integration.ts`, `logistics/tests/address.integration.ts` |
| Driver pages | `logistics/app/driver/page.tsx`, `logistics/app/staff/orders/[id]/assign-driver.tsx` |
| Driver module record | `logistics/docs/driver-module.md` |
| API additions | `logistics/docs/contracts/api.md` |
| Known limitations | `logistics/docs/known-issues.md` |
| Validation record | `logistics/evidence/user-validation.md` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Driver and privacy work merged by pull request; green typecheck, unit, integration, integrity and build |
| D2 Test evidence | Pass | `driver.integration.ts` covers role, CSRF, invalid driver, state, own-tasks-only, concurrent pickup; `privacy.integration.ts` and `address.integration.ts` cover disclosure boundaries |
| D3 Contract sync | Pass | `api.md` documents `GET /api/v1/driver/tasks` and `POST /api/v1/orders/{id}/driver`; `docs/driver-module.md` carries DR-01…DR-07 with their tests; `traceability.md` FR-08 row updated |
| D4 Change record | Pass | v0.4.1 changelog section names FR-08 and NFR-03 |
| D5 Dated evidence | Pass | Validation row for 2 November 2026 with all six tasks passing for both testers; browser check 5 drives staff assignment through the driver page |
| D6 Review gate | Pass | This record; F-04-01 and F-04-02 closed by name |
| D7 Requirement ID | Pass | FR-08 for assignment and delivery, NFR-03 for least privilege, RK-10 for the address data decision |
| D8 Demo safety | Pass | Migration preserves existing shipments and orders without inventing assignments or addresses; `npm run verify:migration` green |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-05-01 | High | No driver capability existed at v0.4.0. The fix adds `Role.DRIVER`, the assignment write, the task list and the pickup/delivery path, with the assignment guarded inside one `updateMany({ where: { orderId, order: { status: "SHIPPED" } } })` | FR-08 | Yin Pei Xu | **Closed** — `lib/driver-api.ts` `assign`; `tests/driver.integration.ts` "assignment enforces role, CSRF, valid driver and state" |
| F-05-02 | Medium | Staff assignment is bounded to the SHIPPED state and locked at pickup. The status check and the write are one statement, `shipment.updateMany({ where: { orderId, order: { status: "SHIPPED" } } })`, so a pickup cannot land between them; once the order is IN_TRANSIT the predicate matches nothing and a late assignment answers 409 | FR-08 | Tang Yi Jie | **Closed** — `lib/driver-api.ts` `assign`; ADR-004 records the window and its lock point; `tests/driver.integration.ts` "assignment enforces role, CSRF, valid driver and state" |
| F-05-03 | High | Staff order views could return the delivery address before the serializer changed. The fix omits customer, customerId and deliveryAddress from staff payloads and keeps the address for the owning customer and the assigned driver only | NFR-03 | Tang Chao | **Closed** — `staffOrderDetail` in `lib/order-api.ts`; `tests/privacy.integration.ts` "Staff order and inventory responses minimize customer identity" |
| F-05-04 | Medium | The address is personal data stored in clear text in the local SQLite file and remains linkable to an order | RK-10 | Wu Peng Bo | **Accepted** — fictional demo addresses only; recorded as item 8 of `docs/known-issues.md` |
| F-05-05 | Low | The driver planning sheet from increment 4 was being read as a driver pass in the validation summary | NFR-05 | Li Mu Qiu | **Closed** — row 5 is the first record in which T3 passes for both testers, and the summary states the distinction |

## Exit criteria met

The increment closes on two recorded suites. `tests/driver.integration.ts` passes with assignment
guarded by role, CSRF and state, the driver seeing assigned tasks only, concurrent pickup claiming the
transition once, and order, shipment, tracking event and notification updated together. The privacy and
address suites pass with staff payloads free of customer identity and address, and the 2 November 2026
validation row shows both testers completing all six tasks unaided, T3 included. F-04-01 and F-04-02
close here; the bounded assignment window — SHIPPED only, locked at pickup — is recorded in ADR-004 and
in F-05-02.

## Evidence

- `logistics/tests/driver.integration.ts` — "driver sees only assigned operational data and cannot access general order queries", "concurrent pickup claims the transition at most once", "pickup and delivery update order, shipment, events and customer notifications once".
- `logistics/tests/privacy.integration.ts` — four cases over staff, customer and admin payloads.
- `logistics/tests/address.integration.ts` — address validation and disclosure cases.
- `logistics/evidence/user-validation.md` — increment 5 row: T1–T6 pass for Chung Ngon Man (2:21) and Li Mu Qiu (2:10).
- `logistics/docs/driver-module.md` — DR-01…DR-07 with their verification links and the scope limits (no GPS, no scanner, simulated milestones).
- `logistics/docs/process/increments.md` — register row 5, outcome "both suites pass".
