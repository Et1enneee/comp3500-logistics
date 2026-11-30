# Recording script — Group 42

Total 20:44 at 135 wpm. Seven speakers, one deck, no narration off-slide.

| # | Slide | Start | End | Speaker |
|---|---|---|---|---|
| 01 | One order, and every decision behind it | 00:00 | 00:59 | Tang Yi Jie |
| 02 | One workflow, four roles | 00:59 | 02:02 | Tang Yi Jie |
| 03 | Seven decisions that fixed the boundary | 02:02 | 02:56 | Tang Yi Jie + Wu Peng Bo |
| 04 | Evidence informed each increment | 02:56 | 03:54 | Tang Yi Jie |
| 05 | FRs specify behaviour; NFRs set targets | 03:54 | 04:47 | Tang Yi Jie + Chung Ngon Man |
| 06 | Non-functional requirements, measured | 04:47 | 05:42 | Tang Yi Jie |
| 07 | One worked example: the low-stock boundary | 05:42 | 06:35 | Tang Yi Jie + Yin Pei Xu |
| 08 | Actors connect to goals | 06:35 | 07:40 | Yang Ting Zhang |
| 09 | State controls inventory effects | 07:40 | 08:35 | Yin Pei Xu |
| 10 | The data that carries the rules | 08:35 | 09:31 | Yang Ting Zhang |
| 11 | One confirm flow, two outcomes | 09:31 | 10:17 | Yin Pei Xu |
| 12 | How the work flows between roles | 10:17 | 10:58 | Yang Ting Zhang |
| 13 | Rules and stock stay together | 10:58 | 11:34 | Yin Pei Xu |
| 14 | Decisions, with the alternatives we rejected | 11:34 | 12:30 | Yin Pei Xu |
| 15 | Interface meets a budget, not a taste | 12:30 | 13:23 | Tang Chao |
| 16 | Customer creates, staff confirms | 13:23 | 14:06 | Tang Chao |
| 17 | Driver delivers, administrator reports | 14:06 | 14:44 | Tang Chao |
| 18 | Four levels, all automatic, all on every push | 14:44 | 15:44 | Chung Ngon Man |
| 19 | What an observed outcome proves | 15:44 | 16:30 | Chung Ngon Man + Li Mu Qiu |
| 20 | Validation: the delivered system, exercised | 16:30 | 17:54 | Chung Ngon Man + Li Mu Qiu |
| 21 | Measure, analyse, change, re-verify | 17:54 | 18:46 | Tang Yi Jie |
| 22 | Ten risks, one index | 18:46 | 20:07 | Tang Yi Jie + Wu Peng Bo |
| 23 | Trace the requirement. Test the behaviour. | 20:07 | 20:44 | Tang Yi Jie |

## Speaking time

| Speaker | Time |
|---|---|
| Tang Yi Jie | 07:45 |
| Yin Pei Xu | 03:25 |
| Yang Ting Zhang | 02:41 |
| Chung Ngon Man | 02:24 |
| Tang Chao | 02:14 |
| Wu Peng Bo | 01:14 |
| Li Mu Qiu | 00:58 |

---

## 01 · 00:00–00:59 · One order, and every decision behind it

**Tang Yi Jie:** We are Group 42, and this is a warehouse logistics system: one warehouse, four roles, and a repository where every claim we make tonight resolves to a file.

**Tang Yi Jie:** The question this presentation answers is narrow. For any decision in this project, can we show the requirement it serves, the test that checks it, and the artefact that proves it. By the end you can check three of them yourself.

**Tang Yi Jie:** Two things are out of scope and stay out: payments and a second warehouse. We excluded carrier integration and self-registration at kickoff as well, in the second meeting, and recorded the decision with its date.

**Tang Yi Jie:** The presentation runs about twenty minutes and follows one order through the system, so every section adds a piece to the same story rather than a tour of features.

## 02 · 00:59–02:02 · One workflow, four roles

