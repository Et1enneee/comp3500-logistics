# ADR-003 — Table-driven order lifecycle

- **Status:** Accepted
- **Date:** 2026-10-09
- **Deciders:** Tang Yi Jie, Yin Pei Xu, Yang Ting Zhang
- **Related:** FR-02, FR-04, RK-02; `lib/constants.ts`, `lib/constants.test.ts`, `docs/diagrams/state-machine.puml`

## Context

The lifecycle is small and it is quoted in five places: the Prisma enum, the status route, the UI
badge labels, the state diagram and the report. Seven states — CREATED, CONFIRMED, PICKING, SHIPPED,
IN_TRANSIT, DELIVERED, CANCELLED — and seven legal transitions: CREATED→CONFIRMED,
CREATED→CANCELLED, CONFIRMED→PICKING, CONFIRMED→CANCELLED, PICKING→SHIPPED, SHIPPED→IN_TRANSIT,
IN_TRANSIT→DELIVERED. Anything else is refused. The risk register carries RK-02, contract rework
caused by changes made without a contract; a lifecycle drifting between five artefacts is that risk.

## Decision

One table, one function, one module. `lib/constants.ts` holds `ORDER_STATUS` (the seven names),
`STATUS_LABEL` (display text, so no page hard-codes a label), `ALLOWED_TRANSITIONS` (the seven
pairs) and `canTransition(from, to)`. The Prisma enum repeats the seven names because the database
needs them. The unit suite iterates the table with `it.each` over the seven legal pairs and asserts
the refusals: CREATED→DELIVERED, CANCELLED→anything, DELIVERED→anything, and every cancellation
after picking. The The table declares; the write enforces. Each transition is a conditional write on
the source status — `updateMany({ where: { id, status: from } })` — inside the transaction of
ADR-002, because calling `canTransition` and then writing reopens the read-then-write window that
produced the v0.2 defect. The route layer excludes SHIPPED from the status endpoint: shipping needs
a carrier, so it goes through `POST /api/v1/shipments`.

## Consequences

A lifecycle change is a visible edit to one table plus its test case, and diagram and report are
checked against it at review. The unit suite names each pair, so a silent extra transition fails a
named case. Adding a transition requires three edits — table entry, guarded write, case — and review
looks for all three. Transition effects stay outside the table: stock release belongs to
cancellation from CONFIRMED, and the table does not pretend to describe it.

## Alternatives considered

- **Rejected:** status strings compared inline in each handler — the v0.2 code did this and the sixth state
  vanished from the diagram within two weeks.
- **Rejected:** a state-machine library — a dependency for seven pairs, on the members least familiar with
  the stack (RK-07).
- **Rejected:** enforce by calling `canTransition` before the write — two layers trusting each other and a
  time-of-check/time-of-use window; the database predicate must be the guard.
