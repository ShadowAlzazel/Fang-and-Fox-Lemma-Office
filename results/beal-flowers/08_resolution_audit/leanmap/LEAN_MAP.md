# Lean proof map: Beal's conjecture (OAI repo)

Paths are relative to `lean/OAI/NumberTheory/Beal/`. Tags: **[read]** = I read it in the source; **[claim]** = the source says so and I did not check further. Nothing was built or run. Only my own scans ran (`08_resolution_audit/leanmap/scripts/`).

## Safety scan

**Import closure [read].** Starting from `GCD.lean`, which imports `Main.lean`, the closure is 924 local files and 176,178 lines, consistent with Sutherland's 925 modules / 176k lines.

- 654 of the 655 Beal files (`FermatLastTheorem.lean` is not used).
- Other OAI folders used:

| Folder | Files | Lines |
|---|---|---|
| Transcendence | 214 | 69.5k |
| ExtendedRiemannHypothesis/Price | 47 | 7.2k |
| ABC/Witt and ABC/LogRootDiscriminant | 7 | 1.0k |
| Combinatorics/WeakComposition | 1 | 246 |
| SetTheory/CountableIncompleteness | 1 | 53 |

- The ERH folder only supplies "Price" definitions. It is not an ERH assumption.
- Outside OAI: only Mathlib (371 modules, not patched) and two Lean meta modules. None of the 27 patched packages is imported.

**Counts outside comments, over all 924 files [read].** All of the following are 0: `sorry`, `admit`, `axiom` declarations, `native_decide`/`ofReduceBool`, `implemented_by`, `@[extern`, `unsafe`, `#eval`, `run_cmd`, `initialize`, `IO`, `debug.skipKernelTC`, `csimp`, `decide := true`.

- With comments included, `admit` and `axiom` each appear once, as English words in comments (Transcendence/Tensor/Price/Width.lean:14, …/SensorTwo/FlatSpec.lean:48).
- With no `native_decide`, `Lean.ofReduceBool` cannot appear. This is consistent with Sutherland's axioms: propext, Classical.choice, Quot.sound.

**Items to note; none breaks soundness [read]:**

- **`decide +kernel`: 22 lines in 13 files.** Each is a kernel evaluation and adds no axiom. Files: Edwards/Verify, Klein/{Box, InitialRun, PhysicalBounds, SieveVerifyBoxes, SieveVerifySyzygy, Verify}, Pair/{Divisibility, FifthDescent, FifthSplit, Verify, WheelProof}, TwoCubes/Sieve.
- **Plain `decide`:** 624 lines, mostly small facts.
- **`maxHeartbeats 0`: 5 uses**, all on the big checks: Klein/SieveVerifyBoxes:10, Klein/SieveVerifySyzygy:10, Klein/Verify:324, Pair/Verify:17, TwoCubes/Sieve:94.
- **Custom elaborators.** These are untrusted builders whose terms the kernel checks:
  - `inline_nat`/`inline_nat_rfl` (Tactic/InlineNat:90,103)
  - `beal_num` interval arithmetic (Numerics:203, 41 uses)
  - `packed_ring` and `quartic_pack` (via `mkAuxTheorem`)
  - `rates`, `diag_bound`
  - WindowPrice tactics
  - `candidate_table` and `cert_table`, which parse string literals into data

  None adds axioms or reads files. The only declaration-adding call is `mkAuxTheorem`, and it adds kernel-checked theorems.
- **Other:**
  - Two `opaque` defs with values (ABC/Witt/Vec:45, Transcendence/…/BoundCore:37); not axioms.
  - `import all` in 5 ProbeCalculus files.
  - No redefinition of standard tactics.
  - No `Nat` namespace shadowing and no new ℕ instances.
- **Build-time IO, outside the proof.** `lean/lakefile.lean` has a `run_cmd` that runs `git clone`/`git apply` for dependency patches (`unsafe evalConstCheck`) on any `lake` call. Replay with a minimal lakefile: Mathlib `d13f23b…`, Lean v4.34.1.
- **Comparator.** `ComparatorChallenges/Beal.json` sets `enable_nanoda: false`, so only one kernel has checked the proof.

**Statement [read].** `Main.lean:31`: for positive a,b,c and x,y,z ≥ 3, if a^x+b^y=c^z then some prime divides all three. `GCD.lean:33` turns this into the Formal-Conjectures form `1 < Finset.gcd {A,B,C} id`, matching `ComparatorChallenges/Beal.lean`.

## The top theorem in steps