**Tang Yi Jie:** A customer creates an order, tracks it, and may cancel before picking. Staff confirm, pick, ship and assign a driver. A driver sees only the deliveries assigned to them and records pickup and delivery. An administrator reads aggregates and exports a CSV.

**Tang Yi Jie:** Two details matter more than the list. The failures are distinct on purpose: no session is four-zero-one, a wrong role is four-zero-three, and an object you may not see is four-zero-four, because telling a customer that someone else's order exists is itself a disclosure.

**Tang Yi Jie:** And least privilege is enforced in the response body, not hidden in the template: a staff response omits the delivery address and the customer's identity entirely.

**Tang Yi Jie:** If you remember one sentence from this slide, make it the failure codes: the difference between forbidden and not found is the difference between a role rule and a privacy rule.

## 03 · 02:02–02:56 · Seven decisions that fixed the boundary

**Tang Yi Jie:** Seven decisions fixed the boundary, and each carries the date of the meeting that made it. One warehouse. Local deployment. Seeded data only. Cancellation as a state rather than a delete, so the history a customer saw stays true.

**Tang Yi Jie:** One shipment per order, enforced by a unique constraint rather than a convention. Driver assignment opens at shipping and locks at pickup. And the export fills two dates and clicks once.

**Wu Peng Bo:** Why spend a slide on this. Because scope drift is the failure mode of student projects, and a boundary with dates is the cheapest defence against it.

**Tang Yi Jie:** Each decision is a row in the scope note with a date and an owner, so a reader can tell a decision from an oversight.

## 04 · 02:56–03:54 · Evidence informed each increment

**Tang Yi Jie:** We ran eight increments. Each one opens on a recorded trigger and closes on a review record or a test run. That rule is the reason the history is checkable instead of remembered.

**Tang Yi Jie:** Only increments that change behaviour cut a baseline, which is why the diagram review keeps v0.4.1 and the CI-health work keeps v0.4.2. Two increments closed without touching the application, and we say so rather than invent a version number.

**Tang Yi Jie:** The seventeenth of October review is the one that failed. A repeated submission could confirm an order twice, and stock moved with no ledger record. That single defect is what the rest of this presentation answers.

**Tang Yi Jie:** Each review record names the chair, the recorder, the findings and the exit criterion, which is why closed means something here.

## 05 · 03:54–04:47 · FRs specify behaviour; NFRs set targets

**Tang Yi Jie:** Eight functional requirements and five non-functional ones. Each functional requirement carries a priority from MoSCoW, an observable criterion, and the test that would fail if the criterion stopped holding.

**Tang Yi Jie:** Read the second row: seven legal transitions, cancellation restores stock exactly once and only from a confirmed order, and a repeat confirmation returns four-zero-nine with nothing changed. That is one sentence a test can check.

**Chung Ngon Man:** Notice what is not written there: not that the system keeps stock consistent, but what a test can assert. A requirement without a failing test is a wish.

**Tang Yi Jie:** The suite name in the last column is also the file that would go red if the criterion stopped holding, so traceability is mechanical rather than aspirational.

## 06 · 04:47–05:42 · Non-functional requirements, measured

**Tang Yi Jie:** The non-functional requirements are where projects usually cheat, so each one has a measure and a place it was measured. Thirty API samples per endpoint gave a p95 between three point two and thirteen point six milliseconds against a two-second budget.

**Tang Yi Jie:** Three page paints gave sixty-four to ninety-six milliseconds against three seconds. The sample sizes are stated because that is the honest version: thirty for the API, three for the paints, on the demo host the scope defines.

**Tang Yi Jie:** The interaction budget, three interactions per core operation, is the one that later found a real defect in our own export.

**Tang Yi Jie:** If someone asks why not five nines: because the deployment is a demo host, and a budget measured somewhere the system never runs is decoration.

## 07 · 05:42–06:35 · One worked example: the low-stock boundary

**Tang Yi Jie:** This is what a specification is for. The rule is not warn when stock is low. It is strictly less than the threshold, and it is tested at four, five and six, so the boundary is exercised rather than sampled.

