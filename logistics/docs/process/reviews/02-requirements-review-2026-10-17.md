# Increment 2 review — Requirements review

| Field | Value |
|---|---|
| Increment | 2 — 17 October review (requirements review), 17 October 2026 |
| Record date | 2026-10-17 |
| Version reviewed | v0.2 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Fail** — v0.2 is not released as a baseline; two Must-requirement defects open |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Confirmation handler under review | `logistics/lib/order-api.ts` |
| Schema as it stood at v0.2 | `logistics/prisma/schema.prisma` |
| Archived v0.2 suite output | `logistics/docs/evidence-history/v0.2-v0.3/` |
| Requirement set | `logistics/docs/requirements/srs.md` |
| Traceability matrix | `logistics/docs/traceability.md` |
| Contract set | `logistics/docs/contracts/api.md`, `logistics/docs/contracts/state-machine.md` |
| Increment register | `logistics/docs/process/increments.md` |
| Risk register | `logistics/docs/process/risks.md` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | v0.2 foundation reached `main` by pull request; the workflow ran typecheck, unit and integration on the head commit |
| D2 Test evidence | **Fail** | No case submitted a second confirmation for the same order, and no case asserted an inventory row for a stock movement. The suite covered one successful confirmation per order |
| D3 Contract sync | **Fail** | `docs/contracts/data-model.md` has no ledger entity and `docs/contracts/api.md` states no rule for a repeated request, so the contract cannot express the intended behaviour |
| D4 Change record | Pass | Changelog section for v0.2 with the two defects entered on the day of the review |
| D5 Dated evidence | **Fail** | The failing behaviour is described from the code and from manual requests; no dated log records it, so the defect is not yet reproducible from an artefact |
| D6 Review gate | Pass | This record; the gate result is Fail, which is what reopens the increment |
| D7 Requirement ID | Pass | Both defects name FR-02 and FR-04 |
| D8 Demo safety | Pass — not applicable | No packaged submission and no manifest exist at v0.2 |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-02-01 | Critical | A second confirmation of the same CREATED order was accepted. The handler read the order, checked the status in application code, then wrote, so two requests arriving together both passed the check and both decremented stock | FR-02 | Yin Pei Xu | **Open** — closed on 2026-10-26 as F-03-01 |
| F-02-02 | High | Stock moved with no ledger row: the quantity changed and nothing recorded the movement, so FR-04 could not be verified and a lost unit could not be traced to an order | FR-04 | Yin Pei Xu | **Open** — closed on 2026-10-26 as F-03-02 |
| F-02-03 | High | The refusal path had no test at all; a run of the suite passed whether or not a repeat was rejected | FR-02, NFR-05 | Chung Ngon Man | **Open** — closed on 2026-10-26 with `tests/orders.integration.ts`, case "PATCH: successful confirmation + repeated call has no effects" |
| F-02-04 | Medium | Cancellation from CONFIRMED existed as a design rule with no route, and the "release exactly once" condition was unspecified | FR-02 | Tang Yi Jie | **Open** — carried to v0.4.0; closed on 2026-11-01 as F-04-04 |
| F-02-05 | Low | The state document and the code disagreed on the state a rejected confirmation leaves behind | FR-02 | Yang Ting Zhang | **Closed** — 409 with business data unchanged recorded in `docs/contracts/api.md` |

## Exit criteria met

The gate fails and the increment does not close. Two Must requirements, FR-02 and FR-04, do not hold in
the delivered behaviour, the suite cannot detect either defect, and the contract has no place to state
the ledger rule. The exit condition is therefore written as a work order rather than a review outcome:
v0.2 is not tagged, the two defects travel to the confirmation increment on 26–28 October 2026, and that
increment closes only on a dated run that shows the repeat refused and a ledger row written. The dated
run exists at `logistics/docs/verification-original-1026.md` and closes both.

## Evidence

- `logistics/docs/evidence-history/v0.2-v0.3/unit.log` — 9 unit tests passed at the archived v0.2/v0.3 boundary.
- `logistics/docs/evidence-history/v0.2-v0.3/integration.log` — 28 integration tests passed, none exercising a repeat confirmation.
- `logistics/docs/evidence-history/v0.2-v0.3/browser.log`, `browser-results.json` — browser run archived with the same boundary.
- `logistics/docs/traceability.md` — FR-02 and FR-04 rows as they stood before the defects were closed.
- `logistics/evidence/user-validation.md` — increment 2 rows: T1 pass for both testers, every other task `—`.
- `logistics/docs/process/increments.md` — register row 2, outcome "two defects found: repeat submissions, no stock ledger".
