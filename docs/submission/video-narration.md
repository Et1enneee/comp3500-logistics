# Recorded presentation — narration

## 01 · Introduction — A warehouse logistics system, and how we ran the project  (0.7 min)

This is Group 42's recorded presentation for COMP 3500 Software Engineering. Our project is a warehouse logistics management system, and the speakers are Tang Yi Jie, Chung Ngon Man and Yang Ting Zhang.
         Over the next twenty minutes we cover four things: what the system does, how the project was run, how it is designed and verified, and what we changed when we found that we were wrong.
         Everything we say is in the repository, and the report is a six-page summary of the same evidence. We will keep the numbers concrete, because a number a reader can check is worth more than an adjective.

## 02 · Scope — One warehouse, four roles  (0.7 min)

The system serves four roles. A customer creates an order from the catalogue, tracks it, and may cancel before picking. Staff confirm the order, pick it, ship it and assign a driver. A driver sees only the deliveries assigned to them and records pickup and delivery. An administrator reads aggregates and exports a CSV.
         The application is a local Next.js system over Prisma and SQLite with seeded demo data. Payments, public registration, a real carrier and a second warehouse were excluded in the second meeting, and the exclusion is recorded with its date, so the boundary is a decision rather than an omission.

## 03 · Scope — Seven decisions that fix the boundary  (0.7 min)

Seven decisions pin the boundary down. One warehouse. Local deployment. Seeded data only. Cancellation is a state that keeps history rather than a delete. One shipment per order, enforced by a unique constraint. A driver assignment that opens at shipping and locks at pickup. And an export that fills two dates and clicks once.
         Each decision is written down with the date of the meeting that made it. That does two things: it stops the boundary drifting during the last month, and it tells a reader exactly what we chose not to build, which is the part most reports leave out.

## 04 · Process — How the work was actually run  (0.7 min)

Before the increments, the mechanics. We met weekly, and every meeting left minutes with an agenda, the decisions taken and an action list with owners and dates. Fourteen meetings in total, from the eighteenth of September to the thirtieth of November.
         Work moved as cards on a pull request: one card, one requirement identifier, one review by the module owner and one by the lead, and CI green before merge. An increment could only close by passing the definition of done, which is eight checks including the evidence path for that increment. That is how a decision becomes something a stranger can audit.

## 05 · Process — Eight increments, each closed by a review or a test run  (0.9 min)

We ran an incremental process with review gates. Eight increments, each opening on a recorded trigger and closing on a review record or a test run.
         The seventeenth of October review found two defects: a repeated submission could confirm an order twice, and stock moved with no ledger record. That increment closed on the twenty-eighth with the fix and the tests. Integration closed on the first of November, driver and privacy on the second, the diagrams were redrawn on the eleventh after the lecturer's critique, export was simplified the same week, and two regression tests closed the CI gap on the twelfth.
         Every closure cuts a version baseline, from v0.1 to v0.4.2, which makes the history checkable rather than remembered.

## 06 · Requirements — Eight functional and five non-functional requirements  (0.9 min)

Eight functional requirements and five non-functional requirements. Each functional requirement has a priority, an observable criterion and the test that checks it, so the requirements table is also our traceability matrix.
         The non-functional requirements are where projects usually cheat, so we made them measurable. Performance gives a budget on the demo host: two seconds for the API, three for the first paint, thirty samples per endpoint. CI is green at every push to main, and every commit's manifest verifies. Least privilege says the delivery address is readable only by the assigned driver. And the interaction budget allows three interactions per core operation, where one interaction is one fill, one selection or one click, and navigation does not count.

## 07 · Requirements — Four activities, not one document  (0.8 min)

Requirements work is not one document; it is four activities that we ran separately and on purpose.
         Elicitation used the two testers as proxy users: each role journey was written by a pair, one person who would build it and one who would test it. Specification turned each journey into a criterion a test could fail, which is why the word usable was replaced by a number.
         Validation was the seventeenth of October review, where the plan was read against the requirement table and two defects came out of it. Management ran through the change log: every change carries a date, an estimated cost and a disposition, whether accepted or rejected. That last activity is what makes the report's evolution section evidence rather than narrative.

## 08 · Models — Who may do what  (0.7 min)

We model the system four ways, and each figure answers a question. The first is the use-case figure, and it answers who may do what.
         It is one table: thirteen use cases down the page, four roles across, and a filled dot where a role may start the use case. The fifth column carries the browser check that exercises it, which turns the figure into the coverage map we use in validation. After the lecturer's critique we rebuilt it this way, because a diagram that names actors but not permissions hands the real question back to the reader.
         Thirteen use cases, four roles, and every one of them reachable from a check that runs.

## 09 · Models — How an order moves  (0.8 min)

