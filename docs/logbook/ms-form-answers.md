# MS Form answers — COMP 3500SEF individual logbook (Tang Yi Jie, Group 42)

Form: https://forms.cloud.microsoft/r/R6bLH9gHhU · deadline 8 December 2026, 23:59
Uploads: this logbook PDF (Q6) and the group report PDF (Q7). Both are rendered from this repository.

One placeholder remains before submitting: `[VIDEO_URL]`. Member numbers below follow the OLE group list exactly (1374120 = 1 … 1375949 = 7).

| # | Field | Answer | Limit |
|---|---|---|---|
| 1 | Project group number | `42` | ≤ 70 |
| 2 | Member number | `1` | ≤ 10 |
| 6 | Personal logbook PDF | `TangYiJie-COMP3500SEF-Logbook.pdf` | 1 file, ≤ 10 MB |
| 7 | Group report PDF | `COMP3500SEF-Final-Report-Group42.pdf` | 1 file, ≤ 10 MB |
| 8 | Repository URL | `https://github.com/Et1enneee/comp3500-logistics` | URL |
| 9 | Recorded presentation URL | `[VIDEO_URL]` | 15–25 min |
| 13 | Integrity confirmation | Yes | — |
| 14 | Group leader | Yes | — |
| 16 | Submit confirmation | `212` | = 212 |

## 3. Individual contribution (394 characters)

> As leader I ran the process: 14 meetings, 8 review-gated increments, baselines v0.1 to v0.4.2. I wrote the SRS, contracts, test plan and acceptance criteria, and the seven-state table code and tests share. I specified the atomic confirmation (guarded claim, ledger, rollback to 409), wrote the failing tests first, added two CI-health tests, built the manifest, gate, report and recording deck.

## 4. Main challenges (396 characters)

> Three baselines disagreed on when stock moved, so I put the lifecycle in one table that code and tests read. On 17 Oct a repeat submission could confirm twice; my first fix guarded the button, which is wrong, so the guard moved into the transaction. Test week collided with Assignment 1 and we shed non-Must cards openly. The report began at 1,300 words and ended at 937: evidence, not narrative.

## 5. Feelings and beliefs about software engineering (379 characters)

> A process is what leaves a trace: the review record, the failing test, the log with its commit and exit code. Closing an increment on a test run ended the argument; closing it on a feeling restarted it two weeks later. Requirements are a contract about failure: NFR-04 found our export took four interactions. Testing is design work; the transition table found the illegal edges.

## 10. Ranking of members

Member numbers follow the group list in OLE; the names below follow the report's order. Members 8–10 are not in the group, so they are marked Below Average as the form instructs.

| Member | Name | Student ID | Rank |
|---|---|---|---|
| 1 | Tang Yi Jie | 1374120 | Above Average |
| 2 | Yin Pei Xu | 1379292 | Excellent |
| 3 | Wu Peng Bo | 1380210 | Above Average |
| 4 | Li Mu Qiu | 1378819 | Above Average |
| 5 | Chung Ngon Man | 1319477 | Above Average |
| 6 | Tang Chao | 1379150 | Above Average |
| 7 | Yang Ting Zhang | 1375949 | Above Average |
| 8 | — (not in group) | Below Average |
| 9 | — (not in group) | Below Average |
| 10 | — (not in group) | Below Average |

## 11. Experience of working with the group (397 characters)

> Seven timetables, one repository. What worked was making the artefact the source of truth: a decision absent from the minutes did not exist, a claim absent from a test was an opinion. Chung and Li ran 64 unaided attempts with no blocked task; Yin's transaction survived every later increment; Yang's diagrams answered the lecturer in four days; Wu's minutes were good enough to hand to a stranger.

## 12. Use of generative AI

**Platforms:** ChatGPT, Claude, GitHub Copilot, and a local code model in the editor.

**How they were used, and whether they helped:**

1. **Report compression and consistency check.** I gave the model my own draft and the 1000-word rule; it proposed cuts and flagged sentences that named no artefact. Helpful for compression. It was unreliable on facts about our own code — two suggestions asserted behaviour the routes do not have — so every number, date and path in the submitted text was checked by me against the repository.
2. **Test scaffolding.** It drafted the skeleton of the state-transition integration cases and the CSV formula-injection case. I rewrote the assertions so that each case fails for the reason it claims; the suite and its logs are mine.
3. **Document structure.** It proposed the shape of the ADRs and the meeting-minutes template. Both were rewritten in the team's vocabulary and then used to record real decisions.

**Example prompts and edits.** "Cut this section to 120 words without losing the evidence links" → kept the links, dropped three adjectives. "List every claim in §6 that has no path or number" → produced five; I rewrote all five the same evening. "Draft an ADR skeleton: context, decision, consequences, rejected alternatives" → used, then filled with the actual alternatives we rejected (deduct at creation; 200 plus warning body on a repeat confirmation).

No AI tool had access to credentials or to the demo database, and no generated text was submitted without being read against the code it describes.

## 15. Group leader summary of contributions

Percentages are my estimate of effort across the whole project; they sum to 100%.

| Member | Name | Contribution | Share |
|---|---|---|---|
| 1 | Tang Yi Jie (leader) | Process and review gates, SRS and contracts, test plan and acceptance criteria, lifecycle table, atomic confirmation, baselines and manifest, integrity checks, submission gate, report, recording deck and script | 30% |
| 2 | Yin Pei Xu | Core engine: order state machine, stock claim and ledger, data layer, shipment numbering; the transaction survived every later increment | 16% |
| 3 | Wu Peng Bo | Minutes for fourteen meetings, change log, SRS and report formatting, evidence archiving | 10% |
| 4 | Li Mu Qiu | Test execution, evidence screenshots, observer script, 32 unaided validation attempts | 10% |
| 5 | Chung Ngon Man | Case inventory and negative cases, review chair for the v0.2 integration, 32 unaided validation attempts | 11% |
| 6 | Tang Chao | Interface: order form, tracking page, report page, and the interaction-budget work that made NFR-04 measurable | 11% |
| 7 | Yang Ting Zhang | Modelling: use-case, state, entity and sequence diagrams, and the four-day redraw after the lecturer's critique; risk register co-owner | 12% |

Two notes for the record. First, the confirmation boundary was specified and tested by me but implemented by Yin Pei Xu; I do not claim his code. Second, the 64 validation attempts were run by Chung Ngon Man and Li Mu Qiu; my part was the protocol and the reading of the results.

## Submission checklist

- [ ] `docs/logbook/logbook.pdf` copied to `TangYiJie-COMP3500SEF-Logbook.pdf` and uploaded (Q6)
- [ ] `docs/submission/report.pdf` copied to `COMP3500SEF-Final-Report-Group42.pdf` and uploaded (Q7)
- [ ] Repository public and reachable while logged out (Q8)
- [ ] Video uploaded, link set to view-only access, 15–25 minutes (Q9)
- [ ] Rankings entered for members 1–10 (Q10)
- [ ] Leader summary pasted (Q15)
- [ ] `212` typed into the final field (Q16)
- [ ] Group report also submitted in OLE by the leader
