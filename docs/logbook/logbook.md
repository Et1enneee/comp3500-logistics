# COMP 3500SEF · Individual Project Logbook

**Tang Yi Jie** · Group 42 · Member No. 1 · Group Leader

**Project:** Warehouse Logistics Management System — https://github.com/Et1enneee/comp3500-logistics

**Submission:** 8 December 2026

**Group 42:** Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu

**Contents:** 1 What I did · 2 Timeline · 3 Interim submissions · 4 Meeting records (fourteen) · 5 Contribution to the project · 6 Contribution to the report · 7 Contribution to the presentation · 8 Challenges · 9 What I believe about software engineering · 10 Working with the group · 11 Use of generative AI · 12 Evidence index

<!-- pagebreak -->

## 0. At a glance

| Item | Record |
|---|---|
| My role | Group leader, Scrum Master, requirements lead, lead developer |
| Meetings recorded | 14 (18 Sep – 30 Nov 2026), agenda, decisions and actions in §4 |
| Interim submissions | 4 checkpoints (30 Sep, 15 Oct, 30 Oct, 15 Nov) in §3 |
| Increments I closed | 8 (v0.1 → v0.4.2), register in §2 and `logistics/docs/process/increments.md` |
| Code I own | `lib/constants.ts` lifecycle table, `lib/order-api.ts` confirmation boundary, `tests/orders.integration.ts`, `tests/integrity.check.mjs` |
| Documents I own | SRS baseline, contracts, five ADRs, report, video script, submission gate |
| Verification at submission | 38 unit, 140 integration, 2 integrity, 26 browser checks, 64/64 unaided user-test attempts |

## 1. What I did on this project

I led a seven-person team from topic choice on 18 September to submission on 8 December. My work had four strands.

**Process.** I argued for an incremental process with review gates rather than a single delivery, and I kept it honest: every increment in the register opens on a recorded trigger and closes on a review record or a test run, and closing an increment cuts a version baseline (v0.1, v0.2, v0.3, v0.3.1, v0.4.0, v0.4.1, v0.4.2). I chaired twelve of the fourteen meetings, wrote the definition of done with Wu Peng Bo, and maintained the risk register with Yang Ting Zhang.

**Requirements and models.** I wrote the SRS baseline on 30 September, froze the contracts on 8 October, and owned the traceability matrix. I introduced NFR-04, the interaction budget of at most three in-app interactions per core operation, because "usable" is not a verifiable requirement until it has a measure. I wrote the seven-state lifecycle table that code and tests share, and I redrew the state and use-case figures after the lecturer's critique on 9 November.

**Implementation.** I owned the confirmation boundary: the guarded stock claim, the per-SKU ledger row, the notification and the rollback to 409 that make FR-02 and FR-04 true under concurrent requests. I wrote the failing tests before the fix on 22 October, and later the two regression tests that closed the CI-health gap. I also owned the structure of the test plan and the acceptance criterion behind every functional requirement, the user-test protocol, the recording deck, and the audit scripts that check the evidence before submission.

**Release and submission.** I cut every baseline, wrote the SHA-256 manifest and the integrity check, and built the submission gate that recounts words and resolves links before the PDF is rendered. I wrote the report and the shooting script for the recorded presentation.

## 2. Timeline

| Date | Event | Output |
|---|---|---|
| 18 Sep | M1 formation and topic choice | Topic 1 chosen, roles provisioned, repository opened |
| 22 Sep | M2 kickoff | Process, scope, risk register v0 |
| 30 Sep | M3 interim 1 | SRS baseline v0.1, FR/NFR numbering, acceptance criteria |
| 8 Oct | M4 contracts freeze | State machine, API contract, data model |
| 15 Oct | M5 interim 2 | v0.2 scope, evidence convention, load-shedding plan |
| 17 Oct | Requirements review | Two defects found: repeat submission, no stock ledger |
| 22 Oct | M6 v0.2 review | Fix plan: atomic confirmation |
| 26–28 Oct | Confirmation increment | v0.3, then v0.3.1 with manifest |
| 29 Oct | M7 v0.3 review | Both defects closed with tests |
| 1 Nov | Integration | v0.4.0, three role flows end-to-end |
| 2 Nov | M8 driver and privacy | v0.4.1, privacy suite green |
| 9 Nov | M9 rehearsal | Four diagrams redrawn after the critique |
| 11 Nov | Export simplification | Issue #15 closed: three interactions |
| 12 Nov | M10 export and CI | v0.4.2, two regression tests, unit 36 → 38 |
| 15 Nov | M11 interim 4 | Report v1 read-through, word gate |
| 20 Nov | M12 video plan | 20-minute shooting script, demo sequence |
| 26 Nov | M13 final read-through | Full verification rerun, logbook review |
| 30 Nov | M14 submission dry run | PDF, links, digests and form answers checked |

