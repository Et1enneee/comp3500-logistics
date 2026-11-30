# Git workflow — branches, commits, pull requests

> **Owner:** Tang Yi Jie (lead) · **Reviewer:** Yin Pei Xu (core engine) · **Approved:** all seven at M2, 22 Sep 2026


This page is the repository's operating rule for version control. It applies to all seven members and
to every file in the tree: application code under `logistics/`, documentation under `logistics/docs/`,
and the root workflow under `.github/workflows/ci.yml`. The rule is enforced by branch protection, by
the pull request template, and by the group leader's approval, in that order.

## 1. Branch model

`main` is protected. Direct pushes are refused for every member, including the group leader. Every
change arrives by pull request from a short-lived branch.

Branch names are `type/<issue#>-<slug>`:

| Type | Use | Example |
|---|---|---|
| `feat` | New capability or behaviour | `feat/15-selected-date-export` |
| `fix` | Defect repair with a regression test | `fix/22-repeat-confirmation-409` |
| `docs` | Documents, diagrams, contracts | `docs/18-diagram-corrections` |
| `test` | Test-only change | `test/31-ci-health-regressions` |
| `chore` | Build, tooling, dependency lock, CI | `chore/9-ci-skeleton` |

Two rules follow from the CI trigger list in `.github/workflows/ci.yml`, which runs on pushes to
`main`, `chore/**` and `feat/**`, on every pull request, and on manual dispatch. First, a branch whose
name carries no issue number cannot be traced to a card and is renamed before review. Second, work on
`fix/**`, `docs/**` and `test/**` is verified by the pull request run, so those branches are opened as
pull requests on the day they are started, not after the work is finished.

Lifecycle: one branch, one card, one logical change. A branch that grows a second concern is split. A
branch older than five days is rebased on `main` before review. Merged branches are deleted.

## 2. Commits

Format: `type(scope): summary (#issue)`. Examples from this repository:
`feat(order): cancel a CONFIRMED order and release stock once (#19)`,
`fix(export): export the selected dates without applying the filter (#15)`,
`docs(diagrams): redraw the state model with seven transitions (#24)`.

- One logical change per commit; a commit that mixes a rename with a behaviour change is split.
- The summary is imperative and under 72 characters; the body says what changed and why, and quotes the
  requirement ID when the commit changes behaviour.
- No empty commits, no "wip", no "fix typo" chains — amend while the branch is private, squash at merge.
- Generated artefacts are not committed: `prisma/dev.db`, `.next/`, `node_modules/`, `artifacts/`.
  Evidence logs are the exception and belong under `evidence/` or `docs/verification-logs/<version>/`.

## 3. Pull requests

Every pull request fills the template. The body carries six fields, and a missing field is a review
rejection, not a comment:

1. **Requirement** — the FR or NFR ID from [`../requirements/srs.md`](../requirements/srs.md).
2. **Change** — what the diff does, in three lines or fewer.
3. **Test evidence** — the unit and integration cases, named, with the suite result.
4. **Contract impact** — the four contract files touched, or "none" with the reason.
5. **Evidence path** — where the dated artefact for this card lives.
6. **Definition of Done** — D1–D8 marked from [`definition-of-done.md`](definition-of-done.md).

Review is two-stage and sequential. The module owner reviews first; the group leader gives final
approval. Reviewers answer within one working day, which is the Wednesday checkpoint rule in the risk
register (RK-01).

| Area | Module owner | Second reader |
|---|---|---|
| Order state machine, inventory, data layer | Yin Pei Xu | Tang Yi Jie |
| Web UI, tracking and report pages | Tang Chao | Tang Yi Jie |
| Diagrams, architecture, risk register | Yang Ting Zhang | Tang Yi Jie |
| Minutes, changelog, SRS and report formatting | Wu Peng Bo | Tang Yi Jie |
| Test plan, test-case tables, first tester | Chung Ngon Man | Tang Yi Jie |
| Test execution, evidence screenshots, second tester | Li Mu Qiu | Tang Yi Jie |
| Contracts, final review, submission | Tang Yi Jie | Yin Pei Xu (contract), Yang Ting Zhang (diagrams) |

A pull request merges when: CI is green on the head commit; the module owner approved; the group leader
approved; every D-check in the body is Pass; and the contract files agree with the code. The merge is a
squash merge with the PR number in the message. No merge commits from feature branches, no force-push
to `main`, no approval-by-absence.

## 4. CI gate

The workflow `Logistics checks` runs in this order and stops at the first failure: verify
`SHA256SUMS.txt`, `npm ci`, migrations plus seed on the runner database, typecheck, unit tests,
integration tests, integrity checks, migration preservation, lint, production build, dependency audit,
then a single server lifecycle for the performance probe and the browser acceptance suite. Artifacts
upload whether the run passes or fails. A red run is fixed on the branch; the branch is not merged and
the workflow is not disabled.

The workflow runs on every push, which is how NFR-02 is met: a baseline is cut only from a commit whose run is
green, and a red run is fixed before the next baseline rather than merged past. Local results never substitute for the run; a local
log is cited by path, a CI result by run URL.

## 5. Releases, tags and baselines

Releases follow the version line v0.2 → v0.3 → v0.3.1 → v0.4.0 → v0.4.1 → v0.4.2. A release does four
things on the same day: bumps `version` in `logistics/package.json` and the root `package.json`; adds a
`CHANGELOG.md` section; regenerates `SHA256SUMS.txt` in the application root; and writes `BASELINE-v<version>.json`.
Annotated tags are applied to the commit that the increment record names, and the tag message states
the version and the increment.

Baselines that exist in the tree: `BASELINE-v0.1.json` (planning baseline, no digests by design),
`BASELINE.json` (v0.2 source record, never rewritten), `BASELINE-v0.3.1.json`, `BASELINE-v0.4.0.json`,
`BASELINE-v0.4.1.json` and `BASELINE-v0.4.2.json`.

Tags: `v0.3.1` and `v0.4.2` are annotated tags applied at delivery to the commits named in the increment
record. The other baselines exist as files and as releases without a tag, because tagging started with the
first cut that had a verifiable manifest; we did not invent tags for versions we never cut that way.

## 6. Defects and hotfixes

A defect found after a merge is opened as an issue with the release it was found in and the requirement
it violates, then fixed on a `fix/` branch with a regression test that fails on the parent commit. When
`main` is red and the fix is longer than a day, the lead may revert the offending squash commit on a
`fix/` branch, merge the revert, and keep the original branch open for the real fix. The revert is
recorded in the changelog with the commit it reverts.

## 7. What is forbidden

Pushing to `main`; merging without a requirement ID; merging with a failing check; rewriting history of
a merged branch; committing secrets, real personal data or `.env.local`; committing a database or a
build directory; deleting a test to make a run green; regenerating `SHA256SUMS.txt` to hide a modified
source file. Any of these is treated as a process defect and logged in the next increment review.