The second figure is the lifecycle. Seven states, seven legal transitions, and the stock effect named on every edge: stock is reserved at confirmation, released only on a cancellation from confirmed, and never deducted a second time at shipping.
         Cancellation is a state rather than a delete, so the history a customer saw stays true. The figure is generated from the same table the code reads, `lib/constants.ts`, so a legal edge cannot exist in the diagram and not in the implementation, and the unit tests assert the table itself.
         The historical source had omitted in-transit and had drawn a rejected request as a loop; the redraw fixed both, and the review record names the change.

## 10 · Models — What the data and the transaction must hold  (0.8 min)

The third figure is the entity model, and it answers what carries the requirements. One shipment per order is a unique constraint on the order identifier. The delivery address lives on the order, while the shipment's driver decides who may read it. The inventory log carries a signed delta, which is why the ledger test can assert a negative row on confirmation and a positive row on cancellation.
         The fourth figure is the confirmation sequence, and it answers what happens inside one request: the session check, the guarded stock claim, one ledger row per item, the notification, and then either a commit or a four-zero-nine. Between them, these four figures cover permission, behaviour, data and interaction.

## 11 · Design — Four layers, and the transaction boundary in the handler  (0.8 min)

Four layers. Pages render. Route handlers authorise and own the transaction. Domain modules hold the rules. Prisma over SQLite is the only persistence.
         The interesting decision is where the transaction boundary sits, and we put it in the handler on purpose. Confirmation is a single transaction: a conditional status write, a stock claim guarded by stock greater than or equal to quantity, one ledger row per item, one notification. If any part fails, a repeat submission or short stock, the whole thing rolls back and the caller receives four-zero-nine.
         That placement is what makes the same rule hold under two simultaneous requests, and it is why the integration suite can test the failure rather than the intention.

## 12 · Design — Sessions, roles and least privilege  (1.0 min)

Authentication is small but real, and it is the design decision recorded as ADR-005. Passwords are hashed with scrypt and a per-user salt. A session token is stored as a SHA-256 hash, and the raw token lives only in an HttpOnly, SameSite cookie beside a CSRF token; a write without the token is rejected before it reaches a handler.
         Every route names the roles that may call it, and the three failures are kept distinct on purpose: no session is a four-zero-one, a wrong role is a four-zero-three, and an object the caller may not see is a four-zero-four rather than a four-zero-three, because telling a customer that someone else's order exists is itself a disclosure.
         Least privilege then goes one step further: staff responses omit the customer's identity and the delivery address, and only the assigned driver's response carries the address.

## 13 · Design — Decisions with the alternatives we rejected  (0.7 min)

We record decisions as architecture decision records, six of them, each with the alternatives we rejected.
         For confirmation we rejected deducting stock at order creation, because an abandoned order would hold stock nobody can use, and we rejected returning two hundred with a warning body on a repeat, because a client cannot tell that from success.
         For driver assignment we rejected assigning before shipping, because the driver would see an order that is not yet outbound, and we rejected a read followed by a write, because a pickup can slip between them. The write is conditional on the status, so the window closes itself.

## 14 · Verification — How the tests are designed  (1.0 min)

The test design is not "one test per screen". The integration suites are state-transition tests: one table declares the seven legal edges, the tests assert each of them and assert that an illegal edge is refused with four-zero-nine and no side effect.
         Around that we use boundary values and equivalence classes. The stock threshold is tested at four, at five and at six, because the alert appears strictly below the threshold. Roles are tested as equivalence classes: a customer, a staff member, a driver, an administrator and no session, against every route that matters.
         Negative cases carry as much weight as positive ones: four-zero-one, four-zero-three, four-zero-four, four-zero-nine and four-zero-zero are each asserted, because a system that fails quietly is worse than one that fails loudly.

## 15 · Verification — Four levels, and configuration guarded as well as code  (0.8 min)

Verification checks the build against the requirements at four levels. Thirty-eight unit tests over the transition table and order totals. One hundred and forty integration tests over the API. Two integrity checks, and twenty-six browser acceptance checks.
         The integrity checks are configuration control rather than code: the packaged submission must match a SHA-256 manifest, and the destructive reset refuses to run without an explicit environment variable, so an evidence run cannot quietly wipe the seed.
         Every log records the commit, the Node version and the exit code, so a log can be tied to the source that produced it rather than floating free.

## 16 · Validation — Two testers, six tasks, sixty-four unaided attempts  (0.8 min)

Validation is different: it exercises the delivered system rather than the specification.
         First, eleven core operations were walked end to end, each within three interactions, and each mapped to a use case. That is how we know the interaction budget is a property of the interface and not a claim in a document.
         Then two testers, independent of the module owners, ran six tasks under a written protocol with an observer and a clock. Thirty-two attempts each, sixty-four in total, and all sixty-four completed unaided, with a median of two point one minutes per session. The protocol, the raw session rows and the summary script are in the repository, so the numbers can be reproduced rather than believed.

