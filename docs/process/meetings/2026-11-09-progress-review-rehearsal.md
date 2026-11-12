# M9 · Progress-review rehearsal and diagram critique response

**Date / Time**: Monday 9 November 2026, 16:00–18:00 (HKT)
**Chair**: Yang Ting Zhang (Architecture and UML)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-11-09-m9.mp4`, 00:00–01:56:30
**Attendees (6/7)**: Tang Yi Jie, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu
**Absent**: Yin Pei Xu — timing the export flow on the demo host; his four-interaction measurement was read into the meeting

## Agenda

1. Rehearse the progress review in report order.
2. Answer the lecturer's diagram critique.
3. Walk the eleven core operations against the interaction budget.
4. Set the export fix as its own increment.

## Summary

Yang Ting Zhang chaired the rehearsal because the critique response is a modelling question. We answered the critique by auditing the diagram set first and redrawing second: the four diagrams named in the critique are rebuilt against the current model, and each replacement is checked in `logistics/docs/diagrams/compliance.md` against the criticism it answers, so the record shows the successor rather than an assurance that it is fixed. We also baselined NFR-04 on evidence: eleven core operations, each counted from the first fill or selection to the confirming click, navigation excluded, and the per-operation count kept with the walkthrough records. That walk found one operation over budget — the selected-date CSV export takes four interactions — so we logged it as issue #15 and gave it its own increment instead of folding it into another change. The rehearsal followed the report order: scope, process, requirements, models, architecture, implementation, verification, validation, evolution.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Diagram critique response | Audit the diagram set, redraw the four diagrams named in the critique, and check each replacement against the criticism it answers in `logistics/docs/diagrams/compliance.md` | Yang Ting Zhang |
| 2 | Interaction budget | NFR-04 is baselined on eleven core operations, each within three in-app interactions counted from the first fill or selection to the confirming click, navigation excluded; the count is kept per operation in `logistics/docs/walkthrough/` | Li Mu Qiu |
| 3 | Export defect | The selected-date CSV export takes four interactions, one over the budget: record it as issue #15 and fix it in a dedicated increment before the report freeze | Tang Yi Jie |
| 4 | Progress-review order | Rehearse and later record in report order — scope, process, requirements, models, architecture, implementation, verification, validation, evolution | Tang Yi Jie |
| 5 | Rehearsal evidence | The rehearsal is read from the running application at `127.0.0.1:3000` on seeded data, not from slides alone | Chung Ngon Man |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Redraw the four diagrams and complete the compliance matrix | Yang Ting Zhang | 2026-11-11 | Done |
| 2 | Add the per-operation interaction counts to the walkthrough records | Li Mu Qiu | 2026-11-11 | Done |
| 3 | Cut the selected-date export to three interactions and open issue #15 with the four-interaction evidence | Tang Chao | 2026-11-11 | Done |

## Risks and blockers

- RK-03 (High/Medium, Lead) — test week on 24 November limits what can happen after the export fix; the fix and the CI tests must land before it.
- RK-08 (Medium/High, Lead and Wu Peng Bo) — the report text is not frozen yet and the diagram redraw changes figures; the freeze is set for the export and CI review on 12 November.
- RK-01 (Medium/High, Lead) — one absence at a rehearsal that needs the export owner; the count was measured and reported instead of deferred.
