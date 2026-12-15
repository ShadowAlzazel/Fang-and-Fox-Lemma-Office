"""Figures for results/a402341/index.html (illustrations only; the proof does not use them).

Folds (1 + x + ... + x^15)^(2t) into the variable v = (1+x)^2/x:
  (1 + ... + x^15)^(2t) / x^M = R(v)^t,  R = v0 v1 v2 v3,  v_{i+1} = (v_i - 2)^2,  M = 15t,
  a(2t) = sum_J d_J C(2(M-J), M-J),  where d_J is the coefficient of v^(M-J) in R^t.

Writes two inline SVGs into ../index.html between <!--fig:NAME--> and <!--/fig:NAME--> markers.
Run: python3 make_figure.py   (from this folder or anywhere)
"""
import os
import re
from math import comb

T = 3  # n = 2t = 6, M = 45


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def v2(x):
    if x == 0:
        return None
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def s2(n):
    return bin(n).count("1")


v = [0, 1]  # coefficients of v, lowest power first
orbit = [v]
for _ in range(3):
    w = orbit[-1][:]
    w[0] -= 2
    orbit.append(pmul(w, w))
R = [1]
for p in orbit:
    R = pmul(R, p)
P = [1]
for _ in range(T):
    P = pmul(P, R)
M = len(P) - 1
assert M == 15 * T
d = [P[M - J] for J in range(M + 1)]  # top-indexed coefficients, d_0 = 1
terms = [d[J] * comb(2 * (M - J), M - J) for J in range(M + 1)]
a_fold = sum(terms)

# direct check: central coefficient of (1 + ... + x^15)^(2t)
G = [1] * 16
Q = [1]
for _ in range(2 * T):
    Q = pmul(Q, G)
assert Q[M] == a_fold, "fold identity failed"
assert v2(a_fold) == s2(M)
assert all(v2(d[J]) is None or v2(d[J]) >= s2(J) + 1 for J in range(1, M + 1))

# style helpers -------------------------------------------------------------
W, H = 720, 270
L, Rm, Tp, B = 44, 14, 16, 40
MONO = "IBM Plex Mono,monospace"


def fill(var, fb):
    return f'style="fill:var(--{var},{fb})"'


def stroke(var, fb):
    return f'style="stroke:var(--{var},{fb})"'


def axes(ymax, ystep, xmax, xlabel, ylabel):
    out = []
    sy = lambda y: Tp + (H - Tp - B) * (1 - y / ymax)
    sx = lambda x: L + (W - L - Rm) * (x / xmax)
    for y in range(0, ymax + 1, ystep):
        out.append(f'<line x1="{L}" x2="{W - Rm}" y1="{sy(y):.1f}" y2="{sy(y):.1f}" {stroke("rule", "#d8dde7")} stroke-width="0.6"/>')
        out.append(f'<text x="{L - 6}" y="{sy(y) + 3.5:.1f}" text-anchor="end" font-size="10" font-family="{MONO}" {fill("muted", "#586275")}>{y}</text>')
    for x in range(0, xmax + 1, 5):
        out.append(f'<text x="{sx(x):.1f}" y="{H - B + 15}" text-anchor="middle" font-size="10" font-family="{MONO}" {fill("muted", "#586275")}>{x}</text>')
    out.append(f'<text x="{(L + W - Rm) / 2:.0f}" y="{H - 6}" text-anchor="middle" font-size="11" font-family="{MONO}" {fill("muted", "#586275")}>{xlabel}</text>')
    out.append(f'<text x="12" y="{(Tp + H - B) / 2:.0f}" text-anchor="middle" font-size="11" font-family="{MONO}" transform="rotate(-90 12 {(Tp + H - B) / 2:.0f})" {fill("muted", "#586275")}>{ylabel}</text>')
    return out, sx, sy


def svg(label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">\n'
            + "\n".join(body) + "\n</svg>")


# figure 1: valuation of every term of a(6) ----------------------------------
vals = [v2(x) for x in terms]
ymax = 24
body, sx, sy = axes(ymax, 4, M, "J (steps down from the top)", "ν₂ of term J")
floor = s2(M) + 1
body.append(f'<line x1="{L}" x2="{W - Rm}" y1="{sy(floor):.1f}" y2="{sy(floor):.1f}" {stroke("petal", "#cf5428")} stroke-width="2" stroke-dasharray="5 4"/>')
body.append(f'<text x="{W - Rm - 4}" y="{sy(floor) + 14:.1f}" text-anchor="end" font-size="10.5" font-family="{MONO}" {fill("ink", "#1b2230")}>tail floor s₂(M)+1 = {floor}</text>')
for J, val in enumerate(vals):
    if val is None:
        body.append(f'<text x="{sx(J):.1f}" y="{sy(ymax) + 10:.1f}" text-anchor="middle" font-size="9" font-family="{MONO}" {fill("muted", "#586275")}>0<title>J = {J}: d_J = 0, no term</title></text>')
        continue
    yy = min(val, ymax)
    if J == 0:
        body.append(f'<circle cx="{sx(J):.1f}" cy="{sy(yy):.1f}" r="6" {fill("petal", "#cf5428")} stroke="var(--surface,#fff)" stroke-width="2"><title>J = 0: C(90,45), ν₂ = {val} = s₂(45)</title></circle>')
    else:
        body.append(f'<circle cx="{sx(J):.1f}" cy="{sy(yy):.1f}" r="4.5" {fill("line", "#2563b8")} stroke="var(--surface,#fff)" stroke-width="1.5"><title>J = {J}: d_J·C({2 * (M - J)},{M - J}), ν₂ = {val} ≥ {floor}</title></circle>')
