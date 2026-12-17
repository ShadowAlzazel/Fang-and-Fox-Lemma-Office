# Beal flowers, Stage 08. The claimed resolution, audited

Fang & Fox Lemma Office · December 17, 2026

[Stage 06](../06_prime_orders/README.md) · [Stage 07](../07_lattes_transport/README.md) · [Paper proof](PROOF.md) · [Review](../OFFICE_REVIEW.md)

**Status.** On December 14, 2026 OpenAI released a Lean proof of Beal's conjecture in the [openai/math](https://github.com/openai/math) repository. Andrew Sutherland reports checking it with several independent Lean kernels. Under the Office's first rule, the exact statement is therefore no longer open. This stage records that prior resolution, audits it with the Office's methods, and writes the Lean proof out as a paper proof. **The proof is OpenAI's.** Nothing here is a new proof of Beal, and the Office has not rebuilt the Lean itself.

Labels: **proven** means an exact computation of ours reproduces it, or we checked it line by line. **Observed** means our own computation, with nothing to compare against, or something we read in a file. **Conjectural** means a guess with evidence. **Source's claim** means a release, preprint or web page says it and we have not checked it.

## What the audit found

| Question | Answer | Label |
|---|---|---|
| Is the Lean theorem the real Beal statement? | Yes. `bealConjecture` is byte for byte the Formal Conjectures definition, at the cited commit and at `main`. Over ℕ with A, B, C ≠ 0 and x, y, z > 2 it is exactly the positive-integer conjecture. [Audit](statement/STATEMENT_AUDIT.md) | proven |
| Can anything in the proof bypass the kernel? | No escape hatch found. Across the 924-file import closure (176,178 lines) there are no `sorry`, `axiom`, `native_decide`, `extern`, `unsafe`, `#eval`, `run_cmd` or `IO` outside comments. There are 22 `decide +kernel` checks, which add no axioms. [Lean map](leanmap/LEAN_MAP.md) | proven (by our scan) |
| Did several kernels accept it? | Sutherland's page reports 925 of 925 modules accepted by `leanchecker`, lean4lean, nanoda and others, with only `propext`, `Classical.choice` and `Quot.sound`. OpenAI's own Comparator config turns nanoda off. | source's claim |
| Do the paper's finite searches hold? | Yes. Our own code, written without running theirs, reproduces Lemma 2.1 at 2^57 (271,433,350 pairs, 0 coprime) and both Section 7 witness searches (15,585,392,628 and 20,737,102,464 pairs, 0 coprime, identical checksums). [Replay](finite/FINITE_REPLAY.md) | proven |
| Is the paper itself reviewed? | No. The paper has no human review yet, and OpenAI's notes say the Lean proof takes a different route from the paper. | source's claim |
| Could Beal still be false? | Only if Lean or Mathlib were unsound, or the kernel checks were mistaken. | observed |

## The paper proof

[PROOF.md](PROOF.md) follows the Lean development from the statement down. Part I reduces to sorted signatures (i, j, k) and settles the small ones. Part II turns the global height bound into effective bounds and closes every signature with i ≥ 4 or j ≥ 5. Part III proves that height bound from the spectral inequality.

| Sorted reduced signature | Lean declaration | Method |
|---|---|---|
| i ≥ 4 or j ≥ 5 | `Pair.exclude` | Height bounds (below 2^74 when all terms are 4-full), then a kernel-checked sieve; Mathlib `fermatLastTheoremFour` for (4,4,4) |
| (3,3,3) | Mathlib `fermatLastTheoremThree` | Mathlib |
| (3,3,4) | `Eisenstein.no_334` | Descent in ℤ[ω] |
| (3,3,p), p ≥ 5 | `exclude33k` | Two-cube descent, kernel-checked below norm 2^177 |
| (3,4,4) | `QuarticCube.plus` and `.minus` | Factoring in the Gaussian integers, then descent |
| (3,4,5) | `Edwards.exclude345` | Height bound 2^270, Klein's icosahedral forms, then a kernel-checked sieve |
| (3,4,p), p ≥ 7 | `Mordell.exclude34`, with `Klein.finite347` at p = 7 | Height bounds, then kernel-checked finite cases (below 2^240 at p = 7) |

Each step names its Lean declaration and file:line, and says whether we read the proof or only the statement. We rechecked 51 constants from Part II with exact fractions and certified intervals. Two margins are tight: `bound357` by 4·10⁻⁴ and `valid_six` by 4·10⁻⁶. Part III notes that the hypothesis `IsTotallyComplex` is never used. The deep core, the arithmetic tensor product formula in `Transcendence/` (about 63,000 lines), is given as statements only. It is the part that most needs human review.

## Corrections to Stage 06