## 17 · Validation — The interaction budget, measured  (0.8 min)

The interaction budget needs a definition before it can be measured, so we wrote one: an interaction is one fill, one selection or one click, and navigation, page loads and waits are excluded. Without that sentence the budget would be an argument.
         With it, the numbers are small and checkable. Creating an order is three interactions. Confirming is two. Picking is one, shipping is two, assigning a driver is two. The date-filtered report is two, and the selected-date export is three: two date fills and one click.
         The old filter-then-export path measured four, and a combined control still measured four, so it was rejected rather than kept for its look.

## 18 · Demonstration — Customer creates, staff confirms and ships  (0.6 min)

Now the system. The customer signs in, chooses a product, sets a quantity and a fictional address, and creates the order. Stock does not move yet, and the order number is shown.
         The staff member finds the order and confirms it: stock drops and a ledger row appears with a negative delta. Confirm it again and the system answers four-zero-nine, with stock and ledger untouched.
         Then pick, then ship, and the order receives a tracking number of its own. Stock is not deducted a second time, which is the rule the state figure names on the edge.

## 19 · Demonstration — Driver delivers, administrator reports  (0.7 min)

Staff assign the demo driver while the order is shipped. The driver signs in and sees only that delivery, with the address, and records pickup and then delivery, which move the order to in transit and then delivered.
         Back as staff, the address is no longer shown, because least privilege is enforced in the response and not in the template. An unassigned driver gets a four-zero-four rather than a four-zero-three.
         Finally the administrator reads the aggregates for a date range and exports the same range as a CSV: two date fills and one click, which is the interaction budget in practice.

## 20 · Evolution — Three changes, each costed before acceptance  (0.8 min)

Three requirements changed after validation, and each change was costed before it was accepted.
         First, the performance and CI requirements were restated when hosting was dropped and CI became the integration point.
         Second, export: filter then export took four interactions, one over budget. We measured a combined filter and export control and it still took four, so we rejected it and adopted a direct selected-date export in three.
         Third, the CI health gap: no test covered what a CI run reports, so two regression tests were added and the unit suite moved from thirty-six to thirty-eight. The change log records the date and the disposition of each change.

## 21 · Evolution — One change, in detail: issue fifteen  (0.8 min)

It is worth showing one change end to end, because it is the smallest honest example of engineering we have.
         The report on the eleventh of November said the export took four interactions. The first proposal was a single control that filters and exports in one action, which sounds like it should be two: open it, choose the range, click. We measured it, and it was still four, because the range needed two fills and the control needed a confirmation.
         So we rejected our own proposal on evidence rather than taste, and adopted a direct selected-date export: two date fills and one click. The issue is closed, and the change log carries the date, the measurement and the decision.

## 22 · Risk — Ten risks, owned and reviewed, and a rule for test week  (0.7 min)

Risk was managed rather than mentioned. Ten risks are owned, dated and reviewed at every meeting, each with probability, impact, mitigation and a named owner.
         The two that mattered were schedule risks: the test week on the twenty-fourth of November, and the coursework peak in October, when two members were inside an assignment deadline while the confirmation increment was open. They decided which increments ran late, and they decided the rule we kept in test week: acceptance and documentation only, and no new feature.
         That rule is why the must-have chain was green by the seventeenth of November, and it is why the last week contained checks rather than decisions.

## 23 · Team — Who did what, and what we would change  (0.9 min)

Seven people and one repository. The lead owned requirements, architecture, release and the report. Yin Pei Xu built the core engine: the state machine, the stock claim and the ledger. Tang Chao built the interface and made the interaction budget measurable. Yang Ting Zhang owned the models and the risk register. Wu Peng Bo kept the minutes that made this logbook possible. Chung Ngon Man wrote the test plan and Li Mu Qiu executed it, and between them they ran the sixty-four validation attempts.
         Two things we would change. We would hand work over earlier: the confirmation boundary is a good example, where the lead wrote the failing test and then had to stop and let its owner implement it. And we would kill our own proposals sooner, the way we eventually did with the combined export control.

## 24 · Summary — What we would tell another team  (0.7 min)

To close. A six-page report under the thousand-word limit, with six models. One warehouse, four roles, thirteen use cases, seven states. Thirty-eight unit tests, one hundred and forty integration tests, two integrity checks, twenty-six browser checks, eleven walked operations and sixty-four unaided attempts. Everything is in the repository, and every number in the report resolves to a file.
         What we would say to another team is simple: make the artefact the source of truth. A decision that is not in a minute does not exist, and a claim that is not in a test is an opinion.
         Thank you for watching.

---

**Total runtime:** 18.8 minutes (24 slides).
