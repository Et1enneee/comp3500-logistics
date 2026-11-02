# Increment 4 review — Integrated application

| Field | Value |
|---|---|
| Increment | 4 — Integrated application, 1 November 2026 |
| Record date | 2026-11-01 |
| Version reviewed | v0.4.0 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — three role workflows integrated; two findings open into increment 5 |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Customer, staff and admin pages | `logistics/app/orders/page.tsx`, `logistics/app/staff/page.tsx`, `logistics/app/admin/page.tsx` |
| Session, order and inventory routes | `logistics/app/api/v1/`, `logistics/lib/order-api.ts`, `logistics/lib/inventory-api.ts` |
| Authentication and boundary rules | `logistics/lib/auth.ts`, `logistics/lib/http.ts` |
| Schema with sessions and notifications | `logistics/prisma/schema.prisma` |
| Role walkthroughs | `logistics/docs/walkthrough/customer.md`, `staff.md`, `admin.md`, `moderator.md` |
| API additions for v0.4.0 | `logistics/docs/contracts/api.md` |
| Acceptance scenarios | `logistics/docs/acceptance.md` |
| Version record | `logistics/CHANGELOG.md` v0.4.0 section |
| Validation record | `logistics/evidence/user-validation.md` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Integration merged by pull request; green typecheck, unit, integration, integrity, lint and build |
| D2 Test evidence | Pass | Every delivered card has its cases: `foundation`, `orders`, `cancel`, `logistics-chain`, `inventory`, `notifications`, `reports` and `auth` suites. The missing privacy suite is F-04-02 and opens a card in increment 5 |
| D3 Contract sync | Pass | `api.md` v0.4.0 additions section documents sessions, order centre, cancellation, inventory, notifications and reports; `data-model.md` and `traceability.md` updated in the same pull request |
| D4 Change record | Pass | v0.4.0 changelog section names FR-01…FR-07 and NFR-03, NFR-04 |
| D5 Dated evidence | Pass | Role walkthroughs dated 1 November 2026; validation rows 4a for both testers |
| D6 Review gate | Pass | This record |
| D7 Requirement ID | Pass | Every card names its FR or NFR; the driver gap is recorded against FR-08 |
| D8 Demo safety | Pass | Seed rebuilt 56 orders with real password hashes, `RESET_DEMO_DATA=YES` gate intact, integrity checks green |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-04-01 | High | The driver role is in scope as FR-08 but the `Role` enum at this commit carries CUSTOMER, STAFF and ADMIN; there is no driver page, no assignment route and no task list | FR-08, RK-01 | Yin Pei Xu | **Open** — increment 5; closed on 2026-11-02 as F-05-01 |
| F-04-02 | High | No automated case asserted that staff order responses omit customer identity and delivery address. The rule lived in the serializers with nothing to catch a regression | NFR-03 | Chung Ngon Man | **Open** — increment 5; `tests/privacy.integration.ts` "Staff order and inventory responses minimize customer identity" added |
| F-04-03 | Medium | Report export required applying the filter first: four interactions against the NFR-04 budget of three. Measured on the admin page, recorded, not argued | NFR-04 | Tang Chao | **Open** — raised as issue #15; closed in increment 7 on 2026-11-11 |
| F-04-04 | Medium | Cancellation from CONFIRMED shipped in code and in the UI but was absent from the acceptance table, so the restock-once rule had no written scenario | FR-02, FR-04 | Li Mu Qiu | **Closed** — FR-02/FR-04 cancellation rows added to `docs/acceptance.md`; `tests/cancel.integration.ts` pins the exactly-once release and the 409 after picking |
| F-04-05 | Low | The driver task T3 could not be attempted in this increment; row 4b is a planning sheet, not a pass | NFR-05 | Wu Peng Bo | **Closed** — the validation record states T3 as `—` and labels 4b as driver planning, so no pass is claimed |

## Exit criteria met

The increment closes on the integration it was created for: customer, staff and administrator workflows
run end to end against one database, the walkthroughs for those three roles are written and dated, and
the validation rows for 1 November 2026 show both testers completing T1, T2, T4, T5 and T6 with T3
recorded as not implemented. D1–D8 pass for the delivered cards; F-04-01 and F-04-02 are the two gaps
that the next increment exists to close, and both name an owner and a target date.

## Evidence

- `logistics/docs/walkthrough/customer.md`, `staff.md`, `admin.md` — dated role walkthroughs for the integrated flows.
- `logistics/evidence/user-validation.md` — increment 4 rows: `4a core` with T1, T2, T4, T5, T6 pass and T3 `—`; `4b driver plan` with every task `—`.
- `logistics/docs/acceptance.md` — acceptance scenarios for order, confirmation, cancellation, inventory, notifications and reports.
- `logistics/tests/` — `foundation`, `orders`, `cancel`, `logistics-chain`, `inventory`, `notifications`, `reports`, `auth` suites.
- `logistics/CHANGELOG.md` — v0.4.0 section: sessions, order centre, cancellation, inventory, notifications, reports, migration.
- `logistics/docs/process/increments.md` — register row 4, outcome "customer, staff, admin workflows end-to-end".
