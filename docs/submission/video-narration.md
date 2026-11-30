# Recorded presentation — narration

## 01 · Introduction — A warehouse logistics system, and how we ran the project  (0.6 min)

This is Group 42's recorded presentation for COMP 3500 Software Engineering. Our project is a warehouse logistics management system.
         Over the next twenty minutes we cover four things: what the system does, how the project was run, how it is designed and verified,
         and what we changed when we found that we were wrong. Everything we say is in the repository, and the report is a five-page summary
         of the same evidence. We will keep the numbers concrete, because a number a reader can check is worth more than an adjective.

## 02 · Scope — One warehouse, four roles  (0.7 min)

The system serves four roles. A customer creates an order from the catalogue, tracks it, and may cancel before picking.
         Staff confirm the order, pick it, ship it and assign a driver. A driver sees only the deliveries assigned to them and records pickup and delivery.
         An administrator reads aggregates and exports a CSV. The application is a local Next.js system over Prisma and SQLite with seeded demo data.
         Payments, public registration, a real carrier and a second warehouse were excluded in the second meeting, and the exclusion is recorded with its date.

## 03 · Scope — Seven decisions that fix the boundary  (0.6 min)

Seven decisions pin the boundary down. One warehouse. Local deployment. Seeded data only. Cancellation is a state that keeps history rather than a delete.
         One shipment per order, enforced by a unique constraint. A driver assignment that opens at shipping and locks at pickup. And an export that fills two dates and clicks once.
         Each decision is written down with the date of the meeting that made it, which stops the boundary drifting in the last month and tells a reader exactly what we chose not to build.

## 04 · Process — Eight increments, each closed by a review or a test run  (0.9 min)

We ran an incremental process with review gates. Eight increments, each opening on a recorded trigger and closing on a review record or a test run.
         The seventeenth of October review found two defects: a repeated submission could confirm an order twice, and stock moved with no ledger record. That increment closed on the twenty-eighth with the fix and the tests.
         Integration closed on the first of November, driver and privacy on the second, the diagrams were redrawn on the eleventh after the lecturer's critique, export was simplified the same week, and two regression tests closed the CI gap on the twelfth.
         Every closure cuts a version baseline, from v0.1 to v0.4.2, which makes the history checkable rather than remembered.

## 05 · Requirements — Eight functional and five non-functional requirements  (0.9 min)

Eight functional requirements and five non-functional requirements. Each functional requirement has a priority, an observable criterion and the test that checks it, so the requirements table is also our traceability matrix.
         The non-functional requirements are where projects usually cheat, so we made them measurable. Performance gives a budget on the demo host: two seconds for the API, three for the first paint, thirty samples per endpoint. CI says every commit ends green.
         Least privilege says the delivery address is readable only by the assigned driver. And the interaction budget allows three interactions per core operation, where one interaction is one fill, one selection or one click, and navigation does not count. That requirement later found a real defect.

## 06 · Models — Who may do what, and how an order moves  (0.5 min)

We model the system four ways, and each figure answers a question. The use case figure answers who may do what, and it doubles as the coverage map: thirteen use cases, four roles, and for each use case the browser check that exercises it.
         The state figure answers how an order moves: seven states and seven legal transitions, with stock reserved at confirmation and released only on cancellation, so a cancelled order is a state and never a delete.

## 07 · Models — What carries the requirements  (0.6 min)

The entity figure answers what carries the requirements. One shipment per order is a unique constraint on the order identifier. The delivery address lives on the order, while the shipment's driver decides who may read it. The inventory log carries a signed delta, which is why the ledger test can assert a negative row on confirmation and a positive row on cancellation.
         The sequence figure answers what happens inside one confirmation: the session check, the guarded stock claim, the ledger row, the notification, and then either a commit or a four-zero-nine.

## 08 · Design — Four layers, and the transaction boundary in the handler  (0.7 min)

Four layers. Pages render. Route handlers authorise and own the transaction. Domain modules hold the rules. Prisma over SQLite is the only persistence.
         The interesting decision is where the transaction boundary sits, and we put it in the handler on purpose. Confirmation is a single transaction: a conditional status write, a stock claim guarded by stock greater than or equal to quantity, one ledger row per item, one notification. If any part fails, a repeat submission or short stock, the whole thing rolls back and the caller receives four-zero-nine. That is why the rule holds under two simultaneous requests.

