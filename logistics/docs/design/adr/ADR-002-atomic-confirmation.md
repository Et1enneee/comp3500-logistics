# ADR-002 — Atomic confirmation with a guarded stock claim

- **Status:** Accepted
- **Date:** 2026-10-27
- **Deciders:** Tang Yi Jie, Yin Pei Xu, Chung Ngon Man
- **Related:** FR-02, FR-04; findings F-02-01, F-02-02, F-03-01…F-03-03

## Context

On 17 October 2026 the review found that a repeat confirmation deducted stock twice: the handler
read the order, checked `status === "CREATED"` in application code, then wrote, so two concurrent
requests both passed the check. The same review found no ledger, so a deduction left no trace.
SQLite serialises writers but grants no lock across a read and a later write; a Prisma interactive
transaction is the only place where a claim and its side effects stay indivisible.

## Decision

Confirmation is one interactive transaction at `Serializable` isolation whose first statement is the
claim:

1. `order.updateMany({ where: { id, status: "CREATED" } })`; a count of 0 means 404 `ORDER_NOT_FOUND` or 409
   `INVALID_STATE_TRANSITION`.
2. Per product, in ascending product-id order, `product.updateMany({ where: { id, stock: { gte: quantity } } })`;
   a count of 0 throws 409 `INSUFFICIENT_STOCK` and rolls back every claim already made.
3. One `InventoryLog` row per movement: negative `delta`, reason `ORDER_CONFIRM`, actor recorded.
4. The customer notification, relying on `@@unique([orderId, type])` so a duplicate cannot notify twice.

Retryable driver errors retry up to three times; `HttpError` refusals never do. Cancellation mirrors
the pattern with its own guard (`status: "CONFIRMED"`) and reason `ORDER_CANCEL_RELEASE`, which
makes the release happen once and never from CREATED.

## Consequences

A repeat and a short stock both answer 409 with business data unchanged, distinguishable by error
code. No handler deducts without a ledger row, because the row is written in the same transaction.
One SQLite writer means concurrent confirmations can exhaust the retry budget and return 503,
recorded as item 3 of `docs/known-issues.md`. Review rejects a write path that reads the status
first.

## Alternatives considered

- **Rejected:** deduct at order creation; abandoned orders would hold stock, and FR-01 states stock is
  unchanged at creation.
- **Rejected:** keep the read-then-write check and widen the retry; the window is the defect, and a retried
  lost update deducts twice.
- **Rejected:** status 200 with a warning body; clients cannot tell a repeat from a success.
- **Rejected:** a database trigger for the ledger; it is invisible to tests and cannot record the acting user.

## Revision history

**2026-10-22 — an earlier answer to the repeat-submission defect, withdrawn.** The first proposal on
record was to disable the Confirm control once pressed. It was withdrawn the same day: the second
request does not have to come from our interface, so an interface guard cannot make the rule true.
The guard moved into the transaction, which is the decision above. Reproduced by Chung Ngon Man,
withdrawn by Tang Yi Jie, implemented by Yin Pei Xu; the failing case was written before the fix and
is recorded in [`../process/reviews/03-confirmation-2026-10-28.md`](../process/reviews/03-confirmation-2026-10-28.md)
and in [`reversals.md`](../process/reversals.md) R2.
