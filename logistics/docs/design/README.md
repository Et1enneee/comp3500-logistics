# Design decisions

> **Owner:** Tang Yi Jie (lead) · **Reviewer:** Yang Ting Zhang (modelling) · **Approved:** Tang Yi Jie, 2 Nov 2026


This directory holds the architecture decision records for the warehouse logistics application
(COMP 3500SEF, Group 42) and the index that ties them to the code. One decision, one file, MADR shape:
status, date, deciders, context, decision, consequences, alternatives considered. Each consequence names
a path in this repository, so a reader can check the decision against the code rather than against the
prose.

## Layered architecture

The application is one Next.js process with four tiers and a single direction of dependency:

1. **Pages** — `app/**/page.tsx` server components read the session, call a domain function and render; no rule and no query lives here.
2. **Route handlers** — `app/api/v1/**/route.ts` parse the request, apply `requireSession` with the allowed roles, delegate, and map errors to HTTP.
3. **Domain services** — `lib/order-api.ts`, `shipment-api.ts`, `driver-api.ts`, `inventory-api.ts`, `notifications-api.ts`, `reports-api.ts`, `auth.ts` own transactions, state claims, stock effects, ledger rows and notifications.
4. **Persistence** — `lib/prisma.ts` and `prisma/schema.prisma` on Prisma 6.19.3 with SQLite, reached from domain services and from nowhere else.
5. **Consequence of the layering** — a page and a route that need the same answer call the same function, so the HTML view and the JSON view cannot disagree, and integration tests exercise the rule without a browser.

## Decision index

| ADR | Decision | Status | Date | Code it governs |
|---|---|---|---|---|
| [ADR-001](adr/ADR-001-layered-architecture.md) | Layered architecture: pages → route handlers → domain services → Prisma/SQLite | Accepted | 2026-10-08 | `app/`, `lib/`, `prisma/` |
| [ADR-002](adr/ADR-002-atomic-confirmation.md) | Atomic confirmation with a guarded stock claim in one transaction; 409 on repeat or short stock | Accepted | 2026-10-27 | `lib/order-api.ts` `confirmOrder`, `cancelOrder` |
| [ADR-003](adr/ADR-003-table-driven-lifecycle.md) | One legal-transition table shared by domain code, tests and diagrams | Accepted | 2026-10-09 | `lib/constants.ts`, `lib/constants.test.ts` |
| [ADR-004](adr/ADR-004-shipment-and-driver-lifetime.md) | One shipment per order; bounded driver assignment window (SHIPPED only, locked at pickup) | Accepted | 2026-11-02 | `prisma/schema.prisma` `Shipment`, `lib/shipment-api.ts`, `lib/driver-api.ts` |
| [ADR-005](adr/ADR-005-authentication-design.md) | scrypt password hashes, SHA-256 session tokens, HttpOnly cookie with CSRF token, role gate per route | Accepted | 2026-10-30 | `lib/auth.ts`, `lib/http.ts`, `lib/page-auth.ts` |
| [ADR-006](adr/ADR-006-evidence-and-reproducibility.md) | SHA-256 manifest, `RESET_DEMO_DATA=YES` guard, deterministic seed, per-commit CI | Accepted | 2026-11-12 | `SHA256SUMS.txt`, `prisma/seed.ts`, `scripts/run-verification.mjs`, `.github/workflows/ci.yml` |

## How these records are maintained

A decision is written when it is taken, not when it is remembered: ADR-002 exists because the 17 October
review found the defect it removes. Statuses are `Proposed`, `Accepted`, `Superseded` and `Deprecated`. A
reversed decision is never edited in place; it is superseded by a new record that names the old one, and
the old one keeps its text so the reasoning survives the reversal. Every increment review in
[`../process/reviews/`](../process/reviews/) checks that the ADRs still match the code paths they name,
and the review record carries the citation when a decision was tested there — ADR-002 in the increment 3
review, ADR-004 in the increment 5 review, ADR-006 in the increment 8 review.

Related reading: the process rules in [`../process/definition-of-done.md`](../process/definition-of-done.md),
[`../process/git-workflow.md`](../process/git-workflow.md) and
[`../process/change-control.md`](../process/change-control.md); the contracts in
[`../contracts/`](../contracts/); the architectural figures in [`../diagrams/architecture.puml`](../diagrams/architecture.puml).
