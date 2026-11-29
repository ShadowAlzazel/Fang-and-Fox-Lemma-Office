"""Exact Spectre supertiles and star triples.

Points live in Z[zeta], zeta = exp(i*pi/6), as integer 4-tuples in the basis (1, z, z^2, z^3) with
z^4 = z^2 - 1. Isometries are (k, s, t): z -> zeta^k * (conj(z) if s else z) + t.
The substitution follows the published construction (Smith-Myers-Kaplan-Goodman-Strauss 2023, as
implemented by C. Kaplan; Python port shrx/spectre), re-implemented here with exact arithmetic.
Only the distinction Gamma (Mystic) / non-Gamma matters for the geometry: every non-Gamma metatile
has children in slots 0..7 with the Gamma child in slot 7; the Gamma metatile omits slot 2.
"""
import math
from fractions import Fraction
from collections import defaultdict

# ---------- Z[zeta12] arithmetic -------------------------------------------------------------


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def mul(a, b):
    c = [0] * 7
    for i in range(4):
        if a[i]:
            for j in range(4):
                c[i + j] += a[i] * b[j]
    # reduce with z^4 = z^2 - 1, z^5 = z^3 - z, z^6 = -1
    r0 = c[0] - c[4] - c[6]
    r1 = c[1] - c[5]
    r2 = c[2] + c[4]
    r3 = c[3] + c[5]
    return (r0, r1, r2, r3)


def conj(a):
    # conj(z) = z - z^3, conj(z^2) = 1 - z^2, conj(z^3) = -z^3
    return (a[0] + a[2], a[1], -a[2], -a[1] - a[3])


ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)
ZP = [ONE]
for _ in range(11):
    ZP.append(mul(ZP[-1], (0, 1, 0, 0)))
assert mul(ZP[11], ZP[1]) == ONE and ZP[6] == (-1, 0, 0, 0)


def xy(a):
    s3 = math.sqrt(3.0)
    return (a[0] + a[2] / 2 + a[1] * s3 / 2, a[1] / 2 + a[3] + a[2] * s3 / 2)


def exact_xy(a):
    """(x, y) as pairs (p, q) meaning p + q*sqrt(3), with Fractions."""
    h = Fraction(1, 2)
    return ((a[0] + a[2] * h, a[1] * h), (a[1] * h + a[3], a[2] * h))


# ---------- isometries -----------------------------------------------------------------------
IDT = (0, False, ZERO)


def apply(T, p):
    k, s, t = T
    return add(mul(ZP[k % 12], conj(p) if s else p), t)


def compose(T1, T2):
    """T1 after T2."""
    k1, s1, t1 = T1
    k2, s2, t2 = T2
    k = (k1 - k2) % 12 if s1 else (k1 + k2) % 12
    return (k, s1 != s2, apply(T1, t2))


