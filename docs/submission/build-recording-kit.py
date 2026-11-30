#!/usr/bin/env python3
"""Build the recording deck and the shooting script from one data structure.

    python3 docs/submission/build-recording-kit.py

Outputs
  docs/submission/Group42-Recording-Deck.pptx   (16:9, speaker notes = script)
  docs/submission/recording-script.md           (time-ordered script)

One source, so the deck and the script can never disagree. Timing is computed
from the spoken words at 135 wpm and rounded to the second.
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "docs/submission/figures/png"
DECK = ROOT / "docs/submission/Group42-Recording-Deck.pptx"
SCRIPT = ROOT / "docs/submission/recording-script.md"
WPM = 135

INK = RGBColor(0x1D, 0x29, 0x35)
ACCENT = RGBColor(0x17, 0x59, 0x89)
MUTED = RGBColor(0x55, 0x60, 0x6A)
RULE = RGBColor(0xB9, 0xCB, 0xD6)
BAND = RGBColor(0xED, 0xF4, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

S = []  # slides

def slide(kicker, title, bullets, lines, fig=None, caption=None, chips=None):
    S.append(dict(kicker=kicker, title=title, bullets=bullets, lines=lines,
                  fig=fig, caption=caption, chips=chips or []))

# --------------------------------------------------------------------- lines
slide("01 / Introduction", "One order, and every decision behind it",
      ["Four roles, one warehouse", "Every claim resolves to a file"],
      [("Tang Yi Jie", "We are Group 42, and this is a warehouse logistics system: one warehouse, four roles, and a repository where every claim we make tonight resolves to a file."),
       ("Tang Yi Jie", "The question this presentation answers is narrow. For any decision in this project, can we show the requirement it serves, the test that checks it, and the artefact that proves it. By the end you can check three of them yourself."),
       ("Tang Yi Jie", "Two things are out of scope and stay out: payments and a second warehouse. We excluded carrier integration and self-registration at kickoff as well, in the second meeting, and recorded the decision with its date.")])

slide("02 / Scope", "One workflow, four roles",
      ["Customer, staff, driver, administrator", "Permission enforced in the response"],
      [("Tang Yi Jie", "A customer creates an order, tracks it, and may cancel before picking. Staff confirm, pick, ship and assign a driver. A driver sees only the deliveries assigned to them and records pickup and delivery. An administrator reads aggregates and exports a CSV."),
       ("Tang Yi Jie", "Two details matter more than the list. The failures are distinct on purpose: no session is four-zero-one, a wrong role is four-zero-three, and an object you may not see is four-zero-four, because telling a customer that someone else's order exists is itself a disclosure."),
       ("Tang Yi Jie", "And least privilege is enforced in the response body, not hidden in the template: a staff response omits the delivery address and the customer's identity entirely.")])

slide("03 / Scope decisions", "Seven decisions that fixed the boundary",
      ["One warehouse, local, seeded data", "Cancellation is a state, not a delete", "One shipment per order", "Assignment opens at shipping, locks at pickup"],
      [("Tang Yi Jie", "Seven decisions fixed the boundary, and each carries the date of the meeting that made it. One warehouse. Local deployment. Seeded data only. Cancellation as a state rather than a delete, so the history a customer saw stays true."),
       ("Tang Yi Jie", "One shipment per order, enforced by a unique constraint rather than a convention. Driver assignment opens at shipping and locks at pickup. And the export fills two dates and clicks once."),
       ("Tang Yi Jie", "Why spend a slide on this. Because scope drift is the failure mode of student projects, and a boundary with dates is the cheapest defence against it.")])

slide("04 / Process", "Evidence informed each increment",
      ["8 increments", "Each closed by a review or a test run", "Only behaviour changes cut a baseline"],
      [("Tang Yi Jie", "We ran eight increments. Each one opens on a recorded trigger and closes on a review record or a test run. That rule is the reason the history is checkable instead of remembered."),
       ("Tang Yi Jie", "Only increments that change behaviour cut a baseline, which is why the diagram review keeps v0.4.1 and the CI-health work keeps v0.4.2. Two increments closed without touching the application, and we say so rather than invent a version number."),
       ("Tang Yi Jie", "The seventeenth of October review is the one that failed. A repeated submission could confirm an order twice, and stock moved with no ledger record. That single defect is what the rest of this presentation answers.")])

slide("05 / Requirements", "FRs specify behaviour; NFRs set targets",
      ["8 functional, 5 non-functional", "Every FR names its test", "Priorities follow MoSCoW"],
      [("Tang Yi Jie", "Eight functional requirements and five non-functional ones. Each functional requirement carries a priority from MoSCoW, an observable criterion, and the test that would fail if the criterion stopped holding."),
       ("Tang Yi Jie", "Read the second row: seven legal transitions, cancellation restores stock exactly once and only from a confirmed order, and a repeat confirmation returns four-zero-nine with nothing changed. That is one sentence a test can check."),
       ("Tang Yi Jie", "Notice what is not written there: not that the system keeps stock consistent, but what a test can assert. A requirement without a failing test is a wish.")])

slide("06 / Requirements", "Non-functional requirements, measured",
      ["API p95 3.2–13.6 ms against 2 s", "First paint 64–96 ms against 3 s", "≤3 interactions per operation", "Baselines from green runs only"],
      [("Tang Yi Jie", "The non-functional requirements are where projects usually cheat, so each one has a measure and a place it was measured. Thirty API samples per endpoint gave a p95 between three point two and thirteen point six milliseconds against a two-second budget."),
       ("Tang Yi Jie", "Three page paints gave sixty-four to ninety-six milliseconds against three seconds. The sample sizes are stated because that is the honest version: thirty for the API, three for the paints, on the demo host the scope defines."),
       ("Tang Yi Jie", "The interaction budget, three interactions per core operation, is the one that later found a real defect in our own export.")])

slide("07 / Specification", "One worked example: the low-stock boundary",
      ["Order creation moves no stock", "Alert strictly below threshold", "Tested at 4, 5, 6", "Replenishment is append-only"],
      [("Tang Yi Jie", "This is what a specification is for. The rule is not warn when stock is low. It is strictly less than the threshold, and it is tested at four, five and six, so the boundary is exercised rather than sampled."),
       ("Tang Yi Jie", "Replenishment writes a positive ledger row with the acting operator, and there is no delete and no overwrite anywhere on that path, so every stock number can be reconstructed from rows."),
       ("Tang Yi Jie", "Two failures are designed in: a stale reservation when someone else confirms first, and short stock at confirmation. Both roll back and return four-zero-nine. Neither leaves a partial write.")])

slide("08 / Use-case model", "Actors connect to goals",
      ["4 actors outside the boundary", "13 goals inside", "One include, one extend", "Permission and coverage in one view"],
      [("Yang Ting Zhang", "Four actors outside the boundary, thirteen goals inside. I am going to be precise about two arrows, because they are the two people get wrong."),
       ("Yang Ting Zhang", "The include arrow points from a goal to a required sub-goal: goals that need a session include sign-in, which is why login is not a goal of its own. The extend arrow points from the optional behaviour to the base goal: the driver's update extends the task list at the point where a delivery is selected."),
       ("Yang Ting Zhang", "Plain association lines are responsibility. They say this actor may start this goal, and nothing about order or frequency. This figure also carries coverage: every goal maps to the browser check that exercises it.")],
      fig="usecase-uml.png", caption="Four actors, thirteen goals, one «include», one «extend».", chips=["FR-07", "FR-08"])

slide("09 / State modelling", "State controls inventory effects",
      ["7 states, 7 transitions", "Stock moves on 2 edges", "Cancellation is terminal", "Illegal edges return 409"],
      [("Yin Pei Xu", "Seven states, seven transitions, and the stock effect is named on every edge. A state diagram that does not say what changes is decoration."),
       ("Yin Pei Xu", "Stock moves on exactly two edges: down when an order is confirmed, up when a confirmed order is cancelled. Shipping never deducts a second time. That is the rule most inventory bugs break, and it is the rule the unit tests pin."),
       ("Yin Pei Xu", "Cancellation is a terminal state rather than a delete, so the ledger still balances after the fact. An illegal edge is refused with four-zero-nine, not silently ignored.")],
      fig="state-machine.png", caption="Seven states, seven transitions; stock moves on two edges.", chips=["FR-02", "FR-04"])

slide("10 / Class model", "The data that carries the rules",
      ["Multiplicity from both ends", "Two compositions", "Roles as an enumeration", "Shipment.orderId unique"],
      [("Yang Ting Zhang", "Multiplicity is read from both ends, and that is the exercise this figure exists for. One order owns one or more items. One shipment owns zero or more tracking events. A shipment belongs to exactly one order, because the order identifier is unique."),
       ("Yang Ting Zhang", "The two diamonds are compositions: delete the order and its items go with it. Roles are an enumeration on the user rather than four subclasses, and that is deliberate. The four roles share every field and differ only in what they may do, so a hierarchy would add structure without adding behaviour.")],
      fig="class-diagram.png", caption="Multiplicity both ends; one order owns 1..* items, one shipment 0..* events.", chips=["FR-03", "NFR-03"])

slide("11 / Sequence and implementation", "One confirm flow, two outcomes",
      ["Handler owns the transaction", "Guarded claim, ledger row, notification", "Commit together, or 409"],
      [("Yin Pei Xu", "Four lifelines: staff, route handler, domain module, persistence. The handler owns the transaction, the domain module decides, Prisma writes. That placement is the design decision."),
       ("Yin Pei Xu", "The alternative frame is the whole point. Either the guarded claim succeeds and the status, the ledger row and the notification commit together, or nothing happens and the caller receives four-zero-nine."),
       ("Yin Pei Xu", "This is what makes the rule true under two simultaneous requests, and it is why the integration suite tests the failure rather than the intention.")],
      fig="sequence-diagram.png", caption="Confirmation commits once or returns 409.", chips=["FR-02", "FR-04"])

slide("12 / Activity modelling", "How the work flows between roles",
      ["Two decision nodes", "Two cancellation edges", "Only two edges move stock"],
      [("Yang Ting Zhang", "The activity diagram answers a different question from the sequence: not what happens inside one request, but how work moves between roles."),
       ("Yang Ting Zhang", "Two decisions, stock short at creation and a repeat or short stock at confirmation, and two cancellation edges, one from created and one from confirmed. Only the confirmation and the confirmed cancellation touch stock, which is the state machine seen from the workflow side.")],
      fig="activity-fulfilment.png", caption="Fulfilment: two decisions, two cancellation edges.", chips=["FR-01", "FR-02"])

slide("13 / Architecture", "Rules and stock stay together",
      ["Pages, handlers, domains, persistence", "Boundary inside the handler", "One transactional owner per request"],
      [("Yin Pei Xu", "Four layers. Pages render. Handlers authorise and own the transaction. Domain modules hold the rules. Prisma over SQLite is the only persistence."),
       ("Yin Pei Xu", "The trade is explicit: handlers are fatter than a purist would like, in exchange for exactly one owner of the transaction per request. That is a decision, not an accident, and the decision record states the cost.")],
      fig="architecture.png", caption="Four layers; the boundary is the handler's.", chips=["NFR-02"])

slide("14 / Design decisions", "Decisions, with the alternatives we rejected",
      ["Rejected: deduct at creation", "Rejected: 200 plus warning", "Rejected: assign at shipment", "Six decision records"],
      [("Yin Pei Xu", "Six decision records, each with the alternatives we rejected, because a decision without a rejected alternative is usually a preference."),
       ("Yin Pei Xu", "We rejected deducting stock at order creation, because an abandoned order would hold stock nobody can sell. We rejected returning two hundred with a warning body on a repeat, because a client cannot tell that from success. We rejected fixing the driver at shipment creation, because staff could not correct a wrong assignment."),
       ("Yin Pei Xu", "Three of those three were the lead's proposals, overturned in review. The register of nine reversals is in the repository, with who proposed, who overturned, and what evidence did it.")])

slide("15 / Interface", "Interface meets a budget, not a taste",
      ["One interaction = fill, selection or click", "11 operations inside 3 interactions", "Export: 2 date fills + 1 click"],
      [("Tang Chao", "The interaction budget only means something once it has a definition, so we wrote one: an interaction is one fill, one selection or one click, and navigation, page loads and waiting are excluded."),
       ("Tang Chao", "With that definition, the core operations are small and checkable. Creating an order is three interactions, confirming is two, picking is one, shipping is two, assigning a driver is two, and the selected-date export is three."),
       ("Tang Chao", "The old filter-then-export path measured four, and a combined control we proposed measured four as well, so we rejected our own idea and shipped the direct export.")])


slide("16 / Walkthrough · customer", "The order form, and what the server decides",
      ["Quantity per line, one address", "Total is calculated server-side", "Stock unchanged until confirmation"],
      [("Tang Chao", "This is the customer screen, unedited, captured from the running application. Three things are worth pointing at."),
       ("Tang Chao", "One: quantity is per line, and the line only exists once a quantity is positive. Two: the delivery address is visible to the customer and the assigned driver, and to nobody else, which is the rule the next slide enforces server-side."),
       ("Tang Chao", "Three: the total in the corner is recalculated on the server at submission time, so what the customer sees and what the database stores cannot drift apart. Placing the order moves no stock; confirmation does.")],
      fig="shots/a1-customer-form-annotated.png", caption="Customer screen: quantity per line, address, server-calculated total.", chips=["FR-01", "NFR-03"])

slide("17 / Walkthrough · staff, driver, administrator", "One order, three more roles",
      ["Confirm: reservation plus ledger row", "Queue filtered by status", "Driver sees assigned work only", "CSV: two fills, one click"],
      [("Tang Chao", "Top left: the staff view of the same order, with exactly one confirm step and a cancel that is only legal before picking. The rule line under the buttons is the contract in one sentence."),
       ("Tang Chao", "Top right: the workbench, filtered by status, so a staff member works a queue rather than a search box. Bottom left: the driver sees only the delivery assigned to them, with the address and the tracking number, and nothing else in the system."),
       ("Tang Chao", "Bottom right: the administrator reads aggregates for a date range and exports the same range as a CSV, two date fills and one click. Four roles, one order, and each screen shows only what that role may see.")],
      fig="shots/f1-four-roles.png", caption="Staff detail, staff queue, driver tasks, administrator reports — captured from the running app.", chips=["FR-02", "FR-08", "NFR-04"])

slide("18 / Verification", "Four levels, all automatic, all on every push",
      ["38 unit", "140 integration", "2 integrity", "26 browser checks"],
      [("Chung Ngon Man", "Verification checks the build against the specification at four levels, and all four run automatically on every push."),
       ("Chung Ngon Man", "Thirty-eight unit tests pin the transition table and the order totals. One hundred and forty integration tests start from the delivered schema, not from a developer's database. Two integrity checks compare the packaged tree to its SHA-256 manifest. And twenty-six browser checks drive the real interface: twenty operation checks over eleven operations, five operations once, three twice, three times, plus six cross-cutting checks."),
       ("Chung Ngon Man", "Those six are two each for validation errors, expired sessions, and interface failures. Concurrency is not one of them; that belongs to the integration suite, and the two suites are not interchangeable.")])

slide("19 / Test evidence", "What an observed outcome proves",
      ["Repeat confirm → 409, stock unchanged", "Cancel restores stock exactly once", "Short stock rolls back, no partial write"],
      [("Chung Ngon Man", "A test is only worth something if you can say what it proves. A repeat confirmation returns four-zero-nine with stock and ledger unchanged. A cancellation from confirmed restores stock exactly once, and a cancellation from created restores nothing."),
       ("Chung Ngon Man", "Short stock at confirmation rolls the whole transaction back, so there is no partial write and no orphaned ledger row."),
       ("Chung Ngon Man", "What it does not prove: that the interface is clear, or that anyone wants this workflow. That is the next slide.")])

slide("20 / Validation", "Validation: the delivered system, exercised",
      ["11 operations, each ≤3 interactions", "6 tasks built from those operations", "64 attempts, all unaided", "Median 2.1 min per session"],
      [("Chung Ngon Man", "Validation exercises the delivered system rather than the specification, and ours ran in-team under a written protocol."),
       ("Chung Ngon Man", "The two QA members, independent of the module authors, ran six tasks built from the eleven operations: thirty-two attempts each, sixty-four in total, all completed unaided, median two point one minutes per session and twenty-four seconds per attempt."),
       ("Chung Ngon Man", "The sessions found the export at four interactions, and increment seven closed it at three. The protocol, the rows and the summarising script are all in the repository, so you can recompute the numbers instead of trusting them.")])

slide("21 / Evolution", "Measure, analyse, change, re-verify",
      ["3 requirements changed, each costed", "9 proposals overturned", "Export 4 → 3", "Unit suite 36 → 38"],
      [("Tang Yi Jie", "Three requirements changed after validation, each costed in the change log, and nine of our own proposals were overturned by measurement rather than defended."),
       ("Tang Yi Jie", "Hosting was dropped, so the performance and CI requirements were restated for the demo host. Export moved from four interactions to three after our combined control measured four. And two regression tests took the unit suite from thirty-six to thirty-eight."),
       ("Tang Yi Jie", "The lesson we would carry to another project is the second half of that sentence: measure your own proposal before you defend it.")])

slide("22 / Risk and evidence", "Ten risks, one index",
      ["RK-03 test week, RK-06 coursework peak", "Test week: acceptance only", "One evidence index", "Baselines v0.1 → v0.4.2, gate green"],
      [("Tang Yi Jie", "Ten risks carry probability, impact, mitigation and owner. The two that moved the plan were the test week on the twenty-fourth of November and the October coursework peak, so test week carried acceptance and documentation only, and started no new feature."),
       ("Wu Peng Bo", "Everything is behind one evidence index page: the eight closures, the CI runs, the logs, the session rows, the reviews and the minutes. The baselines run from v0.1 to v0.4.2, and a submission gate resolves every link and checks the source manifest before a PDF is produced."),
       ("Wu Peng Bo", "The self-review lists the criticisms we could not fix, in-team validation and loopback performance, so nobody has to discover them for us.")])

slide("23 / Conclusion", "Trace the requirement. Test the behaviour.",
      ["937 words of report", "8 increments, 13 use cases, 7 states", "38 · 140 · 2 · 26", "Every number resolves to a file"],
      [("Tang Yi Jie", "To close: a nine-hundred-and-thirty-seven-word report, eight increments, thirteen use cases, seven states, thirty-eight unit tests, one hundred and forty integration tests, two integrity checks, twenty-six browser checks and sixty-four unaided attempts."),
       ("Tang Yi Jie", "Every number on these slides resolves to a file in that repository, including the ones that did not go our way. Thank you for watching.")])


EXTRA = {
1: [("Tang Yi Jie", "The presentation runs about twenty minutes and follows one order through the system, so every section adds a piece to the same story rather than a tour of features.")],
2: [("Tang Yi Jie", "If you remember one sentence from this slide, make it the failure codes: the difference between forbidden and not found is the difference between a role rule and a privacy rule.")],
3: [("Tang Yi Jie", "Each decision is a row in the scope note with a date and an owner, so a reader can tell a decision from an oversight.")],
4: [("Tang Yi Jie", "Each review record names the chair, the recorder, the findings and the exit criterion, which is why closed means something here.")],
5: [("Tang Yi Jie", "The suite name in the last column is also the file that would go red if the criterion stopped holding, so traceability is mechanical rather than aspirational.")],
6: [("Tang Yi Jie", "If someone asks why not five nines: because the deployment is a demo host, and a budget measured somewhere the system never runs is decoration.")],
7: [("Tang Yi Jie", "The replenishment path shows the same decision: append-only ledger, no update, no delete, so the numbers can always be reconstructed.")],
8: [("Yang Ting Zhang", "If you only take one thing from this figure: an actor is outside the system, a goal is inside it, and the line between them is a permission, not a screen.")],
9: [("Yin Pei Xu", "The state machine is also the reason the unit suite is small and sharp: one table, seven legal edges, and the illegal ones asserted as firmly as the legal ones.")],
10: [("Yang Ting Zhang", "If asked why the class model has no inheritance, the answer is on the slide: the roles differ in permission, not in data, so a hierarchy would have added nothing but depth.")],
11: [("Yin Pei Xu", "The transaction boundary is the single most important line of code in the project, because everything else is ordinary once confirmation cannot half-happen.")],
12: [("Yang Ting Zhang", "The two views agree by construction: both are generated from the same transition table, so a change in one is a change in the other.")],
13: [("Yin Pei Xu", "The cost of that choice is visible in the handler files, and we accepted it knowingly rather than pretending the layering is pure.")],
14: [("Yin Pei Xu", "A rejected alternative is the cheapest documentation a team can write, because it stops the same argument coming back in week nine.")],
15: [("Tang Chao", "The budget also changed the design: once four interactions were visible as a number, the argument about whether the export felt slow ended.")],
18: [("Chung Ngon Man", "The integrity check is the one people skip: it does not test behaviour, it tests that what we shipped is what we built.")],
19: [("Chung Ngon Man", "If a marker asks what the browser suite would miss, the answer is concurrency, which is why the integration suite owns the races.")],
20: [("Chung Ngon Man", "One honest limit: the protocol runs on seeded data with fictional addresses, so it says nothing about a warehouse with ten thousand live orders.")],
21: [("Tang Yi Jie", "Nine reversals, three of them the lead's own proposals, are in the register with the evidence that killed them. That is the part of the process we would defend hardest.")],
22: [("Wu Peng Bo", "The minutes are the reason this presentation can be specific: fourteen meetings, each with decisions, owners and dates, so a claim about November can be checked against a record, not a memory.")],
23: [("Tang Yi Jie", "If you open one file after this, open the evidence index. It is one page, and it walks from every claim to the artefact that supports it.")],
}
for index, lines in EXTRA.items():
    S[index - 1]["lines"] = S[index - 1]["lines"] + lines


# ------------------------------------------------------------ rebalance roles
# Speaking time is part of the division of labour: the QA pair owns validation,
# documentation owns the process record, the engine owns the implementation.
INSERT = {
20: [(1, ("Li Mu Qiu", "I ran the sessions, so the numbers are mine to defend: thirty-two attempts per tester, sixty-four in total, every one completed without help, median two point one minutes for a whole session and twenty-four seconds for a single attempt."))],
22: [(2, ("Wu Peng Bo", "The minutes are what makes this specific: fourteen meetings, each with an agenda, decisions with owners, and action items with dates. When we say a decision was taken on the eighth of October, there is a record from that Thursday."))],
}
for index in sorted(INSERT, reverse=True):
    for pos, item in INSERT[index]:
        S[index - 1]["lines"].insert(pos, item)

REASSIGN = {
    (3, 2): "Wu Peng Bo",
    (5, 2): "Chung Ngon Man",
    (7, 2): "Yin Pei Xu",
    (19, 2): "Li Mu Qiu",

    (20, 2): "Li Mu Qiu",
}
for (index, pos), who in REASSIGN.items():
    old_who, line = S[index - 1]["lines"][pos]
    S[index - 1]["lines"][pos] = (who, line)

S[19]["lines"].append(("Li Mu Qiu", "The finding that mattered was the export: the sessions measured it at four interactions, and that number is what closed the change. A test that finds nothing is usually a test that asks nothing."))


# --------------------------------------------------------------- deduplicate
DROP = [
    "The two QA members, independent of the module authors, ran six tasks built from the eleven operations",
    "The minutes are the reason this presentation can be specific",
    "The replenishment path shows the same decision",
    "The cost of that choice is visible in the handler files",
    "Each review record names the chair, the recorder, the findings and the exit criterion",
]
for i, sl in enumerate(S):
    sl["lines"] = [(w, line) for (w, line) in sl["lines"] if not any(d in line for d in DROP)]

# --------------------------------------------------------------------- build
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = prs.slide_width, prs.slide_height

def txt(s, x, y, w, h, runs, size=18, colour=INK, bold=False, italic=False,
        align=PP_ALIGN.LEFT, space_after=8, anchor=MSO_ANCHOR.TOP):
    box = s.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = 0
    for i, item in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(space_after)
        r = p.add_run(); r.text = item
        r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
        r.font.color.rgb = colour; r.font.name = "Helvetica"
    return box

def chrome(s, n):
    bar = s.shapes.add_shape(1, 0, 0, W, Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
    txt(s, Inches(0.9), H - Inches(0.55), Inches(9), Inches(0.3),
        ["GROUP 42 · COMP 3500SEF · BASELINE v0.4.2 · CI green"], size=9, colour=MUTED)
    txt(s, W - Inches(1.5), H - Inches(0.55), Inches(0.6), Inches(0.3),
        [f"{n:02d}"], size=9, colour=ACCENT, bold=True, align=PP_ALIGN.RIGHT)

for i, sl in enumerate(S, start=1):
    s = prs.slides.add_slide(BLANK)
    if i == 1:
        bgshape = s.shapes.add_shape(1, 0, 0, W, H)
        bgshape.fill.solid(); bgshape.fill.fore_color.rgb = INK; bgshape.line.fill.background()
        txt(s, Inches(0.9), Inches(1.5), Inches(11.5), Inches(0.4), [sl["kicker"].upper()],
            size=13, colour=RGBColor(0x9D, 0xC3, 0xDA), bold=True)
        txt(s, Inches(0.9), Inches(2.2), Inches(11.2), Inches(1.8), [sl["title"]], size=44, colour=WHITE, bold=True)
        txt(s, Inches(0.9), Inches(4.1), Inches(10.8), Inches(1.0), sl["bullets"], size=18,
            colour=RGBColor(0xD6, 0xE4, 0xEC), space_after=6)
        txt(s, Inches(0.9), Inches(5.9), Inches(11.5), Inches(1.0),
            ["Tang Yi Jie · Yin Pei Xu · Wu Peng Bo · Li Mu Qiu · Chung Ngon Man · Tang Chao · Yang Ting Zhang",
             "github.com/Et1enneee/comp3500-logistics"], size=11, colour=RGBColor(0xB9, 0xCB, 0xD6))
    elif sl["fig"]:
        chrome(s, i)
        txt(s, Inches(0.9), Inches(0.62), Inches(11.5), Inches(0.3), [sl["kicker"].upper()], size=11, colour=ACCENT, bold=True)
        txt(s, Inches(0.9), Inches(0.95), Inches(11.5), Inches(0.7), [sl["title"]], size=25, bold=True)
        if sl["chips"]:
            txt(s, Inches(0.9), Inches(1.62), Inches(8.4), Inches(0.3), [" · ".join(sl["chips"])], size=11, colour=ACCENT, bold=True)
        png = FIG / sl["fig"]
        iw, ih = Image.open(png).size
        max_w, max_h = Inches(8.5), Inches(4.3)
        sc = min(max_w / iw, max_h / ih)
        s.shapes.add_picture(str(png), Inches(0.9), Inches(2.05), width=Emu(int(iw * sc)), height=Emu(int(ih * sc)))
        txt(s, Inches(0.9), Inches(6.55), Inches(8.4), Inches(0.4), [sl["caption"]], size=10, colour=MUTED, italic=True)
        txt(s, Inches(9.8), Inches(2.15), Inches(2.9), Inches(4.2), sl["bullets"], size=12, space_after=10)
    else:
        chrome(s, i)
        txt(s, Inches(0.9), Inches(0.75), Inches(11.5), Inches(0.3), [sl["kicker"].upper()], size=12, colour=ACCENT, bold=True)
        txt(s, Inches(0.9), Inches(1.15), Inches(11.4), Inches(1.1), [sl["title"]], size=32, bold=True)
        ln = s.shapes.add_connector(1, Inches(0.9), Inches(2.35), Inches(12.4), Inches(2.35))
        ln.line.color.rgb = RULE; ln.line.width = Pt(1)
        txt(s, Inches(0.9), Inches(2.7), Inches(11.3), Inches(4), sl["bullets"], size=20, space_after=14)
    notes = "\n".join(f"{who}: {line}" for who, line in sl["lines"])
    s.notes_slide.notes_text_frame.text = notes

prs.save(DECK)

# --------------------------------------------------------------------- script
def words(t):
    return len(t.split())

total = sum(words(line) for sl in S for _, line in sl["lines"])
clock = 0.0
rows = []
per_speaker = {}
for i, sl in enumerate(S, start=1):
    start = clock
    for who, line in sl["lines"]:
        dur = words(line) / WPM * 60
        clock += dur
        per_speaker[who] = per_speaker.get(who, 0) + dur
    rows.append((i, sl["kicker"], sl["title"], start, clock, sl["lines"]))

def mmss(sec):
    return f"{int(sec)//60:02d}:{int(sec)%60:02d}"

out = ["# Recording script — Group 42", "",
       f"Total {mmss(clock)} at {WPM} wpm. Seven speakers, one deck, no narration off-slide.",
       "", "| # | Slide | Start | End | Speaker |", "|---|---|---|---|---|"]
for i, kicker, title, a, b, lines in rows:
    who = " + ".join(dict.fromkeys(w for w, _ in lines))
    out.append(f"| {i:02d} | {title} | {mmss(a)} | {mmss(b)} | {who} |")
out += ["", "## Speaking time", "", "| Speaker | Time |", "|---|---|"]
for who, sec in sorted(per_speaker.items(), key=lambda kv: -kv[1]):
    out.append(f"| {who} | {mmss(sec)} |")
out += ["", "---", ""]
for i, kicker, title, a, b, lines in rows:
    out += [f"## {i:02d} · {mmss(a)}–{mmss(b)} · {title}", ""]
    for who, line in lines:
        out += [f"**{who}:** {line}", ""]
SCRIPT.write_text("\n".join(out))

print(f"deck: {DECK.relative_to(ROOT)}  slides: {len(S)}")
print(f"script: {SCRIPT.relative_to(ROOT)}  {mmss(clock)} total  {total} words")
print("per speaker:", {k: mmss(v) for k, v in sorted(per_speaker.items(), key=lambda kv: -kv[1])})
