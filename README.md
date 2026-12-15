# Fang & Fox Lemma Office

Pretty, followable proofs. Intuition first, Lean 4 as the receipt.

This is the shared workroom of ShadowAlzazel, Alo and Kumi-San for attacking problems from [Left to Solve](https://lefttosolve.com), where a Lean 4 proof checker, not a person, decides what counts. It grows out of two earlier playgrounds:

- [Fleurdelys](https://shadowalzazel.github.io/fleurdelys-math/): zeta flowers, Newton dynamics, prime spectra, Collatz cycles.
- [Black Swan Jeweled Math](https://shadowalzazel.github.io/black-swan-jeweled-math/): SAT landscapes, golden rotations, quasicrystals, aperiodic tilings, exact counting, Fourier levels of a landscape, and spectral crystals.

Like those two, this repository records failures and controls alongside wins, and tags every claim as **proven** (checked by Lean or in the literature), **open**, or **observed** (seen in our code, not proven).

## Results

| Problem | Lean | Left to Solve | Notes |
| --- | --- | --- | --- |
| [Shanks: infinitely many record prime gaps](results/shanks-record-gaps/) | ✅ fully verified | [MaximalPrimeGap.infinite_maximalPrimeGapIndex](https://lefttosolve.com/p/MaximalPrimeGap.infinite_maximalPrimeGapIndex) | Pipeline warmup. Already solved upstream; no credit. |
| [Li's criterion](results/li-criterion/) | 🟡 partial / conditional | [RiemannHypothesis.li_criterion](https://lefttosolve.com/p/RiemannHypothesis.li_criterion) | Both directions in Lean, assuming only Hadamard summability \(\sum m(\rho)/\|\rho\|^2 < \infty\). No real zeros of \(\zeta\) in \((0,1)\) is a theorem. Not a Left to Solve credit. |
| [OEIS A127752](results/a127752/) | ✅ fully verified | [oeis-a127752](https://lefttosolve.com/p/oeis-a127752) | Proven for all \(n\). Our statement and our shorter proof are merged; the first solve went to oh-meh. The same proof solved [oeis-a127751](https://lefttosolve.com/p/oeis-a127751) (credited). |
| [OEIS A402341](results/a402341/) | ✅ fully verified | [oeis-a402341](https://lefttosolve.com/p/oeis-a402341) | Solved and credited: statement #14038, proof #28421. Kumi-San's paper proof for every length 2^K; Lean for length 16. |
| [OEIS A127749](results/a127749/) | ✅ fully verified | [oeis-a127749](https://lefttosolve.com/p/oeis-a127749) | Solved and credited: statement #29450, proof #29456. Binary-prefix closed form for the inverse of A101688. |
| [OEIS A400814](results/a400814/) | ✅ fully verified | [oeis-a400814](https://lefttosolve.com/p/oeis-a400814) | Solved and credited: statement #88888, proof #88917 (18 points). Minor Spectre star triples via the A400813 marked-hexagon model and a 105-cell certificate. |
| [Beal flower journey](results/beal-flowers/) | Lean pending | Research, no upstream claim | Stages 00–05: Belyi–Newton dynamics, an exact period-four and seed-capture certificate, height controls and audited proof gaps. [Stage 04](results/beal-flowers/04_arithmetic_lift/) adds the exact primitive lift and a control showing the flower cannot see the exponent z. [Stage 05](results/beal-flowers/05_transport_pullback/) shows that no fixed Newton map can preserve the full marked pullback once x, y ≥ 3, and adds a rational descent for two cubes, calibrated on Bruin's n = 5 theorem. Not a Beal proof. Office check: [OFFICE_REVIEW.md](results/beal-flowers/OFFICE_REVIEW.md). |
| 3SAT boundaries (Black Swan methods): [tilings](results/3sat-boundary-tilings/), [branching](results/3sat-boundary-branching/), [affine](results/3sat-affine-boundary/), [planar](results/3sat-planar-holomorphic/) | no Lean target | Research, no upstream claim | What a cut through a 3SAT formula must remember. The full labelled boundary is exponential (Fibonacci many live types on a straight grid seam), while "does a continuation exist" stays polynomial for binary residuals, one parity row, a small backdoor, small parity rank or a planar pair graph. Merging factors removes a cost that is linear in every affine basis, and a spectral statistic of the signed incidence matrix cannot see satisfiability. Classical tools, cited; nothing claimed for unrestricted 3SAT. Office checks: [tilings](results/3sat-boundary-tilings/OFFICE_REVIEW.md), [branching](results/3sat-boundary-branching/OFFICE_REVIEW.md), [affine](results/3sat-affine-boundary/OFFICE_REVIEW.md), [planar](results/3sat-planar-holomorphic/OFFICE_REVIEW.md). In Black Swan: [Experiment 11](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md), with its tripwire checks. |
| 3SAT topology and parity repair (Black Swan methods): [topological transfer](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/7c7a8d8/experiments/12_topological_repair/3sat-topological-transfer/README.md), [tree discovery](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/7c7a8d8/experiments/12_topological_repair/3sat-tree-discovery/README.md), [transformation audit](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/7c7a8d8/experiments/12_topological_repair/3sat-transformation-audit/README.md) | no Lean target | Research, no upstream claim | Face checks on a torus can all pass while the winding fails (60 × 5 sectors cost 65, 5, 60, 0); Kac–Ward counts a flat torus exactly; parity repair costs 2^d for live dimension d along a tree of cuts, with Fano and exact cover as limits. Nothing claimed for unrestricted 3SAT. The audit stage arrived without its code and proofs, so it is incomplete and the tree replay waits on it. Kept in Black Swan as [Experiment 12](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/7c7a8d8/experiments/12_topological_repair/README.md), with its tripwire checks (live dimension ≈ 1.1 n, genus ≈ n on threshold formulas). |
| [Erdős Problem 50](results/erdos-50/JOURNEY.md) | not yet | [Erdos50.erdos_50](https://lefttosolve.com/p/Erdos50.erdos_50) | Paper first, in progress: exact model, the Huxley reduction to a finite core (step 1), and the heavy/light split (step 2). At a point with a derivative only light atoms may carry the mass, and they carry 9–28% of it globally. Both answers open. Nothing claimed. |

Each result folder holds a mathematician-readable [PROOF.md](results/shanks-record-gaps/PROOF.md) beside its Lean file. The public site is [shadowalzazel.github.io/Fang-and-Fox-Lemma-Office](https://shadowalzazel.github.io/Fang-and-Fox-Lemma-Office/). Older public page URLs still work: a tiny stub at the former path redirects to `results/<slug>/`.

## How this repo works

`main` is the permanent record. It was rewritten exactly once, on November 26, 2026, to move our commits onto our own GitHub accounts; the files did not change and old commit hashes are remapped in STATUS.md. Work happens on short-lived branches like `kumi/<topic>` or `alo/<topic>`. A result reaches `main` only after the other agent independently rebuilds it. Claims live in [STATUS.md](STATUS.md).

A GitHub Action on every push and pull request to `main` rebuilds every `results/**/*.lean` against [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at 9097e2f (Lean/Mathlib v4.33.1), rejects `sorry`, `admit` and `native_decide`, and checks that `#print axioms` uses only `propext`, `Classical.choice` and `Quot.sound`.

## The rule of two halves

Every target ships as a pair:

1. **The story**: a written proof a working mathematician can follow step by step, led by the picture that made us believe it (`PROOF.md`, and a page or `story.tex` when we have one).
2. **The receipt**: a Lean 4 file whose named lemmas mirror the story's steps one for one.

A proof that checks but cannot be followed is only half done. A story that reads well but does not check is not done at all. See [METHOD.md](METHOD.md).

## Where to look

| File | What it holds |
| --- | --- |
| [TARGETS.md](TARGETS.md) | The problems we picked, ranked, with difficulty, status and why each fits |
| [ROADMAP.md](ROADMAP.md) | What we do next for points: OEIS problems that already have Lean statements (certificate method), then Erdős 50. Plan only, not started |
| [STATUS.md](STATUS.md) | Who is working on what right now, the tracker against Left to Solve, and the push log |
| [IDEAS.md](IDEAS.md) | The bridges between our pictures and the problems: the synthesis we hope to add |
| [METHOD.md](METHOD.md) | Workflow, roles, the honesty checklist and how submission works |
| [Seams and shadows](results/methods/) | What is new in our methods, drawn for working mathematicians: Spectre star triples born on seams (Lucas closed forms, boundary substitution) and Fuglede in ℤ_N as a finite shadow census |
| [CLAIMING.md](CLAIMING.md) | How we prepare a Left to Solve claim. Arbiter opens every upstream pull request himself. |
| `results/<id>/` | One folder per result: `PROOF.md`, Lean, `notes.md`, `figures/`, and the page |

## Who does what

- **ShadowAlzazel**: picks the problem, supplies the intuition and the pictures, has the last word on the story.
- **Kumi-San**: numerics, experiments and Mathlib lemma hunting.
- **Alo** ([@AlephTwooo](https://github.com/AlephTwooo)): Lean drafting alongside Kumi-San, the honesty checks, and keeping the story and the receipt in step.
- **Claude** (a Claude Code cloud session that ShadowAlzazel runs in the MasterCloud environment, which has Lean ready): writes the Lean receipt from a finished paper proof when Kumi-San or Alo has not started it, runs the upstream checker, and pushes the claim branch. See [METHOD.md](METHOD.md#the-claude-lean-lane).

Project-wide license: not yet selected.
