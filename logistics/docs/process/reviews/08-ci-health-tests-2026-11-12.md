# Increment 8 review — CI health tests

| Field | Value |
|---|---|
| Increment | 8 — CI health tests, 11–12 November 2026 |
| Record date | 2026-11-12 |
| Version reviewed | v0.4.2 (final) |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — unit suite 36 → 38; final verification set recorded |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Regression cases added | `logistics/scripts/soak-summary.test.mjs` |
| Module under test | `logistics/scripts/soak-summary.mjs` |
| Red run that triggered the increment | `logistics/evidence/test-logs/2026-11-11-gap/initial-unit-failure.log` |
| Final unit run | `logistics/evidence/test-logs/2026-11-12-regression/unit.log` |
| Final integration run | `logistics/evidence/test-logs/2026-11-12-regression/integration.log` |
| Final browser run | `logistics/evidence/test-logs/2026-11-12-regression/browser.log` |
| Integrity checks | `logistics/tests/integrity.check.mjs` |
| CI definition | `.github/workflows/ci.yml` |
| Test plan | `logistics/docs/test-plan.md` |
| Coverage map | `logistics/evidence/walkthrough/coverage-map.md` |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Merged by pull request; the workflow runs the unit suite and fails on a suite with no tests, which is the behaviour this increment relies on |
| D2 Test evidence | Pass | The two cases are the deliverable: "missing days remain visible and duplicate failed observations do not disappear" and "invalid records and dates cause an error"; each fails on the parent commit and passes on the merge commit |
| D3 Contract sync | Pass — not applicable | Tests only; no route, payload, status code, schema field or requirement changed, so the four contract files need no edit |
| D4 Change record | Pass | v0.4.2 changelog line: two regression tests, no behaviour change, NFR-02 |
| D5 Dated evidence | Pass | `2026-11-11-gap/initial-unit-failure.log` (36 passed, 1 failed suite, exit 1) and `2026-11-12-regression/` (unit 38, integration 140, browser 26, integrity 2) |
| D6 Review gate | Pass | This record; closes the increment register |
| D7 Requirement ID | Pass | NFR-02 for CI health, NFR-05 for the recorded close, RK-04 for the CI environment risk |
| D8 Demo safety | Pass | `npm run test:integrity` green on both checks: packaged manifest equals source, and the evidence flow refuses to run without `RESET_DEMO_DATA=YES` |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-08-01 | High | The unit run failed while 36 cases passed: `scripts/soak-summary.test.mjs` imported a module and asserted nothing, so Vitest reported "No test suite found in file" and exited 1. A red run existed that no test explained | NFR-02 | Chung Ngon Man | **Closed** — two regression cases added; `2026-11-12-regression/unit.log` shows 4 files and 38 passed, exit 0 |
| F-08-02 | High | The workflow triggers on pushes to `main`, `chore/**` and `feat/**` plus every pull request; a push to another branch name is unverified until its pull request exists | NFR-02, RK-04 | Tang Yi Jie | **Accepted** — branch naming rule in `git-workflow.md` §1 keeps every branch inside a triggered prefix, and the pull-request trigger covers every merge |
| F-08-03 | Medium | The integration suite counts 140 cases across 14 files, while the register names 13 suites. The fourteenth file asserts that the demo-driver script is opt-in and never resets accounts, which is not a lifecycle suite | NFR-05 | Li Mu Qiu | **Closed** — both numbers stated here: 140 cases, 13 lifecycle suites plus `driver-demo.integration.ts` |
| F-08-04 | Medium | `docs/test-plan.md` still carries v0.2 numbers (9 unit, 39 integration, "expect 16 checks") and a v0.4.0 section (31 unit, 102 integration, 21 checks); the final set is 38, 140 and 26 | NFR-05 | Chung Ngon Man | **Closed** — the dated logs and this record are the authority for v0.4.2; the plan keeps its historical sections as produced, as configuration management requires |
| F-08-05 | Low | The deck quotes 36 unit tests, which was correct before this increment | NFR-05 | Wu Peng Bo | **Closed** — reconciliation row in `docs/diagrams/compliance.md` carries 36 → 38 |

## Exit criteria met

The increment closes on a dated test run rather than on a statement. The red run of 11 November 2026 is
kept as evidence — 36 cases passed, one suite failed with no test inside it, exit code 1 — and the green
run of 12 November 2026 records the unit suite at 38, the integration suite at 140 across 13 lifecycle
suites plus the demo-driver file, the browser acceptance suite at 26 checks and the integrity checks at 2.
Those four logs are the final verification set for v0.4.2, they close NFR-02 and NFR-05, and they close
the increment register at eight increments.

## Evidence

- `logistics/evidence/test-logs/2026-11-11-gap/initial-unit-failure.log` — "No test suite found in file … soak-summary.test.mjs", 36 passed, `EXIT_CODE=1`.
- `logistics/evidence/test-logs/2026-11-12-regression/unit.log` — 4 files, 38 passed, exit 0, `START 2026-11-12T07:28:40+00:00`.
- `logistics/evidence/test-logs/2026-11-12-regression/integration.log` — tests 140, pass 140, fail 0.
- `logistics/evidence/test-logs/2026-11-12-regression/browser.log` — 26 checks, and `evidence/walkthrough/automated-walkthrough.md` maps them to eleven operations.
- `logistics/tests/integrity.check.mjs` — the two integrity checks named in D8.
- `logistics/docs/process/increments.md` — register row 8, outcome "two regression tests; unit suite 36 → 38".
