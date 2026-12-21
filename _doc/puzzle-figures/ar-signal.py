"""Usage: python3 _doc/puzzle-figures/ar-signal.py _includes/puzzles

Figure for the AR(1) puzzle: simulated paths of x_{n+1} = a x_n + eps_n for
three values of a, with the band mean +/- 2 standard deviations given by the
closed-form formulas. Same noise in the three panels.
"""
import math
import random
import sys

OUT = sys.argv[1]
BLUE = "var(--brand-primary,#3b82f6)"
TEXT = "var(--text-secondary,#aaa)"
MUTED = "var(--text-muted,#888)"
BORDER = "var(--border-color,#444)"

X0, N, PATHS = 10.0, 50, 4
rng = random.Random(7)
noise = [[rng.gauss(0, 1) for _ in range(N)] for _ in range(PATHS)]


def text(x, y, s, size=12, anchor="middle", bold=False, muted=False):
    style = f"fill:{MUTED if muted else TEXT};font-size:{size}px;font-family:inherit"
    if bold:
        style += ";font-weight:600"
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{style}">{s}</text>'


def mean(a, n):
    return a ** n * X0


def std(a, n):
    if abs(a) == 1:
        return math.sqrt(n)
    return math.sqrt((1 - a ** (2 * n)) / (1 - a * a))


def nice_ticks(lo, hi):
    span = hi - lo
    step = 10 ** math.floor(math.log10(span / 3))
    for m in (1, 2, 5, 10):
        if span / (m * step) <= 4:
            step *= m
            break
    t = math.ceil(lo / step) * step
    out = []
    while t <= hi:
        out.append(t)
        t += step
    return out


def panel(px, a, title, subtitle):
    pw, ph, py = 190, 170, 58
    paths = []
    for eps in noise:
        x, p = X0, [X0]
        for e in eps:
            x = a * x + e
            p.append(x)
        paths.append(p)
    up = [mean(a, n) + 2 * std(a, n) for n in range(N + 1)]
    lo = [mean(a, n) - 2 * std(a, n) for n in range(N + 1)]
    ymin = min(min(lo), min(min(p) for p in paths))
    ymax = max(max(up), max(max(p) for p in paths))
    pad = (ymax - ymin) * 0.05
    ymin, ymax = ymin - pad, ymax + pad

    def sx(n):
        return px + n / N * pw

    def sy(v):
        return py + ph - (v - ymin) / (ymax - ymin) * ph

    out = [text(px + pw / 2, 20, title, size=13, bold=True),
           text(px + pw / 2, 38, subtitle, size=11, muted=True)]
    for t in nice_ticks(ymin, ymax):
        out.append(f'<line x1="{px}" y1="{sy(t):.1f}" x2="{px + pw}" y2="{sy(t):.1f}" '
                   f'style="stroke:{BORDER};stroke-width:1;stroke-opacity:.6"/>')
        out.append(text(px - 6, sy(t) + 4, f"{t:g}", size=10, anchor="end", muted=True))
    band = " ".join(f"{sx(n):.1f},{sy(up[n]):.1f}" for n in range(N + 1))
    band += " " + " ".join(f"{sx(n):.1f},{sy(lo[n]):.1f}" for n in range(N, -1, -1))
    out.append(f'<polygon points="{band}" style="fill:{BLUE};fill-opacity:.13"/>')
    m = " ".join(f"{sx(n):.1f},{sy(mean(a, n)):.1f}" for n in range(N + 1))
    out.append(f'<polyline points="{m}" style="fill:none;stroke:{TEXT};stroke-width:1.5;stroke-dasharray:5 4"/>')
    for p in paths:
        pts = " ".join(f"{sx(n):.1f},{sy(v):.1f}" for n, v in enumerate(p))
        out.append(f'<polyline points="{pts}" style="fill:none;stroke:{BLUE};stroke-width:1.5;'
                   'stroke-opacity:.75;stroke-linejoin:round"/>')
    out.append(f'<line x1="{px}" y1="{py + ph}" x2="{px + pw}" y2="{py + ph}" style="stroke:{MUTED};stroke-width:1"/>')
    for n in (0, 25, 50):
        out.append(text(sx(n), py + ph + 16, str(n), size=10, muted=True))
    out.append(text(px + pw / 2, py + ph + 32, "n", size=11, muted=True))
    return out


body = []
body += panel(44, 0.8, "α = 0.8", "settles into a fixed spread")
body += panel(290, 1.0, "α = 1", "spreads like √n")
body += panel(536, 1.05, "α = 1.05", "explodes")
W, H = 740, 334
ly = 282
body.append(f'<line x1="44" y1="{ly}" x2="64" y2="{ly}" style="stroke:{BLUE};stroke-width:1.5"/>')
body.append(text(72, ly + 4, "simulated paths", size=11, anchor="start"))
body.append(f'<line x1="196" y1="{ly}" x2="216" y2="{ly}" style="stroke:{TEXT};stroke-width:1.5;stroke-dasharray:5 4"/>')
body.append(text(224, ly + 4, "E[xₙ]", size=11, anchor="start"))
body.append(f'<rect x="290" y="{ly - 6}" width="20" height="12" style="fill:{BLUE};fill-opacity:.13"/>')
body.append(text(318, ly + 4, "E[xₙ] ± 2 standard deviations, from the formulas", size=11, anchor="start"))
body.append(text(44, ly + 26, "Simulated with x₀ = 10 and Gaussian noise of mean 0 and variance 1, "
                 "the same noise in the three panels.", size=11, anchor="start", muted=True))
body.append(text(44, ly + 42, "Each panel has its own vertical scale.", size=11, anchor="start", muted=True))
label = ("Simulated paths of the AR(1) signal for alpha 0.8, 1 and 1.05: the spread settles, "
         "grows like the square root of n, or explodes")
svg = ('<figure class="pz-fig">\n'
       f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
       f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0 auto">'
       f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')
with open(f"{OUT}/ar-signal-paths.svg", "w") as f:
    f.write(svg)
