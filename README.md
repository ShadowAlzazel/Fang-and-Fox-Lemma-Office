# Fang & Fox Lemma Office

Pretty, followable proofs. Intuition first, Lean 4 as the receipt.

This is the shared workroom of ShadowAlzazel, Alo and Kumi-San for attacking problems from [Left to Solve](https://lefttosolve.com), where a Lean 4 proof checker, not a person, decides what counts. It grows out of two earlier playgrounds:

- [Fleurdelys](https://shadowalzazel.github.io/fleurdelys-math/): zeta flowers, Newton dynamics, prime spectra, Collatz cycles.
- [Black Swan Jeweled Math](https://shadowalzazel.github.io/black-swan-jeweled-math/): SAT landscapes, golden rotations, quasicrystals, aperiodic tilings, exact counting, Fourier levels of a landscape, and spectral crystals.

Like those two, this repository records failures and controls alongside wins, and tags every claim as **proven** (checked by Lean or in the literature), **open**, or **observed** (seen in our code, not proven).

## Results

<!-- catalogue:results:start -->
✅ Lean: formalized stated result · 🟡 partial formalization · ⬜ not formalized. Credits are for Left to Solve. Full list with sources: [CONTENTS.md](CONTENTS.md).

### Results

| Problem | Lean | Left to Solve | Credit |
| :--- | :---: | :--- | :--- |
| **1.** [Minor Spectre star triples (OEIS A400814)](results/a400814/) | ✅ | [oeis-a400814](https://lefttosolve.com/p/oeis-a400814) | Credited: statement #88888, proof #88917 (18 points). |
| **2.** [The folded circle (OEIS A402341)](results/a402341/) | ✅ | [oeis-a402341](https://lefttosolve.com/p/oeis-a402341) | Credited: statement #14038, proof #28421. |
| **3.** [Binary prefixes invert the window (OEIS A127749)](results/a127749/) | ✅ | [oeis-a127749](https://lefttosolve.com/p/oeis-a127749) | Credited: statement #29450, proof #29456. |
| **4.** [The triangle that doubles (OEIS A127752)](results/a127752/) | ✅ | [oeis-a127752](https://lefttosolve.com/p/oeis-a127752) | Statement credited; the first solve went to oh-meh. The same proof solved A127751 (credited). |
| **5.** [Fredholm–Rueppel parity of A127750](results/a127750/) | ✅ | [oeis-a127750](https://lefttosolve.com/p/oeis-a127750) | Statement credited; the first solve went to oh-meh. |

### Known results we formalized

| Problem | Lean | Left to Solve | Credit |
| :--- | :---: | :--- | :--- |
| **1.** [Infinitely many record prime gaps (Shanks)](results/shanks-record-gaps/) | ✅ | [MaximalPrimeGap.infinite_maximalPrimeGapIndex](https://lefttosolve.com/p/MaximalPrimeGap.infinite_maximalPrimeGapIndex) | Already solved upstream; no credit. |
| **2.** [Li’s criterion](results/li-criterion/) | 🟡 | [RiemannHypothesis.li_criterion](https://lefttosolve.com/p/RiemannHypothesis.li_criterion) | Solved upstream by marcusbuffett; no credit. |

### Partial results on open problems

| Problem | Lean | Left to Solve | Credit |
| :--- | :---: | :--- | :--- |
| **1.** [Fuglede’s conjecture in ℤ₁₈₀](results/fuglede-dim1/) | ⬜ | [Fuglede.FugledeConjecture.variants.dim_1](https://lefttosolve.com/p/Fuglede.FugledeConjecture.variants.dim_1) | — |
| **2.** [How much must a 3SAT tile remember?](results/3sat-boundary-tilings/) | ⬜ | — | — |
| **3.** [Refactor the jewel, then transport its loop constraints](results/3sat-boundary-branching/) | ⬜ | — | — |
| **4.** [Which part of a 3SAT boundary survives a spectral projection?](results/3sat-affine-boundary/) | ⬜ | — | — |
| **5.** [Planar tilings, signed costs and holomorphic dynamics](results/3sat-planar-holomorphic/) | ⬜ | — | — |
| **6.** [Recover a graph after the check coordinates have been scrambled](results/3sat-graphic-recovery/) | ⬜ | — | — |

### Research desk

Campaigns in progress. Nothing here is claimed as a result.

- [Black Swan: P vs NP through SAT landscapes](results/black-swan-p-vs-np/): Twelve experiments asking whether a 3SAT landscape can be reshaped so its solutions stay put while they become easier to find. Every method so far scales exponentially on unplanted threshold formulas. P vs NP stays open; nothing claimed.
- [Beal flower journey](results/beal-flowers/): Stages 00–08: Belyi–Newton dynamics, height controls, an elliptic family that keeps prime orders, and its Lattès entry census. Stage 08 audits OpenAI's December 2026 Lean proof of Beal and writes it as a paper proof; the proof is theirs, not the Office's.
- [Erdős Problem 50](results/erdos-50/): Paper first: exact model, the Huxley reduction to a finite core and the heavy/light split. Both answers open; nothing claimed.
- [Seams and shadows: our methods, drawn](results/methods/): What is new in our methods: Spectre star triples born on seams, and Fuglede in ℤ_N as a finite shadow census.
- [Star triples in the Spectre tiling](results/spectre/): The journey behind A400813/A400814: an exact generator, the reduction to four seam formulas and the boundary substitution behind 2 ± √5.
- [The seven-cycle as a boundary packing problem](results/seven-cycle-packing/): Recreates α(C₅⊠C₅)=5, α(C₇⊠C₇)=10 and α(C₇^⊠3)=33 with exact boundary checks, and shows two layers with the same number of permitted anchors that glue differently. Known values; the method is the point.
<!-- catalogue:results:end -->

The tables above are generated from each result folder's front matter by `scripts/catalogue.py`, so edit the folder's README rather than the table. Each folder holds a mathematician-readable proof beside its Lean file. The public site, a searchable catalogue built from `main` by `scripts/build_site.py`, is [shadowalzazel.github.io/Fang-and-Fox-Lemma-Office](https://shadowalzazel.github.io/Fang-and-Fox-Lemma-Office/). Older public page URLs still work: a tiny stub at the former path redirects to `results/<slug>/`.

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
| [CONTENTS.md](CONTENTS.md) | The full catalogue: every result with its scope, Lean status and evidence |
| [AGENTS.md](AGENTS.md) | The rules for adding a result: the open-problem check, the package, publication |
| [docs/](docs/) | [Verification](docs/verification.md) (how to re-check each result) and [Lean status](docs/lean-status.md) |
| [HISTORY.md](HISTORY.md) | When each result joined |
| [TARGETS.md](TARGETS.md) | The problems we picked, ranked, with difficulty, status and why each fits |
| [ROADMAP.md](ROADMAP.md) | What we do next for points: OEIS problems that already have Lean statements (certificate method), then Erdős 50. Plan only, not started |
| [STATUS.md](STATUS.md) | Who is working on what right now, the tracker against Left to Solve, and the push log |
| [IDEAS.md](IDEAS.md) | The bridges between our pictures and the problems: the synthesis we hope to add |
| [METHOD.md](METHOD.md) | Workflow, roles, the honesty checklist and how submission works |
| [Seams and shadows](results/methods/) | What is new in our methods, drawn for working mathematicians: Spectre star triples born on seams (Lucas closed forms, boundary substitution) and Fuglede in ℤ_N as a finite shadow census |
| [CLAIMING.md](CLAIMING.md) | How we prepare a Left to Solve claim. Arbiter opens every upstream pull request himself. |
| [ML/AI desk](ml-ai/) | Papers, posts and projects in machine learning and AI that we have seen, with who brought each and how far we went, plus longer notes in `ml-ai/notes/` |
| [ML research](ml-ai/research/) | Our own ML research: latent dynamics on ℂ^d learned by joint-embedding prediction, memories as attracting cycles, the lucid dreamer, the master journal, and ShadowAlzazel's ideas in their own words. Research only; the code lives in seraphim-nursery |
| `results/<id>/` | One folder per result: `README.md` (front matter and overview), the proof, Lean, checks, `figures/` and the story page |

## Who does what

- **ShadowAlzazel**: picks the problem, supplies the intuition and the pictures, has the last word on the story.
- **Kumi-San**: numerics, experiments and Mathlib lemma hunting.
- **Alo** ([@AlephTwooo](https://github.com/AlephTwooo)): Lean drafting alongside Kumi-San, the honesty checks, and keeping the story and the receipt in step.
- **Claude** (a Claude Code cloud session that ShadowAlzazel runs in the MasterCloud environment, which has Lean ready): writes the Lean receipt from a finished paper proof when Kumi-San or Alo has not started it, runs the upstream checker, and pushes the claim branch. See [METHOD.md](METHOD.md#the-claude-lean-lane).

This repository is under [LICENSE.md](LICENSE.md): all rights reserved, with training, research, internal use and downloading by Anthropic prohibited. Material taken or adapted from other projects, such as the Left to Solve statements and proofs, keeps its original license and credit.
