"""Figure for results/a127749/index.html (illustration only; the proof does not use it).

Draws A111967 = inverse of A101688 (L(n,k) = 1 iff k <= n <= 2k) for n, k < N, computed exactly
by forward substitution, and checks it against the closed form
  M(n,k) = [(n+1)/(k+1) is a power of 2] - [(n+1)/(k+2) is a power of 2].
Writes an inline SVG into ../index.html between <!--fig:grid--> and <!--/fig:grid-->.
"""
import os
import re

N = 32


def L(n, k):
    return 1 if k <= n <= 2 * k else 0


M = [[0] * N for _ in range(N)]
for k in range(N):
    for n in range(k, N):
        M[n][k] = (1 if n == k else 0) - sum(L(n, j) * M[j][k] for j in range(k, n))


def pw(m, q):
    return m % q == 0 and (m // q) & (m // q - 1) == 0


for n in range(N):
    for k in range(N):
        assert M[n][k] == int(pw(n + 1, k + 1)) - int(pw(n + 1, k + 2)), (n, k)

MONO = "IBM Plex Mono,monospace"
cell, gap = 17, 2
x0, y0 = 40, 26
sumx = x0 + N * cell + 22  # row-sum column
W = sumx + cell + 40
H = y0 + N * cell + 34


def fill(var, fb):
    return f'style="fill:var(--{var},{fb})"'


def reason(n, k, val):
    if val == 1:
        q = (n + 1) // (k + 1)
        return f"(n+1)/(k+1) = {n + 1}/{k + 1} = {q}, a power of 2"
    if val == -1:
        q = (n + 1) // (k + 2)
        return f"(n+1)/(k+2) = {n + 1}/{k + 2} = {q}, a power of 2"
    return "neither ratio is a power of 2"


body = []
for k in range(0, N, 4):
    body.append(f'<text x="{x0 + k * cell + cell / 2:.1f}" y="{y0 - 8}" text-anchor="middle" font-size="10" font-family="{MONO}" {fill("muted", "#586275")}>{k}</text>')
for n in range(0, N, 4):
    body.append(f'<text x="{x0 - 6}" y="{y0 + n * cell + cell / 2 + 3.5:.1f}" text-anchor="end" font-size="10" font-family="{MONO}" {fill("muted", "#586275")}>{n}</text>')
body.append(f'<text x="{x0 + N * cell / 2:.0f}" y="{H - 8}" text-anchor="middle" font-size="11" font-family="{MONO}" {fill("muted", "#586275")}>column k (top labels) · row n (left labels)</text>')
body.append(f'<text x="{sumx + cell / 2:.1f}" y="{y0 - 8}" text-anchor="middle" font-size="10" font-family="{MONO}" {fill("muted", "#586275")}>Σ</text>')
for n in range(N):
    for k in range(n + 1):
        val = M[n][k]
        x, y = x0 + k * cell + gap / 2, y0 + n * cell + gap / 2
        s = cell - gap
        if val == 0:
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="3" style="fill:var(--paper,#f5f6f9)"><title>n = {n}, k = {k}: 0 ({reason(n, k, 0)})</title></rect>')
        else:
            col = ("line", "#2563b8") if val == 1 else ("petal", "#cf5428")
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="3" {fill(*col)}><title>n = {n}, k = {k}: {val:+d} ({reason(n, k, val)})</title></rect>')
    rs = sum(M[n])
    x, y = sumx + gap / 2, y0 + n * cell + gap / 2
    if rs:
        body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell - gap}" height="{cell - gap}" rx="3" {fill("line", "#2563b8")}><title>row {n}: sum = 1 (n + 1 = {n + 1} is a power of 2)</title></rect>')
    else:
        body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell - gap}" height="{cell - gap}" rx="3" style="fill:var(--paper,#f5f6f9)"><title>row {n}: sum = 0</title></rect>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="The inverse of A101688 for n, k below {N}, with row sums">\n'
       + "\n".join(body) + "\n</svg>")
fig = ('<figure>\n<div class="legend"><span><i class="sw" style="background:var(--line)"></i><span>+1: (n+1)/(k+1) is a power of 2</span></span>'
       '<span><i class="sw" style="background:var(--petal)"></i><span>−1: (n+1)/(k+2) is a power of 2</span></span>'
       '<span><i class="sw" style="background:var(--paper);outline:1px solid var(--rule)"></i><span>0</span></span></div>\n'
       + svg
       + f'\n<figcaption>A111967, the inverse of the window triangle, for n, k &lt; {N} (exact computation, checked cell by cell against the closed form). '
       'The +1s run along the dyadic rays n + 1 = (k + 1)·2<sup>i</sup>, and every −1 sits one column left of a +1, where n + 1 = (k + 2)·2<sup>i</sup>. '
       'The Σ column is the row sum: 1 exactly at n = 2<sup>j</sup> − 1, the Fredholm–Rueppel sequence. Hover a cell for the reason.</figcaption>\n</figure>')

page = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")
html = open(page, encoding="utf-8").read()
pat = re.compile(r"<!--fig:grid-->.*?<!--/fig:grid-->", re.S)
assert pat.search(html)
html = pat.sub(lambda m: f"<!--fig:grid-->\n{fig}\n<!--/fig:grid-->", html)
open(page, "w", encoding="utf-8").write(html)
print("closed form verified on", N, "rows; row sums:", [sum(r) for r in M])