## 3. Interim submissions

| Checkpoint | Submitted | What I did for it | Evidence |
|---|---|---|---|
| 30 Sep | SRS baseline v0.1 and the group topic form | Chaired the requirements baseline meeting, consolidated the discussion into eight functional and five non-functional requirements, forced every candidate through MoSCoW, and closed each item with an acceptance criterion and a test owner | minutes M3; `requirements/srs.md`; `traceability.md` |
| 15 Oct | Interim progress report 2 | Re-scoped v0.2 after the test-week risk, set the evidence convention (commit, Node version and exit code in every log), and scheduled the 17 October requirements review | minutes M5; `process/risks.md` |
| 30 Oct | v0.3.1 baseline with the confirmation fix | Reproduced the two defects found on 17 October, wrote the failing cases first, specified the transaction boundary that closed them, and cut the baseline with its manifest | minutes M7; review 03; `tests/orders.integration.ts` |
| 15 Nov | Report v1 and the presentation outline | Read the draft aloud with the team, enforced the 1000-word rule with a script rather than by eye, rewrote the five claims that named no artefact, and fixed the talk around one order workflow | minutes M11; `wordcount.sh`; `submission/report.md` |

Between 31 October and 15 November the report, the evidence review and the presentation ran in parallel with the last two increments. I checked every claim in the draft against the system and the recorded runs, and structured the talk as the journey from requirement to design, implementation, test and change, using a single order as the thread. The same weeks carried Assignment 1's client-and-engineering role-play, which is separate coursework but ran against the same weekly stand-up rhythm.

## 4. Meeting records

### M1 · 18 September 2026 — Formation and topic choice

**Agenda:** confirm the seven-member roster; choose the project topic; agree the meeting rhythm; choose the collaboration tooling.

**Participation and plan.** All seven attended online. We compared the three offered topics against the course's assessed concepts and chose Topic 1, the logistics management system, because it spans four roles, a real state machine and an inventory ledger — three things we could model, test and demonstrate. We provisionally allocated roles by strength rather than by seniority, agreed a Wednesday evening online meeting plus a Thursday campus checkpoint, and adopted a single GitHub repository with protected `main` and pull-request review. We recorded RK-01 immediately: seven timetables rarely align, so a missed meeting had to leave a written trace, not a silent gap.

**My contribution.** I convened the meeting, prepared the comparison of the three topics against the rubric's concept list, and recommended the logistics topic. I opened the repository, set branch protection and wrote the first README with the team table and rules: no direct pushes, one requirement ID per pull request, contract changes in the same commit as the code.

### M2 · 22 September 2026 — Kickoff: process, scope and roles

**Agenda:** choose the process model; fix the scope boundary; plan requirement elicitation; set up tooling; open the risk register.

**Participation and plan.** Seven of seven. We chose an incremental process with review gates over waterfall, because the requirements were stable enough to plan but the team's capacity was not stable enough to promise a single delivery date. Scope was fixed in the same meeting: one warehouse, four roles, local SQLite, seeded demo data only. Payments, multi-warehouse stock, self-registration and carrier integration went out of scope in writing. Elicitation was assigned in pairs — customer and staff journeys to Tang Chao and Yin Pei Xu, driver and administrator journeys to Wu Peng Bo and Yang Ting Zhang — and Chung Ngon Man was made responsible for turning each requirement into a testable scenario. We agreed that a version baseline is cut whenever an increment closes.

**My contribution.** I presented the case for incremental delivery with gates and the team adopted it. I wrote the scope and out-of-scope list that later became `docs/closure/scope-and-srs-addendum.md`, set the version-baseline rule, and allocated the eight functional requirements to owners with dates, which became the traceability matrix.

### M3 · 30 September 2026 — Interim 1: requirements baseline

**Agenda:** review SRS v0.1; confirm requirement IDs and priorities; agree the acceptance-criteria format; re-score risks.

