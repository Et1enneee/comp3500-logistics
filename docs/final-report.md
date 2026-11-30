# Final report — where it lives

The submitted report is generated from source, not written twice:

| Artefact | Path |
|---|---|
| Report source (Markdown, live links) | [`docs/submission/report.md`](submission/report.md) |
| Rendered PDF (the uploaded file) | [`docs/submission/report.pdf`](submission/report.pdf) |
| PDF digest | [`docs/submission/report.pdf.sha256`](submission/report.pdf.sha256) |
| Word gate (course rule: figures and captions excluded) | `sh docs/submission/wordcount.sh` |
| Submission gate (words, links, figures, digest) | `node docs/submission/gate.mjs` |
| Presentation deck and narration | [`docs/submission/Group42-COMP3500SEF-Deck.pptx`](submission/Group42-COMP3500SEF-Deck.pptx), [`video-narration.md`](submission/video-narration.md), `python3 docs/submission/build-deck.py` |

Current state: **935 words** of body text under the course rule (1000 allowed; 995 with captions), six figures (use case, state machine, class, sequence, activity, layering), ten sections and an evidence appendix; every claim carries a path, a date or a test count, and the gate resolves all 22 repository links in the report before the PDF is rendered.

## Evidence trail

- Process: [`logistics/docs/process/`](../logistics/docs/process/) — increment register, eight review records, definition of done, change control, risk register.
- Meetings: [`docs/process/meetings/`](process/meetings/) — fourteen records with agenda, decisions and actions.
- Requirements and models: [`logistics/docs/requirements/srs.md`](../logistics/docs/requirements/srs.md), [`logistics/docs/traceability.md`](../logistics/docs/traceability.md), [`logistics/docs/design/`](../logistics/docs/design/).
- Verification: [`logistics/evidence/`](../logistics/evidence/) — test logs, browser checks, performance JSON, walkthrough.
- Validation: [`docs/user-test/`](user-test/) — protocol and 64 session rows.
- Everything in one page: [`docs/evidence-index.md`](evidence-index.md).

## History

Earlier long-form drafts of this report are kept in Git history and in `logistics/docs/reference/legacy/`. They are not statements about v0.4.2; the report above is.
