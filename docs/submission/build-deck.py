#!/usr/bin/env python3
"""Build the presentation deck from the report's facts.

    python3 docs/submission/build-deck.py      (needs python-pptx)

16:9 slides, one idea per slide, speaker notes on every slide so the deck doubles
as the recording script. Figures are the same SVGs the report embeds, rasterised
into docs/submission/figures/png/.
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "docs/submission/figures/png"
OUT = ROOT / "docs/submission/Group42-COMP3500SEF-Deck.pptx"

INK = RGBColor(0x1D, 0x29, 0x35)
ACCENT = RGBColor(0x17, 0x59, 0x89)
MUTED = RGBColor(0x55, 0x60, 0x6A)
RULE = RGBColor(0xB9, 0xCB, 0xD6)
BAND = RGBColor(0xED, 0xF4, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

W, H = Inches(13.333), Inches(7.5)
prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


def text(slide, x, y, w, h, runs, size=18, colour=INK, bold=False, italic=False,
         align=PP_ALIGN.LEFT, space_after=6, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = 0
    for i, item in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = item
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = colour
        r.font.name = "Helvetica"
    return box


def rule(slide, y, x=Inches(0.9), w=Inches(11.5)):
    line = slide.shapes.add_connector(1, x, y, x + w, y)
    line.line.color.rgb = RULE
    line.line.width = Pt(1)


def chrome(slide, number, total=19):
    bar = slide.shapes.add_shape(1, 0, 0, W, Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
    text(slide, Inches(0.9), H - Inches(0.55), Inches(8), Inches(0.3),
         ["COMP 3500SEF · Group 42 · Warehouse Logistics Management System · v0.4.2"],
         size=10, colour=MUTED)
    text(slide, W - Inches(1.6), H - Inches(0.55), Inches(0.7), Inches(0.3),
         [f"{number:02d}"], size=10, colour=ACCENT, bold=True, align=PP_ALIGN.RIGHT)


def notes(slide, text_body):
    slide.notes_slide.notes_text_frame.text = text_body


def section(kicker, title, bullets, number, note, size=20):
    s = prs.slides.add_slide(BLANK)
    chrome(s, number)
    text(s, Inches(0.9), Inches(0.75), Inches(11.5), Inches(0.4), [kicker.upper()],
         size=13, colour=ACCENT, bold=True)
    text(s, Inches(0.9), Inches(1.2), Inches(11.5), Inches(1.2), [title], size=34, bold=True)
    rule(s, Inches(2.35))
    text(s, Inches(0.9), Inches(2.7), Inches(11.3), Inches(4), bullets, size=size, space_after=14)
    notes(s, note)
    return s


def figure(kicker, title, png, caption, number, note, bullets=None):
    s = prs.slides.add_slide(BLANK)
    chrome(s, number)
    text(s, Inches(0.9), Inches(0.7), Inches(11.5), Inches(0.3), [kicker.upper()],
         size=12, colour=ACCENT, bold=True)
    text(s, Inches(0.9), Inches(1.05), Inches(11.5), Inches(0.7), [title], size=26, bold=True)
    top = Inches(1.95)
    max_w, max_h = Inches(8.4), Inches(4.55)
    from PIL import Image
    iw, ih = Image.open(png).size
    scale = min(max_w / iw, max_h / ih)
    w, h = int(iw * scale), int(ih * scale)
    s.shapes.add_picture(str(png), Inches(0.9), top, width=Emu(w), height=Emu(h))
    text(s, Inches(0.9), Inches(6.55), Inches(8.4), Inches(0.5), [caption], size=11,
         colour=MUTED, italic=True)
    if bullets:
        text(s, Inches(9.7), Inches(2.1), Inches(3.0), Inches(4.2), bullets, size=13, space_after=10)
    notes(s, note)
    return s


def table(kicker, title, header, rows, number, note, widths=None, size=12, top=2.0):
    s = prs.slides.add_slide(BLANK)
    chrome(s, number)
    text(s, Inches(0.9), Inches(0.7), Inches(11.5), Inches(0.3), [kicker.upper()],
         size=12, colour=ACCENT, bold=True)
    text(s, Inches(0.9), Inches(1.05), Inches(11.5), Inches(0.7), [title], size=26, bold=True)
    rows_n = len(rows) + 1
    shape = s.shapes.add_table(rows_n, len(header), Inches(0.9), Inches(top),
                               Inches(11.5), Inches(0.42 * rows_n))
    tbl = shape.table
    if widths:
        for i, wd in enumerate(widths):
            tbl.columns[i].width = Inches(wd)
    for c, h in enumerate(header):
        cell = tbl.cell(0, c)
        cell.text = h
        cell.fill.solid(); cell.fill.fore_color.rgb = BAND
        for p in cell.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = INK
    for r_i, row in enumerate(rows, start=1):
        for c_i, val in enumerate(row):
            cell = tbl.cell(r_i, c_i)
            cell.text = val
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(size); r.font.color.rgb = INK
    notes(s, note)
    return s


# 01 -------------------------------------------------------------------------
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(1, 0, 0, W, H)
bg.fill.solid(); bg.fill.fore_color.rgb = INK; bg.line.fill.background()
text(s, Inches(0.9), Inches(1.5), Inches(11.5), Inches(0.4),
     ["COMP 3500SEF · GROUP 42 · SOFTWARE ENGINEERING"], size=13, colour=RGBColor(0x9D, 0xC3, 0xDA), bold=True)
text(s, Inches(0.9), Inches(2.1), Inches(11.2), Inches(1.8),
     ["One order, and every decision behind it"], size=44, colour=WHITE, bold=True)
text(s, Inches(0.9), Inches(3.9), Inches(11.0), Inches(1.0),
     ["A local warehouse logistics system, from requirements to verified behaviour."], size=20,
     colour=RGBColor(0xD6, 0xE4, 0xEC))
text(s, Inches(0.9), Inches(5.6), Inches(11.5), Inches(1.2),
     ["Tang Yi Jie · Yin Pei Xu · Wu Peng Bo · Li Mu Qiu · Chung Ngon Man · Tang Chao · Yang Ting Zhang",
      "github.com/Et1enneee/comp3500-logistics · baseline v0.4.2 · CI green"], size=12,
     colour=RGBColor(0xB9, 0xCB, 0xD6))
notes(s, "Open with the claim, not a greeting: every decision in this project can be traced from a requirement to a test to an artefact. "
         "One warehouse, four roles, and a repository that can prove each step. Say what the system is not: no payments, no multi-warehouse, no real carrier.")

# 02 -------------------------------------------------------------------------
table("Scope", "One warehouse, four roles",
      ["Role", "May do", "May not do"],
      [["Customer", "Create orders, track, cancel before picking, read notifications", "Read another customer's order (404) or change fulfilment state (403)"],
       ["Staff", "Confirm, pick, ship, assign or reassign a driver before pickup, cancel a confirmed order", "See the delivery address or customer identity; cancel after picking (409)"],
       ["Driver", "See only assigned deliveries, record pickup and delivery", "See unassigned orders, reassign, change state before assignment"],
       ["Administrator", "Read aggregates, export CSV for a date range", "Change fulfilment state (403), cancel, replenish stock"]],
      2, "The permission matrix is the scope in one picture. Two things to say out loud: the failures are distinct on purpose — 401 no session, 403 wrong role, "
         "404 an object you may not see, because telling a customer that someone else's order exists is itself a disclosure; and the delivery address is enforced in the response, not hidden in the template.",
      widths=[1.8, 5.0, 4.7], size=11)

# 03 -------------------------------------------------------------------------
section("Scope decisions", "Seven decisions that fixed the boundary",
        ["One warehouse; local deployment; seeded demo data only",
         "Cancellation is a state, not a delete — history survives",
         "One shipment per order, enforced by a unique constraint",
         "Driver assignment opens at shipping and locks at pickup",
         "Export: two date fills and one click, inside the three-interaction budget"],
        3, "Each decision carries the date of the meeting that made it, and each one is a decision rather than an omission. "
           "Excluded at kickoff: payments, self-registration, OAuth or MFA, real carrier and GPS, multi-warehouse stock, returns and procurement. "
           "The risk register records the boundary from both sides: two accepted risks and two schedule risks.")

# 04 -------------------------------------------------------------------------
table("Process", "Eight increments, each closed by a review or a test run",
      ["Increment", "Trigger", "Closed by", "Version"],
      [["Planning, 9–11 Oct", "kickoff", "scope, roles, API contract", "v0.1"],
       ["17 Oct review", "plan against the FR table", "repeat submission and missing ledger found", "v0.2"],
       ["Confirmation, 26–28 Oct", "row-2 defects", "atomic confirm, 409, ledger row", "v0.3.1"],
       ["Integration, 1 Nov", "role flows isolated", "three role flows end to end", "v0.4.0"],
       ["Driver, privacy, 2 Nov", "driver and privacy suites missing", "both suites pass", "v0.4.1"],
       ["Diagram review, 10–11 Nov", "lecturer critique", "figures redrawn, behaviour unchanged", "v0.4.1"],
       ["Export, 11 Nov", "four interactions", "export in three", "v0.4.2"],
       ["CI health, 11–12 Nov", "no test covered CI outcomes", "two regression tests, 36 → 38", "v0.4.2"]],
      4, "An increment opens on a trigger and closes on evidence; only increments that change behaviour cut a baseline, which is why the diagram review keeps v0.4.1 and the CI-health work keeps v0.4.2. "
         "The 17 October review is the one that failed: a repeat submission could confirm twice. That is the defect the whole design turns on.",
      widths=[3.3, 3.1, 4.1, 1.0], size=11)

# 05 -------------------------------------------------------------------------
table("Requirements", "Functional requirements: criterion and the test that checks it",
      ["ID", "Priority", "Observable criterion", "Test suite"],
      [["FR-01", "Must", "≥1 order line; total = Σ price × qty; stock unchanged", "foundation"],
       ["FR-02", "Must", "seven transitions; cancel at CONFIRMED restocks, at CREATED not; a repeat returns 409", "orders, cancel"],
       ["FR-03", "Must", "unique order and shipment numbers; cross-customer 404", "chain"],
       ["FR-04", "Must", "one ledger row per movement; alert while stock < threshold", "inventory"],
       ["FR-05", "Must", "one notification per event; unread count matches", "notifications"],
       ["FR-06", "Should", "aggregates and CSV over the same range", "reports"],
       ["FR-07", "Must", "session per route; role gate; scrypt, HttpOnly, CSRF", "auth"],
       ["FR-08", "Must", "driver assigned after shipping, locked at pickup", "driver"]],
      5, "Every functional requirement names the test that would fail it, so the requirements table is also the traceability spine. "
         "Priorities are MoSCoW. FR-02 is the one to read aloud: seven legal transitions, cancellation restores stock exactly once, and a repeat confirmation returns 409 with nothing changed.",
      widths=[0.9, 1.1, 6.6, 2.9], size=11)

# 06 -------------------------------------------------------------------------
section("Requirements", "Non-functional requirements: measure, then measure it",
        ["NFR-01 API p95 ≤ 2 s over 30 samples per endpoint — measured 3.2–13.6 ms",
         "NFR-01 first paint p95 ≤ 3 s over 3 paints — measured 64–96 ms",
         "NFR-02 baselines cut only from green runs; every commit's manifest verified",
         "NFR-03 delivery address readable only by the assigned driver",
         "NFR-04 ≤3 in-app interactions per core operation (navigation excluded)",
         "NFR-05 every increment closes on a recorded review or test run"],
        6, "The non-functional requirements are where projects usually cheat, so each one has a measure and a place it was measured. "
           "Note the honesty of the sample sizes: thirty API samples, three page paints, on the demo host that the scope defines. "
           "The interaction budget is the one that later found a real defect in our own export.")

# 07 -------------------------------------------------------------------------
section("Specification", "One worked example: the low-stock boundary",
        ["Creating an order does not move stock; confirmation reserves it",
         "Alert appears while stock < threshold, disappears at exactly the threshold",
         "Test values: 4 (alert), 5 (no alert), 6 (no alert) — a boundary, not a sample",
         "Replenishment writes STOCK_REPLENISH with the acting operator; no delete, no overwrite",
         "Short stock at confirmation rolls back the whole transaction and returns 409"],
        7, "This is the slide that shows what a specification is for. The rule is not 'warn when stock is low'; it is strictly less than the threshold, tested at four, five and six. "
           "Two failures are designed into the path: a stale reservation when someone else confirms first, and a short stock at confirmation — both roll back, neither leaves a partial write.")

# 08 -------------------------------------------------------------------------
figure("Models · 1 of 6", "Who may act: the use-case model", FIG / "usecase-uml.png",
       "Figure 1. Four actors outside the boundary, thirteen goals inside, one «include» for sign-in and one «extend» for the driver's update.",
       8, "Four actors outside, thirteen goals inside. The «include» is sign-in: every goal that needs a session includes it, which is why the login route is not a goal of its own. "
          "The «extend» is the driver's update extending the task list at the extension point where a delivery is selected. Associations are responsibility: a line means that actor may start that goal.",
       bullets=["Actors sit outside the system boundary", "Association = responsibility", "«include» = required sub-goal", "«extend» = optional extension"])

# 09 -------------------------------------------------------------------------
figure("Models · 2 of 6", "What changes: the state machine", FIG / "state-machine.png",
       "Figure 2. Seven states, seven transitions; stock moves on exactly two edges — reservation at confirmation, release at cancellation.",
       9, "Seven states, seven transitions, and the figure names the stock effect on every edge — a state diagram that does not say what changes is decoration. "
          "Stock moves on exactly two edges: down when an order is confirmed, up when a confirmed order is cancelled. Shipping never deducts again, which is the rule most inventory bugs break.",
       bullets=["Stock reserved at CONFIRMED", "Released only on cancellation", "Cancellation is a state, never a delete", "Illegal edges return 409"])

# 10 -------------------------------------------------------------------------
figure("Models · 3 of 6", "What the data must hold: the class model", FIG / "class-diagram.png",
       "Figure 3. Multiplicity at both ends; one order owns 1..* items, one shipment owns 0..* tracking events.",
       10, "Multiplicity is read from both ends: one order owns one or more items; one shipment owns zero or more tracking events; a shipment belongs to exactly one order because orderId is unique. "
           "The two diamonds are compositions — delete the order and its items go with it. Roles are an enumeration on User, not four subclasses, because authorisation differs by route, not by type.",
       bullets=["Multiplicity from both ends", "Two compositions", "Roles as an enumeration", "Shipment.orderId unique"])

# 11 -------------------------------------------------------------------------
figure("Models · 4 of 6", "What one confirmation does: the sequence", FIG / "sequence-diagram.png",
       "Figure 4. One confirmation, two returns: the alt frame covers the guarded claim and the 409 path only.",
       11, "Four lifelines: staff, route handler, domain module, persistence. The handler owns the transaction; the domain module decides; Prisma writes. "
           "The alt frame is the whole point: either the claim succeeds and the status, ledger row and notification commit together, or nothing happens and the caller receives 409.")

# 12 -------------------------------------------------------------------------
figure("Models · 5 of 6", "How work flows: the activity diagram", FIG / "activity-fulfilment.png",
       "Figure 5. Fulfilment with two decision nodes and two cancellation edges; the only two edges that move stock are marked.",
       12, "The activity diagram answers a different question from the sequence: not what happens inside one request, but how the work moves between roles. "
           "Two decisions — stock short at creation, and a repeat or short stock at confirmation — and two cancellation edges, which are the only edges that touch stock.")

# 13 -------------------------------------------------------------------------
figure("Models · 6 of 6", "Where the boundary sits: the architecture", FIG / "architecture.png",
       "Figure 6. Pages, handlers, domains, persistence; the transaction boundary is drawn inside the handler layer.",
       13, "Four layers: pages render, handlers authorise and own the transaction, domain modules hold the rules, Prisma over SQLite persists. "
           "The interesting decision is where the transaction boundary sits, and it sits in the handler on purpose — that placement is what makes the 409 path true under two simultaneous requests.")

# 14 -------------------------------------------------------------------------
table("Design", "Decisions, and the alternatives we rejected",
      ["Decision", "Chosen", "Rejected, and why"],
      [["Confirmation", "One transaction: guarded claim, status write, ledger row, notification", "Deduct at creation — an abandoned order would hold stock nobody can sell"],
       ["Repeat submit", "409 from a conditional write", "200 with a warning body — a client cannot tell that from success"],
       ["Lifecycle", "One transition table read by code and tests", "Scattered if-statements — the illegal edge ships eventually"],
       ["Assignment", "Staff assign or reassign only between shipping and pickup", "Assign at shipment creation — staff could not correct a wrong driver"],
       ["Sessions", "scrypt hash, SHA-256 token, HttpOnly cookie, CSRF token, role per route", "A demo header — it cannot be revoked, and it is not a session"]],
      14, "Six decision records, each with the alternatives we rejected. Three of these rejections were mine, overturned by evidence: deduct-at-creation, "
          "the warning body on a repeat, and an assignment fixed at shipment creation. The register of nine reversals is in the repository, signed.",
      widths=[1.9, 4.9, 4.7], size=11)

# 15 -------------------------------------------------------------------------
section("Verification", "Four levels, all automatic, all on every push",
        ["38 unit tests — the transition table and order totals (4 files)",
         "140 integration tests over the API (14 files, one throwaway database per run)",
         "2 integrity checks — packaged tree vs SHA-256 manifest; guarded reset",
         "26 Playwright browser checks — 20 operations + 6 cross-cutting",
         "Cross-cutting: validation errors, expired sessions, interface failures"],
        15, "This is the part we are proudest of and the part easiest to fake, so it is the part with the most evidence. Unit tests pin the transition table; integration tests start from the delivered schema, "
           "not from a dev database; integrity checks compare the packaged tree to its manifest; and the browser suite drives the real interface. Every push runs all four.")

# 16 -------------------------------------------------------------------------
section("Validation", "Eleven operations, six tasks, sixty-four attempts",
        ["11 core operations walked end to end, each within 3 interactions (NFR-04)",
         "The six user tasks are built from those operations",
         "Our QA pair — Chung Ngon Man and Li Mu Qiu — not external users",
         "32 attempts each, 64 total, all unaided",
         "Median 2.1 minutes per session, 24 seconds per attempt"],
        16, "Validation is not verification: it exercises the delivered system, not the specification. The walkthrough record shows eleven operations inside the interaction budget. "
           "Then two of our own QA members ran six tasks, 64 attempts, all unaided — and say plainly that these are team members, not customers. "
           "The protocol, the per-attempt rows and the summarising script are all in the repository, so the numbers can be reproduced.")

# 17 -------------------------------------------------------------------------
table("Evolution", "Three requirement changes, nine of our own proposals overturned",
      ["Change", "Source", "Disposition"],
      [["Stock effects filed under FR-04", "review, 17 Oct", "moved to FR-02 — the transition owns the effect"],
       ["Diagrams drew the wrong rule", "lecturer, 10–11 Nov", "six models redrawn against code"],
       ["Export took four interactions", "issue #15, 11 Nov", "combined control measured four too; direct export adopted at three"],
       ["CI outcomes untested", "review, 11 Nov", "two regression tests; unit suite 36 → 38"],
       ["NFR-01/02 assumed hosting", "revision log", "restated for the demo host and baseline-level CI"]],
      17, "Change is normal, so each change is costed and recorded. The export row is the best example: our first proposal was a combined filter-and-export control, "
          "which sounds like two interactions; we measured it and it was still four, so we rejected our own design rather than defend it. "
          "Nine reversals in total are recorded, three of them mine.")

# 18 -------------------------------------------------------------------------
section("Risk and evidence", "Ten risks, and one index to every claim",
        ["RK-03 test week (24 November) and RK-06 coursework peak (October) moved increments",
         "Test week carried acceptance and documentation only — no new feature",
         "Evidence index: closures, CI runs, logs, session rows, reviews, minutes",
         "Baselines v0.1 → v0.4.2; submission gate resolves links and checks the manifest",
         "Self-review lists what a hostile reader will find — before they find it"],
        18, "Two schedule risks did the real damage to the plan, and the mitigation was a rule rather than optimism: in test week we ran acceptance and documentation and started nothing new. "
           "Everything a viewer might want to check is behind one index page, and the self-review document lists the criticisms we could not fix — in-team validation and loopback performance — so nobody has to discover them.")

# 19 -------------------------------------------------------------------------
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(1, 0, 0, W, H)
bg.fill.solid(); bg.fill.fore_color.rgb = INK; bg.line.fill.background()
text(s, Inches(0.9), Inches(2.1), Inches(11.5), Inches(1.2), ["Trace the requirement. Test the behaviour."],
     size=40, colour=WHITE, bold=True)
text(s, Inches(0.9), Inches(3.5), Inches(11.0), Inches(1.2),
     ["935 words of report · 8 increments · 13 use cases · 7 states",
      "38 unit · 140 integration · 2 integrity · 26 browser · 64 unaided attempts"], size=18,
     colour=RGBColor(0xD6, 0xE4, 0xEC))
text(s, Inches(0.9), Inches(5.4), Inches(11.0), Inches(1.2),
     ["github.com/Et1enneee/comp3500-logistics", "Every number on these slides resolves to a file in that repository."],
     size=13, colour=RGBColor(0xB9, 0xCB, 0xD6))
notes(s, "Close on the line, not on thanks. One number the viewer can go and check: the integration log says 140 tests, 140 passed. "
         "Then stop talking; a recorded presentation that ends cleanly is easier to mark than one that trails off.")


# ---------------------------------------------------------------- full script
# The notes above are placeholders for editing; this block is the recording
# script: roughly 140 words per slide, which is 19–21 minutes at a measured
# pace and leaves room for pauses on the figures.
NOTES = {
1: "Open with the claim, not a greeting. In one sentence: this project can show, for any decision, the requirement it serves, the test that checks it, and the artifact that proves it. "
   "Then say what the system is: one warehouse, four roles, a local Next.js application over Prisma and SQLite with seeded demo data. Say what it is not, early, because that is the first question a marker asks: "
   "no payments, no second warehouse, no public registration, no real carrier. Everything on the following slides resolves to a file in the repository named at the bottom.",
2: "This matrix is the scope in one picture. Read one row aloud — the customer may create, track and cancel before picking, and may not read another customer's order. "
   "Two design points are worth the pause. The failures are distinct on purpose: no session is 401, a wrong role is 403, and an object you may not see is 404, because telling a customer that someone else's order exists is itself a disclosure. "
   "And least privilege is enforced in the response body, not hidden in the template: staff responses omit the delivery address and the customer's identity entirely.",
3: "Seven decisions fixed the boundary, and each carries the date of the meeting that made it. One warehouse. Local deployment. Seeded data only. Cancellation as a state, not a delete, so history survives. "
   "One shipment per order, enforced by a unique constraint rather than a convention. A driver assignment that opens at shipping and locks at pickup. And an export that fills two dates and clicks once. "
   "What was excluded at kickoff: payments, self-registration, OAuth or MFA, real carrier and GPS, multi-warehouse stock, returns and procurement. The risk register records the boundary from both sides.",
4: "Eight increments. Each opens on a recorded trigger and closes on a review record or a test run — that is the rule we held ourselves to, and it is the reason the history is checkable. "
   "Only increments that change behaviour cut a baseline, which is why the diagram review keeps v0.4.1 and the CI-health work keeps v0.4.2. "
   "The seventeenth of October review is the one that failed: a repeated submission could confirm an order twice. That single defect is what the whole confirmation design answers.",
5: "Every functional requirement names the test that would fail it, so this table is also the traceability spine. Priorities are MoSCoW. "
   "Read FR-02 aloud, because it is the hardest one: seven legal transitions, cancellation restores stock exactly once and only from a confirmed order, and a repeat confirmation returns 409 with nothing changed. "
   "Notice that the criterion is observable. We did not write 'the system keeps stock consistent'; we wrote what a test can assert, which is one ledger row per movement and a guarded claim.",
6: "The non-functional requirements are where projects usually cheat, so each one has a measure and a place it was measured. Thirty API samples per endpoint gave a p95 between 3.2 and 13.6 milliseconds against a two-second budget. "
   "Three page paints gave 64 to 96 milliseconds against three seconds. The sample sizes are stated because that is the honest version: thirty for the API, three for the paints, on the demo host the scope defines. "
   "The interaction budget — three interactions per core operation — later found a real defect in our own export.",
7: "This is what a specification is for. The rule is not 'warn when stock is low'; it is strictly less than the threshold, and it is tested at four, five and six so the boundary is exercised rather than sampled. "
   "Replenishment writes a positive ledger row with the acting operator, and there is no delete and no overwrite anywhere on that path. "
   "Two failures are designed in: a stale reservation when someone else confirms first, and short stock at confirmation. Both roll the transaction back and return 409; neither leaves a partial write behind.",
8: "Four actors outside the boundary, thirteen goals inside. The «include» is sign-in: goals that need a session include it, which is why login is not a goal of its own. "
   "The «extend» is the driver's update extending the task list at the extension point where a delivery is selected. "
   "Associations are responsibility: a line means that actor may start that goal. This figure also carries the coverage: the walkthrough record maps each goal to the browser check that exercises it.",
9: "Seven states, seven transitions, and the stock effect is named on every edge. A state diagram that does not say what changes is decoration. "
   "Stock moves on exactly two edges: down when an order is confirmed, up when a confirmed order is cancelled. Shipping never deducts again — that is the rule most inventory bugs break. "
   "Cancellation is a terminal state rather than a delete, so the history a customer saw stays true, and an illegal edge is refused with 409 rather than silently ignored.",
10: "Multiplicity is read from both ends: one order owns one or more items, one shipment owns zero or more tracking events, and a shipment belongs to exactly one order because orderId is unique. "
   "The two diamonds are compositions: delete the order and its items go with it. "
   "Roles are an enumeration on User rather than four subclasses, and that is a deliberate modelling choice: authorisation differs by route, not by type, so a class hierarchy would add structure without adding behaviour.",
11: "Four lifelines: staff, route handler, domain module, persistence. The handler owns the transaction, the domain module decides, Prisma writes. "
   "The alt frame is the whole point of the figure: either the guarded claim succeeds and the status, ledger row and notification commit together, or nothing happens and the caller receives 409. "
   "That is what makes the rule true under two simultaneous requests, and it is why the integration suite can test the failure rather than the intention.",
12: "The activity diagram answers a different question from the sequence: not what happens inside one request, but how the work moves between roles. "
   "Two decisions — stock short at creation, and a repeat or short stock at confirmation — and two cancellation edges, one from created and one from confirmed. "
   "Only the confirmation and the confirmed cancellation touch stock, which is the same rule the state machine states, seen from the workflow side.",
13: "Four layers: pages render, handlers authorise and own the transaction, domain modules hold the rules, Prisma over SQLite persists. "
   "The interesting decision is where the transaction boundary sits, and it sits in the handler on purpose — that placement is what makes the 409 path true under concurrency. "
   "The cost is that handlers are fatter than a purist would like; we accepted that in exchange for one transactional owner per request, and the decision record states the trade.",
14: "Six decision records, each with the alternatives we rejected, because a decision without a rejected alternative is usually a preference. "
   "Three of these rejections were mine, overturned by evidence: deducting stock at creation, returning a warning body on a repeat, and fixing the driver at shipment creation. "
   "The register of nine reversals is in the repository with who proposed, who overturned, and what evidence did it — including the export control we designed, measured at four interactions, and then rejected.",
15: "This is the part easiest to fake, so it is the part with the most evidence. Thirty-eight unit tests pin the transition table and totals. One hundred and forty integration tests start from the delivered schema, not a dev database. "
   "Two integrity checks compare the packaged tree to its SHA-256 manifest and refuse a destructive reset without an explicit variable. Twenty-six browser checks drive the real interface. "
   "All four levels run automatically on every push, and the appendix of the report lists the log each one wrote.",
16: "Validation is not verification: it exercises the delivered system, not the specification. Eleven operations were walked end to end, each inside three interactions, and the six user tasks are built from those operations. "
   "Then two testers ran the tasks thirty-two times each. Say plainly that they are our own QA pair, not external users — that is the limitation, and it is in the report. "
   "Sixty-four attempts, all unaided, median two point one minutes per session and twenty-four seconds per attempt; the rows and the script are in the repository, so it can be recomputed.",
17: "Change is normal, so every change is costed and recorded. The export row is the best example: our first proposal was a combined filter-and-export control, which sounds like two interactions; we measured it and it was still four. "
   "We rejected our own design rather than defend it, and shipped a direct selected-date export at three. The CI row is the second: two regression tests took the unit suite from thirty-six to thirty-eight. "
   "Nine reversals are recorded in total, three of them mine.",
18: "Two schedule risks did the real damage to the plan: the test week on the twenty-fourth of November, and the October coursework peak. The mitigation was a rule rather than optimism — in test week we ran acceptance and documentation and started nothing new. "
   "Everything a viewer might want to check sits behind one evidence index. And the self-review lists the criticisms we could not fix — in-team validation and loopback performance — so that nobody has to discover them for us.",
19: "Close on the line, not on thanks: trace the requirement, test the behaviour. Give one number the viewer can go and check — the integration log says one hundred and forty tests, one hundred and forty passed. "
   "Then stop. A recorded presentation that ends cleanly is easier to mark than one that trails off into questions nobody asked.",
}

ADDS = {
1: "Say the time budget out loud: about twenty minutes, and the last slide tells the viewer where to check us. If the recording runs short, the two slides to slow down on are the state machine and the test evidence, because those are the two a marker is most likely to challenge.",
2: "If asked who decides what a staff member may see, the answer is the projection in the handler and the test that fails when the address appears in the response. The interface never decides anything; it only renders what the server was willing to send.",
3: "If a marker asks why cancellation is not a delete: because the ledger and the customer's history must still add up after the fact. A delete would break both, and the audit trail is the product here, not a side effect.",
4: "Each review record names the chair, the recorder, the findings and the exit criterion, so 'closed' is a fact rather than a claim. If you only show one artifact from the process, show that record.",
5: "The suite name in the last column is the file that goes red when the criterion stops holding. That is the whole traceability argument in one sentence: a requirement without a failing test is a wish.",
6: "If someone asks why not five nines: because the deployment is a demo host, and a budget measured somewhere the system never runs is decoration. The scope note says local; the measurement says local; the report says both.",
7: "The replenishment path shows the same decision made early: an append-only ledger with no update and no delete, so every stock number can be reconstructed from rows rather than trusted from a field.",
8: "If the question is why thirteen goals and not twenty: each goal maps to a route and a check, and a goal without a route would be a promise. Scope discipline is easier to see in a use-case figure than in a paragraph.",
9: "One consequence worth saying: because cancellation is a state, the customer's timeline stays legible after the fact, and the ledger still balances. A cancel button that deleted rows would look simpler and explain less.",
10: "If asked why roles are not modelled as subclasses: the four roles share every field and differ only in what they may do, which is authorisation, not type. A hierarchy would have added structure and no behaviour.",
11: "Point at the 409 arrow when you say it. The failure is a designed outcome, not an exception: the handler returns it deliberately, and the integration suite asserts it rather than tolerating it.",
12: "The two cancellation edges are also where the ledger gets its positive row, which is why the activity view and the state view tell the same story from opposite directions.",
13: "The trade is explicit and worth admitting: handlers are fatter than a purist would like, in exchange for exactly one owner of the transaction per request. That is a decision, not an accident.",
14: "A rejected alternative is the cheapest documentation a team can write, because it stops the same argument from coming back in week nine. We wrote six of them and referred to them in reviews.",
15: "If asked what the browser suite would miss: concurrency, which is why the integration suite owns the races, and why the two suites are not interchangeable. Each level answers a question the others cannot.",
16: "Ask the viewer to open the session rows while you speak. The median is recomputable in one command, and a number that can be recomputed is worth more than a number that sounds impressive.",
17: "The lesson we would carry to another project: measure your own proposal before defending it. The export control was ours, it was plausible, and it was wrong by one interaction.",
18: "Say what we would do differently: hand work over earlier, and kill our own proposals sooner. The confirmation boundary is the example - the lead wrote the failing test and then had to stop and let its owner implement it.",
}
for key, extra in ADDS.items():
    NOTES[key] = NOTES[key] + " " + extra


ADDS2 = {
2: "The matrix also ends arguments later: when a role question comes up in a review, the answer is a cell in this table rather than a discussion about intent.",
4: "Two of these increments changed no behaviour at all, and saying that out loud is part of the discipline: documentation and tests still had to close on evidence.",
6: "The numbers live in one JSON file per run with the environment recorded beside them, so a later reader can tell whether the machine changed or the code did.",
8: "The coverage map is the bridge between this figure and the browser suite: every goal names the check that exercises it, and every check names the goal it proves.",
11: "If the question is where the ledger row is written, it is inside the same transaction as the status write, which is what makes a partial confirmation impossible.",
15: "The integrity check is the one people skip: it does not test behaviour, it tests that what we shipped is what we built, which is a different failure mode entirely.",
16: "One honest limit: the protocol measures a system with seeded data and fictional addresses, so it says nothing about a warehouse with ten thousand live orders.",
18: "The evidence index is deliberately boring: one page, every artefact, one line each, so a reader can walk from a claim to a file without asking us anything.",
}
for key, extra in ADDS2.items():
    NOTES[key] = NOTES[key] + " " + extra

TOTAL = sum(len(v.split()) for v in NOTES.values())
for index, slide in enumerate(prs.slides, start=1):
    if index in NOTES:
        slide.notes_slide.notes_text_frame.text = NOTES[index]

prs.save(OUT)
print("deck:", OUT.relative_to(ROOT), "slides:", len(prs.slides._sldIdLst), "script words:", TOTAL, "≈", round(TOTAL/135, 1), "minutes at 135 wpm")