**Participation and plan.** Six of seven; Tang Chao sent written comments. We reviewed the first SRS line by line and fixed the format that survived to submission: each functional requirement has an ID, a priority, an observable criterion and the test that checks it; each non-functional requirement has a condition, a measure and a target. Two requirements needed work. "Usable" was not verifiable, so I proposed NFR-04 — at most three in-app interactions per core operation, counting a fill, a selection or a click and excluding navigation — and the team accepted it. The second was placement: stock effects sat under FR-04 although the confirmation step in FR-02 causes them, which we could not settle that evening and carried to the 17 October review.

**My contribution.** I wrote the SRS baseline, introduced the interaction budget, numbered the requirements and defended each criterion against the question "how would a test fail this?". I also opened the risk register entries RK-06 and RK-07 for the coursework peak and the Next.js ramp-up.

### M4 · 8 October 2026 — Contracts freeze

**Agenda:** freeze the order state machine; fix the API contract and error envelope; freeze the data model; fix the immutability rules.

**Participation and plan.** Seven of seven. The meeting's purpose was to remove the most expensive form of rework in an incremental project: interface drift. We froze seven states and seven legal transitions in one table, and froze the rule that the table is the only place a transition is defined — code and tests both read it. The API contract fixed endpoints, payloads and the error envelope, including 409 for an illegal transition and 404 for an object the caller may not see. The data model fixed `Shipment.orderId` as unique, so an order has at most one shipment, and fixed the assignment window: staff assign or reassign a driver only after shipping, and the assignment locks at pickup.

**My contribution.** I authored the transition table and the argument that killed two alternatives: deducting stock at order creation, which would let abandoned orders hold stock, and returning 200 with a warning body on a repeat confirmation, which a client cannot distinguish from success. I drafted the first two decision records, which became ADR-001 and ADR-002.

### M5 · 15 October 2026 — Interim 2: v0.2 scope and risk review

**Agenda:** agree the v0.2 scope; plan capacity around test week; re-score risks; agree the evidence convention.

**Participation and plan.** Five of seven, with two absences inside the Assignment 1 peak; both sent written status and the decisions were circulated the same evening. v0.2 was cut to customer order creation and staff confirmation, with the 17 October review as its gate. We adopted an evidence convention that we then kept for every run: each log folder records the date, the commit, the Node and npm versions and the exit code, so a log can be tied to the source that produced it. For capacity, we agreed load shedding rather than optimism — in test week the team runs acceptance and documentation, and starts no new feature.

**My contribution.** I set the evidence convention and wrote the first log header by hand as the template. I scheduled the 17 October review, took the confirmation transaction as my own card, and re-scored RK-03 and RK-06 so the plan showed the squeeze before it arrived.

### M6 · 22 October 2026 — v0.2 integration review

**Agenda:** read the 17 October findings; agree the fix plan; set the exit gate for the confirmation increment; agree test-week load shedding.

**Participation and plan.** Six of seven, chaired by Chung Ngon Man as test owner. The review of 17 October had returned v0.2 with two defects: a repeated submission could confirm an order twice, and stock moved with no ledger record. We read them as one defect in effect — the confirmation boundary was not a transaction — and agreed to fix both in one change: the status update conditional, the per-SKU stock claim guarded by `stock >= quantity`, one negative ledger row per SKU, one notification, and a rollback to 409 on any failure. The exit gate was set as evidence, not opinion: a recorded confirmation review showing 409 on a repeat and the ledger rows in the log. For test week we made load shedding a rule.

**My contribution.** I reproduced both defects, wrote the failing integration cases before the fix so the failure was recorded, and specified the transaction boundary that Yin Pei Xu implemented: guarded claim, ledger row, notification, rollback. I also wrote the load-shedding rule that later kept the Must chain green by 17 November.

### M7 · 29 October 2026 — v0.3 confirmation increment review

**Agenda:** verify both defects closed; review the transaction boundary; check tracking events; cut the v0.3.1 baseline.

**Participation and plan.** Seven of seven. The integration suite showed a repeat confirmation answering 409 with stock, ledger and notifications untouched, one ledger row per SKU on confirmation, and a rollback when stock fell short. Tracking events for picking and shipping were added in the same increment. We cut baseline v0.3.1 with a SHA-256 manifest of the packaged source, which became the object every later increment was compared against. The privacy rule — a delivery address readable only by the assigned driver — was scheduled for the next increment, with the test written first.

**My contribution.** I ran the integration suite and read the 409 and rollback cases out loud to the meeting, cut the v0.3.1 baseline, wrote the manifest and the release note, and drafted the privacy test cases with Chung Ngon Man.

### M8 · 2 November 2026 — Driver and privacy increment

**Agenda:** review the driver module; settle the address-visibility rule; run the least-privilege review; cut v0.4.1.

