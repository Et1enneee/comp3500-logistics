# M3 · Interim report 1 and requirements baseline

**Date / Time**: Wednesday 30 September 2026, 16:00–17:20 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-09-30-m3.mp4`, 00:00–01:18:30
**Attendees (6/7)**: Tang Yi Jie, Yin Pei Xu, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu
**Absent**: Tang Chao — logbook interim submission due the same day; interface notes tabled in writing

## Agenda

1. Baseline the functional and non-functional requirements.
2. Agree the data position: demo seed only.
3. Agree the contents of interim report 1, due today.

## Summary

We baselined eight functional requirements and five non-functional requirements, each with a number, a priority and a verification entry, and recorded them in `logistics/docs/requirements/srs.md`. FR-01 to FR-08 describe order creation, the lifecycle and stock release, numbering and ownership, inventory and ledger, notifications, administrator output, authentication and authorisation, and driver delivery. NFR-01 to NFR-05 state measurable performance, CI health, least privilege, the interaction budget and process quality, each with a threshold rather than an adjective. We fixed the data position: one local SQLite database, seed data only, fictional addresses, no real personal data, which closes RK-10 as accepted. The baseline is now under change control, so a later requirement change needs a recorded decision rather than an edit. Interim report 1 was assembled from the baseline, the role table and the first-increment plan and submitted the same day.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Requirements baseline | FR-01…FR-08 and NFR-01…NFR-05 baselined in `logistics/docs/requirements/srs.md`, each with priority and a verification entry; later changes go through the recorded decision route | Tang Yi Jie |
| 2 | Data position | One local SQLite database, seed data only, fictional addresses, no real personal data; RK-10 accepted on that basis | Yin Pei Xu |
| 3 | Traceability | Every requirement carries at least one verification entry, kept in `logistics/docs/traceability.md` and readable from requirement to test | Chung Ngon Man |
| 4 | Interim report 1 | Submit on 30 September: scope, role allocation, requirements baseline and the first-increment plan, no more than the brief allows | Wu Peng Bo |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Draft interim report 1 from the baseline and circulate it | Wu Peng Bo | 2026-09-29 | Done |
| 2 | Add a verification entry for each of the thirteen requirements | Chung Ngon Man | 2026-10-07 | Done |
| 3 | Build the demo seed with fixed SKUs, orders and demo accounts | Yin Pei Xu | 2026-10-07 | Done |

## Risks and blockers

- RK-05 (Low/High, Yin Pei Xu) — demo data must be reproducible; the seed carries fixed SKUs, orders covering every status and both cancellation paths, and one low-stock SKU.
- RK-02 (Medium/High, Yin Pei Xu) — contract rework; the baseline alone does not protect the interfaces, so the state machine, API and data model must be frozen before implementation, which is the M4 agenda.
- RK-10 (Low/Low) — accepted: seed data only, no real subjects.
