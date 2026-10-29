# Increment 3 review — Confirmation

| Field | Value |
|---|---|
| Increment | 3 — Confirmation, 26–28 October 2026 |
| Record date | 2026-10-28 |
| Version reviewed | v0.3, re-cut as v0.3.1 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — both row-2 defects closed; v0.3.1 baselined |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Confirmation and status routes | `logistics/lib/order-api.ts` |
| Inventory ledger entity | `logistics/prisma/schema.prisma` |
| Confirmation suite | `logistics/tests/orders.integration.ts` |
| HTTP record, 26 October 2026 | `logistics/docs/verification-original-1026.md` |
| v0.3.1 run logs | `logistics/docs/verification-logs/v0.3.1/` |
| v0.3.1 verification summary | `logistics/docs/verification-v0.3.1.md` |
| Contract set | `logistics/docs/contracts/api.md`, `logistics/docs/contracts/data-model.md`, `logistics/docs/contracts/state-machine.md` |
| State diagram | `logistics/docs/diagrams/state-machine.puml` |
| Increment register | `logistics/docs/process/increments.md` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Confirmation and ledger on `main` by pull request; green typecheck, unit, integration, lint and build on the head commit |
| D2 Test evidence | Pass | `tests/orders.integration.ts` covers repeat confirmation, short stock, duplicate lines, multi-product ledger rows, rollback and injected ledger failure; `lib/constants.test.ts` pins the seven transitions |
| D3 Contract sync | Pass | `data-model.md` gains the ledger entity, `api.md` gains the 409 rules, `state-machine.md` names the implemented route per transition, `traceability.md` rows FR-02 and FR-04 updated |
| D4 Change record | Pass | v0.3 section and the v0.3.1 revision section in `CHANGELOG.md`, each naming FR-02 and FR-04 |
| D5 Dated evidence | Pass | `docs/verification-original-1026.md` records the 26 October HTTP run; `docs/verification-logs/v0.3.1/` holds the 28 October typecheck, unit (9), integration (39), lint, build, browser (16/16) and server logs |
| D6 Review gate | Pass | This record; F-02-01 and F-02-02 are closed by name |
| D7 Requirement ID | Pass | Every card in the increment names FR-02 or FR-04 |
| D8 Demo safety | Pass | Seed refuses to wipe without `RESET_DEMO_DATA=YES`; the run starts from a fresh database verified at `users=0 / orders=0`, then seeds 3 users and 10 products |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-03-01 | Critical | Repeat confirmation deducted stock twice because the status check ran before the write. The fix makes the first statement of the transaction a conditional write, `updateMany({ where: { id, status: "CREATED" } })`; a second request claims zero rows and receives 409 `INVALID_STATE_TRANSITION` with business data unchanged | FR-02 | Yin Pei Xu | **Closed** — `lib/order-api.ts` `confirmOrder`; `tests/orders.integration.ts` "PATCH: successful confirmation + repeated call has no effects" |
| F-03-02 | High | Stock moved with no record. The fix writes one `InventoryLog` row per movement inside the same transaction, `delta` negative, reason `ORDER_CONFIRM`, actor recorded | FR-04 | Yin Pei Xu | **Closed** — `prisma/schema.prisma` `InventoryLog`; "PATCH: multi-product success writes one log per product" |
| F-03-03 | High | A confirmation could deduct one product and fail on the next. The fix claims each product with `updateMany({ where: { stock: { gte: quantity } } })`; a shortfall throws 409 `INSUFFICIENT_STOCK` and the transaction rolls back everything already claimed | FR-02, FR-04 | Yin Pei Xu | **Closed** — "PATCH: later stock shortage rolls back earlier decrement/log/status" |
| F-03-04 | Medium | `PATCH` accepted `to=SHIPPED`, which would have produced a shipment without a carrier. The target list now refuses it with 400 and names `POST /api/v1/shipments` | FR-03 | Tang Chao | **Closed** — `TRANSITION_TARGETS` in `lib/order-api.ts` |
| F-03-05 | Low | The release shipped a documentation revision after the code tag, so the number moved | — | Wu Peng Bo | **Closed** — v0.3.1 section, `BASELINE-v0.3.1.json` and the version line in the register |

## Exit criteria met

The increment closes on a recorded test run rather than on opinion. The confirmation suite passes with
the repeat refused and the ledger row present, the archived v0.3.1 logs show 9 unit and 39 integration
tests green with 16 browser checks, and the 26 October HTTP record shows the refusal on a real request
against a disposable database. F-02-01 and F-02-02 are closed by name, the contract set states the new
rules, and the version is baselined as v0.3.1.

## Evidence

- `logistics/tests/orders.integration.ts` — nine confirmation cases, including the repeat and the rollback cases quoted above.
- `logistics/docs/verification-original-1026.md` — `ORD-20261026-0001`, SKU001 × 2, 300 cents, second confirmation refused with 409 and stock unchanged.
- `logistics/docs/verification-logs/v0.3.1/` — `typecheck.log`, `unit.log` (9 passed), `integration.log` (39 passed), `lint.log`, `build.log`, `browser.log` (16/16), `server.log`.
- `logistics/prisma/schema.prisma` — `InventoryLog` model with `productId`, `delta`, `reason`, `orderId`, `actorId`.
- `logistics/evidence/user-validation.md` — increment 3 rows: T1 and T2 pass for both testers.
- `logistics/docs/process/increments.md` — register row 3, outcome "both defects closed".