**Participation and plan.** Six of seven. The driver module gave a driver only the orders assigned to them, with simulated pickup and delivery recorded as tracking events. The privacy question took most of the meeting: the delivery address has to be readable by the assigned driver and by nobody else, which means staff order views must omit both the address and the customer identity. We agreed that the rule is enforced in the projection, not in the template, because a hidden field is still a leak. The privacy and address suites went green in the same increment and baseline v0.4.1 was cut.

**My contribution.** I wrote the privacy cases with Chung Ngon Man — staff response omits address and identity, a second driver gets 404, the assigned driver gets the address — and reviewed the projection that implements them. I updated NFR-03 in the traceability matrix to point at the suite that proves it.

### M9 · 9 November 2026 — Progress-review rehearsal and diagram critique

**Agenda:** respond to the lecturer's critique of the models; plan the redraw; rehearse the progress review; agree the report skeleton.

**Participation and plan.** Seven of seven, chaired by Yang Ting Zhang. The critique was specific: the use-case figure showed actors but not which role may start which use case, and the state figure named states without naming the stock effect on each edge. We decided to redraw four figures and to make the use-case figure do two jobs at once — permission on the left, the browser check that exercises each use case on the right — so the figure becomes the coverage map for validation. The rehearsal ran to twelve minutes and exposed an over-long process section, which we cut. The report skeleton was fixed at ten sections.

**My contribution.** I redrew the state machine with the stock effect on every edge and added the check-ID column to the use-case figure, then wrote the compliance note that maps each figure to the code it describes. I timed the rehearsal and cut the process section from four minutes to two.

### M10 · 12 November 2026 — Export and CI increment review

**Agenda:** settle the export interaction count; close the CI-health gap; agree the report freeze plan; cut v0.4.2.

**Participation and plan.** Seven of seven. The measurement was blunt: filter-then-export took four interactions, one over the budget in NFR-04. A combined filter-and-export control was proposed and measured at four as well, so it was rejected rather than kept for its look. The adopted path is a selected-date export: two date fills and one click. The second item was the CI-health gap — no test covered what a CI run reports — so two regression tests were written and the unit suite moved from 36 to 38. The report freeze was set for 15 November and baseline v0.4.2 was cut as the submission baseline.

**My contribution.** I measured both export paths, argued for rejecting the combined control, and wrote the two regression tests and their evidence note. I cut v0.4.2, regenerated the manifest and recorded the baseline digest used at submission.

### M11 · 15 November 2026 — Interim 4: report v1 read-through

**Agenda:** read report v1 aloud; enforce the word limit; check every evidence link; assign the remaining sections.

**Participation and plan.** Six of seven. Reading the report aloud found what silent editing hides: three sentences that claimed work without naming an artefact, and a section that repeated Table A in prose. We enforced the 1000-word limit with a script rather than by eye — figures and captions excluded per the course rule, everything else counted — and froze the number of captions so that a later edit could not quietly move prose into a caption. Every claim was required to carry a path, a date or a test count. Five claims had no evidence that evening and were rewritten the same day.

**My contribution.** I wrote §1–§3 and §8, built the word-count gate, and checked every link in the draft against the repository. I also wrote the evidence index so a reader can walk from a claim to the file that supports it.

### M12 · 20 November 2026 — Video plan and demo rehearsal

**Agenda:** plan the 15–25 minute presentation; split the speakers; order the live demo; agree the failure fallback.

**Participation and plan.** Five of seven online. The brief allows 15–25 minutes and the rubric asks for structure — introduction, sequence, summary — and for not reading slides. We planned a twenty-minute video in eight segments: what the system is, how the work was run, requirements, models, architecture, testing and validation, the live demo, and what comes next. Three speakers each own a segment family; the demo is recorded last so a failed run costs one segment only. The fallback is to cut to recorded screenshots and keep narrating rather than debug on camera. Every number in the script was taken from the report.

**My contribution.** I wrote the shooting script with timings and the on-screen artefact for each segment, defined the demo order across the four roles, and set the rule that nothing is said on camera that the repository cannot show.

### M13 · 26 November 2026 — Final verification read-through and logbook check

**Agenda:** rerun the full verification; final report pass; check every logbook against the course requirements; agree the submission checklist.

