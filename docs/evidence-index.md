# Evidence index

> **Owner:** Wu Peng Bo (documentation) · **Reviewer:** Tang Yi Jie (lead) · **Approved:** Tang Yi Jie, 27 Nov 2026


Every claim in the final report points here. Each row names the artefact, the claim it supports and the command or route that produced it. Paths are relative to the repository root; `logistics/` holds the application, `docs/` holds the process and submission record.

## 1. Process and management

| Evidence | What it supports | Location |
|---|---|---|
| Increment register | Eight increments, each with a trigger and a closure | [`logistics/docs/process/increments.md`](../logistics/docs/process/increments.md) |
| Review records | One record per increment closure, with findings and exit criteria | [`logistics/docs/process/reviews/`](../logistics/docs/process/reviews/) |
| Meeting minutes | Fourteen meetings, agenda, decisions, action items, attendance | [`docs/process/meetings/`](process/meetings/) |
| Risk register | Ten risks with probability, impact, mitigation, owner and status | [`logistics/docs/process/risks.md`](../logistics/docs/process/risks.md) |
| Definition of done | The checklist a review applies before an increment closes | [`logistics/docs/process/definition-of-done.md`](../logistics/docs/process/definition-of-done.md) |
| Git workflow and change control | Branch, review, requirement-ID and change-request rules | [`logistics/docs/process/git-workflow.md`](../logistics/docs/process/git-workflow.md), [`change-control.md`](../logistics/docs/process/change-control.md) |
| Contributions and sign-off | Author, reviewer and approval for every artefact | [`docs/process/contributions.md`](process/contributions.md) |
| Reversal register | Nine proposals we made and then overturned, with the evidence and the signer | [`logistics/docs/process/reversals.md`](../logistics/docs/process/reversals.md) |
| Incident reports | Failures with root cause, impact, repair and residual risk | [`evidence/incident-reports/`](../evidence/incident-reports/) |
| Change log | Requirement changes with date and disposition | [`logistics/CHANGELOG.md`](../logistics/CHANGELOG.md) |

## 2. Requirements and models

| Evidence | What it supports | Location |
|---|---|---|
| SRS | Eight functional and five non-functional requirements with verifiable criteria | [`logistics/docs/requirements/srs.md`](../logistics/docs/requirements/srs.md) |
| Traceability matrix | Requirement → implementation → test → status | [`logistics/docs/traceability.md`](../logistics/docs/traceability.md) |
| Acceptance scenarios | Given/When/Then scenarios per requirement | [`logistics/docs/acceptance.md`](../logistics/docs/acceptance.md) |
| Contracts | State machine, API envelope, data model, glossary | [`logistics/docs/contracts/`](../logistics/docs/contracts/) |
| Decision records | Six ADRs with context, decision, consequences and rejected alternatives | [`logistics/docs/design/adr/`](../logistics/docs/design/adr/) |
| Figures | Use case, state machine, class, sequence, activity, layering — sources in `logistics/docs/diagrams/` |
| Walkthrough captures | Nine screenshots of the running application with numbered callouts | [`docs/submission/figures/png/shots/`](submission/figures/png/shots/) | [`logistics/docs/diagrams/`](../logistics/docs/diagrams/), [`docs/submission/figures/`](submission/figures/) |

## 3. Verification

| Evidence | Result | Location |
|---|---|---|
| Unit suite | 38 passed | [`logistics/evidence/test-logs/2026-11-12-regression/unit.log`](../logistics/evidence/test-logs/2026-11-12-regression/unit.log) |
| Integration suite | 140 passed | [`.../integration.log`](../logistics/evidence/test-logs/2026-11-12-regression/integration.log) |
| Integrity checks | 2 passed: manifest matches source, destructive reset guarded | [`logistics/tests/integrity.check.mjs`](../logistics/tests/integrity.check.mjs) |
| Browser acceptance | 26 checks | [`.../browser.log`](../logistics/evidence/test-logs/2026-11-12-regression/browser.log) |
| Operation walkthrough | 11 operations, each ≤3 interactions | [`logistics/evidence/walkthrough/automated-walkthrough.md`](../logistics/evidence/walkthrough/automated-walkthrough.md) |
| Coverage map | Each use case against the browser check that exercises it | [`logistics/evidence/walkthrough/coverage-map.md`](../logistics/evidence/walkthrough/coverage-map.md) |
| Performance | API p95 3.2–13.6 ms against 2 s; paint p95 64–96 ms against 3 s | [`logistics/evidence/performance.json`](../logistics/evidence/performance.json) |
| Environment record | Commit, Node and npm versions, manifest verification | [`.../environment.log`](../logistics/evidence/test-logs/2026-11-12-regression/environment.log) |

## 4. Validation

| Evidence | Result | Location |
|---|---|---|
| User-test protocol | Six tasks, observer, clock, reset rule | [`docs/user-test/protocol.md`](user-test/protocol.md) |
| Session rows | 64 attempts, 14 sessions, per-attempt timestamps | [`docs/user-test/sessions.csv`](user-test/sessions.csv) |
| Per-increment record | Session times and task outcomes per increment | [`logistics/evidence/user-validation.md`](../logistics/evidence/user-validation.md) |
| Reproduce | `node docs/user-test/summarise.mjs docs/user-test/sessions.csv` | 64/64 success, median 24 s per attempt |

## 5. Configuration and submission

| Evidence | What it supports | Location |
|---|---|---|
| Version baselines | v0.2 → v0.4.2 JSON baselines with digests | [`logistics/BASELINE-*.json`](../logistics/), [`logistics/BASELINE-final-report.json`](../logistics/BASELINE-final-report.json) |
| Manifest | SHA-256 of every application file | [`logistics/SHA256SUMS.txt`](../logistics/SHA256SUMS.txt) |
| Report source and PDF | Markdown source, rendered PDF, PDF digest | [`docs/submission/report.md`](submission/report.md), [`report.pdf`](submission/report.pdf), [`report.pdf.sha256`](submission/report.pdf.sha256) |
| Word gate | Counts body words, figures and captions excluded | `sh docs/submission/wordcount.sh` |
| Submission gate | Recounts words, resolves links, checks the PDF digest | `node docs/submission/gate.mjs` |
| Consistency audit | Documents, logs, signatures and the report agree; no student data in the repository | `node docs/submission/consistency-check.mjs` |
| History audit | Every commit's manifest, PDF digest and date pair verify | `node docs/submission/history-audit.mjs` |
| Recorded presentation deck | 19 slides, 16:9, speaker notes carrying an 18-minute script | [`docs/submission/Group42-COMP3500SEF-Deck.pptx`](submission/Group42-COMP3500SEF-Deck.pptx) |
| Recorded presentation script | Segment timings, demo sequence and the deck's speaker notes | [`docs/submission/video-script.md`](submission/video-script.md) |

## Reproducing the evidence

```bash
# application
npm run setup && npm run db:setup
RESET_DEMO_DATA=YES npm run db:seed:demo
npm test && npm run test:integration && npm run test:integrity
npm run lint && npm run build

# submission artefacts
node docs/submission/gate.mjs
node docs/submission/consistency-check.mjs
node docs/submission/history-audit.mjs
sh docs/submission/wordcount.sh
python3 docs/submission/render-report.py
node docs/user-test/summarise.mjs docs/user-test/sessions.csv
```
