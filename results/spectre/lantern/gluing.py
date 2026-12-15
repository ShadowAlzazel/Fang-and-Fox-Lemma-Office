"""Internal gluings of a level-k supertile: which child arcs meet which, edge for edge.

Each child's boundary (in the parent frame) is split at its quad points into arcs named by the quad
points they join, in the child's counterclockwise order. For every edge of a child arc, the reverse
edge is either on another child's boundary (glued) or missing (the edge is on the parent boundary).
Runs of consecutive edges with the same partner are printed as
    slot:arc[a:b/L] ~ slot':arc'[a':b'/L']   (glued, partner offsets run backwards)
    slot:arc[a:b/L] = boundary
Whole arcs are printed without offsets.
"""
import sys

from boundary import boundary_cycle, arcs
from arc_rules import child_data
from spectre_exact import level


def arc_maps(kids):
    maps = []
    for tiles, ccyc, cquad in kids:
        d = {}
        for qa, qb, pts in arcs(ccyc, cquad):
            for t in range(len(pts) - 1):
                d[(pts[t], pts[t + 1])] = (f"{qa}{qb}", t, len(pts) - 1)
        maps.append(d)
    return maps


def fmt(slot, name, a, b, L):
    return f"{slot}:{name}" + ("" if (a == 0 and b == L) else f"[{a}:{b}/{L}]")


def gluings(X, slots):
    kids = child_data(X)
    maps = arc_maps(kids)
    where = {}
    for ci, d in enumerate(maps):
        for e in d:
            where[e] = ci
    rows = []
    for ci, (tiles, ccyc, cquad) in enumerate(kids):
        for qa, qb, pts in arcs(ccyc, cquad):
            L = len(pts) - 1
            runs = []
            for t in range(L):
                u, v = pts[t], pts[t + 1]
                cj = where.get((v, u))
                if cj is None:
                    key, off = ("boundary",), None
                else:
                    name, off, Lp = maps[cj][(v, u)]
                    key = (cj, name, Lp)
                if runs and runs[-1][0] == key and (off is None or runs[-1][4] == off + 1):
                    runs[-1][2] = t + 1
                    if off is not None:
                        runs[-1][4] = off
                else:
                    runs.append([key, t, t + 1, off, off])
            for key, a, b, hi, lo in runs:
                left = fmt(slots[ci], f"{qa}{qb}", a, b, L)
                if key[0] == "boundary":
                    rows.append(f"{left} = boundary")
                else:
                    cj, name, Lp = key
                    rows.append(f"{left} ~ {fmt(slots[cj], name, lo, hi + 1, Lp)}")
    return rows


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    S, G = level(k)
    for name, X, slots in (("S", S, list(range(8))), ("G", G, [0, 1, 3, 4, 5, 6, 7])):
        print(f"level {k} {name}:")
        for r in gluings(X, slots):
            print("  " + r)