**Participation and plan.** Seven of seven. The suites were rerun end to end and reported 38 unit, 140 integration, 2 integrity and 26 browser checks, with the manifest matching the packaged source. The report was read once more for the rubric's three quality criteria — organisation, design and analysis, writing — and Table C was checked against the change log for dates. Each member's logbook was checked for the required parts: agenda, plan and participation per meeting, personal contribution per meeting, and contribution to project, report and presentation. A submission checklist was written so that the last week contains no decisions, only checks.

**My contribution.** I ran the suites, verified the manifest, completed my own logbook, and reviewed two other logbooks for structure and word limits. I wrote the checklist that M14 then executed.

### M14 · 30 November 2026 — Submission dry run

**Agenda:** render the final PDF and check every link; rehearse the uploads; draft the MS Form answers; agree the contingency.

**Participation and plan.** Six of seven online. We rendered the report from source, confirmed the page count, the figure set and every link resolving to a repository path, and recorded the PDF digest. The upload path was rehearsed: the leader submits the group report in OLE, and every member submits the individual logbook with the same group PDF attached. The form answers were drafted and checked against the 400-character limits. The contingency is two offline copies of every deliverable and a written record of what was submitted, by whom and when.

**My contribution.** I performed the dry run, recorded the digest, drafted the form answers for my own submission, and confirmed the repository state that the report cites. I also fixed the last inconsistency found in the dry run: a table that named a suite count the code did not have.

## 5. Contribution to the project

| Artefact | What I did | Where it lives |
|---|---|---|
| Scope and SRS baseline | Wrote the requirement set, the eight FRs and five NFRs, and the acceptance-criteria format | `logistics/docs/requirements/srs.md` |
| Contracts | Froze the state machine, API envelope and data model; wrote the immutability rules | `logistics/docs/contracts/` |
| Lifecycle table | Wrote the single transition table shared by code and tests | `logistics/lib/constants.ts` |
| Confirmation boundary | Specified and reviewed the guarded stock claim, ledger row, notification and rollback | `logistics/lib/order-api.ts`, `logistics/tests/orders.integration.ts` |
| Traceability | Kept FR and NFR rows pointing at the test or evidence that proves them | `logistics/docs/traceability.md` |
| Decision records | Wrote ADR-001 to ADR-006 with the rejected alternatives | `logistics/docs/design/adr/` |
| Release control | Cut every baseline, wrote the SHA-256 manifest and the integrity check | `logistics/SHA256SUMS.txt`, `logistics/tests/integrity.check.mjs` |
| CI health | Wrote the two regression tests that took the unit suite from 36 to 38 | `logistics/scripts/soak-summary.test.mjs` |
| Test design | Set the four test levels and wrote the acceptance criterion for each FR; the QA pair supplied the case inventory and ran them | `logistics/docs/test-plan.md`, `logistics/docs/acceptance.md` |
| Recording deck | Built the 23-slide deck, captured the annotated application screens and wrote the script | `docs/submission/Group42-Recording-Deck.pptx` |
| Report and gate | Wrote the report and the submission gate that counts words and resolves links | `docs/submission/` |
| Meetings and risks | Chaired twelve meetings; kept the risk register with Yang Ting Zhang | `docs/process/meetings/`, `logistics/docs/process/risks.md` |

## 6. Contribution to the report

I owned the report end to end: structure, drafting, evidence and production. I fixed the ten-section structure around the assessed concepts — process, requirements, models, architecture, implementation, verification, validation, evolution, risk, evidence — and wrote §1–§3 and §8 myself. I built the word-count gate and the renderer, which turns the Markdown source into the submitted PDF with live links and every figure regenerated from the repository. I also enforced the rule that no claim appears in the report without a path, a date or a count: the five claims that failed that test on 15 November were rewritten the same day.

## 7. Contribution to the presentation

I wrote the twenty-minute shooting script, fixed the eight-segment structure the rubric asks for, and set the demo sequence across the four roles: customer creates, staff confirms and ships, driver delivers, administrator reports and exports. I ran the rehearsal on 9 November and cut the over-long process segment. I also set the rule that the video shows only what the repository can prove, so every number spoken on camera is traceable to a log or a test file.

## 8. Challenges

**The baseline was not one baseline.** In the first three weeks, three working copies disagreed about when stock moved: one deducted at order creation, one at confirmation, one at shipping. Nobody was careless; the contract simply had not been written down. The fix was not a meeting but an artefact — one transition table in `lib/constants.ts` that code and tests both read, and the rule that an interface change ships in the same commit as its contract. That is the difference between a decision and a document.

