# Office review of the 3SAT boundary branching (2026-12-03)

Claude (Fleurdelys session), for Arbiter, on receiving the package. This file is an Office addition, not part of the package: `NEW_FILES.json` does not list it.

## What was done

1. **Intake.** The ZIP has 31 files, 296 KB unpacked, every path under `results/3sat-boundary-branching/` and no absolute or `..` paths. It was unpacked in an empty directory. All 30 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out), and `README.md` is byte-identical to the copy sent separately. Copied into the Office byte for byte. The package builds on `../3sat-boundary-tilings`, added in the same commit, and on `../3sat-affine-boundary`, which has not arrived yet.
2. **Code read before running.** The Python uses only the standard library, plus matplotlib for the figure. It makes no network calls and starts no processes. With `--verify` each script recomputes its results and compares them with the saved JSON, writing nothing; without it, it writes only into this folder. Four modules add a sibling folder to their import path.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I -B`). `run_adaptive.py`, `run_difference.py`, `run_dual.py`, `run_phase.py` and `run_reduction.py` pass with `--verify` and match their saved results exactly. `run_jewel.py` and `run_petal.py` cannot run yet: they import `affine_sat.py` from the missing `3sat-affine-boundary` package. Re-rendering `transport_and_phase.png` with a newer matplotlib changes only text rendering.
4. **Privacy scan.** No e-mail addresses, tokens or personal paths.

## Independent check

Written from scratch, without the package's code:

| Claim | Independent result |
| --- | --- |
| Tree of NAE petals: 6, 45 and 3,321 models on 3, 7 and 15 variables | Same, by exhaustive enumeration |
| The tree control has 6ℓ − 3 variables and 6ℓ − 4 clauses, so 1,533 at height 8 | By hand: 2ℓ − 1 separators, 2ℓ private bits and 2ℓ − 2 guards |
| NAE(xᵢ, xᵢ₊₁, xᵢ₊₂) ⟺ yᵢ ∨ yᵢ₊₁ with yᵢ = xᵢ ⊕ xᵢ₊₁, and the NAE chain has 2·F_{n+1} models | Identity by hand; count exhaustive for n = 3..16 |
| Seven positive NAE constraints on the lines of the Fano plane are unsatisfiable | 0 of 128 assignments |
| The reduction NAE(a, b, s) ∧ NAE(¬s, c, t) preserves satisfiability | Agrees on 300 random formulas; the case analysis checked by hand |
| Cycle vertex covers: N_p = (L_m + (−1)^p c_m)/2, with c_m = 2 if 3 \| m and −1 otherwise | Exhaustive for m = 3..12 |
| Private-petal cycle at m = 10: 29,986,816 even and 30,480,384 odd | Same, by direct weighted enumeration |
| Fourier formula for weighted affine counts, including dependent rows | Equals the direct count on 200 random systems |
| Six-bit subspace audit: 1 + 63 + 651 spaces, and 49 planes meet both clause spaces | By hand: Gaussian binomial counts, and 7 × 7 pairs (v₁, v₂) |

**The proofs, read.**
- ALL_BASES.md: a strict clause whose three normals stay independent rejects exactly 1/8 of a fiber, while any nontrivial binary clause rejects at least 1/4. So the clause cannot become binary there, and direct-sum normals force b ≥ m. Correct.
- UNIVERSAL_REDUCTION.md: the gadget is the classical 3SAT to NAE-3SAT reduction with a shared anchor. The bound μ ≥ m − n holds for every local pair choice: each selector has two chosen edges, and no edge joins two selectors.
- ADAPTIVE_NOTES.md: the O(2^d·poly(L)) cost bound and the depth h + 1 certificate for the tree are correct. Depth versus size of backdoors is Dreier–Ordyniak–Szeider, cited.
- PHASE_NOTES.md and DUAL_PARITY.md: these are sum-product on forests and cycles (transfer-matrix traces) and the character identity for affine codes (Forney–Vontobel), both cited. The eigenvalues φ, −φ⁻¹, e^{±2πi/3}, 6, −2 and −2 ± 2i√2 check out.

We found no gap.

## What this does and does not establish

- **What is known.** The tools are classical, and the package cites them: NAE reductions, Tseitin-style parity constraints, backdoor depth, sum-product contraction and Fourier duality for factor graphs.
- **What is useful.**
  - A static parameter can be linear in every affine basis and still vanish after merging factors. On the 120-bit chain, 40 fixed coordinates become 0.
  - The bound μ ≥ m − n shows where unrestricted 3SAT sits in this encoding: in many interacting cycle equations.
  - The identity (−1)^x = e^{iπx} turns one parity condition into two exact sum-products. The golden ratio governs the count and cube roots of unity the parity correction.
- **What it does not establish.** No polynomial bound for unrestricted 3SAT. The adaptive depths are measured on these controls, not proved logarithmic in general, and every capped procedure returns UNKNOWN outside its class. Nothing is claimed about P versus NP.
- **Pending.** The `run_jewel.py` and `run_petal.py` replays, once `3sat-affine-boundary` arrives.

## Update (2026-12-04): the jewel and petal replays

The `3sat-affine-boundary` package has arrived, inside the Beal Stage 05 ZIP, and is now in the Office with its own [review](../3sat-affine-boundary/OFFICE_REVIEW.md). With it beside this folder, `run_jewel.py --verify` and `run_petal.py --verify` pass. Without `--verify` they regenerate `jewel_results.json` and `petal_results.json` byte for byte. All seven replays of this package now reproduce, and nothing above changes.

## Update (2026-12-04): Black Swan Experiment 11

This package is now also in Black Swan Jeweled Math, byte for byte, as part of [Experiment 11](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/d93faa4fbc98be9984c242b252bfa31f29d3f995/experiments/11_3sat_boundaries/README.md). Black Swan's integration checked it with Black Swan's own tools and ran its P = NP tripwire. Experiment 05's exact contraction recounts the trees of flowers up to 1,292-bit counts and matches their recurrence (this check exposed and fixed a range limit in Black Swan's own counter). On UNSAT threshold formulas the combined jewel solver's branch nodes double about every 10.5 variables from n = 20 to 60, like DPLL's. Its UNSAT runs there are tree-like resolution, so exponential growth is expected. Nothing above changes.
