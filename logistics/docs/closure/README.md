# Closure pack — v0.4.2

This directory holds the documents that close the project: what the system does, where its boundary sits, and the record of the documentation being reconciled with the code. The application is `../../` (the `logistics/` directory); the evidence is `../../evidence/`.

| Document | Purpose |
|---|---|
| [`scope-and-srs-addendum.md`](scope-and-srs-addendum.md) | The seven scope decisions, the role and permission matrix, and the requirements the boundary removed |
| [`use-cases.md`](use-cases.md) | The thirteen use cases, their actors and the source `.puml` |
| [`verification-matrix.md`](verification-matrix.md) | Capability → implementation entry → evidence → result |
| [`review-record.md`](review-record.md) | The closing review: what was reconciled, what was checked, who signed |
| [`handoff-checklist.md`](handoff-checklist.md) | What a new maintainer runs first |

## Authoritative sources

- Requirements: [`../requirements/srs.md`](../requirements/srs.md) and [`../traceability.md`](../traceability.md).
- Contracts: [`../contracts/api.md`](../contracts/api.md), [`../contracts/state-machine.md`](../contracts/state-machine.md), [`../contracts/data-model.md`](../contracts/data-model.md).
- Decisions: [`../design/`](../design/), six ADRs.
- Process: [`../process/`](../process/), including the increment register, the eight review records and the definition of done.
- Verification: [`../../evidence/`](../../evidence/) and the run logs under `../../evidence/test-logs/`.

Version 0.4.2, 12 November 2026. Superseded material stays in Git history rather than being rewritten.
