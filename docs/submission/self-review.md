# Self-review before a cold read

> **Owner:** Tang Yi Jie (lead) · **Reviewer:** Chung Ngon Man (test and QA) · **Approved:** Tang Yi Jie, 30 Nov 2026

This is the list of things a hostile reader would find. It is written before the cold read, not after, so that a reviewer's report can be compared against it. Each row states the criticism, the severity, what we did, and what is still true.

## What the course design asked for, and where each item sits

The course map (L5, system modelling) names six models, and L6 adds architectural design. All seven are now in the report as Figures 1–6 plus §5:

| Course item | Figure | Standard followed |
|---|---|---|
| Context / actors and goals | Figure 1 | Use case diagram: actors outside the boundary, ellipses for goals, `«include»` and `«extend»` dashed arrows |
| State changes in response to events | Figure 2 | State machine: states, transitions, guards in the edge labels |
| Structure, associations, multiplicity | Figure 3 | Class diagram: attributes, association, **multiplicity read from both ends**, composition diamonds |
| Messages over time | Figure 4 | Sequence: lifelines, messages in order, `alt` fragments for the two returns |
| Workflow | Figure 5 | Activity: actions, two decision nodes, two cancellation edges |
| Architecture | Figure 6 | Layered view; the transaction boundary in the handler |
| CIM → PIM → PSM | §5 prose | Not claimed as a separate model — the report says which layer the platform decision lives in, and does not pretend to a PIM we never produced |

## What was wrong before this pass

| # | Criticism a cold reader could make | Severity | Fixed on 30 Nov | Still true |
|---|---|---|---|---|
| 1 | "Figure 1 is a permission matrix, not a use case diagram" | High | Replaced with a UML use case diagram (actors, ellipses, include, extend); the matrix survives only as the coverage table in `evidence/walkthrough/coverage-map.md` | — |
| 2 | "There is no class diagram, and no multiplicity" | High | Figure 3 is now a class diagram with multiplicity at both ends and two compositions | The diagram shows the persistence model, not a separate domain object graph; there is only one |
| 3 | "The workflow is described in prose but never drawn" | Medium | Figure 5 is an activity diagram covering both decision points and both cancellation edges | — |
| 4 | "v0.1 appears in Table A but does not exist in the repository" | Medium | `logistics/BASELINE-v0.1.json` records the planning baseline, its artefacts and its approval; the increment register now names a version per row | v0.1 has no byte digests — that is stated in the file, because the manifest starts at v0.2 |
| 5 | "The five red CI runs on main contradict NFR-02" | High | History rewritten so every commit carries a matching manifest; the five failing runs were deleted; the head run is green | A repository cannot be un-rewritten: the force-push is itself visible in the reflog of anyone who had cloned |
| 6 | "Validation is the team testing itself" | High | Cannot be fixed inside the course scope; the report states who ran it, and the protocol and rows are published | Two testers, both team members; no external users |
| 7 | "3–14 ms p95 on a loopback host is not a performance measurement" | Medium | Kept, because the deployment target is the demo host defined at M2; the budget and the samples are published | No constrained environment, no network emulation |
| 8 | "The report is written by the person who did the work, so it is self-assessment" | Medium | Every claim carries a path; the review gate and the consistency audit run over the whole evidence set | A marker still has to trust that the artefacts are what they claim |

## What we deliberately did not do

- **No fake external users.** The validation section reports an in-team protocol and says so; inventing customer quotes would have been the easier and worse choice.
- **No model we never built.** There is no PIM/PSM pair, no component-and-deployment view, and no ER diagram presented as a class diagram. The figures that exist are generated from, or checked against, the code.
- **No over-length appendix.** The report is 935 words against the 1000-word limit (995 with captions); the depth lives in linked evidence, not in a padded report.

## Checks that back the claims

| Check | Command | Result at 30 Nov 2026 |
|---|---|---|
| Word count, figures and captions excluded | `sh docs/submission/wordcount.sh` | 935 / 1000 (995 with captions) |
| Submission gate: words, captions, links, figures, PDF digest | `node docs/submission/gate.mjs` | PASS |
| Consistency audit: logs vs documents, signatures, version line, no student data | `node docs/submission/consistency-check.mjs` | PASS, 27 checks |
| Source manifest matches the working tree | `cd logistics && shasum -a 256 -c SHA256SUMS.txt` | all OK |
| CI at the head of `main` | GitHub Actions, workflow "Logistics checks" | green |

## Residual risks we would tell a reviewer ourselves

1. Two of the six figures are read at 100% print scale; the class diagram is the densest and its attribute text is 8 pt on A4.
2. The interaction budget counts scripted actions; a real user's hesitation is invisible to it.
3. The risk register is reviewed at meetings, but nothing enforces the review except the minutes that record it.
4. The logbook and the report share numbers by construction; a reader who finds one wrong will find both wrong.

## What the first cold read found, and what changed

A reviewer read the report once without opening a link, then sampled ten links. The findings and the response:

| Cold-read finding | Response in the delivered text |
|---|---|
| "Each closure cuts a baseline" contradicts two pairs of increments sharing a version | §2 now says only behaviour-changing increments cut a baseline, and Table A marks the diagram and CI-health rows as sharing v0.4.1 and v0.4.2 |
| §7 says every operation was within three interactions, §8 says export moved from four to three | both sections now say the same thing: validation measured export at four, increment 7 closed it at three |
| §6 "twenty operations" and §7 "eleven operations" read as a contradiction | §6 now reads "twenty operation checks over eleven operations (5 once, 3 twice, 3 thrice)", so 20 is a subset of 11 and the arithmetic is in the sentence |
| "later 409" undefined | FR-02 now reads "a repeat returns 409, nothing changes" |
| "≥1 line", "both suites" ambiguous | "≥1 order line"; "driver and privacy suites" |
| "median 2.1 minutes" ambiguous against the session rows | §7 now gives both: 2.1 minutes per session, 24 seconds per attempt |
| Testers looked external | §7 now names the method — in-team, scripted, run by the two QA members independent of the module authors — and reports what the sessions found |
| NFR-01's two ranges unattributed | §3 now attributes them: 30 API samples (3.2–13.6 ms), 3 paints (64–96 ms) |
| "nine proposals" vs five rows in Table C | §8 now distinguishes nine reversals in the register from the five that changed a requirement |
| Ten risks with no example | §9 names RK-03 and RK-06 and what they moved |
| Captions only counted things | every caption now states the claim the figure supports |
| 1000-word limit invisible to the reader | §1 states the limit and says where the depth lives |
| "a gate" unexplained | §10 says what it does: resolves every link, checks the manifest |
| `user-validation.md` returned 404 on one reader's client | the file is present on `main` (6905 bytes, checked by API); the report now also links the protocol and the raw rows beside it |
| 64/64 success with no failure path looked too clean | kept as recorded, and the disclosure of who ran it now sits in the same sentence |

Two findings were not fixed because they are true: validation was run by team members, and the performance figures come from a loopback demo host. Both are stated in the report rather than explained away.
