"""Usage: python3 _doc/puzzle-figures/no-positions.py _includes/puzzles

Figures for the "transformer without positional encoding" puzzle:
  - no-positions-input.svg: token embedding + positional encoding = input vector
  - no-positions-orders.svg: what each position sees after one causal layer,
    for "dog bites man" and "man bites dog"
"""
import math
import random
import sys

OUT = sys.argv[1]
BLUE = "var(--brand-primary,#3b82f6)"
GOLD = "#eab308"
TEXT = "var(--text-secondary,#aaa)"
MUTED = "var(--text-muted,#888)"
BORDER = "var(--border-color,#444)"
SURFACE = "var(--surface-subtle,rgba(127,127,127,.12))"


def text(x, y, s, size=12, anchor="middle", bold=False, muted=False, color=None, italic=False):
    fill = color or (MUTED if muted else TEXT)
    style = f"fill:{fill};font-size:{size}px;font-family:inherit"
    if bold:
        style += ";font-weight:600"
    if italic:
        style += ";font-style:italic"
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{style}">{s}</text>'


def wrap(name, w, h, label, body):
    return ('<figure class="pz-fig">\n'
            f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'style="width:100%;height:auto;max-width:{w}px;display:block;margin:0 auto">'
            f'<title>{label}</title>' + "".join(body) + '</svg>\n</figure>\n')


def arrow(x1, y1, x2, y2):
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - 7 * math.cos(ang - 0.45), y2 - 7 * math.sin(ang - 0.45))
    a2 = (x2 - 7 * math.cos(ang + 0.45), y2 - 7 * math.sin(ang + 0.45))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{MUTED};stroke-width:1.5"/>'
            f'<path d="M{a1[0]:.1f},{a1[1]:.1f} L{x2:.1f},{y2:.1f} L{a2[0]:.1f},{a2[1]:.1f}" '
            f'style="fill:none;stroke:{MUTED};stroke-width:1.5"/>')


# ---------------------------------------------------------------- input figure
def vector(x, y, values, color, cell=13):
    """A column vector: one cell per coordinate, opacity from the value in [-1, 1]."""
    out = []
    for k, v in enumerate(values):
        op = 0.15 + 0.85 * (v + 1) / 2
        out.append(f'<rect x="{x}" y="{y + k * (cell + 2)}" width="{cell}" height="{cell}" rx="2" '
                   f'style="fill:{color};fill-opacity:{op:.2f}"/>')
    return out


