"""Usage: python3 _doc/puzzle-figures/sharpe-ratio.py _includes/puzzles

Figure for the Sharpe-ratio puzzle: normal density of the return R with mean mu = sigma
(Sharpe ratio 1), so that 0 sits exactly one sigma left of the mean.
"""
import math
import sys

OUT = sys.argv[1]
POS = "#3b82f6"     # R >= 0
NEG = "#f97316"     # R < 0

W, H = 640, 300
L, R, T, B = 40, 600, 30, 230
ZMIN, ZMAX = -3.6, 3.6       # in units of sigma around the mean
PEAK = 1 / math.sqrt(2 * math.pi)

def phi(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)

def px(z):
    return L + (R - L) * (z - ZMIN) / (ZMAX - ZMIN)

def py(d):
    return B - (B - T) * d / (PEAK * 1.08)

def text(x, y, s, size=12, anchor="middle", bold=False, muted=False, color=None):
    fill = color or ("var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)")
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'style="fill:{fill};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

def area(z0, z1, color, opacity):
    pts = [f"{px(z0):.1f},{B}"]
    n = 120
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n
        pts.append(f"{px(z):.1f},{py(phi(z)):.1f}")
    pts.append(f"{px(z1):.1f},{B}")
    return (f'<polygon points="{" ".join(pts)}" '
            f'style="fill:{color};fill-opacity:{opacity};stroke:none"/>')

body = [
    area(ZMIN, -1, NEG, .55),
    area(-1, 1, POS, .65),
    area(1, ZMAX, POS, .35),
]
# white gaps between the three areas
for z in (-1, 1):
    body.append(f'<line x1="{px(z):.1f}" y1="{py(phi(z)):.1f}" x2="{px(z):.1f}" y2="{B}" '
                'style="stroke:var(--bg-secondary,#fff);stroke-width:2"/>')
# density curve
pts = " ".join(f"{px(ZMIN + (ZMAX - ZMIN) * k / 300):.1f},{py(phi(ZMIN + (ZMAX - ZMIN) * k / 300)):.1f}"
               for k in range(301))
body.append(f'<polyline points="{pts}" style="fill:none;stroke:var(--text-secondary,#aaa);stroke-width:2"/>')
# axis and ticks
body.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" style="stroke:var(--text-muted,#888);stroke-width:1"/>')
for z, top, bottom in [(-1, "0", "μ − σ"), (0, "μ", "= σ"), (1, "μ + σ", "= 2σ")]:
    body.append(f'<line x1="{px(z):.1f}" y1="{B}" x2="{px(z):.1f}" y2="{B + 6}" '
                'style="stroke:var(--text-muted,#888)"/>')
    body.append(text(px(z), B + 20, top, size=13, bold=True))
    body.append(text(px(z), B + 36, bottom, size=11, muted=True))
# mean line
body.append(f'<line x1="{px(0):.1f}" y1="{py(PEAK):.1f}" x2="{px(0):.1f}" y2="{B}" '
            'style="stroke:var(--bg-secondary,#fff);stroke-width:1;stroke-dasharray:3 3"/>')
body.append(text(R, B + 20, "return R", size=11, anchor="end", muted=True))

# direct labels on the three areas
body.append(text(px(0), py(PEAK * 0.45), "68%", size=18, bold=True, color="#ffffff"))
body.append(text(px(0), py(PEAK * 0.45) + 16, "within ±σ", size=11, color="#ffffff"))
for z, sub in ((2.5, "right tail"), (-2.5, "left tail: R < 0")):
    body.append(text(px(z), py(PEAK * 0.42), "16%", size=15, bold=True))
    body.append(text(px(z), py(PEAK * 0.42) + 15, sub, size=11, muted=True))
    # thin leader from the label down into its area
    zz = 1.5 if z > 0 else -1.5
    body.append(f'<line x1="{px(z):.1f}" y1="{py(PEAK * 0.42) + 21:.1f}" x2="{px(zz):.1f}" y2="{py(phi(zz) * 0.5):.1f}" '
                'style="stroke:var(--text-muted,#888);stroke-width:1"/>')

# brace over R >= 0
y = T - 6
body.append(f'<path d="M{px(-1):.1f},{y + 8} L{px(-1):.1f},{y} L{px(ZMAX) - 4:.1f},{y} L{px(ZMAX) - 4:.1f},{y + 8}" '
            f'style="fill:none;stroke:{POS};stroke-width:1.5"/>')
body.append(f'<rect x="{px(1.15):.1f}" y="{y - 11}" width="168" height="20" rx="3" style="fill:var(--bg-secondary,#222)"/>')
body.append(text(px(1.15) + 84, y + 4, "R ≥ 0:  68% + 16% = 84%", size=12, bold=True, color=POS))

label = "Normal distribution of returns with mean one standard deviation above zero: 84% of the area is at or above zero"
svg = ('<figure class="pz-fig">\n'
       f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
       f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0 auto">'
       f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')
with open(f"{OUT}/sharpe-ratio.svg", "w") as f:
    f.write(svg)
