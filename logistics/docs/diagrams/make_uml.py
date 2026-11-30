#!/usr/bin/env python3
"""Generate the UML figures the course asks for (L5): use case, class, activity.

    python3 logistics/docs/diagrams/make_uml.py

Plain SVG generated from source, so the figures are reproducible and print in
black and white. Each answers one question from the course map: who the actors
are and what they want; what the structure is and how many objects relate; what
the workflow does, including the two edges that move stock.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK, LINE, FILL, ACCENT, MUTED = "#1d2935", "#2b3a45", "#f4f7f9", "#175989", "#55606a"
DEFS = ('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#2b3a45"/>'
        '</marker></defs>')

def svg(w, h, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>', DEFS,
            f'<text x="{w/2}" y="30" font-family="Helvetica, Arial, sans-serif" font-size="18" font-weight="bold" fill="{INK}" text-anchor="middle">{title}</text>']

def t(x, y, s, size=12.5, anchor="middle", colour=INK, italic=False, weight="normal"):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x}" y="{y}" font-family="Helvetica, Arial, sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{colour}" text-anchor="{anchor}"{st}>{s}</text>')

def ln(x1, y1, x2, y2, dash=False, arrow=False, width=1.3):
    d = ' stroke-dasharray="6 5"' if dash else ''
    m = ' marker-end="url(#a)"' if arrow else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINE}" stroke-width="{width}"{d}{m}/>'

def path(d, dash=False, arrow=False, width=1.3):
    st = ' stroke-dasharray="6 5"' if dash else ''
    m = ' marker-end="url(#a)"' if arrow else ''
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{width}"{st}{m}/>'

def ell(cx, cy, label, pad=26):
    rx = pad + len(label) * 3.05
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.0f}" ry="24" fill="#ffffff" stroke="{LINE}" stroke-width="1.25"/>',
            t(cx, cy + 4.5, label, 12.5)], rx

def actor(x, y, label):
    return [f'<circle cx="{x}" cy="{y-32}" r="10" fill="#ffffff" stroke="{LINE}" stroke-width="1.4"/>',
            ln(x, y - 22, x, y + 6, width=1.4), ln(x - 14, y - 10, x + 14, y - 10, width=1.4),
            ln(x, y + 6, x - 12, y + 26, width=1.4), ln(x, y + 6, x + 12, y + 26, width=1.4),
            t(x, y + 46, label, 12.5, weight="bold")]

def act(x, y, w, label, h=44):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{FILL}" stroke="{LINE}" stroke-width="1.25"/>',
            t(x + w / 2, y + 28, label, 12.5)]

def dec(cx, cy, w=118, h=62):
    pts = f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}"
    return [f'<polygon points="{pts}" fill="#ffffff" stroke="{LINE}" stroke-width="1.25"/>']

# ---------------------------------------------------------------- use case
def use_case():
    s = svg(1000, 1000, "Use case diagram: four actors and their goals")
    s.append(f'<rect x="300" y="62" width="440" height="880" rx="10" fill="#fbfdfe" stroke="{ACCENT}" stroke-width="1.3"/>')
    s.append(t(520, 86, "Warehouse logistics system", 12.5, colour=ACCENT))

    rows = [("Sign in", 120), ("Create order", 205), ("Track order", 285), ("Read notifications", 365),
            ("Cancel order", 445), ("Confirm order", 525), ("Pick order", 605), ("Ship order", 685),
            ("Assign driver", 765), ("Manage inventory", 845)]
    pos = {}
    for name, y in rows:
        e, rx = ell(430, y, name)
        s += e
        pos[name] = (430, y, rx)
    right = [("View assigned deliveries", 300), ("Update delivery", 380), ("View reports", 845)]
    for name, y in right:
        e, rx = ell(620, y, name, pad=22)
        s += e
        pos[name] = (620, y, rx)

    s += actor(110, 220, "Customer")
    s += actor(110, 610, "Staff")
    s += actor(890, 340, "Driver")
    s += actor(890, 800, "Administrator")

    def assoc(ax, ay, name):
        x, y, rx = pos[name]
        ax2 = ax + 16 if ax < x else ax - 16
        s.append(ln(ax2, ay, x - rx - 2 if ax < x else x + rx + 2, y, width=1.05))

    for n in ["Sign in", "Create order", "Track order", "Read notifications", "Cancel order"]:
        assoc(110, 220, n)
    for n in ["Sign in", "Confirm order", "Pick order", "Ship order", "Assign driver", "Manage inventory"]:
        assoc(110, 610, n)
    for n in ["View assigned deliveries", "Update delivery"]:
        assoc(890, 340, n)
    assoc(890, 800, "View reports")

    # «include»: the operations that need a session include Sign in
    s.append(ln(430, 181, 430, 146, dash=True, arrow=True))
    s += [t(505, 168, "«include»", 11, italic=True)]
    # «extend»: a driver may extend viewing the task list with an update
    s.append(ln(620, 356, 620, 326, dash=True, arrow=True))
    s += [t(680, 345, "«extend»", 11, italic=True)]
    s += [t(520, 972, "Actors sit outside the boundary; thirteen goals inside. Creation does not move stock; confirmation reserves it.", 11.5, colour=MUTED)]
    return "\n".join(s + ['</svg>'])

# ------------------------------------------------------------- class diagram
def class_diagram():
    s = svg(1080, 880, "Class diagram: structure, multiplicity and composition")

    def cls(x, y, w, name, attrs):
        hh = 26 + 17 * len(attrs) + 6
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" fill="#ffffff" stroke="{LINE}" stroke-width="1.25"/>',
               f'<rect x="{x}" y="{y}" width="{w}" height="24" fill="{FILL}" stroke="{LINE}" stroke-width="1.25"/>',
               t(x + w / 2, y + 17, name, 13, weight="bold")]
        yy = y + 40
        for a in attrs:
            out.append(t(x + 9, yy, a, 11.5, anchor="start"))
            yy += 17
        return out, hh

    boxes = {
        "User": cls(40, 90, 220, "User", ["id : String", "email : String", "passwordHash : String", "role : Role"]),
        "Order": cls(330, 90, 250, "Order", ["id : String", "orderNumber : String", "status : OrderStatus", "totalCents : Int", "deliveryAddress : String?"]),
        "Shipment": cls(650, 90, 250, "Shipment", ["id : String", "orderId : String «unique»", "trackingNumber : String", "driverId : String?", "carrier : String"]),
        "OrderItem": cls(330, 320, 250, "OrderItem", ["id : String", "quantity : Int", "unitPriceCents : Int"]),
        "TrackingEvent": cls(650, 320, 250, "TrackingEvent", ["id : String", "shipmentId : String", "at : DateTime", "location : String"]),
        "Product": cls(330, 510, 250, "Product", ["id : String", "sku : String", "stock : Int", "lowStockThreshold : Int", "priceCents : Int"]),
        "Notification": cls(650, 510, 250, "Notification", ["id : String", "orderId : String", "type : String", "read : Boolean"]),
        "InventoryLog": cls(330, 700, 250, "InventoryLog", ["id : String", "delta : Int", "reason : String", "actorId : String?"]),
    }
    for v, _ in boxes.values():
        s += v
    H = {k: v[1] for k, v in boxes.items()}

    # User 1 -- 0..* Order
    s.append(ln(260, 110, 330, 110))
    s += [t(272, 102, "1", 11), t(326, 102, "0..*", 11, anchor="end"), t(296, 128, "places", 10.5, italic=True)]
    # Order 1 -- 0..1 Shipment
    s.append(ln(580, 110, 650, 110))
    s += [t(592, 102, "1", 11), t(646, 102, "0..1", 11, anchor="end"), t(614, 128, "fulfilled by", 10.5, italic=True)]
    # Order <>-- 1..* OrderItem  (composition; the diamond sits at the whole end)
    s.append(ln(455, 207, 455, 320))
    s.append(f'<polygon points="455,207 446,221 455,235 464,221" fill="{LINE}" stroke="{LINE}"/>')
    s += [t(440, 246, "1", 11, anchor="end"), t(440, 312, "1..*", 11, anchor="end"),
          t(470, 266, "composition", 10.5, anchor="start", italic=True)]
    # OrderItem 0..* -- 1 Product
    s.append(ln(455, 377, 455, 510))
    s += [t(440, 424, "0..*", 11, anchor="end"), t(440, 502, "1", 11, anchor="end"),
          t(470, 450, "refers to", 10.5, anchor="start", italic=True)]
    # Product 1 -- 0..* InventoryLog
    s.append(ln(455, 577, 455, 700))
    s += [t(445, 604, "1", 11, anchor="end"), t(445, 692, "0..*", 11, anchor="end")]
    # Shipment <>-- 0..* TrackingEvent
    s.append(ln(775, 207, 775, 320))
    s.append(f'<polygon points="775,207 766,221 775,235 784,221" fill="{LINE}" stroke="{LINE}"/>')
    s += [t(792, 232, "1", 11, anchor="start"), t(792, 312, "0..*", 11, anchor="start"),
          t(792, 254, "composition", 10.5, anchor="start", italic=True)]
    # Order 1 -- 0..* Notification, routed clear of the grid
    s.append(path("M 520 207 L 520 240 L 1010 240 L 1010 560 L 900 560"))
    s += [t(528, 228, "1", 11, anchor="end"), t(960, 552, "0..*", 11, anchor="end")]

    s.append(f'<rect x="40" y="700" width="250" height="118" rx="6" fill="#fbfdfe" stroke="{ACCENT}" stroke-width="1.1"/>')
    s += [t(52, 726, "Note — roles are an enumeration", 11.5, anchor="start", colour=ACCENT),
          t(52, 746, "CUSTOMER, STAFF, DRIVER, ADMIN", 11, anchor="start", colour=MUTED),
          t(52, 764, "on User, not four subclasses.", 11, anchor="start", colour=MUTED),
          t(52, 788, "Authorisation differs by route,", 11, anchor="start", colour=MUTED),
          t(52, 804, "so a hierarchy adds no behaviour.", 11, anchor="start", colour=MUTED)]
    s += [t(540, 856, "Multiplicity is read from both ends; the diamond marks the whole in a composition.", 11.5, colour=MUTED)]
    return "\n".join(s + ['</svg>'])

# ---------------------------------------------------------- activity diagram
def activity():
    s = svg(1000, 980, "Activity diagram: order fulfilment, including the two stock edges")
    cx = 560
    s.append(f'<circle cx="{cx}" cy="70" r="11" fill="{INK}"/>')
    s += act(cx - 120, 100, 240, "Create order")
    s += act(cx - 120, 176, 240, "Check stock and total")
    s += dec(cx, 270)
    s += act(730, 248, 230, "Reject with 400")
    s += act(cx - 120, 322, 240, "CREATED")
    s += act(cx - 120, 396, 240, "Confirm order")
    s += dec(cx, 490)
    s += act(730, 468, 230, "Roll back, return 409")
    s += act(cx - 120, 542, 240, "Reserve stock, write ledger")
    s += act(cx - 120, 616, 240, "Pick, then ship")
    s += act(cx - 120, 690, 240, "Assign driver")
    s += act(cx - 120, 764, 240, "Driver records delivery")
    s.append(f'<circle cx="{cx}" cy="866" r="13" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<circle cx="{cx}" cy="866" r="8" fill="{INK}"/>')

    for y1, y2 in [(81, 100), (144, 176), (220, 239), (301, 322), (366, 396), (440, 459),
                   (521, 542), (586, 616), (660, 690), (734, 764), (808, 853)]:
        s.append(ln(cx, y1, cx, y2, arrow=True))
    s.append(ln(619, 270, 730, 270, arrow=True)); s += [t(660, 258, "stock short", 11, anchor="start")]
    s.append(ln(619, 490, 730, 490, arrow=True)); s += [t(650, 478, "repeat or short", 11, anchor="start")]
    s += [t(572, 312, "ok", 11, anchor="start")]

    s += act(60, 322, 240, "Cancel from CREATED")
    s += act(60, 396, 240, "CANCELLED, no restock", h=44)
    s.append(ln(440, 344, 300, 344, dash=True, arrow=True)); s += [t(370, 334, "customer", 10.5, italic=True)]
    s.append(ln(180, 366, 180, 396, arrow=True))
    s += act(60, 542, 240, "Cancel from CONFIRMED")
    s += act(60, 616, 240, "CANCELLED, stock released")
    s.append(ln(440, 564, 300, 564, dash=True, arrow=True)); s += [t(362, 554, "customer or staff", 10.5, italic=True)]
    s.append(ln(180, 586, 180, 616, arrow=True))
    s += [t(500, 940, "The only two edges that move stock: reservation at confirmation, release at cancellation.", 11.5, colour=MUTED)]
    return "\n".join(s + ['</svg>'])

if __name__ == "__main__":
    (OUT / "usecase-uml.svg").write_text(use_case())
    (OUT / "class-diagram.svg").write_text(class_diagram())
    (OUT / "activity-fulfilment.svg").write_text(activity())
    print("wrote usecase-uml.svg, class-diagram.svg, activity-fulfilment.svg")