def rot(deg):
    assert deg % 30 == 0
    return ((deg // 30) % 12, False, ZERO)


def trans(v):
    return (0, False, v)


R_REFL = (6, True, ZERO)  # z -> -conj(z), the reference's x -> -x

# ---------- the Spectre polygon (Tile(1,1)) ---------------------------------------------------
EDGE_DIRS = [0, 10, 1, 3, 0, 2, 5, 7, 4, 6, 6, 8, 11, 9]  # unit edges, multiples of 30 degrees
VERTS = [ZERO]
for d in EDGE_DIRS[:-1]:
    VERTS.append(add(VERTS[-1], ZP[d]))
assert add(VERTS[-1], ZP[EDGE_DIRS[-1]]) == ZERO, "polygon does not close"
REF_COORDS = [(0, 0), (1.0, 0.0), (1.5, -math.sqrt(3) / 2), (1.5 + math.sqrt(3) / 2, 0.5 - math.sqrt(3) / 2),
              (1.5 + math.sqrt(3) / 2, 1.5 - math.sqrt(3) / 2), (2.5 + math.sqrt(3) / 2, 1.5 - math.sqrt(3) / 2),
              (3 + math.sqrt(3) / 2, 1.5), (3.0, 2.0), (3 - math.sqrt(3) / 2, 1.5), (2.5 - math.sqrt(3) / 2, 1.5 + math.sqrt(3) / 2),
              (1.5 - math.sqrt(3) / 2, 1.5 + math.sqrt(3) / 2), (0.5 - math.sqrt(3) / 2, 1.5 + math.sqrt(3) / 2),
              (-math.sqrt(3) / 2, 1.5), (0.0, 1.0)]
for v, (rx, ry) in zip(VERTS, REF_COORDS):
    x, y = xy(v)
    assert abs(x - rx) < 1e-12 and abs(y - ry) < 1e-12

# ---------- metatiles ------------------------------------------------------------------------
# A metatile is (kind, children, quad) with kind in {"S", "G"}; children = list of (metatile, T);
# level 0: S = one tile, G = Mystic (two tiles).
TILE = "tile"


def base():
    quad = [VERTS[3], VERTS[5], VERTS[7], VERTS[11]]
    S = ("S", [(TILE, IDT)], quad)
    G = ("G", [(TILE, IDT), (TILE, compose(trans(VERTS[8]), rot(30)))], quad)
    return S, G


RULES = [(60, 3, 1), (0, 2, 0), (60, 3, 1), (60, 3, 1), (0, 2, 0), (60, 3, 1), (-120, 3, 3)]


def supertiles(S, G):
    quad = S[2]
    transforms = [IDT]
    total = 0
    rotation = IDT
    tquad = list(quad)
    for ang, frm, to in RULES:
        if ang:
            total += ang
            rotation = rot(total % 360)
            tquad = [apply(rotation, q) for q in quad]
        ttt = trans(sub(apply(transforms[-1], quad[frm]), tquad[to]))
        transforms.append(compose(ttt, rotation))
    transforms = [compose(R_REFL, T) for T in transforms]
    super_quad = [apply(transforms[6], quad[2]), apply(transforms[5], quad[1]),
                  apply(transforms[3], quad[2]), apply(transforms[0], quad[1])]
    kids_S = [S, S, S, S, S, S, S, G]
    kids_G = [S, S, None, S, S, S, S, G]
    newS = ("S", [(c, T) for c, T in zip(kids_S, transforms)], super_quad)
    newG = ("G", [(c, T) for c, T in zip(kids_G, transforms) if c is not None], super_quad)
    return newS, newG


def leaves(meta, T=IDT, out=None):
    if out is None:
        out = []
    if meta == TILE:
        out.append(T)
        return out
    for child, Tc in meta[1]:
        leaves(child, compose(T, Tc), out)
    return out


def level(n):
    S, G = base()
    for _ in range(n):
        S, G = supertiles(S, G)
    return S, G


# ---------- star triples ---------------------------------------------------------------------
W4 = ZP[4]          # rotation by 120 degrees
ONE_PLUS_W4 = add(ONE, W4)
ONE_MINUS_W8 = sub(ONE, ZP[8])


def q_mul(a, b):  # (p, q) * (r, s) in Q(sqrt3)
    return (a[0] * b[0] + 3 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def q_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def q_sign(a):
    """sign of p + q sqrt3 exactly."""
    p, q = a
    if p >= 0 and q >= 0:
        return 0 if p == 0 and q == 0 else 1
    if p <= 0 and q <= 0:
        return -1
    # opposite signs: compare p^2 with 3 q^2
    lhs, rhs = p * p, 3 * q * q
    if p > 0:
        return 1 if lhs > rhs else (-1 if lhs < rhs else 0)
    return -1 if lhs > rhs else (1 if lhs < rhs else 0)


def on_segment(c, P, Q):
    """c, P, Q exact points ((x), (y)) in Q(sqrt3)^2."""
    dx, dy = q_sub(Q[0], P[0]), q_sub(Q[1], P[1])
    ex, ey = q_sub(c[0], P[0]), q_sub(c[1], P[1])
    cross = q_sub(q_mul(dx, ey), q_mul(dy, ex))
    if q_sign(cross) != 0:
        return False
    dot = (q_mul(dx, ex)[0] + q_mul(dy, ey)[0], q_mul(dx, ex)[1] + q_mul(dy, ey)[1])
    len2 = (q_mul(dx, dx)[0] + q_mul(dy, dy)[0], q_mul(dx, dx)[1] + q_mul(dy, dy)[1])
    return q_sign(dot) >= 0 and q_sign(q_sub(len2, dot)) >= 0


def tile_vertices(T):
    return [apply(T, v) for v in VERTS]


def star_triples(tiles):
    """Return list of (c_exact_xy3, radius, sorted triple of indices) for every star triple."""
    index = {}
    grid = defaultdict(list)
    for i, T in enumerate(tiles):
        index[T] = i
        x, y = xy(T[2])
        grid[(int(math.floor(x / 6)), int(math.floor(y / 6)))].append(i)
    found = {}
    for i, A in enumerate(tiles):
        kA, sA, tA = A
        x, y = xy(tA)
        gx, gy = int(math.floor(x / 6)), int(math.floor(y / 6))
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for j in grid.get((gx + dx, gy + dy), ()):
                    B = tiles[j]
                    if B[1] != sA or B[0] != (kA + 4) % 12:
                        continue
                    tB = B[2]
                    tC = sub(mul(ONE_PLUS_W4, tB), mul(W4, tA))
                    C = ((kA + 8) % 12, sA, tC)
                    if C not in index:
                        continue
                    key = tuple(sorted((i, j, index[C])))
                    if key in found:
                        continue
                    # centre c = (tB - w4 tA)/(1 - w4) = (tB - w4 tA)(1 - w8)/3
                    c3 = mul(sub(tB, mul(W4, tA)), ONE_MINUS_W8)  # 3c
                    c = exact_xy(c3)
                    c = ((c[0][0] / 3, c[0][1] / 3), (c[1][0] / 3, c[1][1] / 3))
                    vs = [exact_xy(v) for v in tile_vertices(A)]
                    if any(on_segment(c, vs[m], vs[(m + 1) % 14]) for m in range(14)):
                        cx = float(c[0][0]) + float(c[0][1]) * math.sqrt(3)
                        cy = float(c[1][0]) + float(c[1][1]) * math.sqrt(3)
                        rad = max(math.hypot(xy(v)[0] - cx, xy(v)[1] - cy) for v in tile_vertices(A))
                        found[key] = (c, rad)
    return found


if __name__ == "__main__":
    import sys, time
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for n in range(nmax + 1):
        t0 = time.time()
        S, G = level(n)
        tiles = leaves(S)
        assert len(set(tiles)) == len(tiles)
        trip = star_triples(tiles)
        radii = sorted({round(r, 9) for _, r in trip.values()})
        counts = {r: sum(1 for _, rr in trip.values() if round(rr, 9) == r) for r in radii}
        print(f"level {n}: {len(tiles)} tiles, {len(trip)} star triples, by radius {counts}  ({time.time() - t0:.1f}s)", flush=True)