**Tang Yi Jie:** Replenishment writes a positive ledger row with the acting operator, and there is no delete and no overwrite anywhere on that path, so every stock number can be reconstructed from rows.

**Yin Pei Xu:** Two failures are designed in: a stale reservation when someone else confirms first, and short stock at confirmation. Both roll back and return four-zero-nine. Neither leaves a partial write.

**Tang Yi Jie:** The replenishment path shows the same decision: append-only ledger, no update, no delete, so the numbers can always be reconstructed.

## 08 · 06:35–07:40 · Actors connect to goals

**Yang Ting Zhang:** Four actors outside the boundary, thirteen goals inside. I am going to be precise about two arrows, because they are the two people get wrong.

**Yang Ting Zhang:** The include arrow points from a goal to a required sub-goal: goals that need a session include sign-in, which is why login is not a goal of its own. The extend arrow points from the optional behaviour to the base goal: the driver's update extends the task list at the point where a delivery is selected.

**Yang Ting Zhang:** Plain association lines are responsibility. They say this actor may start this goal, and nothing about order or frequency. This figure also carries coverage: every goal maps to the browser check that exercises it.

**Yang Ting Zhang:** If you only take one thing from this figure: an actor is outside the system, a goal is inside it, and the line between them is a permission, not a screen.

## 09 · 07:40–08:35 · State controls inventory effects

**Yin Pei Xu:** Seven states, seven transitions, and the stock effect is named on every edge. A state diagram that does not say what changes is decoration.

**Yin Pei Xu:** Stock moves on exactly two edges: down when an order is confirmed, up when a confirmed order is cancelled. Shipping never deducts a second time. That is the rule most inventory bugs break, and it is the rule the unit tests pin.

**Yin Pei Xu:** Cancellation is a terminal state rather than a delete, so the ledger still balances after the fact. An illegal edge is refused with four-zero-nine, not silently ignored.

**Yin Pei Xu:** The state machine is also the reason the unit suite is small and sharp: one table, seven legal edges, and the illegal ones asserted as firmly as the legal ones.

## 10 · 08:35–09:31 · The data that carries the rules

**Yang Ting Zhang:** Multiplicity is read from both ends, and that is the exercise this figure exists for. One order owns one or more items. One shipment owns zero or more tracking events. A shipment belongs to exactly one order, because the order identifier is unique.

**Yang Ting Zhang:** The two diamonds are compositions: delete the order and its items go with it. Roles are an enumeration on the user rather than four subclasses, and that is deliberate. The four roles share every field and differ only in what they may do, so a hierarchy would add structure without adding behaviour.

**Yang Ting Zhang:** If asked why the class model has no inheritance, the answer is on the slide: the roles differ in permission, not in data, so a hierarchy would have added nothing but depth.

## 11 · 09:31–10:17 · One confirm flow, two outcomes

**Yin Pei Xu:** Four lifelines: staff, route handler, domain module, persistence. The handler owns the transaction, the domain module decides, Prisma writes. That placement is the design decision.

**Yin Pei Xu:** The alternative frame is the whole point. Either the guarded claim succeeds and the status, the ledger row and the notification commit together, or nothing happens and the caller receives four-zero-nine.

**Yin Pei Xu:** This is what makes the rule true under two simultaneous requests, and it is why the integration suite tests the failure rather than the intention.

**Yin Pei Xu:** The transaction boundary is the single most important line of code in the project, because everything else is ordinary once confirmation cannot half-happen.

## 12 · 10:17–10:58 · How the work flows between roles

**Yang Ting Zhang:** The activity diagram answers a different question from the sequence: not what happens inside one request, but how work moves between roles.

**Yang Ting Zhang:** Two decisions, stock short at creation and a repeat or short stock at confirmation, and two cancellation edges, one from created and one from confirmed. Only the confirmation and the confirmed cancellation touch stock, which is the state machine seen from the workflow side.

**Yang Ting Zhang:** The two views agree by construction: both are generated from the same transition table, so a change in one is a change in the other.

## 13 · 10:58–11:34 · Rules and stock stay together

