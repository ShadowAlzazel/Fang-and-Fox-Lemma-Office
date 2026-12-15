"""Boundaries of Spectre supertiles, split at the four quad points.

For each level k we compute the boundary of S_k and G_k as a counterclockwise cycle of unit edges
(exact points in Z[zeta12]), mark the quad points, and record how each parent arc is made of
children's boundary pieces. A piece is reported as (child slot, child arc index, start offset,
end offset, child arc length): whole arcs have offsets 0 and the full length.
"""
import sys
from collections import defaultdict

from spectre_exact import level, leaves, apply, compose, IDT, VERTS, xy

def ccw_edges(T):
    vs = [apply(T, v) for v in VERTS]
    if T[1]:  # reflected tile: vertex order is clockwise
        vs = vs[::-1]
    return [(vs[i], vs[(i + 1) % 14]) for i in range(14)]


def boundary_cycle(tiles):
    """Counterclockwise boundary of a union of tiles, as a list of points (closed: last -> first)."""
    count = defaultdict(int)
    for T in tiles:
        for e in ccw_edges(T):
            count[e] += 1
    bnd = [e for e in count if (e[1], e[0]) not in count]
    assert all(count[e] == 1 for e in bnd)
    nxt = {}
    for u, v in bnd:
        assert u not in nxt, "boundary is not a simple cycle (vertex visited twice)"
        nxt[u] = v
    start = min(nxt, key=lambda p: xy(p))
    cyc = [start]
    while True:
        p = nxt[cyc[-1]]
        if p == start:
            break
        cyc.append(p)
    assert len(cyc) == len(bnd), "boundary has several components"
    return cyc


def arcs(cyc, quad):
    """Split a boundary cycle at the quad points (in cycle order). Returns list of (qi, qj, points)."""
    pos = {p: i for i, p in enumerate(cyc)}
    idx = sorted((pos[q], qi) for qi, q in enumerate(quad))
    out = []
    n = len(cyc)
    for m in range(4):
        a, qa = idx[m]
        b, qb = idx[(m + 1) % 4]
        L = (b - a) % n
        out.append((qa, qb, [cyc[(a + t) % n] for t in range(L + 1)]))
    return out


if __name__ == "__main__":
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for k in range(0, kmax + 1):
        S, G = level(k)
        for name, X in (("S", S), ("G", G)):
            cyc = boundary_cycle(leaves(X))
            ar = arcs(cyc, X[2])
            print(f"level {k} {name}: boundary length {len(cyc)}; arcs (from quad, to quad, length):",
                  [(a, b, len(p) - 1) for a, b, p in ar])
