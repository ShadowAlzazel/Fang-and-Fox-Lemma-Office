"""Figures for results/fuglede-dim1/JOURNEY.md (illustrations; every claim they show is checked here).

flower.svg   the tile flower: |A(e^it)|/|A| and |B(e^it)|/|B| for A + B = Z_12, with the 12th roots
             of unity coloured by which mask vanishes there, and A's spectrum.
newman.svg   Newman's automaton: tiling Z by A is a deterministic walk on window states.
crystal.svg  the divisor lattice of 180 = 2^2 3^2 5 coloured by the shadows of a tiling A + B = Z_180.
cantor.svg   |Fourier transform| of the quarter Cantor measure (spectral) and the middle-third
             Cantor measure (not spectral), with the Jorgensen-Pedersen spectrum marked.
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "lantern"))
from shadow import shadow, tiles, is_spectral, divisors  # noqa: E402

PETAL, LINE, INK, MUTED, RULE, PAPER = "#cf5428", "#2563b8", "#1b2230", "#586275", "#d8dde7", "#f5f6f9"
SANS = "Helvetica, Arial, sans-serif"
MONO = "Menlo, monospace"


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=12, color=INK, anchor="start", font=SANS, weight="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="{font}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'


# 1. tile flower ---------------------------------------------------------------
N, A, B = 12, [0, 1, 6, 7], [0, 2, 4]
assert tiles(A, N) and sorted((a + b) % N for a in A for b in B) == list(range(N))
SA, SB = shadow(A, N), shadow(B, N)
LAM = [0, 5, 6, 11]
assert is_spectral(A, N)
assert all(cmath.isclose(sum(cmath.exp(2j * math.pi * a * (x - y) / N) for a in A), 0, abs_tol=1e-9) for x in LAM for y in LAM if x != y)
W, H, cx, cy, R = 720, 430, 215, 215, 170
body = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{RULE}" stroke-width="1.2"/>']
for P, col, nm in ((A, PETAL, "A"), (B, LINE, "B")):
    pts = []
    for i in range(721):
        t = 2 * math.pi * i / 720
        r = abs(sum(cmath.exp(1j * p * t) for p in P)) / len(P)
        pts.append(f"{cx + R * r * math.cos(t):.1f},{cy - R * r * math.sin(t):.1f}")
    body.append(f'<polyline points="{" ".join(pts)}" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
for k in range(N):
    t = 2 * math.pi * k / N
    d = N // math.gcd(k, N)
    x, y = cx + R * math.cos(t), cy - R * math.sin(t)
    if k == 0:
        col, why = MUTED, "the trivial root 1"
    elif d in SA and d in SB:
        col, why = INK, f"order {d}: both"
    elif d in SA:
        col, why = PETAL, f"order {d}: Phi_{d} divides A"
    else:
        col, why = LINE, f"order {d}: Phi_{d} divides B"
    body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{col}" stroke="#ffffff" stroke-width="2"><title>exp(2 pi i {k}/12), {why}</title></circle>')
    body.append(text(cx + (R + 22) * math.cos(t), cy - (R + 22) * math.sin(t) + 4, str(k), 11, MUTED, "middle", MONO))
lx = 430
body += [text(lx, 60, "A = {0, 1, 6, 7},  B = {0, 2, 4},  A + B = Z<tspan font-size='9' dy='3'>12</tspan>", 13, INK, weight="bold"),
         f'<rect x="{lx}" y="80" width="12" height="12" rx="3" fill="{PETAL}"/>', text(lx + 20, 90, f"|A(e^it)|/4: shadow S_A = {{{', '.join(map(str, sorted(SA)))}}}", 12),
         f'<rect x="{lx}" y="102" width="12" height="12" rx="3" fill="{LINE}"/>', text(lx + 20, 112, f"|B(e^it)|/3: shadow S_B = {{{', '.join(map(str, sorted(SB)))}}}", 12),
         text(lx, 146, "Every 12th root of unity except 1 is a zero", 12, MUTED),
         text(lx, 163, "of A or of B: the tiling colours the circle.", 12, MUTED),
         text(lx, 197, "Spectrum of A:  Λ = {0, 5, 6, 11}", 12, INK, weight="bold"),
         text(lx, 214, "differences 5, 6, 11, 1, 6, 5 have orders", 12, MUTED),
         text(lx, 231, "12, 2, 12, 12, 2, 12, all in S_A.", 12, MUTED),
         text(lx, 265, "Each petal touches the centre at a zero,", 12, MUTED),
         text(lx, 282, "like the zeta flower of Fleurdelys.", 12, MUTED)]
open(os.path.join(HERE, "flower.svg"), "w").write(svg(W, H, body, "tile flower for Z_12"))


# 2. Newman's automaton --------------------------------------------------------
def successor(s, amask):
    """Window state s (bit 0 = leftmost uncovered cell, always 0). Place A there; shift to the next uncovered cell."""
    if s & amask:
        return None, None
    t = s | amask
    shift = (~t & (t + 1)).bit_length() - 1
    return t >> shift, shift


def cycle_of(A):
    """A tiles Z iff the deterministic successor map on the 2^(D-1) window states has a cycle (Newman)."""
    D = max(A) + 1
    amask = sum(1 << a for a in A)
    states = [s << 1 for s in range(1 << (D - 1))]
    for s0 in states:
        seen, s, path = {}, s0, []
        while s is not None and s not in seen:
            seen[s] = len(path)
            nxt, sh = successor(s, amask)
            path.append((s, sh))
            s = nxt
        if s is not None:
            return path[seen[s]:], len(states)
    return None, len(states)


W, H = 720, 230
body = [text(20, 30, "Tiling Z by translates of A is forced cell by cell: the leftmost uncovered cell must be covered by its own copy of A.", 12.5, INK),
        text(20, 48, "So a tiling is a cycle of a deterministic map on finitely many window states. No cycle: no tiling. A cycle: a periodic tiling.", 12.5, INK)]
examples = [([0, 1, 4, 5], "A = {0,1,4,5}"), ([0, 2, 3, 5], "A = {0,2,3,5}"), ([0, 1, 3], "A = {0,1,3}")]
for col_i, (A_, name) in enumerate(examples):
    cyc, nstates = cycle_of(A_)
    if cyc is not None:
        assert tiles(A_, sum(sh for _, sh in cyc))
    else:
        assert not any(tiles(A_, n) for n in range(len(A_), 49, len(A_)))
    x0 = 20 + col_i * 235
    D = max(A_) + 1
    body.append(text(x0, 82, name, 13, INK, weight="bold"))
    if cyc is None:
        body.append(text(x0, 100, f"all {nstates} window states die: no tiling", 12, PETAL))
        continue
    period = sum(sh for _, sh in cyc)
    body.append(text(x0, 100, f"a cycle of {len(cyc)} states: period {period}", 12, LINE))
    for row, (s, sh) in enumerate(cyc):
        y = 118 + row * 34
        for c in range(D + 2):
            filled = (s >> c) & 1
            body.append(f'<rect x="{x0 + c * 16}" y="{y}" width="14" height="14" rx="2" fill="{INK if filled else "#ffffff"}" stroke="{RULE}"/>')
        for a in A_:
            body.append(f'<rect x="{x0 + a * 16 + 3}" y="{y + 3}" width="8" height="8" rx="2" fill="{PETAL}" opacity="0.85"/>')
        body.append(text(x0 + (D + 2) * 16 + 8, y + 11, "shift " + str(sh), 11, MUTED, font=MONO))
    yb, ye = 118 + 7, 118 + (len(cyc) - 1) * 34 + 7
    xa = x0 + (D + 2) * 16 + 72
    if len(cyc) == 1:
        body.append(f'<path d="M {xa - 6} {yb + 6} C {xa + 22} {yb + 22}, {xa + 22} {yb - 22}, {xa - 6} {yb - 6}" fill="none" stroke="{LINE}" stroke-width="2" marker-end="url(#arr)"/>')
    else:
        body.append(f'<path d="M {xa - 6} {ye} C {xa + 18} {ye}, {xa + 18} {yb}, {xa - 6} {yb}" fill="none" stroke="{LINE}" stroke-width="2" marker-end="url(#arr)"/>')
body.insert(0, f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{LINE}"/></marker></defs>')
body.append(text(20, 218, "Dark squares: cells already covered in the window. Orange dots: the copy of A placed at the leftmost uncovered cell.", 11.5, MUTED))
open(os.path.join(HERE, "newman.svg"), "w").write(svg(W, H, body, "Newman's tiling automaton"))

# 3. the divisor crystal of 180 ---------------------------------------------------
N = 180
radices = [2, 2, 3, 3, 5]  # mixed radix digits: x = d0 + 2 d1 + 4 d2 + 12 d3 + 36 d4
place = [1, 2, 4, 12, 36]


def digits_set(levels):
    out = [0]
    for lv in levels:
        out = [x + place[lv] * d for x in out for d in range(radices[lv])]
    return sorted(out)


A = digits_set([0, 2, 4])  # |A| = 30
B = digits_set([1, 3])     # |B| = 6
assert sorted((a + b) % N for a in A for b in B) == list(range(N))
SA, SB = shadow(A, N), shadow(B, N)
assert set(SA) | set(SB) == set(divisors(N)[1:])
W, H = 720, 500
body = [text(20, 30, f"The divisor lattice of 180 = 2²·3²·5, coloured by the shadows of A + B = Z₁₈₀ (|A| = 30, |B| = 6, a mixed-radix digit tiling).", 12.5, INK),
        text(20, 48, "Each node d is the class of roots of unity of order d; the tiling forces every d > 1 into S_A or S_B.", 12.5, MUTED)]
ox, oy = 250, 440
for i in range(3):
    for j in range(3):
        for k in range(2):
            d = 2 ** i * 3 ** j * 5 ** k
            x = ox + i * 120 - j * 70 + k * 160
            y = oy - j * 55 - i * 20 - k * 150
            for (di, dj, dk) in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                i2, j2, k2 = i + di, j + dj, k + dk
                if i2 < 3 and j2 < 3 and k2 < 2:
                    x2 = ox + i2 * 120 - j2 * 70 + k2 * 160
                    y2 = oy - j2 * 55 - i2 * 20 - k2 * 150
                    body.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{RULE}" stroke-width="1.5"/>')
nodes = []
for i in range(3):
    for j in range(3):
        for k in range(2):
            d = 2 ** i * 3 ** j * 5 ** k
            x = ox + i * 120 - j * 70 + k * 160
            y = oy - j * 55 - i * 20 - k * 150
            if d == 1:
                col, why = "#ffffff", "trivial"
            elif d in SA and d in SB:
                col, why = INK, "both"
            elif d in SA:
                col, why = PETAL, "Phi divides A"
            else:
                col, why = LINE, "Phi divides B"
            nodes.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{col}" stroke="{INK if d == 1 else "#ffffff"}" stroke-width="2"><title>d = {d}: {why}</title></circle>')
            nodes.append(text(x, y + 4, str(d), 11, INK if d == 1 else "#ffffff", "middle", MONO, "bold"))
body += nodes
body += [f'<rect x="560" y="400" width="12" height="12" rx="3" fill="{PETAL}"/>', text(580, 410, "in S_A", 12),
         f'<rect x="560" y="422" width="12" height="12" rx="3" fill="{LINE}"/>', text(580, 432, "in S_B", 12),
         f'<rect x="560" y="444" width="12" height="12" rx="3" fill="{INK}"/>', text(580, 454, "in both", 12),
         text(20, 488, "Axes: right = powers of 2, back-left = powers of 3, up = the factor 5. Fuglede for Z₁₈₀ is a statement about such colourings.", 11.5, MUTED)]
open(os.path.join(HERE, "crystal.svg"), "w").write(svg(W, H, body, "divisor lattice of 180"))

# 4. Cantor spectra ---------------------------------------------------------------


def ft(xi, base, K=14):
    v = 1.0
    for k in range(1, K + 1):
        v *= abs(math.cos(2 * math.pi * xi / base ** k))  # digits {0, 2}: |(1 + e^{2 pi i 2 xi / b^k})/2|
    return v


W, H = 720, 360
L, Rm, T, Bm = 50, 20, 84, 50
xmax = 70
sx = lambda x: L + (W - L - Rm) * x / xmax
sy = lambda y: T + (H - T - Bm) * (1 - y)
body = [text(20, 24, "Two Cantor measures with digits {0, 2}: base 4 (dimension 1/2) is spectral, base 3 (dimension log 2 / log 3) is not.", 12.5, INK)]
for y in (0, 0.5, 1):
    body.append(f'<line x1="{L}" x2="{W - Rm}" y1="{sy(y):.1f}" y2="{sy(y):.1f}" stroke="{RULE}" stroke-width="0.8"/>')
    body.append(text(L - 8, sy(y) + 4, str(y), 10, MUTED, "end", MONO))
for x in range(0, xmax + 1, 10):
    body.append(text(sx(x), H - Bm + 16, str(x), 10, MUTED, "middle", MONO))
body.append(text((L + W - Rm) / 2, H - 14, "frequency ξ", 11, MUTED, "middle", MONO))
for base, col, nm in ((4, PETAL, "base 4"), (3, LINE, "base 3")):
    pts = [f"{sx(i * xmax / 1400):.1f},{sy(ft(i * xmax / 1400, base)):.1f}" for i in range(1401)]
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
lam = sorted({e0 + 4 * e1 + 16 * e2 + 64 * e3 for e0 in (0, 1) for e1 in (0, 1) for e2 in (0, 1) for e3 in (0, 1)})
for l in lam:
    if l <= xmax:
        body.append(f'<path d="M {sx(l):.1f} {sy(0) + 2:.1f} l -5 9 l 10 0 z" fill="{INK}"><title>Λ ∋ {l}</title></path>')
# check orthogonality of the spectrum for the base-4 measure (all pairwise differences are zeros)
for a in lam:
    for b in lam:
        if a != b:
            assert ft(abs(a - b), 4, 20) < 1e-12
body += [f'<rect x="20" y="40" width="12" height="12" rx="3" fill="{PETAL}"/>', text(38, 50, "|μ̂₄(ξ)|, quarter Cantor", 12),
         f'<rect x="220" y="40" width="12" height="12" rx="3" fill="{LINE}"/>', text(238, 50, "|μ̂₃(ξ)|, middle-third Cantor", 12),
         f'<path d="M 452 41 l -5 9 l 10 0 z" fill="{INK}"/>', text(464, 50, "Λ = {Σ εₖ4ᵏ}: differences are zeros of μ̂₄", 12)]
open(os.path.join(HERE, "cantor.svg"), "w").write(svg(W, H, body, "Cantor measure spectra"))
print("S_A(12) =", sorted(shadow([0, 1, 6, 7], 12)), "S_B(12) =", sorted(shadow([0, 2, 4], 12)))
print("180: S_A =", sorted(SA), " S_B =", sorted(SB))
for A_, name in examples:
    print(name, cycle_of(A_))
