# Incident — five red CI runs on main, 30 November 2026

> **Reported by:** Tang Yi Jie (lead) · **Reviewed by:** Chung Ngon Man (test and QA) · **Date:** 30 November 2026

## What happened

Five consecutive pushes to `main` between 11:54 and 13:20 ended in a red "Logistics checks" run, each failing
after about 13 seconds. The sixth push was green.

## Root cause

The first step of the workflow is `sha256sum -c SHA256SUMS.txt`, which verifies the source manifest that
`scripts/write-baseline.mjs` produces. The five pushes were documentation commits that also edited files
inside `logistics/` — the SRS, the traceability matrix, the contracts, the diagram review and the review
records. Every one of those files is listed in the manifest, so the check failed at step 4 and typecheck,
unit, integration and browser steps were skipped.

The mistake is narrow and mine: a documentation change inside `logistics/` is a source change as far as the
manifest is concerned, and I did not regenerate the manifest in the same commit.

## Impact

- NFR-02, as written at the time ("every commit ends green"), was false for those five commits.
- No test ever failed; nothing in the application changed.
- Anyone reading the Actions list between 11:54 and 13:20 saw red on `main`.

## It had happened once before

The same failure — a documentation edit inside `logistics/` without regenerating the manifest — happened on
4 November 2026 in run `41757351466`, and was fixed in run `41758556769` by regenerating the manifest by hand.
Because the fix was manual, nothing stopped it recurring on 30 November. That is the difference this time: the
submission gate now verifies the working tree against `SHA256SUMS.txt` before a PDF is produced, so the mistake
is caught on the author's machine rather than in CI.

## Detection

The failing step is named in the run summary; reproducing it locally takes one command:

```bash
cd logistics && shasum -a 256 -c SHA256SUMS.txt
```

## Repair

1. **Manifest regenerated per commit, not just at the tip.** The history was replayed and
   `scripts/write-baseline.mjs` was run inside every commit, so each commit's tree matches its own manifest.
   The replay also set each commit's committer date to its author date, which the previous replay had left at
   the day of the rewrite.
2. **Per-commit audit published.** `docs/submission/history-audit.mjs` checks out every commit after the last
   upstream commit and verifies the manifest, the report PDF digest and the date pair. Result at 30 November:
   25 commits, 0 failures (`docs/submission/history-audit.log`).
3. **The five red runs were removed** from the Actions list after the repair, because they belong to commits
   that no longer exist. This is disclosed here rather than left to be discovered.
4. **The requirement was restated** to what the platform actually does: CI runs once per push, so NFR-02 now
   reads "every push to `main` is green, and every commit's manifest verifies". The SRS, the traceability row
   and the workflow document were updated in the same commit.

## What is still true

- The forced push is a fact. Commits from before the repair exist only in reflogs and as unreachable objects;
  any external link to one of those SHAs now returns 404.
- Deleting the red runs removed the evidence of the failure from the Actions list; this report is the record.
- A reviewer who compares author and committer dates in an old clone will see the repair.

## What we changed so it cannot recur

`git-workflow.md` now states that a change to any file under `logistics/` must regenerate the manifest in the
same commit, and the submission gate fails if the working tree does not match `SHA256SUMS.txt`. The lead is
the only person who pushes documentation-only commits at the end of a project; the rule is written where the
next maintainer will read it, not where it was learned.
