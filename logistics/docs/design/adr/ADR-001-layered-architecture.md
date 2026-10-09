# ADR-001 — Layered architecture for a single warehouse application

- **Status:** Accepted
- **Date:** 2026-10-08
- **Deciders:** Tang Yi Jie (lead), Yin Pei Xu (engine), Yang Ting Zhang (architecture and UML)
- **Related:** FR-01…FR-08, NFR-03, RK-07; `docs/diagrams/architecture.puml`

## Context

One Next.js 16.4.3 App Router project on Prisma 6.19.3 with SQLite serves four roles from one
process. Seven members share the work and most met Next.js, Prisma and TypeScript in week one
(RK-07). Two pressures follow. A rule such as "a customer reads only their own orders" must hold for
the HTML page and for the JSON route at once. A new member needs a boundary learnable in an
afternoon and testable without a browser.

## Decision

Four tiers, dependencies pointing down:

1. **Pages** — `app/**/page.tsx`. Read the session through `lib/page-auth.ts`, call a domain function, render.
2. **Route handlers** — `app/api/v1/**/route.ts`. Parse the request, apply `requireSession` with allowed roles, delegate, map errors.
3. **Domain services** — `lib/order-api.ts`, `shipment-api.ts`, `driver-api.ts`, `inventory-api.ts`, `notifications-api.ts`, `reports-api.ts`, `auth.ts`. Transactions, state claims, stock effects, ledger rows, notifications and serializers.
4. **Persistence** — `lib/prisma.ts` and `prisma/schema.prisma` on SQLite, reached from tier 3 and nothing else.

A page and a route that need the same answer call the same function: `/orders` and
`GET /api/v1/orders` both reach `queryOrderList`, and the staff order page and the status route
both reach the order domain module.

## Consequences

Each rule has one home, so a change to the staff serializer is one edit and both views inherit it.
Integration tests call domain functions and handlers against a real temporary SQLite database, which
is how 140 cases run without a browser; the browser suite covers the join between page and handler.
The cost is ceremony: a capability touches a page, a route and a domain module, and review rejects a
page that grew a shortcut.

## Alternatives considered

- **Rejected:** server actions writing to Prisma from the page — the rule would exist once per page, role
  checks would duplicate, and the JSON API used by the tests would drift from the UI.
- **Rejected:** a separate API process behind the front end — a second runtime to start, seed and verify
  for one warehouse, with a direct hit on RK-04.
- **Rejected:** a repository abstraction over Prisma with interfaces and adapters — one implementation, and
  an indirection that would hide the transaction boundary ADR-002 depends on.
