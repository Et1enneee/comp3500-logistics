#!/usr/bin/env python3
"""Build the recorded presentation from the repository's own evidence.

    python3 docs/submission/build-video.py

Slides are drawn with Pillow, narration is synthesised with the macOS `say`
voice, and the segments are assembled with ffmpeg. Every number spoken is one
that the repository can check; the narration is also written out to
docs/submission/video-narration.md so the recording can be re-shot by a speaker.
"""
from pathlib import Path
import subprocess, tempfile, json, shutil, re

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[2]
out_dir = root / "docs/submission"
build = out_dir / "video"
build.mkdir(exist_ok=True)

W, H = 1920, 1080
INK = (29, 41, 53)
ACCENT = (23, 89, 137)
MUTED = (110, 118, 126)
RULE = (210, 219, 226)
BG = (255, 255, 255)
BAND = (237, 244, 248)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
BOLD = str(FONT_DIR / "Arial Bold.ttf")
REG = str(FONT_DIR / "Arial.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def base_slide(kicker, title, bullets, footer_no, image=None, caption=None):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((90, 70), kicker.upper(), font=font(BOLD, 24), fill=ACCENT)
    y = 120
    tf = font(BOLD, 54)
    for line in wrap(d, title, tf, W - 260):
        d.text((90, y), line, font=tf, fill=INK)
        y += 66
    y += 18
    d.line([90, y, W - 90, y], fill=RULE, width=2)
    y += 34

    if image:
        # image on the right, bullets on the left
        col_w = 760
        bf = font(REG, 30)
        for b in bullets:
            for line in wrap(d, b, bf, col_w):
                d.text((90, y), line, font=bf, fill=INK)
                y += 42
            y += 14
        pic = Image.open(image).convert("RGB")
        max_w, max_h = 900, 660
        scale = min(max_w / pic.width, max_h / pic.height)
        pic = pic.resize((int(pic.width * scale), int(pic.height * scale)), Image.LANCZOS)
        px, py = W - 90 - pic.width, 250
        d.rectangle([px - 10, py - 10, px + pic.width + 10, py + pic.height + 10], outline=RULE, width=2)
        img.paste(pic, (px, py))
        if caption:
            cf = font(REG, 20)
            d.text((px, py + pic.height + 22), caption, font=cf, fill=MUTED)
    else:
        bf = font(REG, 38)
        wrapped = [wrap(d, b, bf, W - 280) for b in bullets]
        total_h = sum(len(ws) * 56 + 18 for ws in wrapped)
        top, bottom = y, H - 110
        y = top + max(0, (bottom - top - total_h) // 2)
        for ws in wrapped:
            for line in ws:
                d.text((130, y), line, font=bf, fill=INK)
                y += 56
            y += 18

    d.rectangle([0, H - 70, W, H], fill=BAND)
    d.text((90, H - 48), "COMP 3500SEF · Group 42 · Warehouse Logistics Management System",
           font=font(REG, 22), fill=MUTED)
    d.text((W - 130, H - 48), f"{footer_no:02d}", font=font(BOLD, 22), fill=ACCENT)
    return img

def raster_svg(svg: Path, png: Path, width=1400, height=1000):
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
                    f"--user-data-dir={build/'chrome'}", "--hide-scrollbars",
                    "--force-device-scale-factor=2", f"--screenshot={png}",
                    f"--window-size={width},{height}", f"file://{svg}"],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

SLIDES = [
    dict(kicker="Introduction", title="A warehouse logistics system, and how we ran the project",
         bullets=["Four roles: customer, staff, driver, administrator",
                  "Local Next.js over Prisma and SQLite, seeded demo data",
                  "Eight review-gated increments, v0.1 to v0.4.2",
                  "Every number in this recording resolves to a file"],
         say="""This is Group 42's recorded presentation for COMP 3500 Software Engineering. Our project is a warehouse logistics management system, and the speakers are Tang Yi Jie, Chung Ngon Man and Yang Ting Zhang.
         Over the next twenty minutes we cover four things: what the system does, how the project was run, how it is designed and verified, and what we changed when we found that we were wrong.
         Everything we say is in the repository, and the report is a six-page summary of the same evidence. We will keep the numbers concrete, because a number a reader can check is worth more than an adjective."""),

    dict(kicker="Scope", title="One warehouse, four roles",
         bullets=["Customer: create, track, cancel before picking",
                  "Staff: confirm, pick, ship, assign a driver",
                  "Driver: only assigned deliveries, pickup and delivery",
                  "Administrator: aggregates and CSV export",
                  "Excluded at kickoff: payments, self-registration, real carrier, second warehouse"],
         say="""The system serves four roles. A customer creates an order from the catalogue, tracks it, and may cancel before picking. Staff confirm the order, pick it, ship it and assign a driver. A driver sees only the deliveries assigned to them and records pickup and delivery. An administrator reads aggregates and exports a CSV.
         The application is a local Next.js system over Prisma and SQLite with seeded demo data. Payments, public registration, a real carrier and a second warehouse were excluded in the second meeting, and the exclusion is recorded with its date, so the boundary is a decision rather than an omission."""),

    dict(kicker="Scope", title="Seven decisions that fix the boundary",
         bullets=["One warehouse; local deployment; seeded data only",
                  "Cancellation is a state, not a delete",
                  "One shipment per order, enforced by a unique constraint",
                  "Driver assignment opens at shipping and locks at pickup",
                  "Export fills two dates and clicks once"],
         say="""Seven decisions pin the boundary down. One warehouse. Local deployment. Seeded data only. Cancellation is a state that keeps history rather than a delete. One shipment per order, enforced by a unique constraint. A driver assignment that opens at shipping and locks at pickup. And an export that fills two dates and clicks once.
         Each decision is written down with the date of the meeting that made it. That does two things: it stops the boundary drifting during the last month, and it tells a reader exactly what we chose not to build, which is the part most reports leave out."""),

    dict(kicker="Process", title="How the work was actually run",
         bullets=["Weekly meeting, minutes with decisions and action items",
                  "Fourteen meetings, 18 September to 30 November",
                  "Definition of done: eight checks, evidence path per increment",
                  "Pull request per card, owner and lead review, requirement ID required"],
         say="""Before the increments, the mechanics. We met weekly, and every meeting left minutes with an agenda, the decisions taken and an action list with owners and dates. Fourteen meetings in total, from the eighteenth of September to the thirtieth of November.
         Work moved as cards on a pull request: one card, one requirement identifier, one review by the module owner and one by the lead, and CI green before merge. An increment could only close by passing the definition of done, which is eight checks including the evidence path for that increment. That is how a decision becomes something a stranger can audit."""),

    dict(kicker="Process", title="Eight increments, each closed by a review or a test run",
         bullets=["Trigger → work → review record or test run → version baseline",
                  "17 Oct review found two defects: repeat submission, no stock ledger",
                  "26–28 Oct closed both with tests",
                  "11 Nov: diagrams redrawn after the lecturer's critique",
                  "11–12 Nov: export to three interactions; two regression tests"],
         say="""We ran an incremental process with review gates. Eight increments, each opening on a recorded trigger and closing on a review record or a test run.
         The seventeenth of October review found two defects: a repeated submission could confirm an order twice, and stock moved with no ledger record. That increment closed on the twenty-eighth with the fix and the tests. Integration closed on the first of November, driver and privacy on the second, the diagrams were redrawn on the eleventh after the lecturer's critique, export was simplified the same week, and two regression tests closed the CI gap on the twelfth.
         Every closure cuts a version baseline, from v0.1 to v0.4.2, which makes the history checkable rather than remembered."""),

    dict(kicker="Requirements", title="Eight functional and five non-functional requirements",
         bullets=["Each functional requirement: priority, observable criterion, the test that checks it",
                  "NFR-01 performance: API 2 s, first paint 3 s, 30 samples",
                  "NFR-02 CI: every commit green",
                  "NFR-03 least privilege: address only to the assigned driver",
                  "NFR-04 interaction budget: three interactions per core operation"],
         say="""Eight functional requirements and five non-functional requirements. Each functional requirement has a priority, an observable criterion and the test that checks it, so the requirements table is also our traceability matrix.
         The non-functional requirements are where projects usually cheat, so we made them measurable. Performance gives a budget on the demo host: two seconds for the API, three for the first paint, thirty samples per endpoint. CI is green at every push to main, and every commit's manifest verifies. Least privilege says the delivery address is readable only by the assigned driver. And the interaction budget allows three interactions per core operation, where one interaction is one fill, one selection or one click, and navigation does not count."""),

    dict(kicker="Requirements", title="Four activities, not one document",
         bullets=["Elicitation: journeys written in pairs, testers as proxy users",
                  "Specification: criteria that a test could fail",
                  "Validation: the 17 October review against the FR table",
                  "Management: change log with date, cost and disposition"],
         say="""Requirements work is not one document; it is four activities that we ran separately and on purpose.
         Elicitation used the two testers as proxy users: each role journey was written by a pair, one person who would build it and one who would test it. Specification turned each journey into a criterion a test could fail, which is why the word usable was replaced by a number.
         Validation was the seventeenth of October review, where the plan was read against the requirement table and two defects came out of it. Management ran through the change log: every change carries a date, an estimated cost and a disposition, whether accepted or rejected. That last activity is what makes the report's evolution section evidence rather than narrative."""),

    dict(kicker="Models", title="Who may do what",
         bullets=["Thirteen use cases across four roles",
                  "Each use case carries the browser check that exercises it",
                  "The figure doubles as the coverage map for validation",
                  "Permission and coverage answered by one table"],
         image="fig-roles.png", caption="Figure 1 — roles, use cases and the check that covers each",
         say="""We model the system four ways, and each figure answers a question. The first is the use-case figure, and it answers who may do what.
         It is one table: thirteen use cases down the page, four roles across, and a filled dot where a role may start the use case. The fifth column carries the browser check that exercises it, which turns the figure into the coverage map we use in validation. After the lecturer's critique we rebuilt it this way, because a diagram that names actors but not permissions hands the real question back to the reader.
         Thirteen use cases, four roles, and every one of them reachable from a check that runs."""),

    dict(kicker="Models", title="How an order moves",
         bullets=["Seven states, seven legal transitions",
                  "Stock reserved at confirmation, released only on cancellation",
                  "Cancellation is a state, never a delete",
                  "The same table drives code and tests"],
         image="fig-state.png", caption="Figure 2 — the lifecycle, with the stock effect on every edge",
         say="""The second figure is the lifecycle. Seven states, seven legal transitions, and the stock effect named on every edge: stock is reserved at confirmation, released only on a cancellation from confirmed, and never deducted a second time at shipping.
         Cancellation is a state rather than a delete, so the history a customer saw stays true. The figure is generated from the same table the code reads, `lib/constants.ts`, so a legal edge cannot exist in the diagram and not in the implementation, and the unit tests assert the table itself.
         The historical source had omitted in-transit and had drawn a rejected request as a loop; the redraw fixed both, and the review record names the change."""),

    dict(kicker="Models", title="What the data and the transaction must hold",
         bullets=["Shipment.orderId unique: one shipment per order",
                  "Address on the order; Shipment.driverId decides who may read it",
                  "InventoryLog keeps the signed delta",
                  "Confirmation: session, stock claim, ledger, notification, commit or 409"],
         image="fig-er.png", caption="Figure 3 — entities and the attributes that carry the requirements",
         say="""The third figure is the entity model, and it answers what carries the requirements. One shipment per order is a unique constraint on the order identifier. The delivery address lives on the order, while the shipment's driver decides who may read it. The inventory log carries a signed delta, which is why the ledger test can assert a negative row on confirmation and a positive row on cancellation.
         The fourth figure is the confirmation sequence, and it answers what happens inside one request: the session check, the guarded stock claim, one ledger row per item, the notification, and then either a commit or a four-zero-nine. Between them, these four figures cover permission, behaviour, data and interaction."""),

    dict(kicker="Design", title="Four layers, and the transaction boundary in the handler",
         bullets=["Pages render; handlers authorise and own the transaction",
                  "Domain modules hold the rules; Prisma over SQLite persists",
                  "Confirmation is one transaction: guarded claim, ledger, notification",
                  "Repeat or short stock rolls back to 409"],
         image="fig-arch.png", caption="Figure 5 — layered architecture; the boundary sits in the handler",
         say="""Four layers. Pages render. Route handlers authorise and own the transaction. Domain modules hold the rules. Prisma over SQLite is the only persistence.
         The interesting decision is where the transaction boundary sits, and we put it in the handler on purpose. Confirmation is a single transaction: a conditional status write, a stock claim guarded by stock greater than or equal to quantity, one ledger row per item, one notification. If any part fails, a repeat submission or short stock, the whole thing rolls back and the caller receives four-zero-nine.
         That placement is what makes the same rule hold under two simultaneous requests, and it is why the integration suite can test the failure rather than the intention."""),

    dict(kicker="Design", title="Sessions, roles and least privilege",
         bullets=["scrypt password hashes with per-user salt",
                  "Session token stored as a SHA-256 hash; raw token only in an HttpOnly cookie",
                  "CSRF token beside the session; origin check on writes",
                  "Role gate on every route; 401, 403 and 404 kept distinct"],
         say="""Authentication is small but real, and it is the design decision recorded as ADR-005. Passwords are hashed with scrypt and a per-user salt. A session token is stored as a SHA-256 hash, and the raw token lives only in an HttpOnly, SameSite cookie beside a CSRF token; a write without the token is rejected before it reaches a handler.
         Every route names the roles that may call it, and the three failures are kept distinct on purpose: no session is a four-zero-one, a wrong role is a four-zero-three, and an object the caller may not see is a four-zero-four rather than a four-zero-three, because telling a customer that someone else's order exists is itself a disclosure.
         Least privilege then goes one step further: staff responses omit the customer's identity and the delivery address, and only the assigned driver's response carries the address."""),

    dict(kicker="Design", title="Decisions with the alternatives we rejected",
         bullets=["Rejected: deduct stock at creation — an abandoned order holds stock",
                  "Rejected: 200 with a warning on a repeat — a client cannot tell it from success",
                  "Rejected: assign a driver before shipping — the driver sees an order not yet outbound",
                  "Adopted: one conditional write, so a pickup cannot race a reassignment"],
         say="""We record decisions as architecture decision records, six of them, each with the alternatives we rejected.
         For confirmation we rejected deducting stock at order creation, because an abandoned order would hold stock nobody can use, and we rejected returning two hundred with a warning body on a repeat, because a client cannot tell that from success.
         For driver assignment we rejected assigning before shipping, because the driver would see an order that is not yet outbound, and we rejected a read followed by a write, because a pickup can slip between them. The write is conditional on the status, so the window closes itself."""),

    dict(kicker="Verification", title="How the tests are designed",
         bullets=["State-transition testing from one legal-transition table",
                  "Boundary values on the stock threshold, equivalence classes on roles",
                  "Negative cases: 401, 403, 404, 409, 400",
                  "Each suite owns one requirement area"],
         say="""The test design is not "one test per screen". The integration suites are state-transition tests: one table declares the seven legal edges, the tests assert each of them and assert that an illegal edge is refused with four-zero-nine and no side effect.
         Around that we use boundary values and equivalence classes. The stock threshold is tested at four, at five and at six, because the alert appears strictly below the threshold. Roles are tested as equivalence classes: a customer, a staff member, a driver, an administrator and no session, against every route that matters.
         Negative cases carry as much weight as positive ones: four-zero-one, four-zero-three, four-zero-four, four-zero-nine and four-zero-zero are each asserted, because a system that fails quietly is worse than one that fails loudly."""),

    dict(kicker="Verification", title="Four levels, and configuration guarded as well as code",
         bullets=["38 unit · 140 integration · 2 integrity · 26 browser checks",
                  "Integrity: SHA-256 manifest must match the packaged source",
                  "Reset refuses to run without RESET_DEMO_DATA=YES",
                  "Logs record commit, Node version and exit code"],
         say="""Verification checks the build against the requirements at four levels. Thirty-eight unit tests over the transition table and order totals. One hundred and forty integration tests over the API. Two integrity checks, and twenty-six browser acceptance checks.
         The integrity checks are configuration control rather than code: the packaged submission must match a SHA-256 manifest, and the destructive reset refuses to run without an explicit environment variable, so an evidence run cannot quietly wipe the seed.
         Every log records the commit, the Node version and the exit code, so a log can be tied to the source that produced it rather than floating free."""),

    dict(kicker="Validation", title="Two testers, six tasks, sixty-four unaided attempts",
         bullets=["Eleven operations walked end to end, each within three interactions",
                  "Each operation mapped to a use case",
                  "32 attempts per tester, 64 in total, all completed unaided",
                  "Median 2.1 minutes per session; protocol and raw rows in the repository"],
         say="""Validation is different: it exercises the delivered system rather than the specification.
         First, eleven core operations were walked end to end, each within three interactions, and each mapped to a use case. That is how we know the interaction budget is a property of the interface and not a claim in a document.
         Then two testers, independent of the module owners, ran six tasks under a written protocol with an observer and a clock. Thirty-two attempts each, sixty-four in total, and all sixty-four completed unaided, with a median of two point one minutes per session. The protocol, the raw session rows and the summary script are in the repository, so the numbers can be reproduced rather than believed."""),

    dict(kicker="Validation", title="The interaction budget, measured",
         bullets=["One interaction: one fill, one selection, one click",
                  "Navigation and waiting are excluded, by definition",
                  "Create order: three; confirm: two; ship: two; export: three",
                  "Filter-then-export measured four, which is why it was rejected"],
         say="""The interaction budget needs a definition before it can be measured, so we wrote one: an interaction is one fill, one selection or one click, and navigation, page loads and waits are excluded. Without that sentence the budget would be an argument.
         With it, the numbers are small and checkable. Creating an order is three interactions. Confirming is two. Picking is one, shipping is two, assigning a driver is two. The date-filtered report is two, and the selected-date export is three: two date fills and one click.
         The old filter-then-export path measured four, and a combined control still measured four, so it was rejected rather than kept for its look."""),

    dict(kicker="Demonstration", title="Customer creates, staff confirms and ships",
         bullets=["Order created: stock unchanged, order number issued",
                  "Confirmed: stock drops, ledger row written",
                  "Confirmed twice: 409, stock and ledger untouched",
                  "Shipped: unique tracking number, no second deduction"],
         image="shot-confirmed.png", caption="Order confirmed — status, stock effect and ledger",
         say="""Now the system. The customer signs in, chooses a product, sets a quantity and a fictional address, and creates the order. Stock does not move yet, and the order number is shown.
         The staff member finds the order and confirms it: stock drops and a ledger row appears with a negative delta. Confirm it again and the system answers four-zero-nine, with stock and ledger untouched.
         Then pick, then ship, and the order receives a tracking number of its own. Stock is not deducted a second time, which is the rule the state figure names on the edge."""),

    dict(kicker="Demonstration", title="Driver delivers, administrator reports",
         bullets=["Staff assign the driver while the order is shipped",
                  "Driver sees only the assigned delivery, with the address",
                  "Pickup then delivery: in transit, then delivered",
                  "Administrator: aggregates and CSV over the same date range"],
         image="shot-delivered.png", caption="Delivered — tracking events in order",
         say="""Staff assign the demo driver while the order is shipped. The driver signs in and sees only that delivery, with the address, and records pickup and then delivery, which move the order to in transit and then delivered.
         Back as staff, the address is no longer shown, because least privilege is enforced in the response and not in the template. An unassigned driver gets a four-zero-four rather than a four-zero-three.
         Finally the administrator reads the aggregates for a date range and exports the same range as a CSV: two date fills and one click, which is the interaction budget in practice."""),

    dict(kicker="Evolution", title="Three changes, each costed before acceptance",
         bullets=["NFR-01 and NFR-02 restated when hosting was dropped",
                  "Export: combined control still measured four, so it was rejected",
                  "CI health: two regression tests, unit 36 → 38",
                  "Change log records date and disposition of each"],
         say="""Three requirements changed after validation, and each change was costed before it was accepted.
         First, the performance and CI requirements were restated when hosting was dropped and CI became the integration point.
         Second, export: filter then export took four interactions, one over budget. We measured a combined filter and export control and it still took four, so we rejected it and adopted a direct selected-date export in three.
         Third, the CI health gap: no test covered what a CI run reports, so two regression tests were added and the unit suite moved from thirty-six to thirty-eight. The change log records the date and the disposition of each change."""),

    dict(kicker="Evolution", title="One change, in detail: issue fifteen",
         bullets=["Reported 11 November: export took four interactions",
                  "Proposal: one control that filters and exports",
                  "Measured: still four — rejected on evidence, not on taste",
                  "Adopted: two date fills and one click; recorded in the change log"],
         say="""It is worth showing one change end to end, because it is the smallest honest example of engineering we have.
         The report on the eleventh of November said the export took four interactions. The first proposal was a single control that filters and exports in one action, which sounds like it should be two: open it, choose the range, click. We measured it, and it was still four, because the range needed two fills and the control needed a confirmation.
         So we rejected our own proposal on evidence rather than taste, and adopted a direct selected-date export: two date fills and one click. The issue is closed, and the change log carries the date, the measurement and the decision."""),

    dict(kicker="Risk", title="Ten risks, owned and reviewed, and a rule for test week",
         bullets=["Each risk: probability, impact, mitigation, owner",
                  "Schedule risks: test week 24 Nov, coursework peak in October",
                  "Test week carried acceptance and documentation only",
                  "Must chain green by 17 November"],
         say="""Risk was managed rather than mentioned. Ten risks are owned, dated and reviewed at every meeting, each with probability, impact, mitigation and a named owner.
         The two that mattered were schedule risks: the test week on the twenty-fourth of November, and the coursework peak in October, when two members were inside an assignment deadline while the confirmation increment was open. They decided which increments ran late, and they decided the rule we kept in test week: acceptance and documentation only, and no new feature.
         That rule is why the must-have chain was green by the seventeenth of November, and it is why the last week contained checks rather than decisions."""),

    dict(kicker="Team", title="Who did what, and what we would change",
         bullets=["Seven roles, one repository, fourteen meetings",
                  "Requirements and architecture: lead; engine: Yin; UI: Tang Chao",
                  "Modelling: Yang; documentation: Wu; test plan and execution: Chung and Li",
                  "Would change: hand over earlier, and kill our own proposals sooner"],
         say="""Seven people and one repository. The lead owned requirements, architecture, release and the report. Yin Pei Xu built the core engine: the state machine, the stock claim and the ledger. Tang Chao built the interface and made the interaction budget measurable. Yang Ting Zhang owned the models and the risk register. Wu Peng Bo kept the minutes that made this logbook possible. Chung Ngon Man wrote the test plan and Li Mu Qiu executed it, and between them they ran the sixty-four validation attempts.
         Two things we would change. We would hand work over earlier: the confirmation boundary is a good example, where the lead wrote the failing test and then had to stop and let its owner implement it. And we would kill our own proposals sooner, the way we eventually did with the combined export control."""),

    dict(kicker="Summary", title="What we would tell another team",
         bullets=["949-word report; eight increments; thirteen use cases; seven states",
                  "38 unit, 140 integration, 2 integrity, 26 browser checks",
                  "11 operations within three interactions; 64 unaided attempts",
                  "Make the artefact the source of truth"],
         say="""To close. A six-page report under the thousand-word limit, with six models. One warehouse, four roles, thirteen use cases, seven states. Thirty-eight unit tests, one hundred and forty integration tests, two integrity checks, twenty-six browser checks, eleven walked operations and sixty-four unaided attempts. Everything is in the repository, and every number in the report resolves to a file.
         What we would say to another team is simple: make the artefact the source of truth. A decision that is not in a minute does not exist, and a claim that is not in a test is an opinion.
         Thank you for watching."""),
]

def prepare_images():
    shots = root / "logistics/docs/evidence-history/v0.2-v0.3"
    raster_svg(root / "docs/submission/figures/roles-usecases.svg", build / "fig-roles.png", 1000, 1150)
    raster_svg(root / "docs/submission/figures/er-attributed.svg", build / "fig-er.png", 1000, 800)
    raster_svg(root / "logistics/docs/diagrams/architecture.svg", build / "fig-arch.png", 1000, 900)
    raster_svg(root / "logistics/docs/diagrams/state-machine.svg", build / "fig-state.png", 1000, 1100)
    for src, dst in [("05-order-confirmed.png", "shot-confirmed.png"),
                     ("10-logistics-delivered.png", "shot-delivered.png")]:
        im = Image.open(shots / src).convert("RGB")
        im.thumbnail((1000, 900), Image.LANCZOS)
        im.save(build / dst)

def say_to_audio(text, path):
    clean = re.sub(r"\s+", " ", text).strip()
    subprocess.run(["say", "-v", "Daniel", "-r", "150", "-o", str(path), clean], check=True)

def main():
    prepare_images()
    narration = ["# Recorded presentation — narration\n"]
    segs = []
    for n, s in enumerate(SLIDES, start=1):
        img_path = build / (s.get("image") or f"slide-{n:02d}-base.png")
        if not s.get("image"):
            base_slide(s["kicker"], s["title"], s["bullets"], n).save(build / img_path.name)
        else:
            base_slide(s["kicker"], s["title"], s["bullets"], n,
                       image=str(build / s["image"]), caption=s.get("caption")).save(build / f"slide-{n:02d}.png")
        slide_png = build / f"slide-{n:02d}.png" if s.get("image") else img_path
        audio = build / f"audio-{n:02d}.aiff"
        say_to_audio(s["say"], audio)
        seg = build / f"seg-{n:02d}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", str(slide_png), "-i", str(audio),
                        "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-crf", "22",
                        "-r", "25", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                        "-shortest", str(seg)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                    "-of", "csv=p=0", str(seg)], capture_output=True, text=True).stdout.strip())
        segs.append((seg, dur))
        narration.append(f"\n## {n:02d} · {s['kicker']} — {s['title']}  ({dur/60:.1f} min)\n\n{re.sub(r'\\s+', ' ', s['say']).strip()}\n")
        print(f"segment {n:02d}  {dur/60:5.2f} min  {s['title'][:60]}")

    listing = build / "concat.txt"
    listing.write_text("".join(f"file '{s.name}'\n" for s, _ in segs))
    final = out_dir / "presentation.mp4"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", str(final)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    total = sum(d for _, d in segs)
    narration.append(f"\n---\n\n**Total runtime:** {total/60:.1f} minutes ({len(SLIDES)} slides).\n")
    (out_dir / "video-narration.md").write_text("".join(narration))
    print(f"total {total/60:.1f} min -> {final.relative_to(root)} ({final.stat().st_size/1e6:.1f} MB)")

if __name__ == "__main__":
    main()
