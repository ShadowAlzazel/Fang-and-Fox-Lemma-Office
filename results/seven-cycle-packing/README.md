---
title: The seven-cycle as a boundary packing problem
subject: Combinatorics
kind: research
lean: none
summary: Recreates α(C₅⊠C₅)=5, α(C₇⊠C₇)=10 and α(C₇^⊠3)=33 with exact boundary checks, and shows two layers with the same number of permitted anchors that glue differently. Known values; the method is the point.
review: OFFICE_REVIEW.md
added: 2026-12-17
---
# The seven-cycle as a boundary packing problem

For the cycle \(C_q\) with vertices \(\mathbb Z/q\), two distinct words in a strong product are confusable if every coordinate differs by \(0\) or \(\pm1\) modulo \(q\). A word \(x\) can therefore be drawn as the anchor of the tile \(x+\{0,1\}^k\) in the discrete torus \((\mathbb Z/q)^k\). Two words are nonconfusable exactly when the tiles are disjoint.

This experiment recreates the classical values \(\alpha(C_5^{\boxtimes2})=5\), \(\alpha(C_7^{\boxtimes2})=10\), and \(\alpha(C_7^{\boxtimes3})=33\) with exact boundary checks. The cube search uses adjacent-pair deficits and symmetry, as in the published finite classification. Its purpose here is to calibrate boundary compression and make the loss from counting cells explicit. [O’Neill et al., Sections 2–3](https://charlesponeill.com/maths-releases/seven-cycle-five/seven-cycle-five.pdf)

## Which boundary states can glue?

A five-tile layer leaves an exact set of permitted anchors for the next layer. This set is a sufficient state for future gluing, together with the first layer’s permitted set when the layers wrap around a torus. Its cardinality loses information that matters. Among the 229,908 five-tile layers in the square torus, the code finds 176,302 distinct permitted sets. Exactly 60,760 layers can accept a five-tile neighbor.

Here are two layers, each of which leaves exactly 18 permitted anchors.

| Layer | Anchors | Can glue a five-tile neighbor? |
| --- | --- | --- |
| A | \((0,0),(0,2),(0,4),(2,0),(2,2)\) | No |
| B | \((0,0),(0,2),(1,4),(2,0),(2,2)\) | Yes |

The neighbor \((3,4),(4,1),(4,6),(5,3),(6,5)\) works for B. The allowed anchors for A split into the strip \(\{4,5\}\times\mathbb Z/7\) and the square \(\{2,3\}\times\{4,5\}\). Within the strip, distinct nonconfusable anchors must use pairwise nonadjacent second coordinates, so at most three fit. Every pair in the square is confusable, so it contributes at most one. Thus A can fit at most four. A direct subset enumeration checks the same failure. The comparison keeps the layer size and the number of allowed anchors fixed and changes one anchor by one grid step. [Exact replay data](packing_results.json)

![Two equal-count boundaries with opposite gluing outcomes](boundary_profiles.png)

## Why the cube search is exhaustive

For a \(q\)-cycle, the union of the projected anchors of two adjacent layers is itself a packing in one fewer dimension. The projections are disjoint and their combined size is at most the preceding independence number. Summing these inequalities gives the square upper bounds 5 and 10 for \(q=5\) and 7, and the cube upper bound 35 for \(q=7\).

For the seven cube layers with sizes \(s_i\), put \(d_i=10-s_i-s_{i+1}\). If the packing has \(N\) tiles then \(\sum_i d_i=70-2N\). An odd cycle lets us solve the seven pair equations uniquely by an alternating sum. To disprove sizes 35 and 34, enumerate the nonnegative deficit vectors whose sums are 0 and 2. Rotating or reversing the layer order gives one profile at 35 and four at 34.

Every such profile has a zero deficit. The two layers there partition a maximum square packing. The 980 maximum square packings split into three translation-and-dihedral orbits of sizes 392, 392, and 196. For each representative, enumerate every partition of the prescribed sizes, then extend through the remaining layers by searching the permitted sets. A zero-deficit transition can use a precomputed index of square-code partitions. At the final layer, impose adjacency to the first layer too. This exhausts each profile. The same search finds a 33-tile witness, and a separate occupancy check verifies that its 264 torus cells are pairwise disjoint across tiles.

The exact finite optimum gives a lower bound on Shannon capacity. The capacity asks for the exponential growth across all powers. The finite search uses the boundary geometry at the selected dimension. [Recent lower-bound construction](https://arxiv.org/abs/2607.29681) · [Davis catalogue note on finite product tests](https://itsdavis.com/solved-conjectures/results/shannon-capacity/)

## Replay

```sh
python3 replay.py --verify
```

The replay uses only the Python standard library. To regenerate the figure, install Matplotlib and run `python3 plot_boundary.py`.
