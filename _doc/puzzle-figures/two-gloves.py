"""Usage: python3 _doc/puzzle-figures/two-gloves.py _includes/puzzles

Figure for the two-gloves puzzle: a cross-section of hand, gloves and patient
for each operation. Each glove side is coloured by whose blood it has touched.
"""
import sys

OUT = sys.argv[1]

COLORS = {"S": "#3b82f6", "P1": "#f97316", "P2": "#10b981", "P3": "#a855f7"}
NAMES = {"S": "Surgeon", "P1": "Patient 1", "P2": "Patient 2", "P3": "Patient 3"}

def text(x, y, s, size=12, anchor="start", bold=False, muted=False, color=None):
    fill = color or ("var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)")
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'style="fill:{fill};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

def person(x, y, w, h, who):
    c = COLORS[who]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" '
            f'style="fill:{c};fill-opacity:.22;stroke:{c};stroke-width:1.5"/>'
            + text(x + w / 2, y + h / 2 + 4, NAMES[who], size=12, anchor="middle", bold=True, color=c))

def side(x, y, w, h, marks, label):
    """One side of a glove, coloured by contamination (stacked bands if several)."""
    s = ""
    if not marks:
        s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
              'style="fill:#ffffff;stroke:none"/>')
    else:
        band = h / len(marks)
        for i, m in enumerate(marks):
            s += (f'<rect x="{x}" y="{y + i * band:.1f}" width="{w}" height="{band:.1f}" '
                  f'style="fill:{COLORS[m]};fill-opacity:.85"/>')
    s += text(x + w / 2, y + h + 14, label, size=10, anchor="middle", muted=True)
    return s

def glove(x, y, inner, outer, name, w=30, h=56):
    """A glove seen in cross-section: inner side on the left (hand side), outer on the right."""
    return (text(x + w, y - 8, name, size=11, anchor="middle", bold=True)
            + side(x, y, w, h, inner, "in")
            + side(x + w, y, w, h, outer, "out")
            + f'<rect x="{x}" y="{y}" width="{2 * w}" height="{h}" rx="3" '
              'style="fill:none;stroke:var(--text-secondary,#999);stroke-width:1.2"/>'
            + f'<line x1="{x + w}" y1="{y}" x2="{x + w}" y2="{y + h}" '
              'style="stroke:var(--text-secondary,#999);stroke-width:.8;stroke-dasharray:2 2"/>')

def panel(top, title, caption_lines, gloves, patient):
    y = top + 30
    s = text(20, top + 34, title, size=17, bold=True)
    for i, line in enumerate(caption_lines):
        s += text(20, top + 54 + i * 15, line, size=11, muted=True)
    x = 215
    s += person(x, y, 92, 56, "S")
    x += 96
    for g in gloves:
        s += glove(x, y, *g)
        x += 64
    s += person(x, y, 92, 56, patient)
    return s

body = []
body.append(panel(0, "Operation 1",
                  ["Glove A, then glove B", "on top."],
                  [(["S"], [], "Glove A"), ([], ["P1"], "Glove B")], "P1"))
body.append(panel(115, "Operation 2",
                  ["Remove glove B. A's outside", "was still clean."],
                  [(["S"], ["P2"], "Glove A")], "P2"))
body.append(panel(230, "Operation 3",
                  ["Turn B inside out and", "put it back over A."],
                  [(["S"], ["P2", "P1"], "Glove A"), (["P1", "P2"], ["P3"], "Glove B")], "P3"))

# Each glove side shows whose blood it carries during that operation.
# Operation 3: A's outside (Patient 2) and B's new inside (Patient 1) touch each other,
# so both carry both, but no person touches either of them.

for top in (107, 222):
    body.append(f'<line x1="10" y1="{top}" x2="630" y2="{top}" style="stroke:var(--border-color,#444)"/>')

# Legend
lx, ly = 215, 352
items = [("S", "Surgeon"), ("P1", "Patient 1"), ("P2", "Patient 2"), ("P3", "Patient 3")]
for i, (k, name) in enumerate(items):
    x = lx + i * 92
    body.append(f'<rect x="{x}" y="{ly - 10}" width="12" height="12" style="fill:{COLORS[k]};fill-opacity:.85"/>')
    body.append(text(x + 17, ly, name, size=11))
body.append(text(20, ly, "Blood on a side:", size=11, muted=True))
body.append(text(20, ly + 18, "White = clean. Each person only ever touches a clean side or a side with their own blood.",
                 size=11, muted=True))

label = "Cross-section of hand, gloves and patient for each of the three operations"
svg = ('<figure class="pz-fig">\n'
       f'<svg viewBox="0 0 640 380" role="img" aria-label="{label}" '
       'style="width:100%;height:auto;max-width:640px;display:block;margin:0 auto">'
       f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')
with open(f"{OUT}/two-gloves-solution.svg", "w") as f:
    f.write(svg)
