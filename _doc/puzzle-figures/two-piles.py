"""Usage: python3 _doc/puzzle-figures/two-piles.py _includes/puzzles

Figure for the two-piles (Wythoff) puzzle: the board of positions (x, y),
losing positions filled, with the two golden-ratio lines they follow.
A move is a queen move toward the corner (0, 0).
"""
import math
import sys

OUT = sys.argv[1]
PHI = (1 + 5 ** 0.5) / 2
M = 20                      # board shows 0..M on both axes
C = 22                      # cell size
X0, Y0 = 56, 20             # top-left corner of the board
GOLD = "#eab308"
P_FILL = "var(--brand-primary,#3b82f6)"

def losing():
    out = set()
    n = 0
    while True:
        a = math.floor(n * PHI)
        b = a + n
        if a > M:
            return out
        for p in ((a, b), (b, a)):
            if p[0] <= M and p[1] <= M:
                out.add(p)
        n += 1

def cx(x):
    return X0 + x * C

def cy(y):           # y grows upward
    return Y0 + (M - y) * C

def text(x, y, s, size=11, anchor="middle", bold=False, muted=False, color=None):
    fill = color or ("var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)")
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'style="fill:{fill};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

L = losing()
body = []
side = (M + 1) * C

# queen lines through the losing cell (3, 5): its row, column and diagonal
qx, qy = 3, 5
band = "fill:var(--brand-primary,#3b82f6);fill-opacity:.12"
body.append(f'<rect x="{cx(0)}" y="{cy(qy)}" width="{side}" height="{C}" style="{band}"/>')
body.append(f'<rect x="{cx(qx)}" y="{cy(M)}" width="{C}" height="{side}" style="{band}"/>')
for k in range(-min(qx, qy), M - max(qx, qy) + 1):
    x, y = qx + k, qy + k
    if (x, y) != (qx, qy):
        body.append(f'<rect x="{cx(x)}" y="{cy(y)}" width="{C}" height="{C}" style="{band}"/>')

# grid
for i in range(M + 2):
    body.append(f'<line x1="{cx(i)}" y1="{Y0}" x2="{cx(i)}" y2="{Y0 + side}" '
                'style="stroke:var(--border-color,#444);stroke-width:1"/>')
    body.append(f'<line x1="{X0}" y1="{Y0 + i * C}" x2="{X0 + side}" y2="{Y0 + i * C}" '
                'style="stroke:var(--border-color,#444);stroke-width:1"/>')

# golden-ratio lines through the cell centres: y = phi x and y = x / phi
for slope in (PHI, 1 / PHI):
    if slope > 1:
        x1, y1 = (M + 0.5) / slope, M + 0.5
    else:
        x1, y1 = M + 0.5, (M + 0.5) * slope
    body.append(f'<line x1="{cx(0) + C / 2}" y1="{cy(0) + C / 2}" '
                f'x2="{cx(0) + C / 2 + x1 * C:.1f}" y2="{cy(0) + C / 2 - y1 * C:.1f}" '
                f'style="stroke:{GOLD};stroke-width:1.5;stroke-dasharray:5 4"/>')

# losing cells, with a native tooltip
for (x, y) in sorted(L):
    body.append(f'<rect x="{cx(x) + 2}" y="{cy(y) + 2}" width="{C - 4}" height="{C - 4}" rx="4" '
                f'style="fill:{P_FILL};stroke:var(--bg-secondary,#fff);stroke-width:1">'
                f'<title>({x}, {y}): losing</title></rect>')
# the highlighted one
body.append(f'<rect x="{cx(qx) + 1}" y="{cy(qy) + 1}" width="{C - 2}" height="{C - 2}" rx="4" '
            'style="fill:none;stroke:var(--text-primary,#fff);stroke-width:2"/>')

# axes
for i in range(0, M + 1, 5):
    body.append(text(cx(i) + C / 2, Y0 + side + 16, str(i), muted=True))
    body.append(text(X0 - 8, cy(i) + C / 2 + 4, str(i), anchor="end", muted=True))
body.append(text(X0 + side / 2, Y0 + side + 34, "stones in pile 1", size=12))
body.append(f'<text transform="translate({X0 - 34},{Y0 + side / 2}) rotate(-90)" text-anchor="middle" '
            'style="fill:var(--text-secondary,#aaa);font-size:12px;font-family:inherit">stones in pile 2</text>')

# legend on the right
lx = X0 + side + 24
ly = Y0 + 40
body.append(f'<rect x="{lx}" y="{ly - 12}" width="16" height="16" rx="4" style="fill:{P_FILL}"/>')
body.append(text(lx + 24, ly + 1, "losing position", size=12, anchor="start"))
body.append(f'<line x1="{lx}" y1="{ly + 26}" x2="{lx + 16}" y2="{ly + 26}" '
            f'style="stroke:{GOLD};stroke-width:1.5;stroke-dasharray:5 4"/>')
body.append(text(lx + 24, ly + 30, "y = φx and y = x/φ", size=12, anchor="start"))
body.append(f'<rect x="{lx}" y="{ly + 46}" width="16" height="16" style="{band.replace(".12", ".3")}"/>')
body.append(text(lx + 24, ly + 59, "row, column and", size=12, anchor="start"))
body.append(text(lx + 24, ly + 75, "diagonal of (3, 5)", size=12, anchor="start"))
notes = [
    "A move slides like a chess",
    "queen toward the corner:",
    "left, down or diagonally.",
    "",
    "Each row, column and",
    "diagonal holds exactly one",
    "losing cell: no losing",
    "position can reach another.",
]
for i, line in enumerate(notes):
    if line:
        body.append(text(lx, ly + 120 + i * 17, line, size=12, anchor="start", muted=True))

W = lx + 190
H = Y0 + side + 44
label = "Board of positions with losing positions marked; they lie along the lines y = phi x and y = x / phi"
svg = ('<figure class="pz-fig">\n'
       f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
       f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0 auto">'
       f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')
with open(f"{OUT}/two-piles-board.svg", "w") as f:
    f.write(svg)
print(sorted(p for p in L if p[0] <= p[1]))
