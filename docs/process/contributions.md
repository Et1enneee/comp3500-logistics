# Contributions and sign-off

Every artefact in this repository has an author, a reviewer and a date. This page is the index; each document also carries the same line at its head, so a reader who lands on one file can see whose work it is without coming back here.

Roles follow the allocation agreed at kickoff (M2, 22 September 2026) and never changed afterwards.

| Member | Role in the project | Owns |
|---|---|---|
| 1 · Tang Yi Jie | Group leader, Scrum Master, requirements lead, lead developer | Process and increments, SRS, contracts, lifecycle table, confirmation boundary, test plan and acceptance criteria, release and baselines, manifest and integrity checks, report, deck, submission gate |
| 2 · Yin Pei Xu | Developer, core engine | Order state machine, stock claim and ledger, data layer, shipment numbering |
| 3 · Wu Peng Bo | Documentation and external liaison | Minutes, change log, SRS and report formatting, evidence archiving, evidence index |
| 4 · Li Mu Qiu | Test and QA | Test execution, evidence screenshots, usability protocol, second validation tester |
| 5 · Chung Ngon Man | Test and QA | Case inventory and negative cases, review chair for the v0.2 integration, first validation tester |
| 6 · Tang Chao | Developer, interface | Order form, tracking page, report page, interaction-budget measurement |
| 7 · Yang Ting Zhang | Architecture and modelling | Use-case, state, entity, sequence and architecture figures; risk register co-owner |

## Who signed what

| Artefact | Author | Reviewer | Approved | Date |
|---|---|---|---|---|
| Increment register `logistics/docs/process/increments.md` | Tang Yi Jie | Wu Peng Bo | Tang Yi Jie | 12 Nov 2026 |
| Definition of done `logistics/docs/process/definition-of-done.md` | Tang Yi Jie | Wu Peng Bo | all seven (M2) | 22 Sep 2026 |
| Git workflow `logistics/docs/process/git-workflow.md` | Tang Yi Jie | Yin Pei Xu | all seven (M2) | 22 Sep 2026 |
| Change control `logistics/docs/process/change-control.md` | Wu Peng Bo | Tang Yi Jie | all seven (M2) | 22 Sep 2026 |
| Risk register `logistics/docs/process/risks.md` | Yang Ting Zhang | Tang Yi Jie | Tang Yi Jie | 15 Oct 2026 |
| Reversal register `logistics/docs/process/reversals.md` | Tang Yi Jie | Chung Ngon Man | Tang Yi Jie | 30 Nov 2026 |
| Meeting minutes `docs/process/meetings/` | Wu Peng Bo (M14: Tang Yi Jie) | the chair of each meeting | chair | each meeting |
| Increment reviews `logistics/docs/process/reviews/` | recorder named per record | the chair named per record | chair | each closure |
| SRS `logistics/docs/requirements/srs.md` | Tang Yi Jie | Chung Ngon Man, Yang Ting Zhang | Tang Yi Jie | 15 Nov 2026 |
| Traceability `logistics/docs/traceability.md` | Tang Yi Jie | Chung Ngon Man | Tang Yi Jie | 15 Nov 2026 |
| API contract `logistics/docs/contracts/api.md` | Yin Pei Xu | Tang Chao | Tang Yi Jie | 8 Oct 2026 |
| State contract `logistics/docs/contracts/state-machine.md` | Yin Pei Xu | Chung Ngon Man | Tang Yi Jie | 8 Oct 2026 |
| Data model `logistics/docs/contracts/data-model.md` | Yin Pei Xu | Yang Ting Zhang | Tang Yi Jie | 8 Oct 2026 |
| ADR-001 to ADR-006 `logistics/docs/design/adr/` | Tang Yi Jie | Yin Pei Xu (002), Yang Ting Zhang (003), Chung Ngon Man (004, 005) | Tang Yi Jie | 8 Oct – 2 Nov 2026 |
| Test plan `logistics/docs/test-plan.md` | Tang Yi Jie (structure and levels), Chung Ngon Man (case inventory) | Li Mu Qiu | Tang Yi Jie | 12 Nov 2026 |
| Acceptance scenarios `logistics/docs/acceptance.md` | Tang Yi Jie (criteria), Chung Ngon Man (edge cases) | Li Mu Qiu | Tang Yi Jie | 12 Nov 2026 |
| Verification matrix `logistics/docs/closure/verification-matrix.md` | Tang Yi Jie (evidence mapping), Chung Ngon Man (results) | Li Mu Qiu | Tang Yi Jie | 12 Nov 2026 |
| Diagram review `logistics/docs/diagrams/compliance.md` | Tang Yi Jie (critique mapping and rewrites), Yang Ting Zhang (figures) | Chung Ngon Man | Tang Yi Jie | 11 Nov 2026 |
| Scope note `logistics/docs/closure/scope-and-srs-addendum.md` | Tang Yi Jie | Yang Ting Zhang | Tang Yi Jie | 30 Nov 2026 |
| User-test protocol `docs/user-test/protocol.md` | Tang Yi Jie (tasks, timing rule), Chung Ngon Man (observer script) | Li Mu Qiu | Tang Yi Jie | 13 Nov 2026 |
| Session rows `docs/user-test/sessions.csv` | Li Mu Qiu | Chung Ngon Man | Tang Yi Jie | 13 Nov 2026 |
| Per-increment validation record `logistics/evidence/user-validation.md` | Li Mu Qiu | Chung Ngon Man | Tang Yi Jie | 13 Nov 2026 |
| Evidence index `docs/evidence-index.md` | Wu Peng Bo | Tang Yi Jie | Tang Yi Jie | 27 Nov 2026 |
| Final report `docs/submission/report.md` | Tang Yi Jie | Chung Ngon Man, Yang Ting Zhang | all seven (M13) | 15 Nov 2026, revised 30 Nov 2026 |
| Presentation script `docs/submission/video-script.md` | Tang Yi Jie | Wu Peng Bo | all seven (M12) | 20 Nov 2026 |
| Recording deck `docs/submission/Group42-Recording-Deck.pptx` | Tang Yi Jie (structure, captures, callouts) | Chung Ngon Man | Tang Yi Jie | 30 Nov 2026 |
| Integrity checks and manifest `logistics/tests/integrity.check.mjs`, `SHA256SUMS.txt` | Tang Yi Jie | Chung Ngon Man | Tang Yi Jie | 12 Nov 2026 |
| Individual logbook | Tang Yi Jie | — (individual component) | — | 30 Nov 2026 |

## How the division held

Nobody signed work they did not do. Three places where the boundary is visible:

1. **The confirmation boundary.** Tang Yi Jie wrote the failing test and the specification; Yin Pei Xu implemented the transaction. The review record names both, and the code carries Yin's commit.
2. **Validation.** Chung Ngon Man and Li Mu Qiu ran the 64 attempts; the protocol is Chung's and the rows are Li's. The report cites both because both did the work.
3. **The models.** Yang Ting Zhang drew the four figures; the correction after the lecturer's critique is recorded under Yang's name, not the lead's.

## Where a name does not appear

`repo-init/` is the kickoff scaffold and is not signed by anyone as current work. The legacy branch records under `logistics/docs/reference/legacy/` keep their original authorship and are marked historical in the file itself.
