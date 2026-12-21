"""Usage: python3 _doc/puzzle-figures/burning-ropes.py _includes/puzzles

Generate the two figures for the burning-ropes puzzle.

Rope thickness stands for density: a thick part takes longer to burn.
Burn positions are computed from the cumulative "mass", so the pictures are consistent
with the puzzle (flames meet where half the burn time is used, not at the middle).
"""
import math
import sys

OUT = sys.argv[1]
X0, X1 = 150, 600
N = 200

def w1(u):
    return 10 + 5 * math.sin(2 * math.pi * 1.3 * u + 0.5) + 2 * math.sin(2 * math.pi * 3.1 * u)

def w2(u):
    return 10 + 5 * math.cos(2 * math.pi * 0.9 * u) + 2 * math.sin(2 * math.pi * 4 * u + 1)

def frac_at(w, target):
    """Position u where the burned mass from the left reaches `target` (0..1) of the total."""
    us = [i / 2000 for i in range(2001)]
    cum, total = [0.0], 0.0
    for a, b in zip(us, us[1:]):
        total += (w(a) + w(b)) / 2 * (b - a)
        cum.append(total)
    for u, c in zip(us, cum):
        if c >= target * total:
            return u
    return 1.0

def xu(u):
    return X0 + (X1 - X0) * u

def rope(w, cy, a=0.0, b=1.0):
    """Unburned rope between positions a and b, as a filled outline."""
    pts = [a + (b - a) * i / N for i in range(N + 1)]
    top = [f"{xu(u):.1f},{cy - w(u) / 2:.1f}" for u in pts]
    bot = [f"{xu(u):.1f},{cy + w(u) / 2:.1f}" for u in reversed(pts)]
    return (f'<polygon points="{" ".join(top + bot)}" '
            'style="fill:#c9a36a;stroke:#8a6a3c;stroke-width:1"/>')

def ash(cy, a, b):
    return (f'<line x1="{xu(a):.1f}" y1="{cy}" x2="{xu(b):.1f}" y2="{cy}" '
            'style="stroke:var(--text-muted,#888);stroke-width:2;stroke-dasharray:3 4"/>')

def flame(u, cy, new=False):
    x, y = xu(u), cy - 4
    ring = (f'<circle cx="{x:.1f}" cy="{cy}" r="17" style="fill:none;stroke:#f97316;'
            'stroke-width:1.5;stroke-dasharray:3 3"/>') if new else ""
    return (ring +
            f'<path d="M{x:.1f},{y - 16} C{x + 9:.1f},{y - 6} {x + 8:.1f},{y + 6} {x:.1f},{y + 7} '
            f'C{x - 8:.1f},{y + 6} {x - 9:.1f},{y - 6} {x:.1f},{y - 16} Z" style="fill:#f97316"/>'
            f'<path d="M{x:.1f},{y - 7} C{x + 4:.1f},{y - 2} {x + 4:.1f},{y + 4} {x:.1f},{y + 5} '
            f'C{x - 4:.1f},{y + 4} {x - 4:.1f},{y - 2} {x:.1f},{y - 7} Z" style="fill:#fde047"/>')

def meet(u, cy, label=None):
    x = xu(u)
    s = (f'<line x1="{x:.1f}" y1="{cy - 10}" x2="{x:.1f}" y2="{cy + 10}" '
         'style="stroke:var(--text-secondary,#999);stroke-width:1.5"/>')
    if label:
        s += text(x + 8, cy - 5, label, size=11, muted=True)
    return s

def text(x, y, s, size=13, anchor="start", bold=False, muted=False):
    color = "var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)"
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'style="fill:{color};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

def svg(h, body, label):
    return ('<figure class="pz-fig">\n'
            f'<svg viewBox="0 0 640 {h}" role="img" aria-label="{label}" '
            'style="width:100%;height:auto;max-width:640px;display:block;margin:0 auto">'
            f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')

# ---------- Problem figure: two ropes, uneven thickness ----------
body = [
    text(135, 44, "Rope 1", anchor="end", bold=True), rope(w1, 40),
    text(135, 94, "Rope 2", anchor="end", bold=True), rope(w2, 90),
    text(X0, 130, "Each rope burns in exactly 1 hour, but thick parts burn slower:", size=12, muted=True),
    text(X0, 146, "half the length is not half an hour.", size=12, muted=True),
]
with open(f"{OUT}/burning-ropes-problem.svg", "w") as f:
    f.write(svg(158, body, "Two ropes of uneven thickness, each burning in one hour"))

# ---------- Solution figure: 0, 30 and 45 minutes ----------
m1 = frac_at(w1, 0.5)    # rope 1: flames from both ends meet after 30 min
m2a = frac_at(w2, 0.5)   # rope 2: left flame position after 30 min
m2b = frac_at(w2, 0.75)  # rope 2: both flames meet after 45 min

def panel(top, title, caption, r1, r2):
    return [text(20, top + 30, title, size=20, bold=True),
            text(X0, top + 14, caption, size=12, muted=True),
            text(135, top + 44, "Rope 1", anchor="end"), *r1,
            text(135, top + 88, "Rope 2", anchor="end"), *r2]

body = []
body += panel(0, "0 min", "Light rope 1 at both ends, rope 2 at one end.",
              [rope(w1, 40), flame(0, 40), flame(1, 40)],
              [rope(w2, 84), flame(0, 84)])
body += panel(120, "30 min", "Rope 1 is gone. Light the other end of rope 2.",
              [ash(160, 0, 1), meet(m1, 160, "flames met here (not the middle)")],
              [ash(204, 0, m2a), rope(w2, 204, m2a, 1), flame(m2a, 204), flame(1, 204, new=True)])
body += panel(240, "45 min", "Rope 2 is gone: 30 + 15 = 45 minutes.",
              [ash(280, 0, 1)],
              [ash(324, 0, 1), meet(m2b, 324)])
body.insert(0, '<line x1="10" y1="112" x2="630" y2="112" style="stroke:var(--border-color,#444)"/>'
               '<line x1="10" y1="232" x2="630" y2="232" style="stroke:var(--border-color,#444)"/>')
with open(f"{OUT}/burning-ropes-solution.svg", "w") as f:
    f.write(svg(350, body, "Timeline of the solution at 0, 30 and 45 minutes"))

print(f"rope 1 meets at {m1:.2f}, rope 2 at {m2a:.2f} after 30 min and {m2b:.2f} after 45 min")
