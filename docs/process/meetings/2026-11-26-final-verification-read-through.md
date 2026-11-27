# M13 · Final verification read-through and logbook check

**Date / Time**: Thursday 26 November 2026, 16:00–18:10 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-11-26-m13.mp4`, 00:00–02:04:50
**Attendees (7/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu
**Absent**: none

## Agenda

1. Read the final verification numbers.
2. Read the validation record and the walkthrough.
3. Check every logbook against the limits.
4. Fix the freeze order for report, video and logbook.

## Summary

All seven attended, because this read-through is documentation and acceptance work, which is what test week is reserved for under RK-03 and RK-06. We read the verification evidence as recorded and accepted it: 38 unit tests, 140 integration tests across 13 suites, 2 integrity checks, and 26 browser acceptance checks made of 20 operation checks and 6 cross-cutting checks, with 13 use cases under four roles. We accepted the validation record as written: two testers, six tasks, 32 attempts each, 64 of 64 completed unaided, median session 2.1 minutes, recorded in `logistics/evidence/user-validation.md`. We then checked the walkthrough against the interaction budget — eleven core operations, each within three interactions — and read every logbook against its limits, confirming fourteen entries per member, at most 200 words each, with a contribution statement of at most 100 words. The freeze order is report first, video second, logbook third, all inside 8 December.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Verification accepted | v0.4.2 verification stands as recorded: unit 38, integration 140 in 13 suites, integrity 2, browser acceptance 26 = 20 operation checks plus 6 cross-cutting checks, 13 use cases under four roles | Chung Ngon Man |
| 2 | Validation accepted | Two testers, six tasks, 32 attempts each, 64 of 64 completed unaided, median session 2.1 minutes, recorded in `logistics/evidence/user-validation.md` | Li Mu Qiu |
| 3 | Interaction budget | The walkthrough stands at eleven core operations, each within three in-app interactions, with the per-operation count kept in `logistics/docs/walkthrough/` | Li Mu Qiu |
| 4 | Logbook | Each logbook holds 14 meeting entries within the word limits and one contribution statement; entries close on 30 November and are checked by the document owner before submission | Wu Peng Bo |
| 5 | Freeze order | Report PDF first, video cut second, logbook third, all inside the 8 December deadline | Tang Yi Jie |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Re-run the evidence pipeline on the frozen tree and re-record the source manifest | Yin Pei Xu | 2026-11-27 | Done |
| 2 | Render the report PDF and re-count the words against the limit | Wu Peng Bo | 2026-11-30 | Done |
| 3 | Record the full rehearsal and cut the video to 15–25 minutes | Tang Chao | 2026-12-01 | Open |
| 4 | Close all 14 logbook entries within the limits | All members, checked by Wu Peng Bo | 2026-11-30 | Done |

## Risks and blockers

- RK-03 (High/Medium, Lead) — test week is running; nothing new is started, and the only work left is recording and submission.
- RK-08 (Medium/High, Lead and Wu Peng Bo) — three deliverables, one deadline; the freeze order is the mitigation, and the video is the item at risk.
- RK-04 (Low/Medium, Lead) — the verification numbers are re-derived from the frozen tree, so a local environment difference cannot change a reported figure.
