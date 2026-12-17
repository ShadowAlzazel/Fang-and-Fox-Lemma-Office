# Finite replay — "Beal's conjecture and primes of order three" (OpenAI, Dec 14 2026)

Fang & Fox Lemma Office, Beal Stage 08, 2026-12-17. No program, script or Lean file from the
source repository was compiled or run. Their files were only read, to learn the claims.
All code here is new and uses exact integers: Python int, C++ `uint64`/`unsigned __int128`, g++ 13.3 with `-O2 -fopenmp`, 4 cores.

Tags: **proven** = an exact computation of ours reproduces the number;
**observed** = our run, nothing to compare against; **claim** = the source's word only.

## What the paper searches

| # | Where | Domain | Claimed result |
|---|---|---|---|
| A | §2, Lemma 2.1 (`direct.cpp`) | S = {1} ∪ {bᵉ < 2⁵⁷, e ≥ 4}, T = S ∪ cubes; pairs u ≤ v in S; test u+v, v−u ∈ T | \|S\| = 23,299, \|T\| = 546,773, 271,433,350 pairs, 167 + 258 hits, 0 coprime. **This search carries the main proof.** |
| B | §7, Corollary `cor:witness` (`exact.cpp`) | Case I: F₄\*(2⁵⁷)², T = F₃(2⁵⁷). Case II: 8F₄\*ₒ(2⁶²) × F₄\*ₒ(2⁶⁵), T = F₃ₒ(2⁶⁵) | I: 15,585,392,628 pairs, 1,258,883 + 2,271,445 hits. II: 20,737,102,464 pairs, 226,264 + 427,429 hits. 0 coprime. Mod 2⁶⁴ checksums are printed. The paper says the Beal proof does not use B. |
| C | §2.3–2.4 (Lemmas 2.3 and 2.4) | Small congruence and size tables: cubes mod 3E, closed forms of B for p = 7, the \|T\| table, t ≡ 43 (mod 126), the mod-13 row | Exact statements in the text |
| D | finite/README §1 (`check.cpp`) | Powers below 2⁷⁴, at most one exponent 3 | \|F\| = 406,323, \|R\| = 35,596, 3 × 82.5 × 10⁹ pairs, 934 matches, 0 primitive. Supplementary only. |
| E | finite/README §2 (`cubes.cpp`) | x³+y³ = zᵏ, 4 ≤ k ≤ 40, N(α)ᵏ < 2¹¹² | 82,990,853 roots, 0 primitive. **Already matched by the Office** (CUBE_FILTER.md); not redone. |
| L | Lean `Main.lean` | Lean follows a different route, by signature family. `Klein.finite347`: no primitive signed u⁴+v³ = z⁷ with \|u⁴\|, \|v³\|, \|z⁷\| ≤ 2²⁴⁰. `Mordell.Problem`: y² = x³ + z^(2m+1), m ≥ 5, \|z\|^(2m+1) ≤ 2¹⁶⁷, x ≤ 2⁶⁴, coprime. `Edwards.Bad`: z⁵+y³+u⁴ = 0, height ≤ 2²⁷⁰. `TwoCubes.impossible`: the normalized Eisenstein equation with N(α)ⁿ ≤ 2¹⁷⁷. | Sieve and certificate checks inside Lean, not pair searches |

## What we replayed

**A (Lemma 2.1), two independent methods.**
- `lemma21_twoptr.cpp` (method B). This is a target-driven two-pointer sweep: for each w in T it scans sorted S for u+v = w and v−u = w. S is built from the unique form bᵐ, where b is not a perfect power and m ≥ 4. Nothing is deduplicated, and the code asserts that no value repeats. The source loops over pairs instead.
- `lemma21_pairs.py` (method A). Python, brute-force (b, e) generation with set deduplication. For each u it intersects all of {u+v} and {v−u} with T at once.

**B (Corollary witness), Cases I and II at full size.**
- `witness.cpp` builds r-full numbers from the unique forms a³b⁴c⁵ (3-full) and a⁴b⁵c⁶d⁷ (4-full), where b, c, d are squarefree and pairwise coprime. The code asserts there are no repeats. The source multiplies nested powers and then removes repetitions.
- Pairs are screened with two residue bit-filters, modulo the primes 134,217,689 and 100,000,007. These moduli differ from the source's. Every survivor is checked exactly by binary search in sorted T. The run also prints the source's mod-2⁶⁴ coordinate checksums.
- `witness_check.py` is a third generator, a depth-first search over prime powers pᵉ with e ≥ r, with plain set tests. It cross-checks `witness.cpp` at small bounds (I at 2³⁴, II at 2³⁸, C at 2³²). All counts and checksums agree: `witness_check_small.out` vs `witness_cpp_small.out`.

