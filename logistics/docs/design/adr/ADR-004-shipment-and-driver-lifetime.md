# ADR-004 — One shipment per order, bounded driver assignment

- **Status:** Accepted
- **Date:** 2026-11-02
- **Deciders:** Tang Yi Jie, Yin Pei Xu, Tang Chao
- **Related:** FR-03, FR-08, NFR-03; F-05-01, F-05-02; `docs/driver-module.md`

## Context

Shipping was where the model could grow a second copy of one parcel: two staff shipping the same
order, a retried request or a double click would each create a shipment row, and every later
question (which tracking number is real, which driver carries it, which events belong to it) would
have two answers. The driver increment then put a person on the shipment, which invites edits: a
queue rewritten after work has started, or a tracking page naming another agent.

## Decision

**One shipment per order.** `Shipment.orderId` is `@unique`, so the database refuses a second row.
`POST /api/v1/shipments` claims the order with
`updateMany({ where: { orderNumber, status: "PICKING" } })`, and only the claimer creates the shipment,
its tracking number and first event in one transaction; a loser answers 409 `SHIPMENT_EXISTS`.

**A bounded, race-free assignment window.** `lib/driver-api.ts` `assign` lets STAFF assign or reassign
a driver while the order is SHIPPED, as one conditional write:

    shipment.updateMany({ where: { orderId, order: { status: "SHIPPED" } }, data: { driverId } })

Status check and write are one statement, so a pickup cannot slip between them. After pickup the order
is IN_TRANSIT, the predicate matches nothing, `count` is 0, and the call answers 409
`INVALID_STATE_TRANSITION`: the assignment locks at pickup and stays the record of who carried it. The
advance path requires it (`shipment: { is: { driverId } }`) and the task query selects
`where: { driverId }`.

## Consequences

Duplicate shipping is a database refusal; tracking number, events and assignment hang off one row.
The window is deliberate: staff may correct a choice until the driver starts, and no route rewrites
it afterwards. `app/staff/orders/[id]/assign-driver.tsx` is the single control; `driverId` stays
nullable for historical shipments.

## Alternatives considered

- **Rejected:** letting staff assign before shipping, because the driver would see an order not yet in the
  warehouse's outbound flow.
- **Rejected:** editing `driverId` after pickup, because it rewrites history the customer already tracked.
- **Rejected:** a two-step read-then-write assignment — a pickup can land between the read and the write, and
  the late assignment overwrites a started delivery.
- **Rejected:** a shipment list per order with "latest wins"; every reader needs the same ordering rule.

## Revision history

**2026-11-02 — the first version of this record was wrong.** It stated that `driverId` is written when
the shipment is created and never edited. The driver review showed the rule is unusable: staff must be
able to correct a wrong assignment until the driver starts, and a rule that forbids correction pushes
the mistake into a phone call. The record was rewritten as a bounded window — assignment allowed while
the order is `SHIPPED`, locked at pickup by the same conditional write — and the superseded version is
kept in Git rather than deleted. Rejected by Yin Pei Xu, rewritten and re-signed by Tang Yi Jie; see
[`../process/reviews/05-driver-privacy-2026-11-02.md`](../process/reviews/05-driver-privacy-2026-11-02.md)
and [`reversals.md`](../process/reversals.md) R4.
