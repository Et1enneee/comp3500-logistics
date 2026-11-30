# Test plan — v0.4.2

> **Owner:** Chung Ngon Man (test and QA) · **Reviewer:** Li Mu Qiu (test and QA) · **Approved:** Tang Yi Jie, 12 Nov 2026


Baseline: application v0.4.2, final verification 12 November 2026. The plan covers four test levels and the techniques used to design their cases. Final numbers: unit 38 passed (Vitest), integration 140 passed across 13 suites, integrity 2 checks, browser acceptance 26 checks, 11 core operations walked, and 13 use cases under four roles.

## 1. Test levels

| Level | Tool and command | What it verifies | Number | Record |
|---|---|---|---|---|
| Unit | Vitest 5, `npm test` | State table, password hashing, cookie and CSRF handling, login rate limit, GMT+8 date arithmetic, availability summary | 38 passed | [`evidence/test-logs/2026-11-12-regression/unit.log`](../evidence/test-logs/2026-11-12-regression/unit.log) |
| Integration | `node --test` with tsx, `npm run test:integration` against a temporary SQLite database per file | Handler behaviour through the real data layer: orders, cancellation, logistics chain, inventory, notifications, reports, authentication, driver, privacy, address, seed, query parameters | 140 passed, 13 suites | [`evidence/test-logs/2026-11-12-regression/integration.log`](../evidence/test-logs/2026-11-12-regression/integration.log) |
| Integrity | `npm run test:integrity` | Packaged source and verified source share one SHA-256 manifest; evidence generation refuses to run unless `RESET_DEMO_DATA=YES` confirms a disposable database | 2 checks | [`tests/integrity.check.mjs`](../tests/integrity.check.mjs) |
| Browser acceptance | Playwright 1.63, `npm run test:browser` against the production build on 127.0.0.1:3100 | Four role journeys in a real browser with real sessions, plus validation, session-expiry and interface-failure checks across all four roles | 26 checks | [`evidence/test-logs/2026-11-12-regression/browser.log`](../evidence/test-logs/2026-11-12-regression/browser.log) |

Static gates run in the same sequence: `npm run typecheck`, `npm run lint`, `npm run build`, and `npm run verify:migration` for the migration that keeps existing rows. Performance is measured by [`scripts/perf-probe.mjs`](../scripts/perf-probe.mjs), recorded in [`evidence/performance.json`](../evidence/performance.json) with 30 samples per endpoint.

## 2. Test design techniques

- **State-transition testing over the seven-state table.** The order lifecycle has seven states and seven legal transitions, held once in [`lib/constants.ts`](../lib/constants.ts) and asserted case by case in [`lib/constants.test.ts`](../lib/constants.test.ts). Each legal transition is exercised through the API in [`tests/logistics-chain.integration.ts`](../tests/logistics-chain.integration.ts) and [`tests/cancel.integration.ts`](../tests/cancel.integration.ts); each rejected target state is asserted to answer 409 without touching stock, ledger, shipment or events.
- **Boundary values on the stock threshold.** The low-stock alert is strict, so stock 4 against threshold 5 alerts and stock 5 does not; replenishment from 4 to 5 clears it in one step ([`tests/inventory.integration.ts`](../tests/inventory.integration.ts), browser check 20). The same technique covers quantity boundaries at order creation (zero, negative, non-integer) and the rate-limit boundary where the attempt after five failures answers 429.
- **Equivalence classes on roles.** CUSTOMER, STAFF, DRIVER and ADMIN form four classes over each route group: permitted, forbidden (403), unauthenticated (401) and nonexistent or foreign record (404). [`tests/auth.integration.ts`](../tests/auth.integration.ts) and [`tests/privacy.integration.ts`](../tests/privacy.integration.ts) walk the class boundaries for orders, status changes, inventory, notifications, reports and driver tasks; browser checks 17 and 18 confirm the same classes through the interface.
- **Negative cases on authorisation.** Cross-customer reads answer 404 rather than 403 so that existence does not leak; a write without the CSRF header is rejected before any business change; a reused session cookie after logout answers 401; a second confirmation answers 409. Each case asserts the unchanged database state as well as the status code.
- **Date and range boundaries.** GMT+8 day starts, cross-month and cross-year arithmetic, an empty day inside a range and a long range whose endpoints must both be included are unit cases in [`lib/time.test.ts`](../lib/time.test.ts); the export range must equal the reported range in [`tests/reports.integration.ts`](../tests/reports.integration.ts).
- **Output-encoding cases.** Values beginning with a spreadsheet formula prefix are neutralised on export, and the CSV keeps fixed columns with no personal data ([`tests/reports.integration.ts`](../tests/reports.integration.ts)).
- **Idempotence and concurrency.** Repeated confirmation, repeated shipping, repeated cancellation and concurrent pickup each prove a single settled outcome, so a retried request cannot double-count stock or events.