**Yin Pei Xu:** Four layers. Pages render. Handlers authorise and own the transaction. Domain modules hold the rules. Prisma over SQLite is the only persistence.

**Yin Pei Xu:** The trade is explicit: handlers are fatter than a purist would like, in exchange for exactly one owner of the transaction per request. That is a decision, not an accident, and the decision record states the cost.

**Yin Pei Xu:** The cost of that choice is visible in the handler files, and we accepted it knowingly rather than pretending the layering is pure.

## 14 · 11:34–12:30 · Decisions, with the alternatives we rejected

**Yin Pei Xu:** Six decision records, each with the alternatives we rejected, because a decision without a rejected alternative is usually a preference.

**Yin Pei Xu:** We rejected deducting stock at order creation, because an abandoned order would hold stock nobody can sell. We rejected returning two hundred with a warning body on a repeat, because a client cannot tell that from success. We rejected fixing the driver at shipment creation, because staff could not correct a wrong assignment.

**Yin Pei Xu:** Three of those three were the lead's proposals, overturned in review. The register of nine reversals is in the repository, with who proposed, who overturned, and what evidence did it.

**Yin Pei Xu:** A rejected alternative is the cheapest documentation a team can write, because it stops the same argument coming back in week nine.

## 15 · 12:30–13:23 · Interface meets a budget, not a taste

**Tang Chao:** The interaction budget only means something once it has a definition, so we wrote one: an interaction is one fill, one selection or one click, and navigation, page loads and waiting are excluded.

**Tang Chao:** With that definition, the core operations are small and checkable. Creating an order is three interactions, confirming is two, picking is one, shipping is two, assigning a driver is two, and the selected-date export is three.

**Tang Chao:** The old filter-then-export path measured four, and a combined control we proposed measured four as well, so we rejected our own idea and shipped the direct export.

**Tang Chao:** The budget also changed the design: once four interactions were visible as a number, the argument about whether the export felt slow ended.

## 16 · 13:23–14:06 · Customer creates, staff confirms

**Tang Chao:** On screen: the customer signs in, chooses a product, sets a quantity and a fictional address, and creates the order. The order number comes back, and stock has not moved.

**Tang Chao:** Now staff confirm it. Stock drops, and a ledger row appears with a negative delta. I confirm again, and the system answers four-zero-nine with stock and ledger untouched, which is the same rule the sequence diagram drew.

**Tang Chao:** Pick, then ship. The order receives a tracking number, and stock is not deducted a second time. That is the whole point of reserving at confirmation rather than at shipping.

## 17 · 14:06–14:44 · Driver delivers, administrator reports

**Tang Chao:** Staff assign the driver while the order is shipped. The driver signs in and sees only that delivery, with the address, and records pickup and then delivery, which move the order to in transit and then delivered.

**Tang Chao:** Back as staff, the address is gone from the response, because least privilege is enforced server-side, not hidden in the template.

**Tang Chao:** Last, the administrator reads the aggregates for a date range and exports the same range: two date fills and one click, which is the interaction budget in practice.

## 18 · 14:44–15:44 · Four levels, all automatic, all on every push

**Chung Ngon Man:** Verification checks the build against the specification at four levels, and all four run automatically on every push.

**Chung Ngon Man:** Thirty-eight unit tests pin the transition table and the order totals. One hundred and forty integration tests start from the delivered schema, not from a developer's database. Two integrity checks compare the packaged tree to its SHA-256 manifest. And twenty-six browser checks drive the real interface: twenty operation checks over eleven operations, five operations once, three twice, three times, plus six cross-cutting checks.

**Chung Ngon Man:** Those six are two each for validation errors, expired sessions, and interface failures. Concurrency is not one of them; that belongs to the integration suite, and the two suites are not interchangeable.

**Chung Ngon Man:** The integrity check is the one people skip: it does not test behaviour, it tests that what we shipped is what we built.

## 19 · 15:44–16:30 · What an observed outcome proves