- The two-cube search below 2^112 that Stage 06 calls "the paper's finite reduction" is in the supplement (`verification/finite/README.md` §2), not in the paper's proof. The paper uses Lemma 2.2 (k ≤ 38), Lemmas 2.3 and 2.4, and Bruin's theorems. The supplement reports 22,493 nonzero imprimitive matches where the Office filter reported 74 zero-base hits. Both find no primitive solution. [Paper against the Office](paper/PAPER_VS_OFFICE.md)
- The doubled points 2^jQ of Stage 06 are a different family from the paper's Proposition 7.4, which keeps v₂(h) = 1.
- Every Stage 06 number taken from the paper matches. The 10^10 census is the Office's own and was recomputed: 8,348 numbers, one primitive sum.

## New observations

- **E₉ valuation laws (observed).** On E₉: Y² = X³ − 34992 with Q = (73, 595), every multiple kQ with 0 < |k| ≤ 240 gives a primitive m³ − n³ = 9h³ where 9h³ is never a perfect power and h is never a square. In every case v₂(h) = v₂(k) + 1, v₃(h) = v₃(k) + 1 and v₇₃(h) = v₇₃(k) + 1. If these laws hold for all k, h can be a square only when 438 divides k (conjectural). [Open targets](open/WHAT_STAYS_OPEN.md)
- **Fermat–Catalan census (observed).** Every coprime a^x + b^y = c^z with 1/x + 1/y + 1/z < 1 and all values up to 10^17 is one of the 10 known solutions. This is a control only. Searches by others reach 2^100.

## Your Stage 07 and packing work, checked

- **Lattès entry census (proven).** An independent program, written from scratch with Jacobian doubling modulo p², gives the same 69 entering primes as [Stage 07](../07_lattes_transport/README.md), with the same first step, coordinate and exact order three for every one. It also matches 78,496 good primes, 78,427 never entering, 9, 9 and 51 entries on m³, n³ and 9h³, and the latest entry p = 786431 at j = 17. [Check](intake_checks/lattes/lattes_check.py)
- **Seven-cycle packing (proven).** Independent C++ reproduces α = 5, 10 and 33, rules out 34 and 35, and matches 229,908 layers, 176,302 permitted sets, 60,760 gluable layers, layers A and B with 18 permitted anchors each (maximum 4 and 5), and 980 maximum square packings in orbits 392, 392 and 196. [Check](intake_checks/packing/PACKING_CHECK.md)
- **3SAT graphic recovery (replayed).** `run_graphic_recovery.py --verify` passes. The optional `compiler_smoke.py` needs the `3sat-transformation-audit` folder, which is not in the Office yet. See [its review](../../3sat-graphic-recovery/OFFICE_REVIEW.md).

## What stays open

1. **An Office rebuild of the Lean proof.** Build OpenAI's development offline, run `#print axioms` on `BealConjecture.beal_conjecture`, and diff the statement. Their toolchain is Lean v4.34.1 and the Office pins v4.33.1. Their lakefile runs `git clone` and `git apply` at build time, so a replay needs a minimal lakefile of its own.
2. **Human review of the spectral core** (`Transcendence/` and the `ExtendedRiemannHypothesis/Price` product formula).
3. **Erdős–Mollin–Walsh.** OpenAI's companion paper claims it, with no Lean. Reimplementing its d = 1 search and recovering the same 46 pairs would be an independent check.
4. **Fermat–Catalan completeness**, and a proof of the E₉ valuation laws through the 2-, 3- and 73-adic formal groups.

## Files

| Folder | What it holds |
|---|---|
| [PROOF.md](PROOF.md) | The paper proof, Parts I–III |
| [statement](statement/STATEMENT_AUDIT.md) | Statement audit and its token-diff scripts |
| [leanmap](leanmap/LEAN_MAP.md) | Import closure, safety scan and finite computations inside the Lean |
| [paper](paper/PAPER_VS_OFFICE.md) | The paper against Stages 05–06, with `recheck_family.py` |
| [finite](finite/FINITE_REPLAY.md) | Independent replays of the paper's searches, with saved outputs |
| [open](open/WHAT_STAYS_OPEN.md) | Fermat–Catalan census, E₉ multiples and ranked targets |
| [paperproof/scripts](paperproof/scripts/checks.py) | The 51 constant checks for Part II |
| [intake_checks](intake_checks/) | Independent checks of Stage 07 and the seven-cycle packing |

## Replay

```sh
python3 -B verify.py
```

It reruns the quick exact checks in about 15 seconds, using only the standard library, and prints `RESULT PASS`. The long searches have their commands in the folder reports. No program from openai/math was run at any point; their files were only read.

## Sources

- OpenAI, [openai/math](https://github.com/openai/math), commit `d8a83e95`, December 14, 2026: the Lean development `lean/OAI/NumberTheory/Beal/`, `lean/ComparatorChallenges/Beal.lean`, and the preprint [Beal's conjecture and primes of order three](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026). Read 2026-12-17.
- A. Sutherland, [independent checks of the Beal proof](https://math.mit.edu/~drew/beal/), updated 2026-12-15. Read through a stored copy, 2026-12-17.
- Google DeepMind, [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures), `FormalConjectures/Wikipedia/BealConjecture.lean`, at `9ffa7bd` and at `main`, 2026-12-17.
