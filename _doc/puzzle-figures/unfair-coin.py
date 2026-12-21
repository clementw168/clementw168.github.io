"""Usage: python3 _doc/puzzle-figures/unfair-coin.py _includes/puzzles

Figures for the unfair-coin puzzle:
- solution: the unit square of two tosses, HT and TH have the same area
- follow-up: expected number of tosses E[N] = 1 / (p(1-p)) as a function of p
"""
import sys

OUT = sys.argv[1]
A = "#3b82f6"   # player 1
B = "#f97316"   # player 2

def text(x, y, s, size=12, anchor="middle", bold=False, muted=False, color=None):
    fill = color or ("var(--text-muted,#888)" if muted else "var(--text-secondary,#aaa)")
    weight = "font-weight:600;" if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'style="fill:{fill};font-size:{size}px;{weight}font-family:inherit">{s}</text>')

def write(name, w, h, label, body, extra=""):
    out = ('<figure class="pz-fig">\n'
           f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
           f'style="width:100%;height:auto;max-width:{w}px;display:block;margin:0 auto">'
           f'<title>{label}</title>' + "".join(body) + '</svg>\n' + extra + '</figure>\n')
    with open(f"{OUT}/{name}", "w") as f:
        f.write(out)

# ---------- Solution: the square of two tosses ----------
p = 0.3              # P(T), on purpose far from 1/2
X0, Y0, S = 90, 40, 260
xs = [X0, X0 + S * (1 - p), X0 + S]   # first toss: H then T
ys = [Y0, Y0 + S * (1 - p), Y0 + S]   # second toss: H then T
cells = {  # (col, row): (label, fill, text)
    (0, 0): ("HH", None, "toss again"),
    (0, 1): ("HT", A, "player 1 wins"),
    (1, 0): ("TH", B, "player 2 wins"),
    (1, 1): ("TT", None, "again"),
}
body = []
for (c, r), (name, fill, sub) in cells.items():
    x, y = xs[c] + 1, ys[r] + 1
    w, h = xs[c + 1] - xs[c] - 2, ys[r + 1] - ys[r] - 2
    style = (f"fill:{fill};fill-opacity:.8" if fill
             else "fill:var(--surface-subtle,#333);stroke:var(--border-color,#555);stroke-dasharray:4 3")
    body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" style="{style}"/>')
    ink = "#ffffff" if fill else None
    cx, cy = x + w / 2, y + h / 2
    small = w < 90
    body.append(text(cx, cy - (2 if small else 4), name, size=14 if small else 16, bold=True, color=ink))
    body.append(text(cx, cy + 13, sub, size=10 if small else 11, color=ink, muted=not fill))

# axes labels: first toss along the top, second toss down the left
body.append(text(X0 + S / 2, Y0 - 22, "1st toss", size=11, muted=True))
body.append(text(xs[0] + S * (1 - p) / 2, Y0 - 6, "H: 1 − p", size=11))
body.append(text(xs[1] + S * p / 2, Y0 - 6, "T: p", size=11))
body.append(f'<text transform="translate({X0 - 52},{Y0 + S / 2}) rotate(-90)" text-anchor="middle" '
            'style="fill:var(--text-muted,#888);font-size:11px;font-family:inherit">2nd toss</text>')
body.append(text(X0 - 8, ys[0] + S * (1 - p) / 2 + 4, "H: 1 − p", size=11, anchor="end"))
body.append(text(X0 - 8, ys[1] + S * p / 2 + 4, "T: p", size=11, anchor="end"))

# explanation on the right
tx = X0 + S + 30
for i, (line, muted) in enumerate([
    ("Each cell's area is its probability.", False),
    ("", False),
    ("HT and TH are the same rectangle,", False),
    ("turned a quarter: both have area", False),
    ("p(1 − p), whatever p is.", False),
    ("", False),
    (f"Drawn here with p = {p}.", True),
]):
    if line:
        body.append(text(tx, Y0 + 70 + i * 18, line, size=12, anchor="start", muted=muted))
write("unfair-coin-square.svg", 640, Y0 + S + 16,
      "Unit square of two coin tosses: HT and TH have the same area", body)

# ---------- Follow-up: expected number of tosses ----------
W, H = 640, 300
L, R, T, Bm = 60, 610, 20, 250       # plot box
YMAX = 20

def px(v):
    return L + (R - L) * v

def py(v):
    return Bm - (Bm - T) * min(v, YMAX) / YMAX

body = []
for v in (0, 5, 10, 15, 20):
    body.append(f'<line x1="{L}" y1="{py(v):.1f}" x2="{R}" y2="{py(v):.1f}" '
                'style="stroke:var(--border-color,#444);stroke-width:1"/>')
    body.append(text(L - 8, py(v) + 4, str(v), size=11, anchor="end", muted=True))