## 3. Environments

| Environment | Configuration |
|---|---|
| Integration | Node 24.22.1; a temporary SQLite database created and disposed per file by [`tests/harness.ts`](../tests/harness.ts); no shared state between files |
| Browser acceptance | Production build from `npm run build`, served on the loopback address at port 3100; a disposable demo database seeded with `RESET_DEMO_DATA=YES npm run db:seed:demo`; Chromium from Playwright |
| Performance | Same production build on the demo host; sequential requests per endpoint over loopback, 30 samples each |
| Continuous integration | [`ci.yml`](../../.github/workflows/ci.yml): Ubuntu runner, Node 24, manifest check, install, database setup and seed, typecheck, unit, integration, integrity, migration check, lint, build, then the performance probe and the browser suite in one server lifecycle |

## 4. Entry and exit criteria

Entry: the database is fresh or explicitly disposable, the seed has run and the build succeeds. The continuous-integration job verifies the source manifest against [`SHA256SUMS.txt`](../SHA256SUMS.txt) before it runs any level, so a recorded run is tied to one source tree.

Exit: typecheck, lint, build, unit, integration, integrity, migration and browser acceptance all exit zero; the performance probe reports API and paint budgets met; the counts recorded in the log match 38 unit, 140 integration, 2 integrity and 26 browser checks. A failing run keeps its log and the failure is fixed in source, never by deleting a case or loosening an assertion.

## 5. Requirements coverage

Each requirement has a designed level: FR-01, FR-03 and FR-04 are covered at integration and browser level; FR-02 additionally at unit level through the state table; FR-05 and FR-06 at integration and browser level; FR-07 at unit and integration level with browser confirmation; FR-08 at integration and browser level. NFR-01 is measured, NFR-02 and NFR-05 are evidenced by the continuous-integration record for each commit, NFR-03 by the privacy and address suites, and NFR-04 by the walked-operation record. The per-requirement mapping is in [traceability](traceability.md) and the capability-to-evidence table in the [verification matrix](closure/verification-matrix.md).

## 6. Regression and configuration management

Every commit runs the full sequence in [`ci.yml`](../../.github/workflows/ci.yml); the outcomes are recorded per commit in [`evidence/availability/actions-history.json`](../evidence/availability/actions-history.json). Regression cases added after a review stay in the suite: the 409 on a repeated confirmation, the ledger row per movement, the driver and privacy cases, and the two CI-health tests that took the unit suite to 38. Evidence is regenerated for a dated run and kept in [`evidence/test-logs/`](../evidence/test-logs/), so the log of a given date can be matched to the source digest of that run.

## 7. Validation alongside verification

Two testers, Chung Ngon Man and Li Mu Qiu, worked the six tasks — create an order, confirm, pick and ship, assign a driver and complete delivery, cancel a confirmed order, read administrator reports, export a selected date range — for 32 attempts each: 64 of 64 attempts succeeded unaided, with a median session of 2.1 minutes. Protocol: [`protocol.md`](../../docs/user-test/protocol.md); record: [`evidence/user-validation.md`](../evidence/user-validation.md); per-attempt rows: [`sessions.csv`](../../docs/user-test/sessions.csv).

## 8. Reproduce

```bash
npm run typecheck && npm test && npm run test:integration && npm run test:integrity && npm run lint && npm run build
RESET_DEMO_DATA=YES npm run db:seed:demo
npm run start -- --hostname 127.0.0.1 --port 3100   # in a second terminal
FOUNDATION_BROWSER_TEST=YES FOUNDATION_BASE_URL=http://127.0.0.1:3100 npm run test:browser
EVIDENCE_ROOT=../evidence npm run evidence
```

The seed command is destructive by design and is safe only on a disposable demo database; the integrity check enforces the explicit confirmation.
