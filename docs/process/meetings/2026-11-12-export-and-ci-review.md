# M10 · Export and CI increment review, report freeze plan

**Date / Time**: Thursday 12 November 2026, 16:00–17:40 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-11-12-m10.mp4`, 00:00–01:38:20
**Attendees (7/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu
**Absent**: none

## Agenda

1. Close the export simplification recorded as issue #15.
2. Close the CI-health increment.
3. Freeze the version and the evidence set.
4. Set the report freeze plan.

## Summary

Two increments closed in one review. The selected-date CSV export now takes three interactions — two fills and one click — down from four, the same date range drives both the aggregates and the CSV, and issue #15 is closed. The CI-health increment closed on the gap that no test covered a CI run's own outcome: two regression tests now assert that missing day slots stay visible, that duplicate failed observations do not disappear, and that invalid records or dates fail loudly, which took the unit suite from 36 to 38 tests in four files (`logistics/scripts/soak-summary.test.mjs`). We froze v0.4.2 with the 12 November evidence set: 38 unit tests, 140 integration tests across 13 suites, 2 integrity checks, and 26 browser acceptance checks made of 20 operation checks and 6 cross-cutting checks. The report freezes at v1 on 15 November and stays within 1000 words excluding source code; anything further goes into the video narration rather than the text.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Export simplification | The administrator export takes three interactions, two fills and one click, from the same date range as the aggregates (FR-06); issue #15 is closed and the interaction count is re-walked | Tang Chao |
| 2 | CI health | Two regression tests cover CI-run outcomes — missing day slots stay visible with duplicate failed observations preserved, and invalid records or dates fail loudly; unit suite 36 → 38 in four test files (`logistics/scripts/soak-summary.test.mjs`, log in `logistics/evidence/test-logs/2026-11-12-regression/unit.log`) | Chung Ngon Man |
| 3 | Version and evidence | Freeze v0.4.2 as the reported version on the 12 November evidence set: unit 38, integration 140 in 13 suites, integrity 2, browser acceptance 26 = 20 operation checks plus 6 cross-cutting checks | Tang Yi Jie |
| 4 | Report freeze | Freeze the report at v1 on 15 November, at or under 1000 words excluding source code, with the repository URL on the first line; later material goes into the video instead of the text | Wu Peng Bo |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Publish the v0.4.2 evidence run and record the two new regression tests | Yin Pei Xu | 2026-11-12 | Done |
| 2 | Record the four redrawn diagrams as closed against the critique in the compliance matrix | Yang Ting Zhang | 2026-11-12 | Done |
| 3 | Produce report v1 at or under 1000 words for the read-through | Wu Peng Bo | 2026-11-15 | Done |
| 4 | Re-walk the export against the interaction budget and attach the count | Li Mu Qiu | 2026-11-13 | Done |

## Risks and blockers

- RK-03 (High/Medium, Lead) — test week on 24 November; v0.4.2 is frozen before it, and the final verification read-through falls inside it as documentation work only.
- RK-08 (Medium/High, Lead and Wu Peng Bo) — the report freeze now has a date and a length, so the video carries the remaining risk.
- RK-05 (Low/High, Yin Pei Xu) — the evidence run reproduces its own seed, so the frozen numbers can be re-derived from the tree rather than from a screenshot.
