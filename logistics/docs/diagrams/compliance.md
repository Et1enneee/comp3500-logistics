# Diagram review — response to the critique of 10 November 2026

> **Owner:** Yang Ting Zhang (modelling) · **Reviewer:** Tang Yi Jie (lead) · **Approved:** Tang Yi Jie, 11 Nov 2026


The lecturer's criticism was one sentence long and applied to four figures: *some diagrams are incorrect; the role-based design is clear.* With Yang Ting Zhang chairing, we read that as a demand for one thing — each figure must decide something, and must say the same thing as the code. The review ran on 10–11 November and closed in `../process/reviews/06-diagram-review-2026-11-11.md`.

## What changed

| Figure | What was wrong | What replaced it | Checked against |
|---|---|---|---|
| Use cases | Actors were drawn, but not which role may start which use case — permission lived in prose | One table-figure: thirteen use cases down the page, four roles across, a filled dot for "may start"; a fifth column carries the browser check that exercises each use case | `lib/http.ts` role gates; `docs/closure/usecase.puml`; `evidence/walkthrough/coverage-map.md` |
| State model | The historical source omitted `IN_TRANSIT` and drew a rejected request as a loop, so the figure taught the wrong rule | Seven states, seven edges, each edge labelled with its stock effect; cancellation drawn as a terminal state, not a return arrow | `lib/constants.ts`; `lib/constants.test.ts`; `contracts/state-machine.md` |
| Sequence | The confirmation sequence used a `POST /confirm` route that does not exist, and hid the transaction | Four lifelines — staff, route handler, domain module, Prisma/SQLite — with the guarded claim, ledger row, notification, and the two returns, 200 and 409 | `lib/order-api.ts` `confirmOrder`; `tests/orders.integration.ts` |
| Entity model | Attributes were missing, and multiplicity was implied but not drawn | Every attribute that carries a requirement, with `Shipment.orderId` marked unique and a key note for each relation | `prisma/schema.prisma` |
| Architecture | Layer blocks were arranged horizontally with abbreviated names, so a reader needed the narration to decode them | Top-down layers with full names and labelled interfaces, and the transaction boundary drawn inside the handler layer | `app/**` and `lib/**`; ADR-001 |

## Notation decisions

- **Actors.** Role boxes are labelled rectangles with an `«actor»` stereotype rather than stick figures, because the matrix is read as a table and a stick figure does not align to a column.
- **Colour.** No figure uses colour as the only carrier of meaning: the use-case matrix distinguishes permission by filled and hollow dots, and the state diagram by arrow labels.
- **Captions.** Each caption states what the figure decides. A caption that asks a question ("which transitions reserve stock?") was treated as a defect, because it hands the work back to the reader.
- **Print.** All five figures were rendered at 100% scale and checked for clipped text and overlapping arrow labels; the Python sources are in `../../docs/submission/figures/` and `docs/closure/`.

## Figures and their sources

| Figure | Source |
|---|---|
| Roles and use cases | [`../closure/usecase.puml`](../closure/usecase.puml) → [`../closure/usecase.svg`](../closure/usecase.svg); submission variant `../../docs/submission/figures/roles-usecases.svg` |
| State model | [`state-machine.puml`](state-machine.puml) → [`state-machine.svg`](state-machine.svg) |
| Sequence | [`sequence-diagram.puml`](sequence-diagram.puml) → [`sequence-diagram.svg`](sequence-diagram.svg) |
| Entities | [`er.puml`](er.puml) → [`er.svg`](er.svg); submission variant `../../docs/submission/figures/er-attributed.svg` |
| Architecture | [`architecture.puml`](architecture.puml) → [`architecture.svg`](architecture.svg) |
