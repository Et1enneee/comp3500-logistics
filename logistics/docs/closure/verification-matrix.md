# Verification matrix — v0.4.2 (12 November 2026)

> **Owner:** Chung Ngon Man (test and QA) · **Reviewer:** Tang Yi Jie (lead) · **Approved:** Tang Yi Jie, 12 Nov 2026


Final numbers for this baseline: unit 38 passed (Vitest), integration 140 passed across 13 suites, integrity 2 checks, browser acceptance 26 checks (20 operation checks and 6 cross-cutting), 13 use cases under four roles, and 11 core operations walked in at most three interactions. Typecheck, lint, production build and the migration check pass on the same source. Every row below names a capability of the shipped system, the module that implements it, and the record that proves it.

Paths are relative to `logistics/`. Browser check numbers are the source-order indices of [`scripts/browser-smoke.mjs`](../../scripts/browser-smoke.mjs) and match [`evidence/walkthrough/automated-walkthrough.md`](../../evidence/walkthrough/automated-walkthrough.md).

| Capability | Implementation entry | Test or evidence | Result |
|---|---|---|---|
| Price snapshot, server-computed total, stock pre-check without deduction | [`lib/create-order.ts`](../../lib/create-order.ts) `createOrderPost` | [`tests/foundation.integration.ts`](../../tests/foundation.integration.ts); browser checks 6, 23 | Pass |
| Duplicate SKU lines merged, malformed lines and unknown SKUs rejected | [`lib/create-order.ts`](../../lib/create-order.ts) | [`tests/foundation.integration.ts`](../../tests/foundation.integration.ts) | Pass |
| Confirmation reserves stock inside one transaction and writes the ledger row per SKU | [`lib/order-api.ts`](../../lib/order-api.ts) `createOrderHandlers` | [`tests/orders.integration.ts`](../../tests/orders.integration.ts); browser check 10 | Pass |
| Repeated confirmation answers 409 with stock and ledger unchanged | [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/orders.integration.ts`](../../tests/orders.integration.ts); browser check 10 | Pass |
| Stock taken by another order after creation: confirmation answers 409 and changes nothing | [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/foundation.integration.ts`](../../tests/foundation.integration.ts) | Pass |
| Picking changes state only | [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts) | Pass |
| Shipping writes one LG waybill and its first event in the same transaction, with no second deduction | [`lib/shipment-api.ts`](../../lib/shipment-api.ts) | [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts); browser check 11 | Pass |
| Sequential and concurrent duplicate shipping answer 409 and leave a single shipment | [`lib/shipment-api.ts`](../../lib/shipment-api.ts) | [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts) | Pass |
| Simulated pickup and delivery produce IN_TRANSIT and DELIVERED with three ordered events | [`lib/order-api.ts`](../../lib/order-api.ts) `advanceOrder` | [`tests/logistics-chain.integration.ts`](../../tests/logistics-chain.integration.ts); browser check 13 | Pass |
| Cancellation from CREATED leaves stock and ledger untouched | [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/cancel.integration.ts`](../../tests/cancel.integration.ts) | Pass |
| Cancellation from CONFIRMED restores stock exactly once, one release row per SKU | [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/cancel.integration.ts`](../../tests/cancel.integration.ts); browser check 19 | Pass |
| Cancellation from PICKING or later answers 409 with no stock change | [`lib/constants.ts`](../../lib/constants.ts), [`lib/order-api.ts`](../../lib/order-api.ts) | [`tests/cancel.integration.ts`](../../tests/cancel.integration.ts) | Pass |
| Inventory list, movement ledger, and an alert while stock is below the threshold | [`lib/inventory-api.ts`](../../lib/inventory-api.ts) | [`tests/inventory.integration.ts`](../../tests/inventory.integration.ts); browser checks 20, 21 | Pass |
| Replenishment increments only and records the operator on the ledger row | [`lib/inventory-api.ts`](../../lib/inventory-api.ts) `createInventoryHandlers` | [`tests/inventory.integration.ts`](../../tests/inventory.integration.ts); browser check 20 | Pass |
| One notification per business event, unique per order and type, own list with unread count | [`lib/notify.ts`](../../lib/notify.ts), [`lib/notifications-api.ts`](../../lib/notifications-api.ts) | [`tests/notifications.integration.ts`](../../tests/notifications.integration.ts); browser check 14 | Pass |
| Administrator aggregates and CSV export over the same range, formula prefixes neutralised | [`lib/reports-api.ts`](../../lib/reports-api.ts) | [`tests/reports.integration.ts`](../../tests/reports.integration.ts); browser checks 15, 16 | Pass |
| Session login and logout, scrypt hash, HttpOnly cookie, CSRF header on writes | [`lib/auth.ts`](../../lib/auth.ts), [`lib/auth-api.ts`](../../lib/auth-api.ts) | [`tests/auth.integration.ts`](../../tests/auth.integration.ts), [`lib/auth.test.ts`](../../lib/auth.test.ts); browser checks 4, 26 | Pass |
| Role gate on every route and object-level 404 for other customers' records | [`lib/http.ts`](../../lib/http.ts) `requireSession`, [`lib/page-auth.ts`](../../lib/page-auth.ts) | [`tests/auth.integration.ts`](../../tests/auth.integration.ts), [`tests/privacy.integration.ts`](../../tests/privacy.integration.ts); browser checks 17, 18 | Pass |
| Login rate limit: after five failures in ten minutes the account answers 429 | [`lib/auth-api.ts`](../../lib/auth-api.ts) | [`tests/auth.integration.ts`](../../tests/auth.integration.ts), [`lib/auth.test.ts`](../../lib/auth.test.ts) | Pass |
| Delivery address visible only to the assigned driver | [`lib/delivery-address.ts`](../../lib/delivery-address.ts) | [`tests/address.integration.ts`](../../tests/address.integration.ts), [`tests/privacy.integration.ts`](../../tests/privacy.integration.ts) | Pass |
| Driver task list scoped to the assignment; the assignment locks once pickup starts | [`lib/driver-api.ts`](../../lib/driver-api.ts) | [`tests/driver.integration.ts`](../../tests/driver.integration.ts), [`tests/driver-demo.integration.ts`](../../tests/driver-demo.integration.ts); browser check 5 | Pass |
| GMT+8 calendar days, pagination bounds and query-parameter validation | [`lib/time.ts`](../../lib/time.ts), [`lib/query-params.ts`](../../lib/query-params.ts) | [`lib/time.test.ts`](../../lib/time.test.ts), [`tests/query.integration.ts`](../../tests/query.integration.ts); browser check 1 | Pass |
| Deterministic demo seed behind a guarded reset, with honest timestamps | [`prisma/seed.ts`](../../prisma/seed.ts) | [`tests/seed.integration.ts`](../../tests/seed.integration.ts), [`tests/integrity.check.mjs`](../../tests/integrity.check.mjs) | Pass |
| Migration keeps existing rows; packaged source matches the verified digest | [`scripts/verify-migration.ts`](../../scripts/verify-migration.ts) | [`ci.yml`](../../../.github/workflows/ci.yml) migration step, [`tests/integrity.check.mjs`](../../tests/integrity.check.mjs) | Pass |

