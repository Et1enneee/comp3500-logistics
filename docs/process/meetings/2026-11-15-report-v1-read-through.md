# M11 · Interim report 4 and report v1 read-through

**Date / Time**: Sunday 15 November 2026, 15:00–16:40 (HKT)
**Chair**: Tang Yi Jie (Group Leader)
**Minutes by**: Wu Peng Bo
**Recording**: `recordings/2026-11-15-m11.mp4`, 00:00–01:35:10
**Attendees (6/7)**: Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man
**Absent**: Li Mu Qiu — assembling the evidence screenshot set the walkthrough window needs; review comments sent in writing

## Agenda

1. Read report v1 end to end against the fact page.
2. Check the length and the first line.
3. Reconcile every number with the frozen evidence set.

## Summary

We read report v1 aloud, section by section, with the frozen evidence set open beside it, and accepted it as the text of record. Every number in it comes from the 12 November run or from the validation record: 38 unit tests, 140 integration tests across 13 suites, 2 integrity checks, 26 browser acceptance checks, 13 use cases under four roles and 11 core operations inside the interaction budget. The report stays at or under 1000 words with source code excluded, the first line is the repository URL, and the length is counted by a script rather than estimated, because the brief makes it a limit rather than a target. We kept two figures — the role and use case figure and the attributed ER figure — and left the rest of the model set in the repository where it can be read at full size. Each section now names where its evidence lives, so a reader can go from the claim to the file without asking us.

## Decisions

| # | Topic | Decision | Raised by |
|---|---|---|---|
| 1 | Report v1 accepted | Report v1 is the text of record; every number comes from the 12 November evidence set or from the validation record, with no figure carried over from an earlier run | Tang Yi Jie |
| 2 | Length discipline | Keep the report at or under 1000 words excluding source code, counted by script; the first line is the repository URL; removed detail moves into the video narration, not into an appendix | Wu Peng Bo |
| 3 | Figures | Keep two figures — the role and use case figure and the attributed ER figure; the remaining models stay in `logistics/docs/diagrams/` as repository models and are cited, not redrawn | Yang Ting Zhang |

## Action items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Render report v1 to PDF and record the counted word total | Wu Peng Bo | 2026-11-18 | Done |
| 2 | Check every number in the report against the evidence set and the validation record | Chung Ngon Man | 2026-11-18 | Done |
| 3 | Close the validation rows for the 17–24 November walkthrough window | Li Mu Qiu | 2026-11-24 | Done |

## Risks and blockers

- RK-08 (Medium/High, Lead and Wu Peng Bo) — the report is frozen; the video and the logbooks remain on the same 8 December deadline.
- RK-03 (High/Medium, Lead) — the walkthrough window ends on 24 November, inside test week, so it runs as documentation work only.
- Blockers: none. One absence was covered by written comments, and no decision depended on it.
