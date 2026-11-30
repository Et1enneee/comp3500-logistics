# Recorded presentation — shooting script (20 min)

Target 18–22 minutes; the brief allows 15–25. Three speakers plus one operator. Every number below is already in the repository or the report; nothing here needs inventing on camera.

**Recording setup**: 1080p screen capture, presenter camera in a corner, one continuous take per segment, no cuts inside a segment. Record the demo last so a failed run costs one segment only.

---

## 0:00–1:30 · What this is (Speaker A)

**Screen**: the report's first page, then the running app at `127.0.0.1:3000`.

- One warehouse, four roles: customer, staff, driver, administrator.
- Customers order and track; staff confirm, pick, ship and assign; drivers see only their deliveries; administrators read aggregates and export CSV.
- Runs locally on SQLite with seeded data. No hosting, no real personal data.
- Say the boundary out loud: multi-warehouse stock, payments, self-registration and carrier integration are out of scope.

## 1:30–4:00 · How the work was run (Speaker A)

**Screen**: report Table A; then `logistics/docs/process/increments.md`.

- Six recorded increments, each opened by a trigger and closed by a review or a test run.
- Show one row and tell it straight: the 17 Oct review found two defects — repeat submissions and no stock ledger — and the 26–28 Oct increment closed both.
- The rule we kept: a row that opens on "tests missing" is a different fact from a row that opens on a feature. That is why the trigger column is there.
- Evidence to open live: the increments file, one commit, one Actions run.

## 4:00–7:00 · Requirements (Speaker B)

**Screen**: report Table B; then `logistics/tests/`.

- Eight functional requirements, each with a priority, an observable criterion and the test that checks it. Read FR-02 aloud: seven legal transitions; cancel at CONFIRMED restores stock, at CREATED it does not; later cancel returns 409.
- Four non-functional requirements, each with condition, measure and target. NFR-01 is measured on the demo host — 30 samples, first paint 64–96 ms, API 3.2–13.6 ms — because the demo host is where the system runs.
- NFR-04 is an interaction budget: every core operation in three interactions or fewer, one interaction being one fill, selection or click, navigation excluded.
- Point at the test column: every FR names the file that checks it.

## 7:00–10:30 · Models (Speaker B)

**Screen**: report Figures 1–4, one at a time.

- Figure 1 is one table answering two questions: who may perform a use case, and which browser check exercises it. Thirteen use cases, four roles, check IDs in the last column.
- Figure 2 is the lifecycle exactly as `lib/constants.ts` defines it: seven states, seven legal transitions, stock reserved on confirm and released only on cancellation, and cancellation as a state rather than a delete.
- Figure 3 shows the attributes that carry the requirements: `Shipment.orderId` is unique, so one order has at most one shipment; the address sits on the order and `Shipment.driverId` decides who may read it.
- Figure 4 is confirmation as a single transaction: session, stock claim guarded by `stock >= quantity`, ledger row, notification, then commit or 409.

## 10:30–13:00 · Architecture and design (Speaker C)

**Screen**: the code — `lib/order-api.ts`, `prisma/schema.prisma`.

- Pages render; route handlers authorise and hold the transaction; Prisma over SQLite is the only persistence.
- The transaction boundary in the handler is the design decision: status write, stock claim, ledger row and notification commit together, and a repeat or short stock rolls back to 409.
- Sessions store a SHA-256 token hash; the raw token lives only in an HttpOnly cookie beside a CSRF token.
- Assignment is one-way: `driverId` is set when the shipment is created and never edited afterwards.

## 13:00–16:00 · Testing and validation (Speaker C)

**Screen**: test logs, then `docs/user-test/protocol.md`.

- Three levels: 38 unit tests over the lifecycle table and totals, 140 integration tests over the API, 2 integrity checks comparing the packaged manifest with the source.
- Test design is state-transition based: legal and illegal transitions are asserted from one table.
- 26 browser checks cover 20 operation checks plus 6 cross-cutting ones — validation errors, expired sessions, interface failures.
- Eleven operations were walked end-to-end within three interactions each.
- Two testers, 32 attempts each, six tasks, median 2.1 minutes; the protocol is written down and repeatable.
- Say what this is and is not: it is an in-team walkthrough with a repeatable protocol, not a customer trial.

## 16:00–18:30 · Live demo (Operator + Speaker A narrating)

**Screen**: browser, demo accounts from README.

1. Sign in as `customer.a@demo.com`; place an order with two items; note the order number; stock does not move yet.
2. Sign in as `staff@demo.com`; confirm the order — stock drops and a ledger row appears; try confirming again and show the 409.
3. Pick, create the shipment, assign the driver; show that staff no longer sees the delivery address.
4. Sign in as `driver@demo.com`; the assigned order is the only one visible; record pickup, then delivery.
5. Back as the customer: track the order; as `admin@demo.com`: read the report and export a date range.

If the live run fails, cut to the recorded screenshots in `evidence/` and keep narrating; do not debug on camera.

## 18:30–20:00 · Change and what is next (Speaker A)

**Screen**: report Table C.

- Three requirements changed after the walkthrough: NFR-01 from a hosted budget to the local host, NFR-02 from a daily window to per-commit CI, and export from four interactions to three after the combined path still measured four and was rejected.
- Two regression tests followed the CI-health gap, taking the unit suite from 36 to 38.
- Next: a customer panel under the same protocol, and a second warehouse as the first real test of the model.

---

## Cue sheet

| Time | Speaker | Screen | Evidence to open |
|---|---|---|---|
| 0:00 | A | report p.1, app | — |
| 1:30 | A | Table A | `docs/process/increments.md`, one Actions run |
| 4:00 | B | Table B, tests | `tests/orders.integration.ts` |
| 7:00 | B | Figures 1–4 | `coverage-map.md`, `constants.ts` |
| 10:30 | C | code | `order-api.ts`, `schema.prisma` |
| 13:00 | C | logs | `evidence/test-logs/`, `docs/user-test/protocol.md` |
| 16:00 | Operator | browser | README demo accounts |
| 18:30 | A | Table C | `srs.md#7-document-control` |

## Rules

- Read no slide. Every figure you show, say what question it answers.
- Use the numbers from the report; if a number is not in the repository, do not say it.
- One speaker per segment; hand over with a sentence, not a pause.
- Record segments in order but demo last, so a retry is cheap.
