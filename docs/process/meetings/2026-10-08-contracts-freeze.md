# M4 · Contracts freeze: state machine, API and data model

**Date / Time**: Thursday 8 October 2026, 16:00–17:45 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-10-08-m4.mp4`, 00:00–01:44:05
**Attendees (6/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Li Mu Qiu
**Absent**: Chung Ngon Man — coursework test plan due 9 October; the contract draft was circulated and his review comments were read in

## Agenda

1. Freeze the order state machine.
2. Freeze the API contract, including error codes.
3. Freeze the data model and the meaning of `Product.stock`.
4. Agree change control after the freeze.

## Summary

We froze the three contracts that everything else depends on. The lifecycle has seven states — CREATED, CONFIRMED, PICKING, SHIPPED, IN_TRANSIT, DELIVERED and CANCELLED — and exactly seven legal transitions; the table exists once in `logistics/lib/constants.ts` and is mirrored into `logistics/docs/contracts/state-machine.md`. The API contract in `logistics/docs/contracts/api.md` fixes the order, shipment, tracking and status routes, treats `{id}` as the internal order id only, and carries a real sample response so the interface is not guessed. `Product.stock` means available stock, one inventory-ledger row records one movement, and the ER model in `logistics/docs/contracts/data-model.md` matches `logistics/prisma/schema.prisma`. After the freeze, a contract change needs a recorded decision in the minutes and an update in all three places, which is how we hold RK-02 down.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | State machine | Seven states and seven legal transitions, defined once in `logistics/lib/constants.ts` and mirrored in `logistics/docs/contracts/state-machine.md`; no self-loop and no transition outside the table | Yin Pei Xu |
| 2 | API contract | Order, shipment, tracking and status routes frozen in `logistics/docs/contracts/api.md`; `{id}` is the internal order id only; illegal transitions answer 409 and never partially apply | Tang Yi Jie |
| 3 | Data model | `Product.stock` means available stock; one ledger row per stock movement; the ER model in `logistics/docs/contracts/data-model.md` matches `logistics/prisma/schema.prisma` | Yin Pei Xu |
| 4 | Change control | A change after the freeze needs a recorded decision here and an update to the code, the contract and the model in the same change; one definition in three places | Yang Ting Zhang |
| 5 | Test derivation | Integration cases are derived from the frozen transition table, one case per legal transition and one per illegal target | Li Mu Qiu |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Publish the frozen transition table and the route list in the contracts directory | Yin Pei Xu | 2026-10-14 | Done |
| 2 | Reconcile the ER model with the Prisma schema and publish `data-model.md` | Yang Ting Zhang | 2026-10-14 | Done |
| 3 | Derive the state-transition test cases from the frozen table | Chung Ngon Man | 2026-10-21 | Done |
| 4 | Record the contract freeze in the increment register | Wu Peng Bo | 2026-10-09 | Done |

## Risks and blockers

- RK-02 (Medium/High, Yin Pei Xu) — mitigated by this freeze: the three contracts are now one definition in three places with change control attached.
- RK-07 (High/Medium, Yang Ting Zhang) — the app-router and API-route conventions remain the ramp-up cost; the frozen routes give everyone a fixed target to code against.
- Blockers: none. Implementation of the confirmation transaction starts once the freeze is published on 14 October.