All steps are [read].

1. **Definitions** (`ReducedPowers.lean:10,14`; `PrimitiveSum.lean:16`).
   - `Exclude i j k := ∀ a b c, ¬PrimitiveSum (a^i) (b^j) (c^k)`.
   - `PrimitiveSum` = three positive, pairwise coprime numbers, one the sum of the other two.
   - `ReducedExponent i := 3 ≤ i ∧ (i.Prime ∨ i = 4)`.
   - `Full k n` = every prime factor of n appears to at least the k-th power.
2. **`Spectral.inequality : SpectralInequality`** (`SpectralBound/Inequality.lean:21`; definition `Spectral.lean:129`).
   - For each Galois, totally complex number field K and `Input K` (nonzero x ∈ 𝓞_K², flags at finite places, a band, a matrix of conjugates), it proves `∑ᶠ v, weight·(ψ + 2·width·δ − w·S) ≤ width·(j + 2·len + 4θ)`.
   - This is the new adelic height inequality.
3. **`Cyclic.localBridge`** (`Cyclic/LocalEstimate.lean:88`; definition `Cyclic/LocalBridge.lean:37`). p-adic local step for the shapes square (ω²+1=0) and hex (ω²+ω+1=0): a local witness yields a flag that fits and carries a guaranteed gain.
4. **`Cyclic.global_of_spectral`** (`Cyclic/Bridge.lean:35`; definition `Cyclic/Global.lean:38`). An effective bound on a prime-weighted sum: `primeSum g ≤ A + s.delta + max 0 (log(n|R|/2) + budget q)`, for algebraic a_i, b_i whose ratios lie in an inverse-stable set avoiding 0 and ±1.
5. **`rationalBounds`** (`Cyclic/Rational.lean:179`). Three effective, abc-strength bounds:
   - `c4_lt`: three 4-full numbers in a primitive sum have max < 2^74.
   - `c6`: a log inequality for (3,5,6)-full triples.
   - `c3_lt`: (7,3,3)-full with max(U,V) ≤ 2T gives max < 2^112.
6. **`degreeSix_of_global`** (`Cyclic/DegreeSixBound.lean:316`). `i·log A + j·log J ≤ max(logHt/3, 10) + 2.333`, with tabulated weights for exponents 4, 5, 7, 11.
7. **`degreeTwelve_of_global`** (`Cyclic/DegreeTwelveEstimate.lean:45`). For (3,4,4)-full triples:
   - `0.2001·log T ≤ 4.39 + log(√N+√Q)/3` when logHt ≥ 60.
   - Max < 2^206 when max(N,Q) ≤ 2T.
   - Max < 2^191 when 256N ≤ Q.
8. **`conjecture_of_signature_families`** (`Signatures.lean:56`). Beal follows from four hypotheses (steps 9–12). The cases 333, 334 and 344 are proved inside it.
9. **`Pair.exclude`** (`Pair.lean:220`). Sorted reduced (i,j,k) with i ≥ 4 or j ≥ 5:
   - i ≥ 4: (4,4,4) by Mathlib FLT4. Otherwise `c4_lt` gives < 2^74, so exponents are capped at 73 and a sieve finishes.
   - (3,5,5): `bound355` gives an upper height bound. `Fifth.lower` gives 6954³ ≤ \|x\|+\|y\| for x⁵+y⁵=z³. The two contradict.
   - (3,5,k≥7) and (3,j≥7,k): `bound357`/`bound375`, then the sieve or wheel.
10. **`exclude33k`** (`TwoCubes/Main.lean:25`). (3,3,p), p ≥ 5:
    - Eisenstein factorisation, with norm ≤ 2^177 from `Global`.
    - p ≥ 67 is impossible since 7^64 > 2^177. p ≤ 61 is closed by sieve.
11. **`Edwards.exclude345`** (`Edwards/Main.lean:15`). (3,4,5):
    - Height ≤ 2^270.
    - Descent to Edwards' degree-12 forms (credits Edwards 2004, Siksek–Stoll) with \|z\| ≤ 768, \|y\| ≤ 90000.
    - Kernel search.
12. **`Mordell.exclude34`** (`Mordell/Signature34.lean:94`). (3,4,p), p ≥ 7, with max ≤ 2^191:
    - p = 7 (or c = 1) uses `Klein.finite347` (`Klein/Signature347.lean:18`): no primitive u⁴+v³=z⁷ with all terms ≤ 2^240, via Klein-quartic invariants and certificates.
    - p ≥ 11 reduces to y² = x³ + z^(2m+1), \|z\|^p ≤ 2^167, x ≤ 2^64. `Mordell.finite` (Signature34:17) does binary-cubic descent and a certified search.

