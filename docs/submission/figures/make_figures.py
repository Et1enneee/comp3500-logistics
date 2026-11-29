#!/usr/bin/env python3
"""Generate the two report figures: role/use-case matrix and attributed ER."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent

# --- Figure 1: roles x use cases (source: usecase.puml, coverage-map.md) ---
ROLES = ["Customer", "Staff", "Driver", "Admin"]
ROWS = [
    ("Sign in", {"Customer", "Staff", "Driver", "Admin"}, "4 (2, 18, 26)"),
    ("Create order", {"Customer"}, "6, 23"),
    ("Track order", {"Customer"}, "7, 13"),
    ("Read notifications", {"Customer"}, "14"),
    ("Cancel order", {"Customer", "Staff"}, "19"),
    ("Confirm order", {"Staff"}, "10, 19"),
    ("Pick order", {"Staff"}, "11"),
    ("Ship order", {"Staff"}, "11"),
    ("Assign driver", {"Staff"}, "5"),
    ("Manage inventory", {"Staff"}, "20, 21"),
    ("View assigned deliveries", {"Driver"}, "5"),
    ("Update delivery", {"Staff", "Driver"}, "5, 13"),
    ("View reports", {"Admin"}, "15, 16"),
]

W, H = 900, 620
left, right = 300, 700          # role column bounds
colw = (right - left) / 4
top, rowh = 96, 34
x0 = 24

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
    f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
    '<text x="24" y="34" font-size="19" font-weight="bold" fill="#1d2935">Who may perform which use case</text>',
    '<text x="24" y="56" font-size="12.5" fill="#5b6670">Thirteen use cases, four roles, and the browser check that exercises each (Figure 1).</text>',
]

# header
parts.append(f'<rect x="{x0}" y="{top-26}" width="{right+96-x0}" height="26" fill="#edf4f8"/>')
parts.append(f'<text x="{x0+8}" y="{top-8}" font-size="12" font-weight="bold" fill="#234357">Use case</text>')
for i, r in enumerate(ROLES):
    cx = left + colw * (i + 0.5)
    parts.append(f'<text x="{cx}" y="{top-8}" font-size="12" font-weight="bold" text-anchor="middle" fill="#234357">{r}</text>')
parts.append(f'<text x="{right+52}" y="{top-8}" font-size="12" font-weight="bold" text-anchor="middle" fill="#234357">Check</text>')

for n, (name, roles, check) in enumerate(ROWS):
    y = top + n * rowh
    if n % 2 == 0:
        parts.append(f'<rect x="{x0}" y="{y}" width="{right+96-x0}" height="{rowh}" fill="#f7fafc"/>')
    parts.append(f'<text x="{x0+8}" y="{y+22}" font-size="12.5" fill="#262c30">{html.escape(name)}</text>')
    for i, r in enumerate(ROLES):
        cx = left + colw * (i + 0.5)
        if r in roles:
            parts.append(f'<circle cx="{cx}" cy="{y+17}" r="5.2" fill="#175989"/>')
        else:
            parts.append(f'<circle cx="{cx}" cy="{y+17}" r="5.2" fill="none" stroke="#c3ced6" stroke-width="1.1"/>')
    parts.append(f'<text x="{right+52}" y="{y+22}" font-size="11.5" text-anchor="middle" fill="#5b6670">{check}</text>')

parts.append(f'<line x1="{x0}" y1="{top+len(ROWS)*rowh}" x2="{right+96}" y2="{top+len(ROWS)*rowh}" stroke="#9fb3c0" stroke-width="1"/>')
parts.append(f'<text x="24" y="{top+len(ROWS)*rowh+30}" font-size="11.5" fill="#5b6670">Filled = the role may initiate the use case. Check column: browser check IDs from evidence/walkthrough/coverage-map.md.</text>')
parts.append('</svg>')
(OUT / "roles-usecases.svg").write_text("\n".join(parts), encoding="utf-8")

# --- Figure 3: entities with key attributes ---
ENTITIES = [
    ("User", ["id PK", "email", "passwordHash", "role", "createdAt"]),
    ("Order", ["id PK", "orderNumber", "customerId FK", "deliveryAddress", "status", "totalCents"]),
    ("OrderItem", ["id PK", "orderId FK", "productId FK", "quantity", "unitPriceCents"]),
    ("Product", ["id PK", "sku", "priceCents", "stock", "lowStockThreshold"]),
    ("Shipment", ["id PK", "orderId FK unique", "trackingNumber", "carrier", "driverId FK"]),
    ("TrackingEvent", ["id PK", "shipmentId FK", "at", "location", "description"]),
    ("InventoryLog", ["id PK", "productId FK", "delta", "reason", "orderId FK", "actorId FK"]),
    ("Notification", ["id PK", "userId FK", "orderId FK", "type", "read", "createdAt"]),
]
REL = [
    "User 1 - 0..* Order (customer)",
    "Order 1 - 0..* OrderItem",
    "Product 1 - 0..* OrderItem",
    "Order 1 - 0..1 Shipment",
    "Shipment 1 - 0..* TrackingEvent",
    "User 1 - 0..* Shipment (driver)",
    "Product 1 - 0..* InventoryLog",
    "User 1 - 0..* InventoryLog (actor)",
    "User 1 - 0..* Notification",
    "Order 1 - 0..* Notification",
]

W2, H2 = 660, 500
bw, bh = 196, 124
gx, gy = 16, 16
x_start, y_start = 18, 84
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}" font-family="Helvetica, Arial, sans-serif">',
    f'<rect width="{W2}" height="{H2}" fill="#ffffff"/>',
    '<text x="20" y="32" font-size="18" font-weight="bold" fill="#1d2935">Entities and the attributes that carry the requirements</text>',
    '<text x="20" y="54" font-size="12" fill="#5b6670">PK/FK as in prisma/schema.prisma; one shipment per order is a unique constraint.</text>',
]
for idx, (name, attrs) in enumerate(ENTITIES):
    col, row = idx % 3, idx // 3
    x = x_start + col * (bw + gx)
    y = y_start + row * (bh + gy)
    parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3" fill="#ffffff" stroke="#9fb3c0"/>')
    parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="24" rx="3" fill="#edf4f8"/>')
    parts.append(f'<text x="{x+9}" y="{y+17}" font-size="12.5" font-weight="bold" fill="#234357">{html.escape(name)}</text>')
    for k, a in enumerate(attrs):
        parts.append(f'<text x="{x+10}" y="{y+41+k*15}" font-size="10.6" fill="#333c42">{html.escape(a)}</text>')
parts.append('</svg>')
(OUT / "er-attributed.svg").write_text("\n".join(parts), encoding="utf-8")
print("wrote", OUT / "roles-usecases.svg", OUT / "er-attributed.svg")
