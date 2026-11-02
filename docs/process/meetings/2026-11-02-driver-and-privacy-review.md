# M8 · Driver and privacy increment review

**Date / Time**: Monday 2 November 2026, 16:00–17:30 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-11-02-m8.mp4`, 00:00–01:27:40
**Attendees (6/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu
**Absent**: Yang Ting Zhang — preparing the diagram audit that the coming critique response needs; written notes tabled

## Agenda

1. Review the integrated application delivered on 1 November.
2. Close the driver and privacy test gaps.
3. Fix the delivery-address visibility rule.

## Summary

The integrated application runs the customer, staff and administrator workflows end to end, and this review closed the two suites that were missing from v0.4.0: driver and privacy both pass, which closes increment 5 as v0.4.1. We fixed driver assignment as an immutable fact of the shipment: `driverId` is set when the shipment is created, reassignment is locked after pickup, and a driver sees assigned orders only. We then fixed the address rule that carries NFR-03: the delivery address is visible to the owning customer and the assigned driver, and staff order lists, staff details and the staff APIs omit the address and the customer identity, so least privilege is enforced in the response and not only in the screen. Cross-customer reads stay a uniform 404 rather than 403, which keeps object existence from leaking. The simulated limits are recorded in `logistics/docs/driver-module.md`: no GPS, no scanner and no recipient telephone are connected.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Driver assignment | `driverId` is set at shipment creation and immutable afterwards; reassignment is locked after pickup; a driver sees assigned orders only (FR-08, `logistics/lib/driver-api.ts`) | Yin Pei Xu |
| 2 | Address visibility | The delivery address is visible to the owning customer and the assigned driver only; staff order views and APIs omit the address and the customer identity (NFR-03, `logistics/lib/delivery-address.ts`) | Tang Yi Jie |
| 3 | Test coverage | Increment 5 closes only when `logistics/tests/driver.integration.ts` and `logistics/tests/privacy.integration.ts` both pass; both pass in this review | Chung Ngon Man |
| 4 | Cross-customer reads | A cross-customer object answers a uniform 404 rather than 403, so an existing order and a missing one are indistinguishable (FR-03) | Chung Ngon Man |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Write the driver suite: assignment, immutability after pickup, assigned-only access | Chung Ngon Man | 2026-11-02 | Done |
| 2 | Write the privacy suite: staff list and detail omission, driver address view | Li Mu Qiu | 2026-11-03 | Done |
| 3 | Record the simulated limits and the address rule in the driver module note | Tang Chao | 2026-11-05 | Done |
| 4 | Add the driver and privacy rows to the acceptance table | Chung Ngon Man | 2026-11-05 | Done |

## Risks and blockers

- RK-03 (High/Medium, Lead) — test week on 24 November; the two new suites have to stay green through every later increment.
- RK-07 (High/Medium, Yang Ting Zhang) — the driver module is the first place where an authorisation rule had to be written twice, in the query and in the response; the pattern is now shared.
- RK-10 (Low/Low) — accepted: seed addresses are fictional and the address column stays local demo data.
