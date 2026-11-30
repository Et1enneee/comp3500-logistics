# Definition of Done

> **Owner:** Tang Yi Jie (lead) · **Reviewer:** Wu Peng Bo (documentation) · **Approved:** all seven at M2, 22 Sep 2026


This page defines when a work card is finished and when an increment may close. It applies to every
pull request on `main` and to the closing review of every increment in
[`increments.md`](increments.md). Eight checks, no more: a card is done when all eight are recorded as
**Pass**; an increment closes only when every card in it carries eight Pass marks and every finding is
dispositioned in the increment record under [`reviews/`](reviews/).

A check is marked **Pass**, **Fail**, or **Pass — not applicable** with the reason written next to it.
"Not applicable" is reserved for checks whose subject does not exist in the card: a documentation card
has no runtime test, a planning card has no executable behaviour. Nothing else is waived. A Fail on
any card blocks the merge; a Fail on an increment blocks the close and reopens the work.

## 1. The eight checks

| ID | Check | What the reviewer reads | Who signs |
|---|---|---|---|
| D1 | Merge state: the change reached `main` through a pull request, not a push, and CI is green on the merge commit | The PR page, the merge commit, and the `Logistics checks` workflow run for that commit | Module owner, then group leader |
| D2 | Test evidence: every new rule has a unit test, every new or changed route has an integration test, and every defect fix ships a regression test that failed before the fix | `npm test` and `npm run test:integration` output in the PR, test names quoted in the description | Test and QA owner |
| D3 | Contract sync: `docs/contracts/api.md`, `data-model.md`, `state-machine.md` and `docs/traceability.md` agree with the code in the same PR whenever a shape, route, status code or requirement changes | The diff of the four contract files inside the same PR | Architecture owner for diagrams, group leader for the contract |
| D4 | Change record: a requirement or interface change carries a `CHANGELOG.md` line (date, change, reason, requirement ID) and the version bump the change-control rule requires | The `CHANGELOG.md` hunk in the same PR | Group leader |
| D5 | Dated evidence: one artefact under `evidence/` or `docs/verification-logs/<version>/` records the run, its date and the source commit; the increment record links it | The file path, its timestamp line and its commit line | Test and QA owner |
| D6 | Review gate: the increment has a record in `docs/process/reviews/NN-slug.md` with D1–D8 marked, a findings table, and the exit paragraph written | The record file itself | Group leader |
| D7 | Requirement ID: the PR title or body names the FR-01…FR-08 or NFR-01…NFR-05 it serves, and documentation cards name the requirement they describe | PR body field "Requirement" filled in with an ID from the SRS | Module owner |
| D8 | Demo safety: the destructive guards are intact — `RESET_DEMO_DATA=YES` on `prisma/seed.ts` and `scripts/run-verification.mjs`, the fixed seed `createRandom(20261030)`, and a regenerated `SHA256SUMS.txt` | `npm run test:integrity` (two checks) green, and the manifest line count unchanged unless files were added | Group leader |

## 2. What each check means in practice

**D1.** `main` is protected. The only route onto it is a pull request with a green
`.github/workflows/ci.yml` run. The workflow typechecks, runs the unit suite, the integration suite,
the integrity checks, the migration-preservation check, lint and the production build, then starts the
production server and runs the performance probe and the browser acceptance suite in one server
lifecycle. A red run keeps the branch open; it is never merged with "the failure is unrelated" as the
argument. Push triggers cover `main`, `chore/**` and `feat/**`; any other branch is verified at its
pull request, which is why branch names follow the two allowed prefixes.

**D2.** State-machine changes need a unit case in `lib/constants.test.ts`; a transition that the table
declares but no test pins is incomplete work. Route changes need an integration case in the matching
`tests/*.integration.ts` file, against a real temporary SQLite database. A defect fix quotes the
failing case first and the passing case after it, in the same file name, so the regression is
reproducible from the log.

**D3.** The contract set is four files and they move together: `docs/contracts/api.md` for routes,
error codes and payloads; `docs/contracts/data-model.md` for the Prisma shape; `docs/contracts/state-machine.md`
for the lifecycle; `docs/traceability.md` for the requirement-to-test mapping. A route that exists in
code and not in `api.md` is a Fail, and so is a requirement row that names a test file that no longer
contains the case.

**D4.** The rule lives in [`change-control.md`](change-control.md): behaviour change without a schema
change bumps the patch number, a new capability bumps the minor number, and the version line is
v0.2 → v0.3 → v0.3.1 → v0.4.0 → v0.4.1 → v0.4.2. The changelog entry is written on the day of the
change and is never reconstructed later.

**D5.** One increment, one directory. Runs from 11–12 November 2026 are under
`evidence/test-logs/2026-11-12-regression/`, each log carrying `START`/`END` timestamps and an exit
code; the version snapshots of the v0.3.1 baseline are under `docs/verification-logs/v0.3.1/`. A log
without a date is not evidence, and a screenshot without the page and role in its filename is not
evidence either.

**D6.** The increment record is the gate: increment number, date, version, chair, attendees, artefacts
with repository paths, D1–D8 with results, the findings table with owner and disposition, the exit
paragraph and the evidence list. A finding with no disposition keeps the increment open.

**D7.** Cards without an ID are not started. The ID comes from the SRS in
[`docs/requirements/srs.md`](../requirements/srs.md), and the card inherits the priority recorded there:
Must cards block a release, Should cards can be deferred with a line in the changelog.

**D8.** The guards are the difference between a demo and an accident. The seed refuses to run without
`RESET_DEMO_DATA=YES`; the evidence flow refuses the same way and works inside a temporary copy of the
source, checking the source digest before and after the run; the seed's pseudo-random generator is
fixed at `createRandom(20261030)` so every rebuild has the same shape; `SHA256SUMS.txt`
(208 entries at v0.4.2) is verified in CI before install.

## 3. Conditional attachments

- **Interface cards** attach a screenshot of the changed screen at 1440 px and at 390 px, named
  `<role>-<screen>-<date>.png`.
- **Data cards** state the seed distribution the change relies on and the query or page that shows it
  after `RESET_DEMO_DATA=YES npm run db:seed:demo` on a disposable database.
- **Documentation cards** name the requirement ID and the code path the document describes; a document
  that describes no path is deleted rather than maintained.

## 4. Closing an increment

The closing sequence is fixed. Test and QA runs the suites and writes the log directory. The module
owners bring their cards with D1–D4 and D7 marked. The chair reads D5, D6 and D8 against the files. The
record is written the same day, the increment row in `increments.md` gets its outcome, and the next
increment starts from a tag or a baseline file.

A failed gate is recorded as a failure, not as a close. The register row then carries the failure and the
increment that reopens it: row 2 records the two defects of 17 October 2026 and row 3 records their
closure on 26–28 October, with the evidence that closed them. Increments 1–8 produced eight records
between 11 October and 12 November 2026, seven passes and one recorded failure, all in
[`reviews/`](reviews/).