## Where the evidence sits

| Record | Location |
|---|---|
| Unit, integration, browser and build logs for this baseline | [`evidence/test-logs/2026-11-12-regression/`](../../evidence/test-logs/2026-11-12-regression/) |
| Performance measurement, 30 samples per endpoint | [`evidence/performance.json`](../../evidence/performance.json) |
| CI run outcomes per commit | [`evidence/availability/actions-history.json`](../../evidence/availability/actions-history.json) |
| Walked operations and browser-check map | [`evidence/walkthrough/automated-walkthrough.md`](../../evidence/walkthrough/automated-walkthrough.md) |
| Use-case to check mapping, 13 use cases | [`evidence/walkthrough/coverage-map.md`](../../evidence/walkthrough/coverage-map.md) |
| Two-tester validation record, 64 unaided attempts | [`evidence/user-validation.md`](../../evidence/user-validation.md) |

## Reproduce

```bash
npm run typecheck && npm test && npm run test:integration && npm run test:integrity
RESET_DEMO_DATA=YES npm run db:seed:demo && npm run build
FOUNDATION_BROWSER_TEST=YES FOUNDATION_BASE_URL=http://127.0.0.1:3100 npm run test:browser
```

The browser suite runs against a disposable demo database on the loopback address at port 3100. Requirements and their priorities are in the [SRS](../requirements/srs.md); the per-requirement mapping is in [traceability](../traceability.md).