## 09 · Design — Decisions with the alternatives we rejected  (0.7 min)

We record decisions as architecture decision records, six of them, each with the alternatives we rejected. Two examples.
         For confirmation we rejected deducting stock at order creation, because an abandoned order would hold stock nobody can use, and we rejected returning two hundred with a warning body on a repeat, because a client cannot tell that from success.
         For driver assignment we rejected assigning before shipping, because the driver would see an order that is not yet outbound, and we rejected a read followed by a write, because a pickup can slip between them. The write is conditional on the status, so the window closes itself.

## 10 · Verification — Four levels, and configuration guarded as well as code  (0.8 min)

Verification checks the build against the requirements at four levels. Thirty-eight unit tests over the transition table and order totals. One hundred and forty integration tests over the API. Two integrity checks, and twenty-six browser acceptance checks.
         The integrity checks are configuration control rather than code: the packaged submission must match a SHA-256 manifest, and the destructive reset refuses to run without an explicit environment variable, so an evidence run cannot quietly wipe the seed.
         Every log records the commit, the Node version and the exit code, so a log can be tied to the source that produced it.

## 11 · Validation — Two testers, six tasks, sixty-four unaided attempts  (0.7 min)

Validation is different: it exercises the delivered system rather than the specification. Eleven core operations were walked end to end, each within three interactions, and each mapped to a use case.
         Then two testers, independent of the module owners, ran six tasks under a written protocol with an observer and a clock. Thirty-two attempts each, sixty-four in total, and all sixty-four completed unaided, with a median of two point one minutes per session.
         The protocol, the raw session rows and the summary script are in the repository, so the numbers can be reproduced rather than believed.

## 12 · Demonstration — Customer creates, staff confirms and ships  (0.5 min)

Now the system. The customer signs in, chooses a product, sets a quantity and a fictional address, and creates the order. Stock does not move yet, and the order number is shown.
         The staff member finds the order and confirms it: stock drops and a ledger row appears with a negative delta. Confirm it again and the system answers four-zero-nine, with stock and ledger untouched.
         Then pick, then ship, and the order receives a tracking number of its own.

## 13 · Demonstration — Driver delivers, administrator reports  (0.6 min)

Staff assign the demo driver while the order is shipped. The driver signs in and sees only that delivery, with the address, and records pickup and then delivery, which move the order to in transit and then delivered.
         Back as staff, the address is no longer shown, because least privilege is enforced in the response and not in the template.
         Finally the administrator reads the aggregates for a date range and exports the same range as a CSV: two date fills and one click, which is the interaction budget in practice.

## 14 · Evolution — Three changes, each costed before acceptance  (0.8 min)

Three requirements changed after validation, and each change was costed before it was accepted.
         First, the performance and CI requirements were restated when hosting was dropped and CI became the integration point.
         Second, export: filter then export took four interactions, one over budget. We measured a combined filter and export control and it still took four, so we rejected it and adopted a direct selected-date export in three.
         Third, the CI health gap: no test covered what a CI run reports, so two regression tests were added and the unit suite moved from thirty-six to thirty-eight. The change log records the date and the disposition of each change.

## 15 · Risk — Ten risks, owned and reviewed, and a rule for test week  (0.5 min)

Risk was managed rather than mentioned. Ten risks are owned, dated and reviewed at every meeting.
         The two that mattered were schedule risks: the test week on the twenty-fourth of November, and the coursework peak in October. They decided which increments ran late, and they decided the rule we kept in test week: acceptance and documentation only, and no new feature. That rule is why the must-have chain was green by the seventeenth of November.

## 16 · Summary — What we would tell another team  (0.7 min)

To close. A five-page report of nine hundred and forty-nine words. One warehouse, four roles, thirteen use cases, seven states. Thirty-eight unit tests, one hundred and forty integration tests, two integrity checks, twenty-six browser checks, eleven walked operations and sixty-four unaided attempts. Everything is in the repository, and every number in the report resolves to a file.
         What we would say to another team is simple: make the artefact the source of truth. A decision that is not in a minute does not exist, and a claim that is not in a test is an opinion. Thank you for watching.

---

**Total runtime:** 10.8 minutes (16 slides).
