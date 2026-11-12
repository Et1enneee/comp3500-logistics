# Increment 6 review — Diagram review

| Field | Value |
|---|---|
| Increment | 6 — Diagram review, 10–11 November 2026 |
| Record date | 2026-11-11 |
| Version reviewed | v0.4.1 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — four diagrams redrawn and checked against code |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Critique matrix and reconciliation | `logistics/docs/diagrams/compliance.md` |
| State model diagram | `logistics/docs/diagrams/state-machine.puml` |
| Architecture diagram | `logistics/docs/diagrams/architecture.puml` |
| Sequence diagram | `logistics/docs/diagrams/sequence-diagram.puml` |
| Use-case diagram | `logistics/docs/closure/usecase.puml` |
| Entity-relationship diagram | `logistics/docs/diagrams/er.puml` |
| Repository audit, 10 November 2026 | `logistics/docs/audit-2026-11-10.md` |
| Transition table the diagrams must match | `logistics/lib/constants.ts` |
| Status and shipment routes | `logistics/app/api/v1/orders/[id]/status/route.ts`, `logistics/app/api/v1/shipments/route.ts` |
| Schema the ER model describes | `logistics/prisma/schema.prisma` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Diagram work landed by pull request; the four `.puml` sources and their exported `.svg` files moved in one change |
| D2 Test evidence | Pass — not applicable | No behaviour changed, so no case was added or removed; the existing suites remain the regression evidence for the model |
| D3 Contract sync | Pass | Each diagram names the code path it depicts: `state-machine.puml` matches `ALLOWED_TRANSITIONS`, `sequence-diagram.puml` names the live routes, `er.puml` labels schema multiplicity and the API constraint |
| D4 Change record | Pass | v0.4.1 changelog names the diagram correction; no version bump beyond the patch already released |
| D5 Dated evidence | Pass | `compliance.md` carries the critique, the successor file and a reconciliation row per criticism; `audit-2026-11-10.md` records the 10 November audit |
| D6 Review gate | Pass | This record |
| D7 Requirement ID | Pass | FR-02 for the lifecycle, FR-08 for the driver actor, FR-01 and FR-03 for the ER cardinalities |
| D8 Demo safety | Pass — not applicable | Documents only; no seed, manifest or guard touched |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-06-01 | High | The state diagram omitted IN_TRANSIT and drew a rejected cancellation as a self-loop, so the picture disagreed with the seven-transition table the code enforces | FR-02 | Yang Ting Zhang | **Closed** — `state-machine.puml` redrawn: seven transitions, no self-loop, terminal states marked |
| F-06-02 | High | The use-case diagram marked cancellation as pending and omitted the driver actor after the driver role shipped on 2 November 2026 | FR-02, FR-08 | Yang Ting Zhang | **Closed** — `usecase.puml` redrawn with four labelled `«actor»` boxes and the 13 use cases under them |
| F-06-03 | High | The confirmation sequence still called the retired `POST /confirm` | FR-02 | Yin Pei Xu | **Closed** — `sequence-diagram.puml` redrawn against `PATCH /api/v1/orders/{id}/status` followed by `POST /api/v1/shipments` |
| F-06-04 | Medium | The architecture figure arranged layer blocks horizontally and mixed actors into the layer stack, which reads as a role-based decomposition rather than a layered one | FR-02 | Yang Ting Zhang | **Closed** — `architecture.puml` redrawn top-down: pages, route handlers, domain services, Prisma and SQLite, actors outside the stack |
| F-06-05 | Medium | The presentation still carries a planning date of 28 September and an API p95 of 18.2 ms; the repository records 9–11 October and a probe with targets of API p95 ≤ 2000 ms and first paint p95 ≤ 3000 ms, measured at 3.2–13.6 ms and 64–96 ms | NFR-01, NFR-05 | Wu Peng Bo | **Closed** — reconciliation rows in `compliance.md` point at `evidence/performance.json`; the deck quotes the record and is not itself evidence |
| F-06-06 | Low | The ER model left multiplicity ambiguous: the schema permits zero order items while the creation route requires one, and the shipment is optional and unique per order | FR-01, FR-03 | Yang Ting Zhang | **Closed** — multiplicity labels added to `er.puml` with a note on the API-side constraint; not a redraw |

## Exit criteria met

The increment closes on the review outcome and on four redrawn sources. Use case, architecture, state
model and sequence were redrawn on 10–11 November 2026 and each was checked line by line against the
code path it depicts — `lib/constants.ts` for the lifecycle, the two route files for the sequence, the
four-tier call chain for the architecture, and the shipped role set for the actors. The ER model received
multiplicity labels in the same pass. Every criticism in `compliance.md` has a successor file and a
reconciliation row, and the deck figures that disagreed with the repository are reconciled against the
record rather than the record against the deck.

## Evidence

- `logistics/docs/diagrams/compliance.md` — critique table with successors and §9 reconciliation rows.
- `logistics/docs/diagrams/state-machine.puml`, `architecture.puml`, `sequence-diagram.puml`, `er.puml` and the exported `.svg` files.
- `logistics/docs/closure/usecase.puml` and `usecase.svg` — four labelled actor boxes, 13 use cases.
- `logistics/docs/audit-2026-11-10.md` — the 10 November audit observations each diagram was corrected against.
- `logistics/lib/constants.ts` — `ALLOWED_TRANSITIONS`, the table the state model is checked against.
- `logistics/docs/process/increments.md` — register row 6, outcome "four diagrams redrawn and checked".