for v in (0, 0.25, 0.5, 0.75, 1):
    body.append(text(px(v), Bm + 18, f"{v:g}", size=11, muted=True))
body.append(text((L + R) / 2, Bm + 40, "p = probability of tails", size=12))
body.append(f'<text transform="translate(16,{(T + Bm) / 2}) rotate(-90)" text-anchor="middle" '
            'style="fill:var(--text-secondary,#aaa);font-size:12px;font-family:inherit">expected tosses E[N]</text>')

pmin = (1 - (1 - 4 / YMAX) ** 0.5) / 2  # where E[N] = YMAX: solve q(1 - q) = 1 / YMAX
pts = []
steps = 300
for k in range(steps + 1):
    q = pmin + (1 - 2 * pmin) * k / steps
    pts.append(f"{px(q):.1f},{py(1 / (q * (1 - q))):.1f}")
body.append(f'<polyline points="{" ".join(pts)}" '
            'style="fill:none;stroke:var(--brand-primary,#3b82f6);stroke-width:2;stroke-linejoin:round"/>')

# the minimum, labelled directly
body.append(f'<circle cx="{px(0.5)}" cy="{py(4):.1f}" r="5" '
            'style="fill:var(--brand-primary,#3b82f6);stroke:var(--bg-secondary,#fff);stroke-width:2"/>')
body.append(text(px(0.5), py(4) + 22, "fair coin: 4 tosses", size=12, bold=True))
body.append(f'<circle cx="{px(0.1):.1f}" cy="{py(1 / 0.09):.1f}" r="4" style="fill:var(--brand-primary,#3b82f6)"/>')
body.append(text(px(0.1) + 10, py(1 / 0.09) + 4, "p = 0.1: about 11 tosses", size=11, anchor="start"))

# hover layer: crosshair + readout
body.append('<g class="uc-hover" style="display:none;pointer-events:none">'
            f'<line class="uc-x" y1="{T}" y2="{Bm}" style="stroke:var(--text-muted,#888);stroke-dasharray:3 3"/>'
            '<circle class="uc-dot" r="4" style="fill:var(--brand-primary,#3b82f6)"/>'
            '<rect class="uc-box" width="132" height="24" rx="4" '
            'style="fill:var(--bg-secondary,#222);stroke:var(--border-color,#555)"/>'
            '<text class="uc-txt" style="fill:var(--text-primary,#eee);font-size:12px;font-family:inherit"></text>'
            '</g>')
body.append(f'<rect class="uc-hit" x="{L}" y="{T}" width="{R - L}" height="{Bm - T}" style="fill:transparent"/>')

script = f"""<script>
(function () {{
  var svg = document.currentScript.parentNode.querySelector('svg');
  var hit = svg.querySelector('.uc-hit'), g = svg.querySelector('.uc-hover');
  var L = {L}, R = {R}, T = {T}, B = {Bm}, YMAX = {YMAX};
  function move(evt) {{
    var pt = svg.createSVGPoint(); pt.x = evt.clientX; pt.y = evt.clientY;
    var loc = pt.matrixTransform(svg.getScreenCTM().inverse());
    var p = Math.min(0.98, Math.max(0.02, (loc.x - L) / (R - L)));
    var e = 1 / (p * (1 - p));
    var x = L + (R - L) * p, y = B - (B - T) * Math.min(e, YMAX) / YMAX;
    g.style.display = '';
    g.querySelector('.uc-x').setAttribute('x1', x); g.querySelector('.uc-x').setAttribute('x2', x);
    var d = g.querySelector('.uc-dot'); d.setAttribute('cx', x); d.setAttribute('cy', y);
    var bx = x + 140 > R ? x - 140 : x + 8, by = Math.max(T, Math.min(y - 30, B - 24));
    var box = g.querySelector('.uc-box'); box.setAttribute('x', bx); box.setAttribute('y', by);
    var t = g.querySelector('.uc-txt'); t.setAttribute('x', bx + 8); t.setAttribute('y', by + 16);
    t.textContent = 'p = ' + p.toFixed(2) + ':  E[N] = ' + e.toFixed(1);
  }}
  hit.addEventListener('mousemove', move);
  hit.addEventListener('mouseleave', function () {{ g.style.display = 'none'; }});
}})();
</script>
"""
write("unfair-coin-tosses.svg", W, H, "Expected number of tosses 1/(p(1-p)) as a function of p, minimum 4 at p = 1/2",
      body, extra=script)
