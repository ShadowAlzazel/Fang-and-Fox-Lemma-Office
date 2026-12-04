# Office review of the 3SAT planar holomorphic package (2026-12-04)

Claude (Fleurdelys session), for Arbiter, on receiving the package. This file is an Office addition, not part of the package: `NEW_FILES.json` does not list it.

## What was done

1. **Intake.** The ZIP `fang-and-fox-planar-holomorphic-new-only.zip` has 21 files, 287 KB unpacked, all under `results/3sat-planar-holomorphic/`, with no absolute or `..` paths. It was unpacked in an empty directory. All 20 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out). Copied into the Office byte for byte. The package builds on `../3sat-boundary-tilings` and `../3sat-boundary-branching`, which are already in the Office.
2. **Code read before running.** The Python uses NetworkX for the planarity embedding and blossom matching, and SciPy for the linear program that proposes clause weights. Every decision is then checked with exact integers or fractions. It makes no network calls and starts no processes. With `--verify` each runner recomputes its results and compares them with the saved files, writing nothing. The lab page and its template load nothing external and make no network requests.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I -B`, NetworkX 3.7 and SciPy 1.18; the package pins NetworkX 3.5). `run_planar.py`, `run_reweight.py` and `run_closure.py` pass with `--verify`. Without it they regenerate all their saved outputs byte for byte, including the lab page.
4. **Privacy scan.** No e-mail addresses, tokens or personal paths. The external links are citations.

## Independent check

Written from scratch. The package's generators were used only to build the instances, and its closure solver only as the object under test:

| Claim | Independent result |
| --- | --- |
| Penrose patches, depths 2–5: 50/130/340/890 triangles, 42/97/232/537 variables, 10/20/40/60 perimeter edges, cycle rank 61/151/381/951 | Same counts, recomputed from the generated factors. They also agree with Euler's formula for a disk |
| On each patch the optimum satisfies every factor before the twist and all but one after it | The planted colouring fails 0 factors, and 1 after the twist. Eliminating each perimeter gadget's private bits by enumeration leaves exactly one parity relation per perimeter edge. These edges form one closed cycle whose required differences XOR to 0 before the twist and to 1 after, so the twisted patch cannot satisfy every factor |
| Triangular grid: 42 of 42, then 41 of 42 after the twist | Exhaustive search over the 2¹⁶ mesh assignments, with each gadget maximized exactly |
| Ring defect polynomials: the coefficient of z^k is C(m, k) in the sector k ≡ δ, on 174,720 assignments | Same, on the same 174,720 assignments (m = 3..8, both sectors), by our own enumeration |
| m = 12 orbit: seeds ±10⁻¹² reach ±0.999999964 after 12 steps | Same, iterating P₁/P₀ directly in 80-digit decimals, without the conjugacy |
| Reweighting example: weights (1, 2, 1) cancel the cubic and the S₁ terms; 5 source models; the compiled pair objective is exact | Our own multilinear expansion. The pair-plus-anchor objective equals 8·Σwᵢ·Iᵢ on all 16 lifted assignments |
| Cubic cancellation with weights q and p whenever both sign products occur | 300 seeded sign multisets |
| The closure solver decides 2-CNF plus parity rows correctly | 400 seeded instances (n ≤ 10, up to 4 parity rows) against our own truth tables: all 400 agree (215 SAT, 185 UNSAT), and every SAT witness checks |
| Fano plane control is UNSAT | 0 of 128 assignments |
| Clique selection: 2-CNF plus one odd row per colour class is SAT exactly when a multicoloured clique exists | 60 random graphs, both sides by brute force |

**The proofs, read.**
- *PLANAR.md.* A satisfied NAE triple has exactly one equal pair, so P(x) = m + 2·#violated. Face walks span the cycle space, repairs are T-joins in the dual, and a minimum T-join is a minimum perfect matching on shortest-path distances, since the costs are nonnegative. Correct. This is Barahona's planar Ising construction; that planar NAE-3SAT is polynomial is also Moret (1988).
- *PENROSE.md.* NAE(x_u, ℓ_v, z) ∧ NAE(x_u, ℓ_v, ¬z) holds exactly when x_u ≠ ℓ_v, and the q-gadget forces z = x_u. The perimeter parity argument and the planted colouring give the exact optimum. The Robinson counts follow (a, o) → (a + o, a + 2o). Correct.
- *REWEIGHT.md.* The expansion of the violation indicator, the anchor lift x_v = z_v ⊕ z_a and the shift to nonnegative costs are correct. The obstruction, a cubic row whose terms all have one sign, is valid for the stated target graph.
- *DYNAMICS.md.*
  - P_δ = (∏(1 + aᵢz) ± ∏(1 − aᵢz))/2 and C(R) = ∏(1 + aᵢz)/(1 − aᵢz), so unit weights give R = C⁻¹∘(w ↦ w^m)∘C, with Julia set the imaginary axis.
  - The Blaschke factors have α = (a − 1)/(a + 1), and the angle derivative is at least Σ min(aᵢ, 1/aᵢ).
  - Correct.
- *CLOSURES.md.* In a minimal solution the source components have linearly independent syndromes, so there are at most r of them, and the solution is a union of at most r implication closures. This gives the Σ_{j≤r} C(n, j) bound. Correct.

We found no gap.

## What this does and does not establish

- **What is known.**
  - The planar optimization is Barahona's planar Ising and max-cut construction, cited. Planar NAE-3SAT is polynomial (Moret 1988).
  - The Robinson triangles are the standard Penrose subdivision, cited.
  - The ring generating function is the even and odd part of a product.
  - One parity row over 2-SAT is Stroeks–Terhal, cited.
- **What is useful.**
  - Aggregating pair costs before testing planarity is cheap preprocessing that enlarges the planar class.
  - The Penrose twist is a clean benchmark pair: one changed literal turns SAT into UNSAT on an aperiodic patch with hundreds of independent cycles, and the cost is exactly one factor.
  - The ring dynamics is an honest negative control. Both sectors give the same rational map R = P₁/P₀; the answer sits in which sector the constraints select (P₀(0) = 1 against P₁(0) = 0), not in the dynamics.
- **An Office remark.** The clique-selection construction in CLOSURES.md implies a standard parameterized lower bound. Multicoloured clique with k colours becomes 2-CNF plus parity rows of rank k, in polynomial time, so the problem is W[1]-hard with parameter r. An f(r)·poly(n) algorithm would give FPT = W[1], and an n^{o(r)} algorithm would contradict the Exponential Time Hypothesis (Chen, Huang, Kanj and Xia 2006, for clique). The n^{O(r)} closure method is therefore essentially the best possible dependence on r.
- **What it does not establish.**
  - Anything for unrestricted 3SAT.
  - The planar guarantee needs a planar active pair graph.
  - The reweighting needs a proposed support and can return UNKNOWN, and a single ordinary clause already blocks it.
  - The closure method is exponential in the parity rank, which can grow linearly for transported 3SAT.

## Update (2026-12-04): Black Swan Experiment 11

This package is now also in Black Swan Jeweled Math, byte for byte, as part of [Experiment 11](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/d93faa4fbc98be9984c242b252bfa31f29d3f995/experiments/11_3sat_boundaries/README.md). Black Swan's integration checked it with Black Swan's own tools and ran its P = NP tripwire. Its lab renders all 29 control settings at 1200 and 390 px in Chromium with no console errors, overflow or NaN, and it is card 11 on Black Swan's lab index. On threshold formulas the selector encoding's parity rank is m, one row per clause, so the closure method returns UNKNOWN above its rank cap, as stated. Nothing above changes.