**C.** `lemma_large_checks.py` uses exact Eisenstein arithmetic in the basis (1, ζ). It covers:
- S = T·B and the closed forms of B for p = 7, on 4,000 random (a, d)
- the |T| table for every prime 7 ≤ p ≤ 400
- the leftover t candidates
- B mod 7, 8 and 9
- the mod-13 row and (−83)⁷, 43⁷ mod 13

18 of 18 claims pass. One first-run FAIL came from a bug in our own comparison: we compared a string-sorted list. It was fixed to compare sets.

**D (cardinalities only).** `f74_cardinality.py` gives |F| = 406,323 and |R| = 35,596 at 2⁷⁴ (**proven**). The pair passes were not run.

## Controls (the code can find solutions)

- **Lemma 2.1 pipeline, squares allowed** (`lemma21_controls.out`). With exponents ≥ 2 below 2²⁴, 823 primitive sum hits and 1,646 primitive difference hits are found. They include:
  - 1 + 2³ = 3² (Catalan)
  - 2⁵ + 7² = 3⁴
  - 2⁷ + 17³ = 71²
  - 13² + 7³ = 2⁹
  - 10² + 3⁵ = 7³
  - 3⁵ + 11⁴ = 122²

  With the paper's exact S (exponent ≥ 4) and squares added to T below 2⁴⁰, both methods find exactly 3⁵ + 11⁴ = 122² and 3⁴ − 2⁵ = 7². Methods A and B agree on every control count.
- **Section 7 pipeline, all three sets equal to F₃** (mode C). The run finds the primitive 3-full sum 271³ + 2³·3⁵·73³ = 919³, the Browkin–Brzeziński example cited in the paper. It finds it at 2³⁰ and again at 2³², where the Python generator agrees.

## Results table

| Search | Our count | Source count | Match | Runtime | Tag |
|---|---|---|---|---|---|
| A: \|S\|, \|T\|, pairs | 23,299 / 546,773 / 271,433,350 | same | yes | — | proven |
| A: u+v hits, coprime | 167, 0 (both methods) | 167, 0 | yes | B 16 s, A 48 s | proven |
| A: v−u hits, coprime | 258, 0 (both methods) | 258, 0 | yes | (same) | proven |
| B-I: \|X\|, \|T\|, pairs | 176,552 / 2,332,938 / 15,585,392,628 | same | yes | — | proven |
| B-I: x+y, \|x−y\| hits | 1,258,883 (0) / 2,271,445 (0) | same | yes | 95 s | proven |
| B-I checksums sx, sy, dx, dy | identical 64-bit values | exact.log | yes | — | proven |
| B-II: \|X\|, \|Y\|, \|T\|, pairs | 110,224 / 188,136 / 4,436,106 / 20,737,102,464 | same | yes | — | proven |
| B-II: x+y, \|x−y\| hits | 226,264 (0) / 427,429 (0) | same | yes | 188 s | proven |
| B-II checksums | identical 64-bit values | exact.log | yes | — | proven |
| C: 18 small claims of Lemmas 2.3 and 2.4 | all PASS | text | yes | 1 s | proven |
| D: \|F\|, \|R\| at 2⁷⁴ | 406,323 / 35,596 | same | yes | 3 s | proven |

Total compute was about 6 minutes.

## What we did not replay

- **The height inequalities** (Theorem 1.2, M < 2⁵⁷ and 2⁶⁵; Theorem 1.3, M < 2⁵⁵). These are what make the searches finite. They remain the source's **claim** and are the real load-bearing step. Our replay shows only that the finite searches are correct *given* those bounds.
- **D's pair passes** (about 2.5 × 10¹¹ pair tests). Too large for the budget, and supplementary.
- **The Lean certificates** (Klein 2²⁴⁰, Mordell 2¹⁶⁷, Edwards 2²⁷⁰, TwoCubes 2¹⁷⁷). These are certificate sieves, not enumerations we could match at reduced size. We did not check how Lean's route relates to the paper's §2.
- **Bruin's (3,3,4) and (3,3,5) results, and Chen–Siksek.** Cited, not computed here.
- **Coverage logic of Lemma 2.1 and Case I/II.** We checked it by reading (**observed**): every hypothetical counterexample lands in the searched sets. It is not machine-checked.

Files: `lemma21_twoptr.cpp`, `lemma21_pairs.py`, `witness.cpp`, `witness_check.py`, `lemma_large_checks.py`, `f74_cardinality.py`, and the `*.out` logs in this folder.
