# Change control

> **Owner:** Wu Peng Bo (documentation) · **Reviewer:** Tang Yi Jie (lead) · **Approved:** all seven at M2, 22 Sep 2026


Change control protects two assets: the contracts frozen on 8 October 2026 and the requirement baseline
agreed on 30 September 2026. The rule is simple and it was applied eight times between October and
November 2026: change the requirement first, change the code second, record both on the day, and bump
the version according to the table in §4. A change that skips a step is reverted, not negotiated.

## 1. What counts as a change

| Kind | Example from this project | Route |
|---|---|---|
| Requirement change | A new FR or NFR, a priority change, a scope addition | Change request, baseline update |
| Contract change | Route, payload, error code, state name, transition, schema field | Change request, contract update, tests |
| Design correction | A diagram or document that misstates existing code | Documentation PR, no version bump |
| Defect repair | Repeat confirmation returned 200 and deducted twice | `fix/` branch, regression test, patch bump |
| Tooling change | CI step, dependency lock, script | `chore/` branch, no contract impact |

A correction that only makes a document agree with code that already ships is not a requirement change;
it is recorded in the increment review and in the `CHANGELOG.md` line for the version it corrects.

## 2. Change request form

Every change opens an issue labelled `change` with these nine fields. The form is the record; a verbal
agreement is not a decision.

```
CR ID:            CR-<increment>-<nn>
Date raised:      YYYY-MM-DD
Raised by:        <member> (<role>)
Requirement:      FR-xx / NFR-xx, or "new requirement (proposed ID)"
Change:           one paragraph, what changes and what it replaces
Impact — code:    files and layers touched (page, route, domain, schema)
Impact — tests:   suites and cases to add or amend; regression case named
Impact — docs:    contracts, traceability, diagrams, report sections
Cost:             member-hours, and the interaction count if NFR-04 is affected
Alternatives:     the options considered and why the chosen one wins
Decision:         approved / rejected / deferred — by whom, on what date
```

The lead approves requirement and contract changes. Contract changes that touch the state machine or the
order/shipment schema need the lead plus the module owner of the engine (Yin Pei Xu). A deferred change
keeps its CR number and appears in the next increment record as an open finding.

## 3. Freeze points and the order of work

- **30 September 2026** — requirements baseline. FR-01…FR-07 and NFR-01…NFR-05 fixed with priorities.
- **8 October 2026** — contracts frozen: `docs/contracts/api.md`, `data-model.md`, `state-machine.md`.
  From this date the state machine changes only through a CR.
- **26 October 2026 onwards** — every contract or requirement change needs a CR, an approved decision, a
  changelog line, and a test that proves the new behaviour before the old text is edited.

Order of work inside a CR: (1) CR approved; (2) requirement or contract text updated with its ID;
(3) test written that fails on the current code; (4) implementation; (5) traceability row updated;
(6) changelog line; (7) version bump if the release is cut. Steps 2–6 land in one pull request.

## 4. Version bump rule

| Change | Bump | Recorded as |
|---|---|---|
| Fix or documentation correction inside an existing contract | patch (v0.4.1 → v0.4.2) | `CHANGELOG.md` section |
| New capability, new route, new requirement, new role | minor (v0.3.1 → v0.4.0) | `CHANGELOG.md` section plus baseline file |
| Contract-breaking rewrite with data migration | minor with an explicit migration note | baseline file plus migration test |

The repository never used a major number: the version line is v0.2 → v0.3 → v0.3.1 → v0.4.0 → v0.4.1 →
v0.4.2, and each step is tied to an increment in [`increments.md`](increments.md). A patch bump without a
changelog line is a process defect; a minor bump without a new `BASELINE-v<version>.json` is the same.

Applied changes and their route, for reference:

| CR | Date | Change | Version |
|---|---|---|---|
| CR-02-01 | 2026-10-17 | Repeat confirmation must be refused; stock ledger must exist | v0.3 |
| CR-03-01 | 2026-10-28 | `to=SHIPPED` moves out of the status route into the shipment route | v0.3.1 |
| CR-04-01 | 2026-11-01 | Driver role and address column added to the schema | v0.4.0 |
| CR-07-01 | 2026-11-11 | Export no longer requires applying the filter first (issue #15) | v0.4.2 |
| CR-08-01 | 2026-11-12 | Two regression tests for the CI-run gap; no behaviour change | v0.4.2 |

## 5. Baseline rule

A baseline is a claim that a set of files is the agreed release. It is made of four artefacts produced
together: the annotated tag on the increment's commit, `SHA256SUMS.txt` in the application root (208 entries at v0.4.2),
`BASELINE-v<version>.json`, and the increment record that names the version. Verification of a baseline
is mechanical: `sha256sum -c SHA256SUMS.txt` in CI, plus `npm run test:integrity` for the packaged
manifest and the reset guard.

A baseline is immutable. If a released baseline is wrong, the fix is a new patch version with its own
tag and a note in the changelog that names the baseline it supersedes. `BASELINE.json` stays as the v0.2
source of record; later baselines are additive.

## 6. Change log discipline

`CHANGELOG.md` is written during the change, never afterwards. Each section opens with the version, a
one-line heading, and a bullet list of what changed, what stayed the same, and what was deliberately not
touched. The entry names the requirement ID and the increment. A section that cannot name the increment
is not ready to merge.

## 7. Out-of-scope register

A rejected or deferred request is recorded, not deleted: multiple warehouses, payments and refunds,
public self-registration, password recovery, OAuth and MFA, real carrier or GPS integration, and hosted
deployment. Each is a scope decision with a date, recorded in [`../requirements/srs.md`](../requirements/srs.md)
and in the risk register as RK-09 and RK-10. A member who wants one of them back opens a new CR; the old
decision is not quietly reversed.