def input_figure():
    D = 6
    rng = random.Random(3)
    words = ["The", "cat", "sat"]
    nxt = ["cat", "sat", "on"]
    emb = {w: [rng.uniform(-1, 1) for _ in range(D)] for w in words}
    pos = [[(math.sin if k % 2 == 0 else math.cos)(i / 10000 ** ((k // 2 * 2) / D)) for k in range(D)]
           for i in range(1, 4)]
    body = []
    W, colw, x0 = 720, 170, 70
    vec_h = D * 15 - 2
    ytok, yvec, ybox = 312, 150, 54
    for i, w in enumerate(words):
        cx = x0 + 40 + i * colw
        # token
        body.append(f'<rect x="{cx - 30}" y="{ytok - 18}" width="60" height="26" rx="6" '
                    f'style="fill:{SURFACE};stroke:{BORDER}"/>')
        body.append(text(cx, ytok, w, size=13, bold=True))
        body.append(text(cx, ytok + 26, f"position {i + 1}", size=11, muted=True))
        # embedding + position
        ex, px = cx - 44, cx + 31
        body += vector(ex, yvec, emb[w], BLUE)
        body += vector(px, yvec, pos[i], GOLD)
        body.append(text(cx + 6, yvec + vec_h / 2 + 6, "+", size=18, bold=True))
        body.append(text(ex + 6, yvec + vec_h + 18, f"e({w})", size=11, italic=True))
        body.append(text(px + 6, yvec + vec_h + 18, f"p{i + 1}", size=11, italic=True))
        body.append(arrow(cx, ytok - 20, cx, yvec + vec_h + 26))
        body.append(arrow(cx, yvec - 6, cx, ybox + 52))
        # prediction above the box
        body.append(arrow(cx, ybox - 2, cx, 30))
        body.append(text(cx, 22, f"“{nxt[i]}”", size=12, muted=True))
    bx, bw = x0 - 20, 2 * colw + 120
    body.append(f'<rect x="{bx}" y="{ybox}" width="{bw}" height="50" rx="8" '
                f'style="fill:{SURFACE};stroke:{BORDER}"/>')
    body.append(text(bx + bw / 2, ybox + 22, "Decoder layers", size=13, bold=True))
    body.append(text(bx + bw / 2, ybox + 39, "masked self-attention + MLP, repeated", size=11, muted=True))
    # legend
    lx = bx + bw + 26
    body.append(f'<rect x="{lx}" y="{yvec}" width="13" height="13" rx="2" style="fill:{BLUE}"/>')
    body.append(text(lx + 20, yvec + 11, "token embedding", size=12, anchor="start"))
    body.append(text(lx + 20, yvec + 27, "(depends on the word)", size=11, anchor="start", muted=True))
    body.append(f'<rect x="{lx}" y="{yvec + 44}" width="13" height="13" rx="2" style="fill:{GOLD}"/>')
    body.append(text(lx + 20, yvec + 55, "positional encoding", size=12, anchor="start"))
    body.append(text(lx + 20, yvec + 71, "(depends on the position)", size=11, anchor="start", muted=True))
    label = ("Each token becomes its embedding plus a positional encoding, then goes through the "
             "decoder layers, which predict the next token at every position")
    return wrap("input", W, 352, label, body)


# --------------------------------------------------------------- orders figure
def orders_figure():
    W, H = 660, 244
    rows = [100, 138, 176]
    body = []

    def panel(x0, sentence):
        out = [text(x0 + 145, 26, f"“{' '.join(sentence)}”", size=14, bold=True)]
        out.append(text(x0 + 22, 62, "position", size=11, muted=True))
        out.append(text(x0 + 84, 62, "token", size=11, muted=True))
        out.append(text(x0 + 212, 62, "what it can see", size=11, muted=True))
        for i, y in enumerate(rows):
            seen = "{" + ", ".join(sorted(sentence[:i + 1])) + "}"
            same = i == 2
            fill = SURFACE if same else "rgba(59,130,246,.16)"
            stroke = BORDER if same else BLUE
            out.append(text(x0 + 22, y + 5, str(i + 1), size=12, muted=True))
            out.append(f'<rect x="{x0 + 56}" y="{y - 13}" width="56" height="24" rx="6" '
                       f'style="fill:{SURFACE};stroke:{BORDER}"/>')
            out.append(text(x0 + 84, y + 4, sentence[i], size=12, bold=True))
            out.append(arrow(x0 + 116, y, x0 + 140, y))
            out.append(f'<rect x="{x0 + 146}" y="{y - 13}" width="132" height="24" rx="6" '
                       f'style="fill:{fill};stroke:{stroke}"/>')
            out.append(text(x0 + 212, y + 4, seen, size=12))
        return out

    body += panel(18, ["dog", "bites", "man"])
    body += panel(348, ["man", "bites", "dog"])
    for i, y in enumerate(rows):
        body.append(text(332, y + 6, "=" if i == 2 else "≠", size=17, bold=True,
                         color=TEXT if i == 2 else BLUE))
    notes = [
        "Sets are written in alphabetical order: inside a set, the order is lost.",
        "The last word sees the same set in both sentences. The earlier words do not.",
    ]
    for k, line in enumerate(notes):
        body.append(text(W / 2, 226 + k * 16, line, size=12, muted=k == 0))
    label = ("For dog bites man and man bites dog, the set of tokens each position can see "
             "with a causal mask: same set at position 3, different sets at positions 1 and 2")
    return wrap("orders", W, H + 4, label, body)


with open(f"{OUT}/no-positions-input.svg", "w") as f:
    f.write(input_figure())
with open(f"{OUT}/no-positions-orders.svg", "w") as f:
    f.write(orders_figure())
