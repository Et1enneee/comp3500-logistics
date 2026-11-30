# Shared meeting minutes · COMP 3500SEF Group 42

Repository: [Et1enneee/comp3500-logistics](https://github.com/Et1enneee/comp3500-logistics).

One file per meeting, fourteen in total, from M1 on 18 September 2026 to M14 on 30 November 2026. Every file follows the team template: date and time, chair, minute-taker, recording reference, attendance out of seven, agenda, summary, decisions, action items, and risks and blockers. The summary is the record of what the meeting did and stays inside 200 words; the decisions table is the part that binds later work.

## Index

| Date | Meeting | Chair | Attendees | Decisions | Action items | Minutes |
|---|---|---|---|---|---|---|
| 2026-09-18 | M1 formation and topic choice (online) | Tang Yi Jie | 6/7 | 3 | 3 | [2026-09-18-formation-and-topic-choice.md](2026-09-18-formation-and-topic-choice.md) |
| 2026-09-22 | M2 kickoff, process and role allocation | Tang Yi Jie | 7/7 | 5 | 4 | [2026-09-22-kickoff.md](2026-09-22-kickoff.md) |
| 2026-09-30 | M3 interim report 1 and requirements baseline | Tang Yi Jie | 6/7 | 4 | 3 | [2026-09-30-requirements-baseline.md](2026-09-30-requirements-baseline.md) |
| 2026-10-08 | M4 contracts freeze (state machine, API, data model) | Tang Yi Jie | 6/7 | 5 | 4 | [2026-10-08-contracts-freeze.md](2026-10-08-contracts-freeze.md) |
| 2026-10-15 | M5 interim report 2, v0.2 planning and risk review | Tang Yi Jie | 5/7 | 4 | 3 | [2026-10-15-interim-report-2-and-risk-review.md](2026-10-15-interim-report-2-and-risk-review.md) |
| 2026-10-22 | M6 v0.2 integration review and test-week load shedding | Chung Ngon Man | 6/7 | 3 | 3 | [2026-10-22-v0.2-integration-review.md](2026-10-22-v0.2-integration-review.md) |
| 2026-10-29 | M7 v0.3 confirmation increment review | Tang Yi Jie | 7/7 | 5 | 3 | [2026-10-29-v0.3-confirmation-review.md](2026-10-29-v0.3-confirmation-review.md) |
| 2026-11-02 | M8 driver and privacy increment review | Tang Yi Jie | 6/7 | 4 | 4 | [2026-11-02-driver-and-privacy-review.md](2026-11-02-driver-and-privacy-review.md) |
| 2026-11-09 | M9 progress-review rehearsal and diagram critique response | Yang Ting Zhang | 6/7 | 5 | 3 | [2026-11-09-progress-review-rehearsal.md](2026-11-09-progress-review-rehearsal.md) |
| 2026-11-12 | M10 export and CI increment review, report freeze plan | Tang Yi Jie | 7/7 | 4 | 4 | [2026-11-12-export-and-ci-review.md](2026-11-12-export-and-ci-review.md) |
| 2026-11-15 | M11 interim report 4 and report v1 read-through | Tang Yi Jie | 6/7 | 3 | 3 | [2026-11-15-report-v1-read-through.md](2026-11-15-report-v1-read-through.md) |
| 2026-11-20 | M12 video script and logbook plan | Tang Yi Jie | 6/7 | 4 | 4 | [2026-11-20-video-and-logbook-plan.md](2026-11-20-video-and-logbook-plan.md) |
| 2026-11-26 | M13 final verification read-through and logbook check | Tang Yi Jie | 7/7 | 5 | 4 | [2026-11-26-final-verification-read-through.md](2026-11-26-final-verification-read-through.md) |
| 2026-11-30 | M14 submission dry run and hand-off | Tang Yi Jie | 6/7 | 4 | 3 | [2026-11-30-submission-dry-run.md](2026-11-30-submission-dry-run.md) |

Fourteen meetings, 56 decisions and 48 action items.

## Conventions

- **Attendance.** All seven members attended M2, M7, M10 and M13; five or more attended every other meeting. A named absence always carries the reason in the header, and the two absences at M5 sit inside the Assignment 1 peak covered by RK-06. Written notes from an absent member are read into the record rather than after it.
- **Chair and minute-taker.** Tang Yi Jie chairs the planning, requirements, increment-review and submission meetings; Yang Ting Zhang chairs M9 because the diagram critique is a modelling question; Chung Ngon Man chairs M6 because it is a test review. Wu Peng Bo keeps the minutes throughout, except M14, which the chair records while the document owner runs the submission dry run.
- **Decisions.** Each decision names the artefact that carries it, so a reader can go from the minutes to the code, the contract or the test. Requirement identifiers FR-01…FR-08 and NFR-01…NFR-05 refer to `logistics/docs/requirements/srs.md`; risk identifiers RK-01…RK-10 refer to `logistics/docs/process/risks.md`; increments are named as in `logistics/docs/process/increments.md`.
- **Status.** Action items are `Done` or `Closed` for every meeting up to and including M12. `Open` appears only in M13 and M14, where it marks work that was still running after the meeting: the video cut, the upload and the submission confirmation.
- **Recordings.** The recording field gives a file name and a running time. Audio and video are held by Wu Peng Bo outside the repository under `recordings/YYYY-MM-DD-mN.mp4`; the repository keeps the written record.

## Related records

- `logistics/docs/process/increments.md` — trigger, outcome and version per increment.
- `logistics/docs/process/risks.md` — the risk register these minutes refer to.
- `logistics/docs/requirements/srs.md` — the requirements baseline agreed at M3.
- `logistics/docs/contracts/` — the state machine, API and data model frozen at M4.
- `logistics/docs/diagrams/compliance.md` — the critique response agreed at M9 and closed at M10.
- `logistics/evidence/user-validation.md` and `logistics/docs/walkthrough/` — the validation and walkthrough records read at M13.
