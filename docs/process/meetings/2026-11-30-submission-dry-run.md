# M14 · Submission dry run and hand-off

**Date / Time**: Monday 30 November 2026, 16:00–17:55 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Tang Yi Jie (Wu Peng Bo ran the dry run and read the results into the meeting)
**Recording**: not recorded; minutes only
**Attendees (6/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Li Mu Qiu
**Absent**: Chung Ngon Man — assembling the verification appendix of his logbook; the verification numbers were read from his record

## Agenda

1. Run the submission dry run from a clean clone.
2. Check the report, the video and the logbooks against the brief.
3. Fix the hand-off state and the reproduction statement.

## Summary

We ran the submission from a clean clone rather than from a working copy: `npm run setup`, `npm run db:setup`, `RESET_DEMO_DATA=YES npm run db:seed:demo`, `npm run dev:local`, then the five demo accounts in the README. The run reproduced the reported behaviour, the reset guard refused to wipe a database without the explicit confirmation value, and the source manifest matched the packaged tree, so the hand-off state is the tree we tested and not a later edit of it. The report is at or under 1000 words excluding source code with the repository URL on the first line, the video runs inside 15–25 minutes, and the seven logbooks each carry 14 meeting entries within the word limits. We froze v0.4.2 as the submitted version and agreed that anything still moving is submission text only. The remaining work is upload and confirmation before 8 December.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Submission set | Submit the report PDF at or under 1000 words excluding source code with the repository URL on the first line, the recorded video at 15–25 minutes, and seven individual logbooks, by 8 December 2026 | Tang Yi Jie |
| 2 | Hand-off state | v0.4.2 is the submitted version; the SHA-256 manifest is regenerated from the frozen tree and the packaging step re-verifies it before delivery | Yin Pei Xu |
| 3 | Reproduction statement | The README route is the reproduction statement — `npm run setup`, `npm run db:setup`, `RESET_DEMO_DATA=YES npm run db:seed:demo`, `npm run dev:local` — with the reset guard requiring the explicit confirmation value | Yin Pei Xu |
| 4 | Change freeze | After this dry run only the submission text may change; the application, the evidence set and the reported numbers stay frozen | Tang Yi Jie |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Regenerate the manifest from the frozen tree and re-verify the packaged submission | Yin Pei Xu | 2026-12-03 | Done |
| 2 | Upload the report PDF and the video and collect the seven logbooks | Wu Peng Bo | 2026-12-07 | Open |
| 3 | Confirm the submission on the course page and archive the receipt | Tang Yi Jie | 2026-12-08 | Open |

## Risks and blockers

- RK-08 (Medium/High, Lead and Wu Peng Bo) — closed by this dry run: report, video and logbooks are all inside the brief, and only the upload remains.
- RK-01 (Medium/High, Lead) — the hand-off needs six people in one slot before the deadline; the dry run is done with enough room that a rerun is still possible.
- RK-05 (Low/High, Yin Pei Xu) — the clean-clone run regenerated its own seed and reproduced the reported behaviour, so the demo data is reproducible from the tree.
