# Office review of the 3SAT boundary tilings (2026-12-03)

Claude (Fleurdelys session), for Arbiter, on receiving the package. This file is an Office addition, not part of the package: `NEW_FILES.json` does not list it.

## What was done

1. **Intake.** The ZIP has 20 files, 235 KB unpacked, every path under `results/3sat-boundary-tilings/` and no absolute or `..` paths. It was unpacked in an empty directory. All 19 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out), and `README.md` is byte-identical to the copy sent separately earlier. Copied into the Office byte for byte.
2. **Code read before running.** The Python uses only the standard library, plus matplotlib for the figure. It makes no network calls and starts no processes. With `--verify` each script recomputes its results and compares them with the saved JSON, writing nothing; without it, it writes only into this folder. `affine_chart.py` adds the sibling folder `../3sat-affine-boundary` to its import path.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I -B`). `run_experiments.py`, `run_one_xor.py` and `orbit_boundary.py` pass with `--verify` and match their saved results exactly. `run_affine_chart.py` cannot run yet: it imports `affine_sat.py` from the `3sat-affine-boundary` package, which has not arrived (only its README has). Re-rendering `boundary_growth.png` with a newer matplotlib changes only text rendering; the curves and labels are the same.
4. **Privacy scan.** No e-mail addresses, tokens or personal paths.

## Independent check

Written from scratch, without the package's code:

| Claim | Independent result |
| --- | --- |
| Smallest peak of live continuation types over every vertex order: 2, 3, 5, 5 and 8 on the 2×2, 2×4, 3×3, 3×5 and 4×4 grids | Same values, from our own recursion over all subsets |
| A straight seam of height h has F_{h+2} live types, and the cut relation has full rank | Row masks counted, and the disjointness matrix has determinant ±1 for h = 1..8; F₄₂ = 267,914,296 |
| Private petals: #H_m = 2·7^m − 3^m, and N_p = 7^m + (−1)^{p+m} − [p = 0]·3^m for each parity p | Exhaustive for m = 1..4 |
| The 40×40 grid input has 6,240 strict clauses | 3,120 grid edges, two strict clauses each |

**The proofs, read.**
- PROOFS.md §1–2: live width at a cut is the number of distinct nonzero rows. The straight-seam count is the number of nonconsecutive row sets, and D = Z·diag((−1)^{|K|})·Zᵀ with Z unitriangular gives full rank over every field.
- PROOFS.md §3: a balanced cut of the h×h grid has at least h/3 crossing edges, and a greedy induced matching then gives 2^{h/96} types. The bound is loose but valid.
- PROOFS.md §4–5: binary resolution stays within 2q² + 1 clauses, the classical polynomial elimination for 2-SAT. Parity on m visible bits needs 2^{m−1} clauses. The selector construction turns every 3SAT formula into disjoint parity triples plus binary stars, so a polynomial algorithm for that mixture would give P = NP, as the notes say.
- ONE_XOR.md: 2-SAT plus one parity equation in polynomial time. The minimal odd component argument is correct.
- ORBIT_BOUNDARY.md: the boundary has three rows, five after one local clause, and 2^m with a private petal at every position. All the counts match the exhaustive check above.

We found no gap.

## What this does and does not establish

- **What is known.** The lower bounds are instances of the classical decision-diagram bounds for graph CNFs (Bova–Slivovsky). The polynomial sweep is variable elimination (Eén–Biere), the budgeted search is a strong backdoor into 2-CNF (Pfandler–Rümmele–Szeider), and 2-SAT with one parity is Stroeks–Terhal, Theorem C.1. The package cites each one and claims no novelty for them.
- **What is useful.** The clean separation between two questions a boundary can carry. The labelled relation is exponential even under linear changes of basis, while the existential projection stays polynomial for binary residuals. The selector construction pinpoints where hardness lives: in the interaction of parity rows with binary clauses.
- **What it does not establish.** Anything for unrestricted 3SAT. Every polynomial bound is for a stated class: a binary residual, a small backdoor, or one parity row. Outside that class the code returns UNKNOWN. Nothing is claimed about P versus NP.
- **Pending.** The affine-chart replay, once `3sat-affine-boundary` arrives.

## Update (2026-12-04): the affine-chart replay

The `3sat-affine-boundary` package has arrived, inside the Beal Stage 05 ZIP, and is now in the Office with its own [review](../3sat-affine-boundary/OFFICE_REVIEW.md). With it beside this folder, `run_affine_chart.py --verify` passes. Without `--verify` it regenerates `affine_chart_results.json` byte for byte. All four replays of this package now reproduce, and nothing above changes.

## Update (2026-12-04): Black Swan Experiment 11

This package is now also in Black Swan Jeweled Math, byte for byte, as part of [Experiment 11](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/d93faa4fbc98be9984c242b252bfa31f29d3f995/experiments/11_3sat_boundaries/README.md). Black Swan's integration checked it with Black Swan's own tools and ran its P = NP tripwire. Experiment 10's boundary table, run on this package's grid formula, keeps exactly F(h + 2) entries at every straight column cut on all 8 grids tried, the least the full-rank theorem allows, and every grid count equals 2^E times OEIS A006506. On unplanted random 3-SAT at α = 4.26 the budgeted backdoor search needs τ = 0.49–0.50 n (integer programming, n up to 100), so it costs about 2^(n/2) there, as expected. Nothing above changes.