**The confirmation boundary.** The 17 October review found that a repeat submission could confirm an order twice. My first instinct was to guard the button; that is wrong, because the second request can arrive from anywhere. We moved the guard into the transaction: a conditional status update and a stock claim guarded by `stock >= quantity`, with the ledger row and the notification committing or rolling back together. Writing the failing test first made the defect visible in a log instead of a discussion.

**Test week arrived on schedule.** Two members were inside the Assignment 1 peak while the confirmation increment was open. Load shedding kept the Must chain green, but it cost the nice-to-have cards, and I had to say so in the meeting rather than absorb it silently.

**Three hundred words over.** The first report draft was 1,300 words and every sentence felt necessary. Cutting it meant deciding what the report is for: evidence, not narrative. The word gate made the argument concrete — figures excluded, everything else counted — and the report ended at 937 words with more evidence in it than the draft had at 1,300.

## 9. What I now believe about software engineering

**A process is what leaves a trace.** Before this project I thought a process was a Gantt chart. Now I think it is the set of artefacts that survive the week: the review record, the failing test, the log with its commit and exit code, the baseline digest. When an increment closed on a test run rather than a feeling, the team could move on without an argument, and when it closed on a feeling, we argued again two weeks later.

**Requirements are a contract about failure.** A requirement that cannot fail a test is a wish. Writing NFR-04 as three interactions forced us to discover that our export took four, and that discovery changed the design. "Usable" would have discovered nothing.

**Models earn their keep when they decide something.** The state figure is worth drawing because the seven legal transitions are the same seven the code executes and the tests assert; the moment a diagram and a table disagree, the diagram is decoration. The lecturer's critique on 9 November was useful for exactly that reason: it asked what the figure was deciding.

**Testing is a design activity.** The best tests we wrote came from the transition table, not from the screens. State-transition testing found the illegal edges; the integration suite found the rollback; the integrity check found that a packaged submission could drift from its source. None of those were visible from the user interface.

**Change is normal and should be costed.** Three requirements changed after validation. Each change was estimated, recorded and either accepted or rejected on evidence — the combined export control was rejected because it still measured four interactions. Treating change as normal made it cheap; treating it as failure would have made it secret.

## 10. Working with the group

Seven people, six time zones of timetable and one repository. What worked was making the artefact the source of truth: a decision that was not in a minute did not exist, and a claim that was not in a test was an opinion. What needed work was my own tendency to fix things myself rather than hand them over — the confirmation boundary is a good example, where I wrote the failing test and then had to stop and let its owner implement it.

The team was strongest where the work was concrete. Chung Ngon Man and Li Mu Qiu turned every requirement into a scenario and ran 64 unaided attempts without a single blocked task; Yin Pei Xu's implementation of the transaction survived every later increment unchanged; Yang Ting Zhang's diagrams were the reason the marker's critique could be answered in four days. Wu Peng Bo kept the minutes to a standard I could hand to a stranger. Tang Chao carried the interface work that made the interaction budget measurable.

## 11. Use of generative AI

I used AI assistance in three ways and recorded it here because the course asks for it explicitly.

1. **Drafting and editing the report.** I used a language model to compress my own drafts against the 1000-word limit and to check that each claim named an artefact. Every number, date and path in the final text was verified by me against the repository; two of its suggestions were rejected because they asserted work the code does not do.
2. **Test scaffolding.** I used it to draft the skeleton of the state-transition integration cases and the CSV-injection case, then rewrote the assertions myself so that every case fails for the reason it claims.
3. **Documentation structure.** I used it to propose the shape of the ADRs and the meeting-minutes template, both of which I then edited to the team's own vocabulary.

No AI tool had access to the repository's credentials, and no generated text was submitted without being read against the code it describes.

## 12. Evidence index

| Claim in this logbook | Evidence |
|---|---|
| 14 meetings with decisions and actions | `docs/process/meetings/` |
| 8 increments, each closed on a record | `logistics/docs/process/increments.md`, `logistics/docs/process/reviews/` |
| 38 unit, 140 integration, 2 integrity | `logistics/evidence/test-logs/2026-11-12-regression/` |
| 26 browser checks, 11 operations in three interactions | `logistics/evidence/walkthrough/` |
| 64 unaided attempts, median 2.1 minutes per session | `docs/user-test/sessions.csv`, `logistics/evidence/user-validation.md` |
| Risk register with ten risks and owners | `logistics/docs/process/risks.md` |
| Six decision records with rejected alternatives | `logistics/docs/design/adr/` |
| Report at 937 words with live links | `docs/submission/report.md`, `docs/submission/report.pdf` |
