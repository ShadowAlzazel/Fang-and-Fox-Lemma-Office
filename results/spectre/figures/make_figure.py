"""seams.svg: where star triples are born in the level-4 Spectre supertile.

The 8 children (level-3 supertiles) are shaded and outlined in ink; the 63 grandchildren (level 2; the Mystic child has 7)
are outlined thin. Every star triple is a dot at its centre: orange for major, blue for minor;
large if its three tiles lie in two different children (born at level 4, on an ink seam),
small if they lie in one child (born at level 3, on a thin seam).

Run from this folder:  python3 make_figure.py   (needs ../lantern on the path; about 10 s)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "lantern"))

from spectre_exact import level, leaves, compose, IDT, xy, star_triples  # noqa: E402
from boundary import boundary_cycle  # noqa: E402

PETAL, LINE, INK, MUTED, RULE, PAPER = "#cf5428", "#2563b8", "#1b2230", "#586275", "#d8dde7", "#f5f6f9"
TINTS = ["#eef1f6", "#e2e7ef"]  # two pale greys, alternated so neighbouring children separate


def main():
    S4, _ = level(4)
    kids = []
    for ci, (child, Tc) in enumerate(S4[1]):
        tiles = leaves(child, compose(IDT, Tc))
        grand = [leaves(g, compose(Tc, Tg)) for g, Tg in child[1]]
        kids.append((tiles, grand))
    all_tiles, owner = [], []
    for ci, (tiles, _) in enumerate(kids):
        all_tiles += tiles
        owner += [ci] * len(tiles)
    trip = star_triples(all_tiles)

    pts = [xy(p) for tiles, _ in kids for p in boundary_cycle(tiles)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad, W = 6.0, 860.0
    sc = (W - 2 * 30) / (max(xs) - min(xs) + 2 * pad)
    H = (max(ys) - min(ys) + 2 * pad) * sc + 2 * 30 + 70

    def P(p):
        x, y = xy(p) if len(p) == 4 else p
        return (30 + (x - min(xs) + pad) * sc, 30 + 50 + (max(ys) - y + pad) * sc)

    def path(cyc):
        q = [P(p) for p in cyc]
        return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in q) + " Z"

    body = []
    order = sorted(range(8), key=lambda i: i)
    for ci in order:
        tiles, grand = kids[ci]
        body.append(f'<path d="{path(boundary_cycle(tiles))}" fill="{TINTS[ci % 2]}" stroke="none"/>')
    for ci in order:
        for g in kids[ci][1]:
            body.append(f'<path d="{path(boundary_cycle(g))}" fill="none" stroke="{MUTED}" stroke-width="0.6" stroke-opacity="0.55"/>')
    for ci in order:
        body.append(f'<path d="{path(boundary_cycle(kids[ci][0]))}" fill="none" stroke="{INK}" stroke-width="1.6"/>')

    counts = {}
    for key, (c, rad) in trip.items():
        cx = float(c[0][0]) + float(c[0][1]) * math.sqrt(3)
        cy = float(c[1][0]) + float(c[1][1]) * math.sqrt(3)
        kind = "major" if rad > 4.1 else "minor"
        born4 = len({owner[i] for i in key}) > 1
        counts[(kind, born4)] = counts.get((kind, born4), 0) + 1
        x, y = P((cx, cy))
        r = 4.2 if born4 else 2.3
        col = PETAL if kind == "major" else LINE
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="#ffffff" stroke-width="{0.9 if born4 else 0.5}"/>')

    title = ("Level-4 Spectre supertile (4401 tiles): star triples are born on seams. "
             f"Major (orange) {counts[('major', True)] + counts[('major', False)]}, minor (blue) "
             f"{counts[('minor', True)] + counts[('minor', False)]}.")
    sub = (f"Large dots: born at level 4 on the ink seams between the 8 children ({counts[('major', True)]} major, "
           f"{counts[('minor', True)]} minor). Small dots: born at level 3, on thin seams inside a child.")
    head = [f'<text x="30" y="34" font-family="Inter, system-ui, sans-serif" font-size="14" fill="{INK}">{title}</text>',
            f'<text x="30" y="56" font-family="Inter, system-ui, sans-serif" font-size="12" fill="{MUTED}">{sub}</text>']
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img">\n'
           f'<title>Star triples on the seams of the level-4 Spectre supertile</title>\n'
           f'<rect width="{W:.0f}" height="{H:.0f}" fill="#ffffff"/>\n' + "\n".join(head + body) + "\n</svg>\n")
    out = os.path.join(HERE, "seams.svg")
    open(out, "w").write(svg)
    print(out, f"{len(svg) // 1024} KB", counts)


if __name__ == "__main__":
    main()
