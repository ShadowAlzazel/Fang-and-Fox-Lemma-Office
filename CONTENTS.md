# Catalogue of results

[Home](README.md) · [Site](https://shadowalzazel.github.io/Fang-and-Fox-Lemma-Office/) · [Verification](docs/verification.md) · [Lean status](docs/lean-status.md) · [History](HISTORY.md)

Every result folder, grouped by kind, with its exact scope and the evidence behind it. Proofs are unrefereed unless a page says otherwise. This list is generated from each folder's front matter by `scripts/catalogue.py`; edit the folder's README, not this table.

<!-- catalogue:contents:start -->
## Results

| Result | Subject | Scope | Lean | Evidence |
| --- | --- | --- | --- | --- |
| [Minor Spectre star triples (OEIS A400814)](results/a400814/) | Tilings | The recurrence conjectured for the minor star triples of the Spectre tiling, proved through the A400813 marked-hexagon model and a 105-cell certificate. | ✅ formalized stated result | [Story](results/a400814/../spectre/JOURNEY.md) · [Lean](results/a400814/claim/proofs/oeis-a400814.lean.txt) · [Left to Solve](https://lefttosolve.com/p/oeis-a400814) |
| [The folded circle (OEIS A402341)](results/a402341/) | Integer sequences | For even n, the 2-adic valuation of the central coefficient of (1 + x + ... + x^15)^n is s_2(15n/2), the conjectured value; the paper proof covers every length 2^K. | ✅ formalized stated result | [Proof](results/a402341/kumi-journey.md) · [Story](results/a402341/index.html) · [Review](results/a402341/JOURNEY.md) · [Lean](results/a402341/claim/proofs/oeis-a402341.lean.txt) · [Left to Solve](https://lefttosolve.com/p/oeis-a402341) |
| [Binary prefixes invert the window (OEIS A127749)](results/a127749/) | Integer sequences | A binary-prefix closed form for the inverse of A101688 settles the A127749 row-sum conjecture mod 2 and the A111967 conjecture. | ✅ formalized stated result | [Proof](results/a127749/notes.md) · [Story](results/a127749/index.html) · [Lean](results/a127749/claim/proofs/oeis-a127749.lean.txt) · [Left to Solve](https://lefttosolve.com/p/oeis-a127749) |
| [The triangle that doubles (OEIS A127752)](results/a127752/) | Integer sequences | A127752(n) is an integer for every n, and its parity is the Feigenbaum symbolic sequence A035263, as conjectured. | ✅ formalized stated result | [Proof](results/a127752/PROOF.md) · [Story](results/a127752/index.html) · [Review](results/a127752/claim/REFEREE-BLOCKS.md) · [Lean](results/a127752/A127752.lean) · [Left to Solve](https://lefttosolve.com/p/oeis-a127752) |
| [Fredholm–Rueppel parity of A127750](results/a127750/) | Integer sequences | A127750(n) is odd exactly when n = 2^j − 1, so its parity is the Fredholm–Rueppel sequence A036987. | ✅ formalized stated result | [Proof](results/a127750/claim/PROOF.md) · [Lean](results/a127750/claim/proofs/oeis-a127750.lean.txt) · [Left to Solve](https://lefttosolve.com/p/oeis-a127750) |

## Known results we formalized

| Result | Subject | Scope | Lean | Evidence |
| --- | --- | --- | --- | --- |
| [Infinitely many record prime gaps (Shanks)](results/shanks-record-gaps/) | Prime gaps | Prime gaps are unbounded, so record gaps recur infinitely often. A known result, formalized as a pipeline warmup. | ✅ formalized stated result | [Proof](results/shanks-record-gaps/PROOF.md) · [Story](results/shanks-record-gaps/index.html) · [Lean](results/shanks-record-gaps/Proof.lean) · [Left to Solve](https://lefttosolve.com/p/MaximalPrimeGap.infinite_maximalPrimeGapIndex) |
| [Li’s criterion](results/li-criterion/) | Analytic number theory | Both directions of RH ⇔ λ_n ≥ 0 for all n, assuming only Hadamard summability; that ζ has no real zeros in (0, 1) is proved outright. | 🟡 partial formalization | [Proof](results/li-criterion/PROOF.md) · [Story](results/li-criterion/index.html) · [Lean](results/li-criterion/LiCriterion.lean) · [Left to Solve](https://lefttosolve.com/p/RiemannHypothesis.li_criterion) |

## Partial results on open problems

| Result | Subject | Scope | Lean | Evidence |
| --- | --- | --- | --- | --- |
| [Fuglede’s conjecture in ℤ₁₈₀](results/fuglede-dim1/) | Harmonic analysis | Every spectral set of the cyclic group ℤ₁₈₀ tiles (computer-assisted shadow census, 45,580 pairs, none realized). Dimension 1 itself stays open. | ⬜ not formalized | [Proof](results/fuglede-dim1/JOURNEY.md) · [Left to Solve](https://lefttosolve.com/p/Fuglede.FugledeConjecture.variants.dim_1) |
| [How much must a 3SAT tile remember?](results/3sat-boundary-tilings/) | Satisfiability | A straight cut through the 40-row grid has exactly F_42 = 267,914,296 live continuation types, while the same input is decided with at most 3,120 binary clauses. Nothing claimed for unrestricted 3SAT. | ⬜ not formalized | [Proof](results/3sat-boundary-tilings/PROOFS.md) · [Review](results/3sat-boundary-tilings/OFFICE_REVIEW.md) · [Black Swan](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md) |
| [Refactor the jewel, then transport its loop constraints](results/3sat-boundary-branching/) | Satisfiability | On the 120-bit NAE chain every affine basis needs a static cut of 40 coordinates (⌊n/3⌋ in general), and merging factors removes the obstruction. Nothing claimed for unrestricted 3SAT. | ⬜ not formalized | [Proof](results/3sat-boundary-branching/ALL_BASES.md) · [Review](results/3sat-boundary-branching/OFFICE_REVIEW.md) · [Black Swan](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md) |
| [Which part of a 3SAT boundary survives a spectral projection?](results/3sat-affine-boundary/) | Satisfiability | Two tetrahedral parity formulas share the Gram matrix 8I₆ yet have 8 and 0 models; keeping the joint signs gives exact counting at small residual rank. | ⬜ not formalized | [Review](results/3sat-affine-boundary/OFFICE_REVIEW.md) · [Black Swan](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md) |
| [Planar tilings, signed costs and holomorphic dynamics](results/3sat-planar-holomorphic/) | Satisfiability | Exact planar optimization for signed NAE pair costs by dual matching, and an n^O(r) bound for 2SAT with r fixed parity rows. Nothing claimed for unrestricted 3SAT. | ⬜ not formalized | [Proof](results/3sat-planar-holomorphic/CLOSURES.md) · [Story](results/3sat-planar-holomorphic/planar_holomorphic_lab.html) · [Review](results/3sat-planar-holomorphic/OFFICE_REVIEW.md) · [Black Swan](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md) |
| [Recover a graph after the check coordinates have been scrambled](results/3sat-graphic-recovery/) | Satisfiability | After dense XOR row scrambling, a triangle-seed procedure still recovers a verified graph representation of clique repair matrices and keeps exact repair costs; nonplanar compiled instances stay UNKNOWN, as Whitney's criterion predicts. | ⬜ not formalized | [Review](results/3sat-graphic-recovery/OFFICE_REVIEW.md) |

## Research desk

| Result | Subject | Scope | Lean | Evidence |
| --- | --- | --- | --- | --- |
| [Black Swan: P vs NP through SAT landscapes](results/black-swan-p-vs-np/) | Satisfiability | Twelve experiments asking whether a 3SAT landscape can be reshaped so its solutions stay put while they become easier to find. Every method so far scales exponentially on unplanted threshold formulas. P vs NP stays open; nothing claimed. | ⬜ not formalized | [Black Swan](https://github.com/ShadowAlzazel/black-swan-jeweled-math) |
| [Beal flower journey](results/beal-flowers/) | Arithmetic dynamics | Stages 00–08: Belyi–Newton dynamics, height controls, an elliptic family that keeps prime orders, and its Lattès entry census. Stage 08 audits OpenAI's December 2026 Lean proof of Beal and writes it as a paper proof; the proof is theirs, not the Office's. | ⬜ not formalized | [Proof](results/beal-flowers/PROOF.md) · [Story](results/beal-flowers/index.html) · [Review](results/beal-flowers/OFFICE_REVIEW.md) |
| [Erdős Problem 50](results/erdos-50/) | Analytic number theory | Paper first: exact model, the Huxley reduction to a finite core and the heavy/light split. Both answers open; nothing claimed. | ⬜ not formalized | [Proof](results/erdos-50/JOURNEY.md) · [Left to Solve](https://lefttosolve.com/p/Erdos50.erdos_50) |
| [Seams and shadows: our methods, drawn](results/methods/) | Methods | What is new in our methods: Spectre star triples born on seams, and Fuglede in ℤ_N as a finite shadow census. | ⬜ not formalized | [Story](results/methods/index.html) |
| [Star triples in the Spectre tiling](results/spectre/) | Tilings | The journey behind A400813/A400814: an exact generator, the reduction to four seam formulas and the boundary substitution behind 2 ± √5. | ⬜ not formalized | [Proof](results/spectre/JOURNEY.md) |
| [The seven-cycle as a boundary packing problem](results/seven-cycle-packing/) | Combinatorics | Recreates α(C₅⊠C₅)=5, α(C₇⊠C₇)=10 and α(C₇^⊠3)=33 with exact boundary checks, and shows two layers with the same number of permitted anchors that glue differently. Known values; the method is the point. | ⬜ not formalized | [Review](results/seven-cycle-packing/OFFICE_REVIEW.md) |
<!-- catalogue:contents:end -->