body.append(f'<text x="{sx(0) + 10:.1f}" y="{sy(vals[0]) + 19:.1f}" font-size="10.5" font-family="{MONO}" {fill("ink", "#1b2230")}>centre C(90,45): ν₂ = s₂(45) = {vals[0]}</text>')
fig1 = ('<figure>\n<div class="legend"><span><i class="sw" style="background:var(--petal)"></i><span>the centre term, J = 0</span></span>'
        '<span><i class="sw" style="background:var(--line)"></i><span>tail terms, J ≥ 1</span></span></div>\n'
        + svg(f"2-adic valuation of each term of a(6) = {a_fold}", body)
        + f'\n<figcaption>The {M + 1} terms of a(6) = {a_fold:,} in the folded basis, d<sub>J</sub>·C(2(45−J), 45−J), by their 2-adic valuation. '
        f'The centre term sits at s₂(45) = {vals[0]}; every tail term sits on or above the dashed floor {floor}, so the sum has valuation exactly {vals[0]}. '
        f'Terms with d<sub>J</sub> = 0 are marked 0 at the top. Hover a dot for its value.</figcaption>\n</figure>')

# figure 2: the jewel bound on the tail coefficients -------------------------
ymax2 = 20
body, sx, sy = axes(ymax2, 4, M, "J", "ν₂(d_J)")
pts = []
for J in range(1, M + 1):
    b = s2(J) + 1
    pts.append(f"{sx(J - 0.5):.1f},{sy(b):.1f} {sx(J + 0.5):.1f},{sy(b):.1f}")
body.append(f'<polyline points="{" ".join(pts)}" fill="none" {stroke("petal", "#cf5428")} stroke-width="2" stroke-linejoin="round"/>')
for J in range(1, M + 1):
    val = v2(d[J])
    b = s2(J) + 1
    if val is None:
        body.append(f'<text x="{sx(J):.1f}" y="{sy(ymax2) + 10:.1f}" text-anchor="middle" font-size="9" font-family="{MONO}" {fill("muted", "#586275")}>0<title>J = {J}: d_J = 0</title></text>')
        continue
    yy = min(val, ymax2)
    body.append(f'<circle cx="{sx(J):.1f}" cy="{sy(yy):.1f}" r="4.5" {fill("line", "#2563b8")} stroke="var(--surface,#fff)" stroke-width="1.5"><title>J = {J}: ν₂(d_J) = {val}, bound s₂(J)+1 = {b}{" (tight)" if val == b else ""}</title></circle>')
tight = [J for J in range(1, M + 1) if v2(d[J]) == s2(J) + 1]
fig2 = ('<figure>\n<div class="legend"><span><i class="sw" style="background:var(--line)"></i><span>ν₂(d<sub>J</sub>), the tail coefficients of R(v)³</span></span>'
        '<span><i class="sw" style="background:var(--petal)"></i><span>the jewel bound s₂(J) + 1</span></span></div>\n'
        + svg("2-adic valuations of the tail coefficients against the jewel bound", body)
        + f'\n<figcaption>The jewel, coefficient by coefficient, for R(v)³ (M = 45). Every dot is on or above the staircase s₂(J) + 1: the bound that survives products and doubling. '
        f'It is met exactly at J = {", ".join(map(str, tight))}. Values above {ymax2} are drawn at {ymax2}; hover a dot for its value.</figcaption>\n</figure>')

# inject ----------------------------------------------------------------------
page = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")
html = open(page, encoding="utf-8").read()
for name, fig in (("terms", fig1), ("jewel", fig2)):
    pat = re.compile(rf"<!--fig:{name}-->.*?<!--/fig:{name}-->", re.S)
    assert pat.search(html), name
    html = pat.sub(lambda m: f"<!--fig:{name}-->\n{fig}\n<!--/fig:{name}-->", html)
open(page, "w", encoding="utf-8").write(html)
print(f"a(6) = {a_fold}, nu2 = {v2(a_fold)}, s2(45) = {s2(M)}; tight at J = {tight}; max tail nu2 = {max(x for x in vals[1:] if x is not None)}")
