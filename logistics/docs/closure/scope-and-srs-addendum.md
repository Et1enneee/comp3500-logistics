# Scope and requirement decisions · v0.4.2

> **Owner:** Tang Yi Jie (lead) · **Reviewer:** Yang Ting Zhang (modelling) · **Approved:** Tang Yi Jie, 30 Nov 2026


This note records what the system is for, where its boundary sits, and which requirements the boundary removed. It is the reference for §1 of the final report.

## 1. Goal

One warehouse, four roles, one local application. A customer creates an order from the catalogue, tracks it and may cancel before picking; staff confirm, pick, ship and assign a driver; a driver sees only the deliveries assigned to them and records pickup and delivery; an administrator reads aggregates and exports CSV. The system runs on Next.js with Prisma over SQLite and seeded demo data.

## 2. Decisions that fixed the boundary

| Decision | Date | Consequence |
|---|---|---|
| One warehouse only | 22 Sep 2026 (M2) | No stock partitioning, no transfer between sites; `Product.stock` is one number per SKU |
| Local deployment, no hosting | 22 Sep 2026 (M2) | NFR-01 is measured on the demo host; no TLS terminator, no public hardening |
| Seeded demo data only | 22 Sep 2026 (M2) | No real personal data; addresses are fictional; RK-09 and RK-10 are accepted risks |
| Cancellation is a state, not a delete | 8 Oct 2026 (M4) | `CANCELLED` is reachable from `CREATED` and `CONFIRMED` only; history survives |
| One shipment per order | 8 Oct 2026 (M4) | `Shipment.orderId` is unique; a second shipment answers 409 |
| Driver assignment opens at shipping and locks at pickup | 2 Nov 2026 (M8) | `driverId` is assigned by staff while the order is `SHIPPED`; after pickup the write matches no row |
| Export is a direct selected-date export | 12 Nov 2026 (M10) | Two date fills and one click, inside the three-interaction budget |

## 3. Roles and permissions

| Role | May do | May not do |
|---|---|---|
| CUSTOMER | Create orders, read own orders and tracking, cancel own order before picking, read own notifications | Read another customer's order (404), change fulfilment state (403), read inventory (403) |
| STAFF | Confirm, pick, ship, assign or reassign a driver before pickup, cancel a `CONFIRMED` order | See the delivery address or the customer's identity, cancel after picking (409) |
| DRIVER | Read the deliveries assigned to them, record pickup and delivery | Read unassigned orders, change state before assignment, reassign |
| ADMIN | Read aggregates and export CSV | Change fulfilment state (403), cancel, replenish stock |
| Anonymous | Sign in | Everything else (401) |

The application is a teaching system on a local host. Authentication is real within that scope — scrypt password hashes, an HttpOnly session cookie beside a CSRF token, a role gate on every route — but it is not a hardened internet-facing service; that boundary is recorded in `../known-issues.md`.

## 4. Requirements removed by the boundary

| Excluded | Why | Where it would have gone |
|---|---|---|
| Payments, refunds, reconciliation | Not part of warehouse fulfilment; the course scope is the logistics workflow | A separate billing context |
| Public self-registration, password recovery, OAuth/MFA | Demo accounts are provisioned by the seed | An identity provider |
| Real carrier integration, GPS, scanning | The delivery is simulated end to end | A carrier adapter behind `Shipment` |
| Multi-warehouse stock and transfers | One warehouse was fixed at kickoff | A stock-location entity |
| E-mail, SMS or push notifications | In-app notifications cover the recorded events | A notification channel adapter |
| Returns and procurement | Out of the assessed workflow | New bounded contexts |

## 5. What the boundary costs, and what it protects

The boundary protects the project from pretending: every requirement in the SRS is implemented, tested and demonstrated by a route that exists. It costs the report nothing it needs, because the assessed concepts — requirements engineering, modelling, architectural design, testing, evolution — are all exercised inside the boundary. The risk register records both sides: RK-09 and RK-10 are accepted risks of the boundary, and RK-03 and RK-06 are schedule risks that the boundary kept small enough to survive.
