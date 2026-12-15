"""Seam-only star-triple counts for the level-n S and G supertiles, split by child pair.

Only tiles in grid cells near tiles of another child are examined, so level 7 is feasible.
A triple is a seam triple if its three tiles do not all lie in one child.
"""
import math
import sys
import time
from collections import defaultdict, Counter

from spectre_exact import (level, leaves, compose, IDT, xy, sub, mul, ONE_PLUS_W4, W4, ONE_MINUS_W8,
                           exact_xy, tile_vertices, on_segment)

CELL = 6.0


def seam_triples(meta):
    tiles, owner = [], []
    for ci, (child, Tc) in enumerate(meta[1]):
        for T in leaves(child, compose(IDT, Tc)):
            tiles.append(T)
            owner.append(ci)
    index = {T: i for i, T in enumerate(tiles)}
    grid = defaultdict(list)
    cell_owners = defaultdict(set)
    for i, T in enumerate(tiles):
        x, y = xy(T[2])
        g = (int(math.floor(x / CELL)), int(math.floor(y / CELL)))
        grid[g].append(i)
        cell_owners[g].add(owner[i])
    hot = set()
    for g in grid:
        owners = set()
        for dx in (-2, -1, 0, 1, 2):
            for dy in (-2, -1, 0, 1, 2):
                owners |= cell_owners.get((g[0] + dx, g[1] + dy), set())
        if len(owners) > 1:
            hot.add(g)
    found = {}
    for g in hot:
        for i in grid[g]:
            A = tiles[i]
            kA, sA, tA = A
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for j in grid.get((g[0] + dx, g[1] + dy), ()):
                        B = tiles[j]
                        if B[1] != sA or B[0] != (kA + 4) % 12:
                            continue
                        tB = B[2]
                        C = ((kA + 8) % 12, sA, sub(mul(ONE_PLUS_W4, tB), mul(W4, tA)))
                        k = index.get(C)
                        if k is None:
                            continue
                        key = tuple(sorted((i, j, k)))
                        if key in found or len({owner[i], owner[j], owner[k]}) == 1:
                            continue
                        c3 = mul(sub(tB, mul(W4, tA)), ONE_MINUS_W8)
                        c = exact_xy(c3)
                        c = ((c[0][0] / 3, c[0][1] / 3), (c[1][0] / 3, c[1][1] / 3))
                        vs = [exact_xy(v) for v in tile_vertices(A)]
                        if any(on_segment(c, vs[m], vs[(m + 1) % 14]) for m in range(14)):
                            cx = float(c[0][0]) + float(c[0][1]) * math.sqrt(3)
                            cy = float(c[1][0]) + float(c[1][1]) * math.sqrt(3)
                            rad = max(math.hypot(xy(v)[0] - cx, xy(v)[1] - cy) for v in tile_vertices(A))
                            owners = tuple(sorted({owner[i], owner[j], owner[k]}))
                            found[key] = ("major" if rad > 4.1 else "minor", owners)
    return found


if __name__ == "__main__":
    nmax = int(sys.argv[1])
    for n in range(3, nmax + 1):
        S, G = level(n)
        for name, meta in (("S", S), ("G", G)):
            t0 = time.time()
            f = seam_triples(meta)
            tot = Counter(kind for kind, _ in f.values())
            pairs = Counter((kind, own) for kind, own in f.values())
            three = sum(1 for _, own in f.values() if len(own) > 2)
            print(f"level {n} {name}: seam major {tot['major']}, minor {tot['minor']}, triples over 3 children {three} ({time.time() - t0:.0f}s)")
            print("   by child pair:", dict(sorted(pairs.items())), flush=True)
