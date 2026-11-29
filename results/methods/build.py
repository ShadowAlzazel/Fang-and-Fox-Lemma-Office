"""Builds results/methods/index.html: what is new in our methods, drawn.

Run from this folder:  python3 build.py   (about 20 s; needs only the Office lanterns)
Figures are inline SVG coloured through CSS variables, so they follow the page's light and dark
themes. Series colours (--s1..--s4) were checked with the dataviz palette validator: light mode passes
on all pairs; dark mode passes on every pair that touches in a figure (a-b, b-c, c-d, d-a); every
coloured mark also carries a text label.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "spectre", "lantern"))
from spectre_exact import level, leaves, compose, IDT, xy, star_triples  # noqa: E402
from boundary import boundary_cycle, arcs, ccw_edges  # noqa: E402
from arc_rules import child_data  # noqa: E402

FONT = "Instrument Sans,Helvetica Neue,Arial,sans-serif"
MONO = "IBM Plex Mono,ui-monospace,monospace"
ARC = {(0, 1): "a", (1, 2): "b", (2, 3): "c", (3, 0): "d"}      # a supertile's own arcs, counterclockwise
CHILD_ARC = {(1, 0): "a", (2, 1): "b", (3, 2): "c", (0, 3): "d"}  # a child's arcs seen in its parent (reflected)
COLOR = {"a": "var(--s1)", "b": "var(--s2)", "c": "var(--s3)", "d": "var(--s4)"}


def sub(base, s):
    return f'{base}<tspan baseline-shift="sub" font-size="72%">{s}</tspan>'


def text(x, y, s, size=12, fill="var(--ink)", anchor="start", weight="normal", font=FONT, halo=False):
    h = ' paint-order="stroke" stroke="var(--surface)" stroke-width="3.5" stroke-linejoin="round"' if halo else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-family="{font}" font-weight="{weight}" '
            f'text-anchor="{anchor}" style="fill:{fill}"{h}>{s}</text>')


class Frame:
    """Maps plane points to an SVG box (y up in the plane, y down on screen)."""

    def __init__(self, pts, x0, y0, w, h, pad=0.0):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.minx, self.maxy = min(xs) - pad, max(ys) + pad
        span = max(max(xs) - min(xs), max(ys) - min(ys)) + 2 * pad
        self.s = min(w / (max(xs) - min(xs) + 2 * pad), h / (max(ys) - min(ys) + 2 * pad))
        self.x0 = x0 + (w - (max(xs) - min(xs) + 2 * pad) * self.s) / 2
        self.y0 = y0 + (h - (max(ys) - min(ys) + 2 * pad) * self.s) / 2

    def __call__(self, p):
        x, y = xy(p) if len(p) == 4 else p
        return self.x0 + (x - self.minx) * self.s, self.y0 + (self.maxy - y) * self.s


def path(frame, pts, close=True, prec=1):
    q = [frame(p) for p in pts]
    f = f"{{:.{prec}f}}"
    d = "M" + " L".join(f"{f.format(x)} {f.format(y)}" for x, y in q)
    return d + (" Z" if close else "")


# ---------------------------------------------------------------- figure 1: seams and stars
def fig_seams():
    S4, _ = level(4)
    kids = []
    for child, Tc in S4[1]:
        kids.append((leaves(child, compose(IDT, Tc)), [leaves(g, compose(Tc, Tg)) for g, Tg in child[1]]))
    tiles, owner = [], []
    for ci, (t, _) in enumerate(kids):
        tiles += t
        owner += [ci] * len(t)
    trip = star_triples(tiles)
    outlines = [boundary_cycle(t) for t, _ in kids]
    fr = Frame([xy(p) for c in outlines for p in c], 10, 10, 640, 640, pad=3)
    body = []
    for ci, c in enumerate(outlines):
        body.append(f'<path d="{path(fr, c, prec=0)}" style="fill:var(--rule);fill-opacity:{0.28 if ci % 2 else 0.6}"/>')
    for _, grand in kids:
        for g in grand:
            body.append(f'<path d="{path(fr, boundary_cycle(g), prec=0)}" style="fill:none;stroke:var(--muted)" stroke-width="0.6" stroke-opacity="0.55"/>')
    for c in outlines:
        body.append(f'<path d="{path(fr, c, prec=0)}" style="fill:none;stroke:var(--ink)" stroke-width="1.7" stroke-linejoin="round"/>')
    counts = {}
    for key, (c, rad) in trip.items():
        cx = float(c[0][0]) + float(c[0][1]) * math.sqrt(3)
        cy = float(c[1][0]) + float(c[1][1]) * math.sqrt(3)
        major = rad > 4.1
        born4 = len({owner[i] for i in key}) > 1
        counts[(major, born4)] = counts.get((major, born4), 0) + 1
        x, y = fr((cx, cy))
        tip = ("major" if major else "minor") + " star triple, born at level " + ("4 on a seam between two children" if born4 else "3 inside one child")
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.6 if born4 else 2.4}" style="fill:{"var(--s2)" if major else "var(--s1)"};stroke:var(--surface)" stroke-width="{1.2 if born4 else 0.6}"><title>{tip}</title></circle>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 660" role="img" '
           f'aria-label="The level-4 Spectre supertile with its 8 children and 63 grandchildren outlined; star triples sit on the seams">'
           + "".join(body) + "</svg>")
    assert counts == {(True, True): 94, (True, False): 142, (False, True): 57, (False, False): 79}, counts
    return svg, counts


# ---------------------------------------------------------------- figure 2: the boundary substitution
def runs_of_parent(X):
    """Parent boundary cycle split into runs of one child arc each: list of (type, points)."""
    kids = child_data(X)
    owner = {}
    for ci, (tl, ccyc, cquad) in enumerate(kids):
        for qa, qb, pts in arcs(ccyc, cquad):
            for t in range(len(pts) - 1):
                owner[(pts[t], pts[t + 1])] = (ci, CHILD_ARC[(qa, qb)])
    cyc = boundary_cycle([T for tl, _, _ in kids for T in tl])
    par = arcs(cyc, X[2])
    out = []
    for qa, qb, pts in par:
        pieces = []
        for t in range(len(pts) - 1):
            key = owner[(pts[t], pts[t + 1])]
            if pieces and pieces[-1][0] == key:
                pieces[-1][1].append(pts[t + 1])
            else:
                pieces.append([key, [pts[t], pts[t + 1]]])
        out.append((ARC[(qa, qb)], [(k[1], p) for k, p in pieces]))
    return out, kids


def outward_label(fr, pts, dist):
    """A point beside the middle of an open boundary run, pushed outward (counterclockwise boundary)."""
    m = len(pts) // 2
    (x1, y1), (x2, y2) = fr(pts[max(0, m - 3)]), fr(pts[min(len(pts) - 1, m + 3)])
    xm, ym = fr(pts[m])
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1.0
    # on screen y points down, so the outward (right-hand in the plane) normal is (-dy, dx)
    return xm - dy / n * dist, ym + dx / n * dist


def fig_substitution():
    S2, _ = level(2)
    S3, _ = level(3)
    # left panel: S_2 and its four arcs
    L = []
    tiles2 = leaves(S2)
    cyc2 = boundary_cycle(tiles2)
    frL = Frame([xy(p) for p in cyc2], 30, 40, 300, 300, pad=2)
    for T in tiles2:
        vs = [e[0] for e in ccw_edges(T)]
        L.append(f'<path d="{path(frL, vs)}" style="fill:none;stroke:var(--rule)" stroke-width="0.7"/>')
    for qa, qb, pts in arcs(cyc2, S2[2]):
        nm = ARC[(qa, qb)]
        L.append(f'<path d="{path(frL, pts, close=False)}" style="fill:none;stroke:{COLOR[nm]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><title>arc {nm} of S2</title></path>')
        x, y = outward_label(frL, pts, 17)
        L.append(text(x, y + 6, nm, 18, "var(--ink)", "middle", "bold", halo=True))
    for i, q in enumerate(S2[2]):
        x, y = frL(q)
        L.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" style="fill:var(--ink);stroke:var(--surface)" stroke-width="1.5"/>')
    L.append(text(180, 24, sub("S", "2") + ": four arcs between the quad points", 15, "var(--ink)", "middle", "600"))
    L.append(text(180, 362, "71 tiles · arc lengths 34, 34, 76, 38", 13, "var(--muted)", "middle"))
    left = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 376" style="flex:360 1 288px" role="img" '
            f'aria-label="The level-2 Spectre supertile with its four boundary arcs a, b, c, d">' + "".join(L) + "</svg>")
    # right panel: S_3, its boundary cut into child arcs, its own arcs named
    R = []
    runs, kids = runs_of_parent(S3)
    cyc3 = boundary_cycle([T for tl, _, _ in kids for T in tl])
    frR = Frame([xy(p) for p in cyc3], 70, 50, 380, 380, pad=3)
    for tl, ccyc, _ in kids:
        R.append(f'<path d="{path(frR, ccyc)}" style="fill:var(--rule);fill-opacity:0.35;stroke:var(--muted)" stroke-width="0.8" stroke-opacity="0.7"/>')
    words = {}
    par_arcs = {ARC[(qa, qb)]: pts for qa, qb, pts in arcs(cyc3, S3[2])}
    for parent_name, pieces in runs:
        words[parent_name] = " ".join(t for t, _ in pieces)
        for t, pts in pieces:
            R.append(f'<path d="{path(frR, pts, close=False)}" style="fill:none;stroke:{COLOR[t]}" stroke-width="4.5" stroke-linecap="butt" stroke-linejoin="round"><title>a child arc of type {t}, inside arc {parent_name} of S3</title></path>')
            x, y = outward_label(frR, pts, 12)
            R.append(text(x, y + 5, t, 13, "var(--ink)", "middle", "600", halo=True))
    poly = [frR(p) for p in cyc3]
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)

    def inside(x, y):
        c = False
        for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c

    def near(x, y, r):
        return any((px - x) ** 2 + (py - y) ** 2 < r * r for px, py in poly[::3])

    for parent_name, pts in par_arcs.items():
        q = [frR(p) for p in pts]
        mx, my = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)
        ux, uy = mx - cx, my - cy
        n = math.hypot(ux, uy) or 1.0
        ux, uy = ux / n, uy / n
        t = 0.0
        while inside(mx + t * ux, my + t * uy) or near(mx + t * ux, my + t * uy, 26):
            t += 2.0
        x, y = min(max(mx + t * ux, 34), 486), min(max(my + t * uy, 40), 470)
        R.append(text(x, y + 6, f"arc {parent_name}", 15, "var(--ink)", "middle", "bold", halo=True))
    R.append(text(260, 24, sub("S", "3") + ": each arc is a chain of whole child arcs", 15, "var(--ink)", "middle", "600"))
    R.append(text(260, 478, "559 tiles in 8 children · arc lengths 144, 144, 322, 148", 13, "var(--muted)", "middle"))
    for i, q in enumerate(S3[2]):
        x, y = frR(q)
        R.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" style="fill:var(--ink);stroke:var(--surface)" stroke-width="1.5"/>')
    right = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 492" style="flex:520 1 416px" role="img" '
             f'aria-label="The level-3 supertile: its arcs are chains of whole child arcs, a to b c b, b to a b c, c to b c b a b c b, d to a d c">' + "".join(R) + "</svg>")
    assert words == {"a": "b c b", "b": "a b c", "c": "b c b a b c b", "d": "a d c"}, words
    return left, right, words


# ---------------------------------------------------------------- figure 3: spectral = a clique in the shadow graph
def fig_shadow_example():
    N, A, B = 12, [0, 1, 2], [0, 4, 8]
    out = []

    def ring(cx, cy, r):
        return {k: (cx + r * math.sin(2 * math.pi * k / N), cy - r * math.cos(2 * math.pi * k / N)) for k in range(N)}

    def frame(body, label):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 292" role="img" aria-label="{label}">'
                + "".join(body) + "</svg>")

    # panel 1: A on the circle
    b1 = []
    P = ring(120, 150, 82)
    b1.append('<circle cx="120" cy="150" r="82" style="fill:none;stroke:var(--rule)" stroke-width="1"/>')
    for k, (x, y) in P.items():
        on = k in A
        b1.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if on else 4.5}" style="fill:{"var(--s2)" if on else "var(--surface)"};stroke:{"var(--surface)" if on else "var(--muted)"}" stroke-width="{2 if on else 1}"/>')
        lx, ly = 120 + 103 * math.sin(2 * math.pi * k / N), 150 - 103 * math.cos(2 * math.pi * k / N)
        b1.append(text(lx, ly + 4.5, str(k), 12.5, "var(--muted)", "middle", font=MONO))
    b1.append(text(120, 24, "1. A = {0, 1, 2} in " + sub("ℤ", "12"), 15, "var(--ink)", "middle", "600"))
    b1.append(text(120, 280, "mask 1 + X + X² = " + sub("Φ", "3") + "(X)", 13, "var(--muted)", "middle"))
    out.append(frame(b1, "A = {0,1,2} on the circle of Z_12"))
    # panel 2: the divisor lattice with the shadow
    b2 = []
    pos = {1: (60, 230), 2: (120, 200), 4: (180, 170), 3: (60, 140), 6: (120, 110), 12: (180, 80)}
    for a, b in [(1, 2), (2, 4), (3, 6), (6, 12), (1, 3), (2, 6), (4, 12)]:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        b2.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:var(--rule)" stroke-width="1.5"/>')
    for d, (x, y) in pos.items():
        on = d == 3
        b2.append(f'<circle cx="{x}" cy="{y}" r="16" style="fill:{"var(--s3)" if on else "var(--surface)"};stroke:{"var(--surface)" if on else "var(--muted)"}" stroke-width="{2 if on else 1}"><title>{"in the shadow: Φ_3 divides the mask" if on else "not in the shadow"}</title></circle>')
        b2.append(text(x, y + 4.5, str(d), 13, "var(--ink)", "middle", "600" if on else "normal", MONO))
    b2.append(text(120, 24, "2. its shadow " + sub("S", "A") + " = {3}", 15, "var(--ink)", "middle", "600"))
    b2.append(text(120, 280, "divisors d of 12 with " + sub("Φ", "d") + " | mask", 13, "var(--muted)", "middle"))
    out.append(frame(b2, "The divisor lattice of 12 with the shadow {3} marked"))
    # panel 3: the shadow graph and a maximum clique
    b3 = []
    Q = ring(120, 150, 82)
    for x in range(N):
        for y in range(x + 1, N):
            if N // math.gcd(y - x, N) == 3:
                hot = x in B and y in B
                (x1, y1), (x2, y2) = Q[x], Q[y]
                b3.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" style="stroke:{"var(--s1)" if hot else "var(--rule)"}" stroke-width="{3.2 if hot else 1.4}"/>')
    for k, (x, y) in Q.items():
        on = k in B
        b3.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if on else 4.5}" style="fill:{"var(--s1)" if on else "var(--surface)"};stroke:{"var(--surface)" if on else "var(--muted)"}" stroke-width="{2 if on else 1}"/>')
        lx, ly = 120 + 103 * math.sin(2 * math.pi * k / N), 150 - 103 * math.cos(2 * math.pi * k / N)
        b3.append(text(lx, ly + 4.5, str(k), 12.5, "var(--muted)", "middle", font=MONO))
    b3.append(text(120, 24, "3. the shadow graph " + sub("G", "{3}"), 15, "var(--ink)", "middle", "600"))
    b3.append(text(120, 280, "x ~ y when ord(x − y) = 3", 13, "var(--muted)", "middle"))
    out.append(frame(b3, "The shadow graph of {3} on Z_12: four triangles; the clique {0,4,8} is a spectrum"))
    return out


# ---------------------------------------------------------------- figure 4: how suspicious shadows die
MECH = [  # (order, size, forced prime power, forced T2 product, forced other divisor, joint); realized: 0 everywhere
    ("36", 12, 59, 7, 0, 0),
    ("60", 184, 377, 86, 0, 0),
    ("72", 192, 428, 45, 0, 0),
    ("90", 134, 389, 109, 0, 0),  # 8 near misses: 2 is forced via the fiber lemma (the solver alone had timed out)
]
MECH_NAMES = ["no set of that size exists", "a missing prime power is forced", "a missing T2 product is forced",
              "another divisor is forced", "two divisors at once"]
MECH_COLS = ["var(--s1)", "var(--s2)", "var(--s3)", "var(--s4)", "var(--muted)"]


def zn(n, size):
    return f'ℤ<tspan dy="{size * 0.3:.1f}" font-size="{size * 0.68:.1f}">{n}</tspan>'


def fig_mechanisms(rows):
    W, left, right, top, rowh, barh = 460, 10, 10, 8, 64, 24
    scale = (W - left - right) / max(sum(r[1:]) for r in rows)
    body = []
    for i, r in enumerate(rows):
        y = top + i * rowh
        total = sum(r[1:])
        extra = [f"{r[4]} other divisor" if r[4] else "", f"{r[5]} joint" if r[5] else ""]
        note = " · ".join(e for e in extra if e)
        body.append(text(left, y + 15, zn(r[0], 16), 16, "var(--ink)", "start", "600"))
        body.append(text(left + 40, y + 15, f"{total} checked · realized: 0" + (f" · {note}" if note else ""), 12.5, "var(--muted)", "start"))
        x, yb = left, y + 24
        for j, v in enumerate(r[1:]):
            w = v * scale
            if w <= 0:
                continue
            body.append(f'<rect x="{x:.1f}" y="{yb}" width="{max(w - 2, 1.5):.1f}" height="{barh}" rx="3" style="fill:{MECH_COLS[j]}"><title>Z{r[0]}: {v} shadows, {MECH_NAMES[j]}</title></rect>')
            if w > 30:
                body.append(text(x + w / 2 - 1, yb + barh / 2 + 4.5, str(v), 12.5, "#ffffff", "middle", "600"))
            x += w
    h = top + len(rows) * rowh
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" style="max-width:600px;display:block;margin:0 auto" role="img" '
            f'aria-label="For each order, how the suspicious shadows die; none is realized">'
            + "".join(body) + "</svg>")


# ---------------------------------------------------------------- figure 5: the twisted-coset lemma
Z180 = os.path.join(HERE, "..", "fuglede-dim1", "lantern", "z180")


def twist_cases():
    """The two worked cases, checked against twist_lemma.py."""
    sys.path.insert(0, Z180)
    from twist_lemma import Twist
    tw = Twist(180)
    a = tw.check([3, 5, 6, 15, 20, 36, 60, 180], 30)
    b = tw.check([4, 5, 6, 10, 12, 18, 20, 30, 60], 20)
    assert (a["rule"], a["d"], a["m"], a["g"], a["q"]) == ("ii", 4, 45, 60, 15), a
    assert (b["rule"], b["d"], b["m"], b["g"], b["q"]) == ("iii", 2, 15, 180, 15), b
    return tw


def fig_twist():
    # panel a: counting. Z_180 as 45 fibers j + 45Z (4 points each), in three cosets of 3Z (15 fibers each)
    A = []
    A.append(text(180, 22, "Counting: |A| = 30", 15, "var(--ink)", "middle", "600"))
    A.append(text(180, 40, "shadow {3, 5, 6, 15, 20, 36, 60, 180}", 12.5, "var(--muted)", "middle"))
    x0, step, cw, ch, gap = 64, 19, 13, 7.5, 1.5
    for r in range(3):
        y = 76 + r * 50
        A.append(text(10, y + 21, f"{r} + 3ℤ", 12.5, "var(--ink)", "start", "600" if r == 0 else "normal", MONO))
        for c in range(15):
            x = x0 + c * step
            hot = r == 0
            j = r + 3 * c
            for t in range(4):
                A.append(f'<rect x="{x}" y="{y + t * (ch + gap):.1f}" width="{cw}" height="{ch}" rx="1.5" '
                         f'style="fill:{"var(--s1)" if hot else "var(--surface)"};fill-opacity:{0.22 if hot else 1};'
                         f'stroke:{"var(--s1)" if hot else "var(--muted)"};stroke-opacity:{1 if hot else 0.6}" stroke-width="{1.2 if hot else 0.8}">'
                         f'<title>the point {j + 45 * t} of Z180, in the fiber {j} + 45Z</title></rect>')
    # bracket over the hot coset
    yb = 70
    A.append(f'<path d="M{x0} {yb} V{yb - 5} H{x0 + 14 * step + cw} V{yb}" style="fill:none;stroke:var(--s1)" stroke-width="1.6"/>')
    A.append(text(x0 + (14 * step + cw) / 2, yb - 9, "one twisted sum τ ≠ 0 on all 15 fibers", 12.5, "var(--ink)", "middle", halo=True))
    A.append(text(180, 252, "so all 15 fibers meet A: ≥ 15 points here", 13, "var(--ink)", "middle", "600"))
    A.append(text(180, 270, "but 3 ∈ S, so each coset of 3ℤ has 30/3 = 10", 12.5, "var(--muted)", "middle"))
    left = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 282" style="flex:360 1 288px" role="img" '
            f'aria-label="Z_180 drawn as 45 fibers of 4 points in three cosets of 3Z; in one coset the order-4 twisted sum is the same nonzero number on all 15 fibers, '
            f'so it needs 15 points, but it holds only 10">' + "".join(A) + "</svg>")
    # panel b: congruence. 15 cosets of 15Z, one signed count tau != 0, counts = tau mod 2
    B = []
    B.append(text(180, 22, "Congruence: |A| = 20", 15, "var(--ink)", "middle", "600"))
    B.append(text(180, 40, "shadow has 6, 10, 30 but not 2", 12.5, "var(--muted)", "middle"))
    B.append(text(180, 66, "15 cosets of 15ℤ; in each, #even − #odd = τ ≠ 0", 12.5, "var(--ink)", "middle"))
    bx, bstep, bw = 23, 21, 18
    rows = [("if τ is odd: every count is odd, ≥ 1", "1", "var(--s1)", "15 odd numbers: the sum is odd, never 20"),
            ("if τ is even: every count is even, ≥ 2", "2", "var(--s1)", "the sum is at least 30 > 20")]
    for i, (head, digit, col, foot) in enumerate(rows):
        y = 100 + i * 84
        B.append(text(180, y, head, 12.5, "var(--ink)", "middle", "600"))
        for c in range(15):
            x = bx + c * bstep
            B.append(f'<rect x="{x}" y="{y + 8}" width="{bw}" height="{bw}" rx="3" style="fill:{col};fill-opacity:0.25;stroke:{col}" stroke-width="1.3">'
                     f'<title>the coset {c} + 15Z (12 points): its count is {"odd" if digit == "1" else "even and at least 2"}</title></rect>')
            B.append(text(x + bw / 2, y + 8 + bw / 2 + 4.5, digit, 12.5, "var(--ink)", "middle", "600", MONO))
        B.append(text(180, y + 46, foot, 12.5, "var(--muted)", "middle"))
    B.append(text(180, 270, "either way |A| ≠ 20, so 2 must be in the shadow", 13, "var(--ink)", "middle", "600"))
    right = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 282" style="flex:360 1 288px" role="img" '
             f'aria-label="15 cosets of 15Z with the same nonzero signed count; odd counts give an odd total, even counts give at least 30, so a set of 20 is impossible">'
             + "".join(B) + "</svg>")
    return left, right


def census_cover(tw):
    """How the Z_180 census decided each pair, and whether the lemma alone also closes it."""
    import glob
    import json
    run = os.path.join(Z180, "run")
    pairs = [tuple(p) for p in json.load(open(os.path.join(run, "pairs_180.json")))["pairs"]]
    how = {}
    for f in sorted(glob.glob(os.path.join(run, "pairs_180*.jsonl"))):
        for line in open(f):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("result") in (None, "unknown"):
                continue
            for m in r.get("masks", [r["m"]]):
                how[(m, r["k"])] = r["result"]
    D = tw.D[1:]
    rows = {}
    for m, k in pairs:
        h = how[(m, k)]
        h = "lemma" if h in ("fiber_lemma", "twist_lemma") else h
        closes = tw.check([D[i] for i in range(len(D)) if m >> i & 1], k) is not None
        tot, yes = rows.get(h, (0, 0))
        rows[h] = (tot + 1, yes + closes)
    return rows


COVER_NAMES = [("relaxed_infeasible", "no set of that size vanishes on S"), ("forced_divisor", "a missing divisor is forced"),
               ("exact_infeasible", "the exact model is infeasible"), ("lemma", "fiber lemma (19) and the last five (5)")]


def fig_cover(rows):
    W, left, right, top, rowh, barh = 460, 10, 10, 8, 68, 22
    scale = (W - left - right) / max(t for t, _ in rows.values())
    body = []
    for i, (key, name) in enumerate(COVER_NAMES):
        tot, yes = rows[key]
        y = top + i * rowh
        body.append(text(left, y + 14, name, 13, "var(--ink)", "start", "600"))
        body.append(text(left, y + 30, f"{tot:,} pairs · the lemma alone closes {yes:,}", 12.5, "var(--muted)", "start"))
        x, yb = left, y + 36
        for v, col, lab in [(yes, "var(--s1)", "the twisted-coset lemma closes it too"), (tot - yes, "var(--muted)", "only the solver decides it")]:
            w = v * scale
            if v == 0:
                continue
            body.append(f'<rect x="{x:.1f}" y="{yb}" width="{max(w - 2, 1.5):.1f}" height="{barh}" rx="3" '
                        f'style="fill:{col};fill-opacity:{1 if col == "var(--s1)" else 0.45}"><title>{name}: {v:,} pairs, {lab}</title></rect>')
            x += w
    h = top + len(COVER_NAMES) * rowh + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" style="max-width:600px;display:block;margin:0 auto" role="img" '
            f'aria-label="For each way the Z_180 census decided a pair, how many the twisted-coset lemma alone also closes: 42,231 of 45,580 in all">'
            + "".join(body) + "</svg>")


# ---------------------------------------------------------------- the page
def build():
    seams_svg, seam_counts = fig_seams()
    subst_left, subst_right, words = fig_substitution()
    shadow_panels = fig_shadow_example()
    mech_rows = list(MECH)
    extra = os.path.join(HERE, "mechanisms_extra.txt")  # later orders, appended as runs finish: N,size,pp,t2
    if os.path.exists(extra):
        for line in open(extra):
            if line.strip() and not line.startswith("#"):
                f = line.strip().split(",")
                mech_rows.append((f[0],) + tuple(int(v) for v in f[1:]))
    mech_svg = fig_mechanisms(mech_rows)
    mech_table = "".join(f'<tr><td>ℤ<sub>{r[0]}</sub></td><td class="num">{sum(r[1:])}</td>' + "".join(f'<td class="num">{v}</td>' for v in r[1:4]) + '<td class="num">0</td></tr>' for r in mech_rows)
    tw = twist_cases()
    twist_left, twist_right = fig_twist()
    cover = census_cover(tw)
    assert sum(t for t, _ in cover.values()) == 45580 and sum(y for _, y in cover.values()) == 42231, cover
    cover_svg = fig_cover(cover)
    cover_table = "".join(f'<tr><td>{name}</td><td class="num">{cover[key][0]:,}</td><td class="num">{cover[key][1]:,}</td>'
                          f'<td class="num">{cover[key][0] - cover[key][1]:,}</td></tr>' for key, name in COVER_NAMES)
    cover_table += (f'<tr><td><b>all pairs</b></td><td class="num"><b>45,580</b></td><td class="num"><b>42,231</b></td>'
                    f'<td class="num"><b>3,349</b></td></tr>')
    html = open(os.path.join(HERE, "page.template.html"), encoding="utf-8").read()
    for key, val in {"{{FIG_SEAMS}}": seams_svg, "{{FIG_SUBST}}": f'<div class="panels">{subst_left}{subst_right}</div>',
                     "{{FIG_SHADOW}}": '<div class="panels three">' + "".join(shadow_panels) + "</div>",
                     "{{FIG_MECH}}": mech_svg, "{{MECH_TABLE}}": mech_table,
                     "{{FIG_TWIST}}": f'<div class="panels">{twist_left}{twist_right}</div>',
                     "{{FIG_COVER}}": cover_svg, "{{COVER_TABLE}}": cover_table}.items():
        assert html.count(key) == 1, key
        html = html.replace(key, val)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
    print("index.html", len(html) // 1024, "KB; seam counts", seam_counts, "; words", words)


if __name__ == "__main__":
    build()
