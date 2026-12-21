"""Usage: python3 _doc/puzzle-figures/endless-corridor.py _includes/puzzles

Figures for the endless-corridor puzzle: a circular corridor seen from above,
rooms around it with their lamp on (yellow) or off.
"""
import math
import sys

OUT = sys.argv[1]
ON = "#facc15"
FWD = "#3b82f6"
BACK = "#f97316"

def text(x, y, s, size=12, anchor="middle", bold=False, muted=False, color=None):
    fill = color or ("var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)")
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'style="fill:{fill};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

def pos(cx, cy, r, i, n):
    a = -math.pi / 2 + 2 * math.pi * i / n   # door 0 at the top, clockwise
    return cx + r * math.cos(a), cy + r * math.sin(a)

def arc(cx, cy, r, i0, i1, n, color, dashed=False):
    """Arc along the corridor from door i0 to door i1 (fractional; i1 < i0 walks back)."""
    pts = []
    for k in range(61):
        a = -math.pi / 2 + 2 * math.pi * (i0 + (i1 - i0) * k / 60) / n
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    dash = "stroke-dasharray:4 3;" if dashed else ""
    mid = "back" if dashed else "fwd"
    return (f'<polyline points="{" ".join(pts)}" marker-end="url(#arr-{mid})" '
            f'style="fill:none;stroke:{color};stroke-width:2;{dash}"/>')

def corridor(cx, cy, lamps, R=55, start=True, labels=True, you=None):
    n = len(lamps)
    s = (f'<circle cx="{cx}" cy="{cy}" r="{R}" '
         'style="fill:none;stroke:var(--border-color,#555);stroke-width:12"/>')
    for i, on in enumerate(lamps):
        x, y = pos(cx, cy, R + 21, i, n)
        fill = ON if on else "var(--bg-secondary,#222)"
        s += (f'<rect x="{x - 8:.1f}" y="{y - 8:.1f}" width="16" height="16" rx="3" '
              f'style="fill:{fill};stroke:var(--text-secondary,#999);stroke-width:1.2"/>')
        if labels:
            s += text(x, y + 3.5, "S" if (start and i == 0) else str(i), size=9, bold=True,
                      color="#1f2937" if on else None)
    if you is not None:
        x, y = pos(cx, cy, R, you, n)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" style="fill:{FWD};stroke:#fff;stroke-width:1.5"/>'
    return s

def defs():
    return ('<defs>'
            f'<marker id="arr-fwd" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" style="fill:{FWD}"/></marker>'
            f'<marker id="arr-back" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" style="fill:{BACK}"/></marker>'
            '</defs>')

def svg(w, h, body, label, name):
    out = ('<figure class="pz-fig">\n'
           f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
           f'style="width:100%;height:auto;max-width:{w}px;display:block;margin:0 auto">'
           f'<title>{label}</title>' + defs() + "".join(body) + '</svg>\n</figure>\n')
    with open(f"{OUT}/{name}", "w") as f:
        f.write(out)

# ---------- Problem figure ----------
lamps = [0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0]
body = [corridor(160, 110, lamps, R=62, start=False, labels=False, you=0),
        text(160, 114, "?", size=28, bold=True, muted=True),
        text(330, 70, "Rooms around a circular corridor,", size=12, anchor="start"),
        text(330, 88, "each lamp randomly on", size=12, anchor="start"),
        f'<rect x="466" y="77" width="12" height="12" rx="2" style="fill:{ON}"/>',
        text(484, 88, "or off.", size=12, anchor="start"),
        text(330, 118, "From the corridor, every door", size=12, anchor="start", muted=True),
        text(330, 136, "looks the same.", size=12, anchor="start", muted=True)]
svg(560, 215, body, "A circular corridor with rooms whose lamps are randomly on or off",
    "endless-corridor-problem.svg")

# ---------- Solution figure: 6 rooms, walked from the start S ----------
# Initial lamps: room 3 and room 4 happen to be on.
W, H = 660, 300
cxs = [110, 330, 550]
cy = 125
body = []
for i, (title, lines) in enumerate([
    ("1. Search", ["Light S. Walk forward, switching", "lamps off, until a lit room: the 3rd."]),
    ("2. Check", ["Switch it off, walk back 3 rooms.", "S is still on: not a full lap. Go on."]),
    ("3. Full lap", ["(4th room: same check.) The 6th is lit.", "Switch off, walk back 6: S is off. n = 6."]),
]):
    body.append(text(cxs[i], 22, title, size=14, bold=True))
    for j, line in enumerate(lines):
        body.append(text(cxs[i], 245 + j * 16, line, size=11, muted=True))

c = cxs[0]
body.append(corridor(c, cy, [1, 0, 0, 1, 1, 0]))
body.append(arc(c, cy, 40, 0, 2.75, 6, FWD))

c = cxs[1]
body.append(corridor(c, cy, [1, 0, 0, 0, 1, 0]))
body.append(arc(c, cy, 40, 0, 3, 6, FWD))
body.append(arc(c, cy, 28, 3, 0.25, 6, BACK, dashed=True))

c = cxs[2]
body.append(corridor(c, cy, [0, 0, 0, 0, 0, 0]))
body.append(arc(c, cy, 40, 0, 5.8, 6, FWD))
body.append(arc(c, cy, 28, 6, 0.2, 6, BACK, dashed=True))

for x in (220, 440):
    body.append(f'<line x1="{x}" y1="30" x2="{x}" y2="270" style="stroke:var(--border-color,#444)"/>')

# Legend
body.append(f'<line x1="170" y1="292" x2="196" y2="292" style="stroke:{FWD};stroke-width:2"/>')
body.append(text(202, 296, "forward", size=11, anchor="start"))
body.append(f'<line x1="270" y1="292" x2="296" y2="292" style="stroke:{BACK};stroke-width:2;stroke-dasharray:4 3"/>')
body.append(text(302, 296, "back to S", size=11, anchor="start"))
body.append(f'<rect x="380" y="285" width="13" height="13" rx="2" style="fill:{ON}"/>')
body.append(text(399, 296, "lamp on", size=11, anchor="start"))
svg(W, H + 8, body, "The counting strategy on a corridor with 6 rooms", "endless-corridor-solution.svg")