## How the signatures are covered

All [read], `Signatures.lean`.

**Reduction.**

1. Every x ≥ 3 has a divisor i that is an odd prime or 4, and a^x = (a^{x/i})^i.
2. With no common prime, a^x, b^y, c^z form a `PrimitiveSum`.
3. Six permutation lemmas sort the exponents to i ≤ j ≤ k.

**Sorted cases.**

| Signature | Handled by |
|---|---|
| i ≥ 4 or j ≥ 5 | `Pair.exclude` |
| (3,3,3) | Mathlib FLT3 |
| (3,3,4) | `Eisenstein.no_334` |
| (3,3,p≥5) | `exclude33k` |
| (3,4,4) | `QuarticCube.plus`/`minus` |
| (3,4,5) | `exclude345` |
| (3,4,6) | Not reduced, so impossible |
| (3,4,p≥7) | `exclude34` |

**Exhaustiveness.** If the bulk condition fails, then i = 3 and j ∈ {3,4}, and every k is listed. Inside `Pair.exclude`, i = 3 with a reduced j ≥ 5 means j = 5 or j ≥ 7, and both are handled.

## Finite computations

These are replay candidates. Each is a kernel `decide`, a kernel `Eq.refl` on Nat circuits, or a certificate with a soundness lemma; none uses native code [read].

| # | What | Bound | Lean check |
|---|---|---|---|
| C1 | `Pair/Ranges.Run` sieve | i ≤ j ≤ k ≤ 73, terms < 2^74; (3,j,k) 7 ≤ j ≤ k ≤ 103, < 2^102; (3,5,k): y⁵ < 2^75, z^k < 2^102; wheel y⁵ < 2^129, z^k < 2^99; z < 2^15 | `decide +kernel` per leaf |
| C2 | Fifth-power local checks (FifthSplit, Divisibility, FifthDescent) | primes 31…1201; 2, 9, 19; ZMod 31 | `decide +kernel` |
| C3 | Two-cubes sieve | primes 5–61, tabulated moduli | `decide +kernel` |
| C4 | Edwards search | zero case ≤ 300; \|z\| ≤ 768 | `decide +kernel` |
| C5 | Mordell certificate | 936 tapes covering key ∈ [0, 9.375·10¹⁰) | `inline_nat_rfl` + `Check.sound`; generating Python in a comment [claim: not needed for trust] |
| C6 | Klein (3,4,7) ≤ 2^240 | initial configs c4/c5/c9; syzygy grid 13×249; 21 boxes; polynomial bounds; 2491 candidates/certificates | `decide +kernel` |
| C7 | Real constants (e.g. 2.333) | 41 `beal_num` + `norm_num` | `Eq.refl true` on intervals |

## Size

Beal: 655 files, 98,128 lines [read].

| Subfolder | Lines | Subfolder | Lines |
|---|---|---|---|
| ProbeCalculus | 10,676 | SpectralBound | 1,904 |
| Klein | 7,210 | Edwards | 1,884 |
| JetBounds | 6,105 | Rate | 1,799 |
| Calibration | 6,022 | SectorTap | 1,795 |
| Mordell | 5,685 (certificate 3,636) | Pair | 1,654 |
| Profile | 4,891 | PrimeEstimate | 1,436 |
| Cyclic | 4,355 | TwoCubes | 947 |
| Cone | 4,070 | PowerPrice | 937 |
| Jets | 3,793 | ScaledModel | 746 |
| Degree | 3,786 | WindowProtocol | 740 |
| Bose | 3,783 | Tactic | 732 |
| Sensor | 3,663 | Eisenstein | 694 |
| Gauss | 3,395 | QuarticCube | 650 |
| top-level files | 3,071 | Mean | 518 |
| Width | 2,948 | Numerics | 409 |
| WindowPrice | 2,601 | Packet | 319 |
| NeutralSubstitution | 2,151 | Spectral | 240 |
| Segre | 1,949 | LocalModel, Asymptotic, Angle, Residue | 570 |

The split below is my estimate from folder names; I did not trace every import.

- About 72% of the Beal lines, plus Transcendence, serve the spectral inequality (steps 2–4).
- About 18.7k lines serve the finite exclusions: Klein, Mordell, Edwards, Pair, TwoCubes, Eisenstein, QuarticCube.
