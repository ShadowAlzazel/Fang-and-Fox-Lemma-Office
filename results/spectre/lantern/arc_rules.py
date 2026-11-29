"""How each arc of a level-k supertile is made from its children's boundary arcs.

For every child we compute its own boundary cycle in the parent frame and split it at its quad points.
Each parent arc is walked edge by edge; the edges are grouped by child, and each group is located
inside the child's arcs. A group that covers child arcs only partially is printed with offsets.
"""
import sys
from collections import defaultdict

from boundary import boundary_cycle, arcs, ccw_edges
from spectre_exact import level, leaves, apply, compose, IDT, TILE


def child_data(X):
    out = []
    for slot_i, (child, Tc) in enumerate(X[1]):
        tiles = leaves(child, compose(IDT, Tc)) if child != TILE else [Tc]
        cyc = boundary_cycle(tiles)
        quad = [apply(Tc, q) for q in child[2]] if child != TILE else None
        out.append((tiles, cyc, quad))
    return out


def describe(k, name, X, slots):
    kids = child_data(X)
    edge_owner = {}
    for ci, (tiles, _, _) in enumerate(kids):
        for T in tiles:
            for e in ccw_edges(T):
                edge_owner[e] = ci
    cyc = boundary_cycle([T for tiles, _, _ in kids for T in tiles])
    par_arcs = arcs(cyc, X[2])
    # child arcs: map each directed child-boundary edge to (arc index, offset, arc length, (qa,qb))
    child_edge = []
    for tiles, ccyc, cquad in kids:
        d = {}
        for ai, (qa, qb, pts) in enumerate(arcs(ccyc, cquad)):
            for t in range(len(pts) - 1):
                d[(pts[t], pts[t + 1])] = (qa, qb, t, len(pts) - 1)
        child_edge.append(d)
    lines = []
    for qa, qb, pts in par_arcs:
        runs = []
        for t in range(len(pts) - 1):
            e = (pts[t], pts[t + 1])
            ci = edge_owner[e]
            ca, cb, off, L = child_edge[ci][e]
            key = (slots[ci], ca, cb)
            if runs and runs[-1][0] == key and runs[-1][2] == off:
                runs[-1][2] = off + 1
            else:
                runs.append([key, off, off + 1, L])
        desc = []
        for (slot, ca, cb), a, b, L in runs:
            whole = (a == 0 and b == L)
            desc.append(f"{slot}:{ca}{cb}" + ("" if whole else f"[{a}:{b}/{L}]"))
        lines.append(f"  arc {qa}->{qb} (len {len(pts) - 1}) = " + " ".join(desc))
    print(f"level {k} {name}:")
    print("\n".join(lines), flush=True)


if __name__ == "__main__":
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for k in range(2, kmax + 1):
        S, G = level(k)
        describe(k, "S", S, list(range(8)))
        describe(k, "G", G, [0, 1, 3, 4, 5, 6, 7])
