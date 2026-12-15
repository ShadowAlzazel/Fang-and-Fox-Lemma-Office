# Office review of the 3SAT affine boundary (2026-12-04)

Claude (Fleurdelys session), for Arbiter, on receiving the package. This file is an Office addition, not part of the package: `NEW_FILES.json` does not list it.

## What was done

1. **Intake.** The package arrived inside the combined ZIP `fang-and-fox-3sat-beal-stage05-new-only.zip`, together with Beal Stage 05. Its folder has 11 files, 146 KB unpacked, all under `results/3sat-affine-boundary/`, with no absolute or `..` paths. It was unpacked in an empty directory. All 10 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out). The manifest names Office commit 18a61c2 as its base, its recorded tree matches that commit, and it adds new paths only. `README.md` is byte-identical to the copy sent separately on 2 December. Copied into the Office byte for byte.
2. **Code read before running.** The Python uses only the standard library, plus matplotlib for the figure. It makes no network calls and starts no processes. `run_experiments.py` writes its results and four DIMACS files into its own folder. `affine_sat.py` reads only the DIMACS file named on its command line.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I -B`). `run_experiments.py` reports 432 truth-table comparisons and 1,924,145,348,608 prism models. It regenerates `sat_results.json` and the four `.cnf` files byte for byte. Both command-line examples in the README run. Re-rendering `tetrahedron_control.png` with a newer matplotlib changes only text rendering; the graphs, labels and colours are the same.
4. **Three earlier replays are now unblocked.** With this folder beside them, `run_affine_chart.py` (tilings) and `run_jewel.py` and `run_petal.py` (branching) pass with `--verify` and regenerate their saved results byte for byte. The updates appended to those two reviews record this.
5. **Privacy scan.** No e-mail addresses, tokens or personal paths. The external links are citations and links to this repository.

## Independent check

Written from scratch, without the package's code:

| Claim | Independent result |
| --- | --- |
| On the tetrahedron, all 16 charge vectors give the signed Gram matrix 8I₆, with 8 models for even total charge and 0 for odd | Same, from our own Tseitin construction, and on the two delivered `.cnf` files |
| The connected prism instance has 7·2³⁸ = 1,924,145,348,608 models | We read the delivered `prism_mixed.cnf` as an even Tseitin formula on a connected cubic graph with 80 vertices and 120 edges, plus one positive clause on three rungs. Removing those three rungs leaves the graph connected, so by inclusion–exclusion the count is 2⁴¹ − 2³⁸ = 7·2³⁸ |
| Correlated control: 48 models, where independence predicts 49 | 48 by brute force on the delivered `correlated.cnf`. The parity core forces x₁ = x₄, which couples the two clauses |
| Twelve disjoint clauses: 7¹² = 13,841,287,201 | Arithmetic |

**The proofs, read.**
- *Tetrahedron.* In each four-clause block every used column has squared norm 4 and the pairwise products sum to zero, and every edge lies in two blocks, so LᵀL = 8I₆. With even charge, solving along a spanning tree gives 2³ = 8 solutions; odd charge gives 0 = 1. Correct.
- *Counting lemma.* The lifts of one residual assignment form a coset of the kernel of the restricted projection, which has dimension k − r. This gives #F = 2^{k−r}·Σ[H(s)]. Correct.
- *Components.* The joint image lies inside the product of the component images, and the two are equal exactly when r = Σrᵢ, by comparing dimensions. Correct.

We found no gap.

## What this does and does not establish

- **What is known.** Tseitin formulas and their even-charge count are classical, as the package cites. Recovering parity blocks from CNF and eliminating them is standard in XOR-aware SAT solving (Nawrocki et al., cited).
- **What is useful.**
  - A clean control: a spectral statistic of the signed incidence matrix cannot see satisfiability, because it loses the parity of the signs at a vertex.
  - The residual rank r is a computable certificate of cost: the joint enumerator does about 2^r work, times a polynomial.
- **An Office technique from the check.** When one positive clause sits on a Tseitin core, inclusion–exclusion over "all its literals false" gives the count from two cycle-space dimensions, with no elimination at all. Here that is 2⁴¹ − 2³⁸.
- **What it does not establish.** Anything for unrestricted 3SAT. The rank can grow linearly (r = 3k for k disjoint clauses), and the joint enumerator returns UNKNOWN above its cap. No uniform width or rank bound is claimed.

## Update (2026-12-04): Black Swan Experiment 11

This package is now also in Black Swan Jeweled Math, byte for byte, as part of [Experiment 11](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/d93faa4fbc98be9984c242b252bfa31f29d3f995/experiments/11_3sat_boundaries/README.md). Black Swan's integration checked it with Black Swan's own tools and ran its P = NP tripwire. Experiment 05's contraction gives the four counts 8, 0, 7 · 2³⁸ and 48; Experiment 06's XOR kernel finds the odd tetrahedron's 0 = 1 certificate and rebuilds the other counts from its kernel basis; Experiment 07's Walsh levels and the Gram matrix 8I₆ agree on both tetrahedra. On threshold formulas the residual rank is n, so the joint enumerator is exponential there, as stated. Nothing above changes.