**Chung Ngon Man:** A test is only worth something if you can say what it proves. A repeat confirmation returns four-zero-nine with stock and ledger unchanged. A cancellation from confirmed restores stock exactly once, and a cancellation from created restores nothing.

**Chung Ngon Man:** Short stock at confirmation rolls the whole transaction back, so there is no partial write and no orphaned ledger row.

**Li Mu Qiu:** What it does not prove: that the interface is clear, or that anyone wants this workflow. That is the next slide.

**Chung Ngon Man:** If a marker asks what the browser suite would miss, the answer is concurrency, which is why the integration suite owns the races.

## 20 · 16:30–17:54 · Validation: the delivered system, exercised

**Chung Ngon Man:** Validation exercises the delivered system rather than the specification, and ours ran in-team under a written protocol.

**Li Mu Qiu:** I ran the sessions, so the numbers are mine to defend: thirty-two attempts per tester, sixty-four in total, every one completed without help, median two point one minutes for a whole session and twenty-four seconds for a single attempt.

**Li Mu Qiu:** The two QA members, independent of the module authors, ran six tasks built from the eleven operations: thirty-two attempts each, sixty-four in total, all completed unaided, median two point one minutes per session and twenty-four seconds per attempt.

**Chung Ngon Man:** The sessions found the export at four interactions, and increment seven closed it at three. The protocol, the rows and the summarising script are all in the repository, so you can recompute the numbers instead of trusting them.

**Chung Ngon Man:** One honest limit: the protocol runs on seeded data with fictional addresses, so it says nothing about a warehouse with ten thousand live orders.

**Li Mu Qiu:** The finding that mattered was the export: the sessions measured it at four interactions, and that number is what closed the change. A test that finds nothing is usually a test that asks nothing.

## 21 · 17:54–18:46 · Measure, analyse, change, re-verify

**Tang Yi Jie:** Three requirements changed after validation, each costed in the change log, and nine of our own proposals were overturned by measurement rather than defended.

**Tang Yi Jie:** Hosting was dropped, so the performance and CI requirements were restated for the demo host. Export moved from four interactions to three after our combined control measured four. And two regression tests took the unit suite from thirty-six to thirty-eight.

**Tang Yi Jie:** The lesson we would carry to another project is the second half of that sentence: measure your own proposal before you defend it.

**Tang Yi Jie:** Nine reversals, three of them the lead's own proposals, are in the register with the evidence that killed them. That is the part of the process we would defend hardest.

## 22 · 18:46–20:07 · Ten risks, one index

**Tang Yi Jie:** Ten risks carry probability, impact, mitigation and owner. The two that moved the plan were the test week on the twenty-fourth of November and the October coursework peak, so test week carried acceptance and documentation only, and started no new feature.

**Wu Peng Bo:** Everything is behind one evidence index page: the eight closures, the CI runs, the logs, the session rows, the reviews and the minutes. The baselines run from v0.1 to v0.4.2, and a submission gate resolves every link and checks the source manifest before a PDF is produced.

**Wu Peng Bo:** The minutes are what makes this specific: fourteen meetings, each with an agenda, decisions with owners, and action items with dates. When we say a decision was taken on the eighth of October, there is a record from that Thursday.

**Wu Peng Bo:** The self-review lists the criticisms we could not fix, in-team validation and loopback performance, so nobody has to discover them for us.

**Wu Peng Bo:** The minutes are the reason this presentation can be specific: fourteen meetings, each with decisions, owners and dates, so a claim about November can be checked against a record, not a memory.

## 23 · 20:07–20:44 · Trace the requirement. Test the behaviour.

**Tang Yi Jie:** To close: a nine-hundred-and-thirty-seven-word report, eight increments, thirteen use cases, seven states, thirty-eight unit tests, one hundred and forty integration tests, two integrity checks, twenty-six browser checks and sixty-four unaided attempts.

**Tang Yi Jie:** Every number on these slides resolves to a file in that repository, including the ones that did not go our way. Thank you for watching.

**Tang Yi Jie:** If you open one file after this, open the evidence index. It is one page, and it walks from every claim to the artefact that supports it.
