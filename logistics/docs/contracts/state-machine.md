# Order lifecycle — contract (v0.4.2)

> **Owner:** Yin Pei Xu (core engine) · **Reviewer:** Chung Ngon Man (test and QA) · **Approved:** Tang Yi Jie, 8 Oct 2026


The lifecycle is defined once, in `lib/constants.ts`, and both the domain code and the tests read it. This page states the same contract in prose so a reviewer can check three artefacts against each other: this table, the state diagram, and the transition table in code.

## States

`CREATED`, `CONFIRMED`, `PICKING`, `SHIPPED`, `IN_TRANSIT`, `DELIVERED`, `CANCELLED`.

There is no `RETURNED` and no `FAILED`: returns and payment failure are outside the scope recorded in `../closure/scope-and-srs-addendum.md`.

## Transitions

| From → to | Actor | Route | Stock and ledger effect |
|---|---|---|---|
| CREATED → CONFIRMED | STAFF | `PATCH /api/v1/orders/{id}/status` (`to=CONFIRMED`) | Reserves stock: one negative `ORDER_CONFIRM` ledger row per SKU, guarded by `stock >= quantity`; rollback to 409 if short |
| CREATED → CANCELLED | CUSTOMER (own order) | `PATCH /api/v1/orders/{id}/status` (`to=CANCELLED`) | None: nothing was reserved |
| CONFIRMED → CANCELLED | CUSTOMER (own order) or STAFF | `PATCH /api/v1/orders/{id}/status` (`to=CANCELLED`) | Releases the reservation exactly once: one positive `ORDER_CANCEL_RELEASE` row per SKU |
| CONFIRMED → PICKING | STAFF | `PATCH /api/v1/orders/{id}/status` (`to=PICKING`) | None |
| PICKING → SHIPPED | STAFF | `POST /api/v1/shipments` | None: stock was reserved at confirmation; a second deduction would double-count. Creates the shipment, its `LG-YYYYMMDD-NNNNNN` number and its first tracking event in one transaction |
| SHIPPED → IN_TRANSIT | STAFF, or the assigned DRIVER | `PATCH /api/v1/orders/{id}/status` (`to=IN_TRANSIT`) | None; records a tracking event |
| IN_TRANSIT → DELIVERED | STAFF, or the assigned DRIVER | `PATCH /api/v1/orders/{id}/status` (`to=DELIVERED`) | None; records the delivery event |

## Rules that follow from the table

1. **Cancellation is a state, never a delete.** A cancelled order keeps its number, its items and its ledger rows, so the history a customer saw remains true.
2. **Stock moves twice at most.** Down at confirmation, up at cancellation from `CONFIRMED`. Shipping never deducts again.
3. **Illegal edges answer 409.** An attempt from `PICKING`, `SHIPPED`, `IN_TRANSIT`, `DELIVERED` or `CANCELLED` to `CANCELLED` returns `INVALID_STATE_TRANSITION` with business data unchanged. `CREATED → DELIVERED` is rejected the same way.
4. **Every transition is a single conditional write.** The status predicate sits inside the `WHERE` clause, so two concurrent requests cannot both succeed: the loser matches no row and receives 409.
5. **The service enforces, the table declares.** `lib/constants.ts` names the legal edges; the routes check them before writing. A route cannot implement an edge the table does not name — `lib/constants.test.ts` asserts the table, and the integration suites assert the routes.

## Driver assignment

`driverId` is not part of the lifecycle; it is a field on `Shipment`, assigned by staff through `POST /api/v1/orders/{id}/driver` while the order is `SHIPPED`, and locked at pickup because the write is conditional on that status. See `../design/adr/ADR-004-shipment-and-driver-lifetime.md`.
