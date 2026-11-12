# Increment 7 review — Export simplification

| Field | Value |
|---|---|
| Increment | 7 — Export simplification, 11 November 2026 |
| Record date | 2026-11-11 |
| Version reviewed | v0.4.2 |
| Chair | Tang Yi Jie — Group Leader, Scrum Master, Requirements Lead |
| Recorder | Wu Peng Bo — Documentation and external liaison |
| Gate result | **Pass** — selected-date export lands in three interactions; issue #15 closed |
| Attendees | Tang Yi Jie, Yin Pei Xu, Tang Chao, Yang Ting Zhang, Wu Peng Bo, Chung Ngon Man, Li Mu Qiu |

## Artefacts reviewed

| Artefact | Repository path |
|---|---|
| Admin page with the export control | `logistics/app/admin/page.tsx` |
| CSV route | `logistics/app/api/v1/reports/export.csv/route.ts` |
| Report aggregation and CSV formatting | `logistics/lib/reports-api.ts` |
| Range validation shared by page and route | `logistics/lib/query-params.ts` |
| Reports suite | `logistics/tests/reports.integration.ts` |
| Browser acceptance check 16 | `logistics/scripts/browser-smoke.mjs` |
| Interaction walkthrough | `logistics/evidence/walkthrough/automated-walkthrough.md` |
| Export contract row | `logistics/docs/contracts/api.md` |
| Validation record | `logistics/evidence/user-validation.md` |
| Change request | issue #15 (change request CR-07-01) |

## Check list

| Check | Result | Note |
|---|---|---|
| D1 Merge state | Pass | Merged by pull request on issue #15; green typecheck, unit, integration, integrity, lint, build and browser run |
| D2 Test evidence | Pass | `tests/reports.integration.ts` extended with the CSV-versus-filter, column, formula-injection and range cases; browser check 16 drives the direct export; no case removed |
| D3 Contract sync | Pass | `api.md` already documents `GET /api/v1/reports/export.csv?from=&to=` with the fixed column list, and the change keeps that shape; `traceability.md` NFR-04 row updated to the three-interaction measurement |
| D4 Change record | Pass | v0.4.2 changelog line records the export change, its reason and FR-06/NFR-04; patch bump per change-control §4 |
| D5 Dated evidence | Pass | `automated-walkthrough.md` row "Export selected dates without applying the filter — 3 actions — ≤3: Yes"; browser log under `evidence/test-logs/` |
| D6 Review gate | Pass | This record; F-04-03 closed by name |
| D7 Requirement ID | Pass | FR-06 for the same range on aggregates and export, NFR-04 for the interaction budget |
| D8 Demo safety | Pass | No schema, seed or manifest change; integrity checks green |

## Findings

| ID | Severity | Finding | Requirement or risk | Owner | Disposition |
|---|---|---|---|---|---|
| F-07-01 | High | Export sat behind Apply Filters: fill from, fill to, apply, then export — four interactions where NFR-04 allows three. The fix gives the export button its own `formAction` pointing at the CSV route, so the two dates travel without a filter round trip | NFR-04, FR-06 | Tang Chao | **Closed** — `app/admin/page.tsx` export button; walkthrough row records three actions (two fills, one click) |
| F-07-02 | Medium | Two range sources could disagree: the filter state produced the table, the link produced the file. The export now reads its own two dates from the form and the route re-validates them with `parseReportParams`, so an invalid or inverted range is refused rather than exported | FR-06 | Yin Pei Xu | **Closed** — `lib/reports-api.ts` + `lib/query-params.ts`; "CSV matches filter, has explicit columns and no personal data" |
| F-07-03 | Medium | An invalid date range cleared the operator's input, so correcting a typo took a full re-entry | FR-06 | Li Mu Qiu | **Closed** — the form keeps the submitted values and shows the error; browser check 3 covers the recovery path |
| F-07-04 | Low | The walkthrough listed core operations without stating how many interactions each took, so the NFR-04 claim rested on a narrative | NFR-04 | Wu Peng Bo | **Closed** — `automated-walkthrough.md` lists the eleven operations with an action count and a ≤3 column, generated from the browser script |
| F-07-05 | Low | The deck still presented the four-interaction export as the product behaviour | NFR-04, NFR-05 | Wu Peng Bo | **Closed** — deck figure reconciled against `automated-walkthrough.md`, which now carries the three-action row |

## Exit criteria met

The increment closes on a recorded browser run and a written interaction count. Check 16 in
`scripts/browser-smoke.mjs` fills both dates and exports the selection without applying the filter; the
walkthrough table generated from the same script records three actions for that operation and marks the
≤3 column Yes; the validation record for 11 November 2026 shows T6 passing for both testers on the new
path. Issue #15 is closed, the patch version v0.4.2 carries the change, and the contract row for the CSV
endpoint describes the route that ships.

## Evidence

- `logistics/evidence/walkthrough/automated-walkthrough.md` — eleven operations with action counts; the direct-export row shows 3 and ≤3: Yes.
- `logistics/scripts/browser-smoke.mjs` — check 16, "admin exports selected dates without applying the filter".
- `logistics/tests/reports.integration.ts` — range boundaries, aggregation reconciliation, CSV columns, formula-injection prefix, no personal data.
- `logistics/evidence/user-validation.md` — increment 7 rows: T6 on the three-interaction path, both testers pass.
- `logistics/CHANGELOG.md` — v0.4.2 section; `logistics/docs/contracts/api.md` export row.
- `logistics/docs/process/increments.md` — register row 7, outcome "selected-date export in three interactions".
