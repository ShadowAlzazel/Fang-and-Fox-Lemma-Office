# Fuglede's conjecture in dimension 1: a documented attempt

*Lemma Office journey, started 2026-11-28. Written by Claude (Fleurdelys session) at ShadowAlzazel's request, doing Kumi-San's numerics and Alo's literature and honesty checks. Labels follow Fleurdelys: **Proven** (a theorem, with reference), **Claimed** (an unrefereed 2026 preprint), **Observed** (our computation or a pattern we noticed), **Open**.*

*Left to Solve: [`Fuglede.FugledeConjecture.variants.dim_1`](https://lefttosolve.com/p/Fuglede.FugledeConjecture.variants.dim_1) (open, 47 points, nobody on it on 2026-11-28).*

## The question

A bounded measurable set Ω ⊂ ℝ of positive measure is **spectral** if L²(Ω) has an orthogonal basis of exponentials e^{2πiλx}, λ ∈ Λ. It **tiles** if translates Ω + t, t ∈ T, cover ℝ with overlaps of measure zero. Fuglede (1974) conjectured: spectral ⇔ tiles.

ShadowAlzazel's brief: be creative, think about the hat tiling, transformations, chaos dimensions and borders (the Fatou border, cyclic patterns). Prefer smart over brute force, and document the attempt.

## 1. Where the frontier is (literature, read 2026-11-28)

| Setting | Status |
| --- | --- |
| ℝⁿ, n ≥ 3 | **Proven false** in both directions (Tao 2004, then Matolcsi, Kolountzakis–Matolcsi, Farkas–Matolcsi–Móra and Farkas–Révész, 2004–2006). |
| ℝ² | **Claimed false** in both directions: T. Zhang, [arXiv 2607.15632](https://arxiv.org/abs/2607.15632) (July 2026). Two 60-point sets in ℤ₆₀ × ℤ₁₂, lifted to unions of unit squares. Left to Solve lists the dim-2 variant as settled. |
| Convex bodies, any dimension | **Proven** true (Lev–Matolcsi 2019/2022). |
| ℝ¹ | **Open.** Now the last open dimension. |
| ℝ¹ ⇔ every cyclic group ℤ_N | **Proven** reduction: Dutkay–Lai [1301.0814](https://arxiv.org/abs/1301.0814), plus rational spectra (Lai–Wang [1908.02794](https://arxiv.org/abs/1908.02794); Fu–Song [2607.19858](https://arxiv.org/abs/2607.19858) claimed). |
| Unions of 2 intervals; 3 intervals | **Proven** (Łaba 2001); **claimed** for 3 (R. Shi [2607.24005](https://arxiv.org/abs/2607.24005)). |

**Cyclic groups ℤ_N, where everything now lives.**

| Order N | Status |
| --- | --- |
| pⁿ, pⁿq | **Proven** (Łaba 2002; Malikiosis–Kolountzakis [1612.01328](https://arxiv.org/abs/1612.01328)) |
| pᵐqⁿ with one exponent ≤ 6, or p^{m−2} < q⁴ | **Proven** (Malikiosis [2005.05800](https://arxiv.org/abs/2005.05800)) |
| pqr; pⁿqr; p²qr | **Proven** (Shi [1805.11261](https://arxiv.org/abs/1805.11261); Zhang [2210.15174](https://arxiv.org/abs/2210.15174); [1907.04398](https://arxiv.org/abs/1907.04398)) |
| pqrs | **Proven** (Kiss–Malikiosis–Somlai–Vizer [2011.09578](https://arxiv.org/abs/2011.09578)) |
| p²q²r with p²q² < r | **Proven** (Fallon–Kiss–Mayeli–Somlai [2308.16277](https://arxiv.org/abs/2308.16277)) |
| all square-free N | **Claimed** (Tan–Zhang [2610.02218](https://arxiv.org/abs/2610.02218), Sept 2026); Somlai [2607.26534](https://arxiv.org/abs/2607.26534) for rapidly growing primes |

**Tile ⇒ spectral** follows from the Coven–Meyerowitz condition (T2) for all integer tiles. T1 and T2 together imply spectral (Łaba 2002). (T2) is **proven** for |A| with ≤ 2 prime factors (Coven–Meyerowitz 1999) and for periods (pqr)² (Łaba–Londner [2106.14044](https://arxiv.org/abs/2106.14044), [2207.11809](https://arxiv.org/abs/2207.11809)).

**Two September 2026 preprints claim (T2) for every integer tile:**
- Prajapati, [2609.22280](https://arxiv.org/abs/2609.22280), with a public Lean 4 development: [infinityscroll/coven-meyerowitz-t2](https://github.com/infinityscroll/coven-meyerowitz-t2).
- Li–Wu–Hu–Wang, [2609.14026](https://arxiv.org/abs/2609.14026).

A November 2026 paper by Kiss–Marshall–Matolcsi–Somlai ([2611.13593](https://arxiv.org/abs/2611.13593)) still treats the related weak-tiling questions as open. If either T2 claim holds, **tile ⇒ spectral is settled in dimension 1**, and only spectral ⇒ tile remains.

### The smallest open order (Observed, from the table above)

The orders not covered above all have at least two squared primes plus a third prime (outside the p²q²r, p²q² < r case), or a square and four or more primes. The smallest is **N = 180 = 2²·3²·5**: 2²·3² = 36 > 5, so the p²q²r theorem does not apply.

At N = 180, tile ⇒ spectral already holds, without the 2026 claims. A tiling of ℤ₁₈₀ lifts to one of period 900 = (2·3·5)², where Łaba–Londner proved (T2), and (T1) is always true. So **in ℤ₁₈₀ only spectral ⇒ tile is open.**

Kiss–Marshall–Matolcsi–Somlai built their November 2026 T2-related example in ℤ₁₈₀ too. That is where the experts are probing. We are not certain no paper covers 180; this is our reading of the abstracts above.

## 2. The reformulation we use: cyclotomic shadows

For A ⊂ ℤ_N with mask polynomial A(x) = Σ_{a∈A} xᵃ, the **shadow** is S_A = { d | N, d > 1 : Φ_d(x) divides A(x) }. These are the orders of the roots of unity at which the mask vanishes. Then:
- **spectral:** A is spectral ⇔ the circulant graph on ℤ_N with edges {x : N/gcd(x, N) ∈ S_A} has a clique of size |A|. The clique is the spectrum: orthogonality of e^{2πiaλ/N} and e^{2πiaλ'/N} on A means A vanishes at a root of unity of order N/gcd(λ − λ', N).
- **tile:** A tiles ⇔ some B with |A|·|B| = N has S_A ∪ S_B ⊇ every divisor > 1 (Coven–Meyerowitz). We test it by exact cover.

So both properties are colourings of the **divisor lattice** of N, a small box, and not of the 2ᴺ subsets. Code: [`lantern/shadow.py`](lantern/shadow.py). Exact integer arithmetic throughout (cyclotomic polynomials by exact division).

**Validation (Observed).** [`lantern/validate.py`](lantern/validate.py):
- the clique test agrees with brute-force orthogonality for every subset of ℤ_N, N ≤ 10;
- for **every subset of ℤ_N containing 0, N ≤ 20** (about a million sets), spectral = tile, and every tile satisfies (T1) and (T2).

These N are all proven cases, so this tests our tools, not the conjecture. It caught a real bug of ours on the way: the prime-power search for (T1) must go up to s ≤ 2·max A, because φ(pᵏ) ≥ pᵏ/2.

## 3. The creative angles

### 3a. Why dimension 1 has no "hat": Newman's automaton

![Newman's automaton](figures/newman.svg)

In a tiling of ℤ by a finite set A, the leftmost uncovered cell must be the minimum of its own copy of A: any smaller element would land on a cell that is already covered. So a tiling is an orbit of a **deterministic map** on the finitely many "window states" (which of the next max(A) cells are already covered). A finite deterministic system either dies or cycles. So every tiling of ℤ is periodic (Newman 1977, **proven**). This is exactly why dimension 1 reduces to the finite groups ℤ_N.

The [hat](https://arxiv.org/abs/2303.10798) shows the opposite in the plane: an aperiodic monotile, though it needs rotations and reflections. For translations alone, the **periodic tiling conjecture** is true for single tiles of ℤ² (Bhattacharya) and false in high dimensions (Greenfeld–Tao 2022).

> **Observed pattern, the rank border:** every known Fuglede counterexample lives in a group with a p-part of rank ≥ 2: ℤ₃⁵ (Tao), (ℤ/p)⁴ (Mattheus; Ferguson–Sothanaphan), and ℤ₆₀ × ℤ₁₂ (Zhang 2026: 2-rank 2 and 3-rank 2). Cyclic groups have every p-part of rank 1. That is a natural reason dimension 1 resists. It is a pattern in the literature, not a theorem; a cyclic counterexample would have to build the needed "Hadamard room" inside rank 1.

### 3b. The tile flower: the arithmetic lives on the Julia set's border

![tile flower](figures/flower.svg)

Draw |A(e^{it})|/|A| as a polar curve, the way Fleurdelys draws the zeta flower: every zero of the mask on the circle is a petal through the centre. For a tiling A ⊕ B = ℤ_N, every N-th root of unity except 1 is a zero of A or of B. The pair colours the circle.

The unit circle is the **Julia set of z ↦ z^m**: the border between the Fatou basins of 0 and ∞. Roots of unity are exactly its periodic and pre-periodic points. The Galois action ζ ↦ ζᵗ (t coprime to the order) sends a zero of A to a zero of A. So zero sets are unions of whole Galois orbits, the "cyclic patterns", and the problem never leaves that border.

The matching transformation on sets is dilation: if A tiles and t is coprime to |A|, then tA tiles with the same complement (Tijdeman 1995, **proven**). Symmetry reduction by these dilations and translations is what keeps the searches small.

### 3c. The divisor crystal of 180

![divisor lattice of 180](figures/crystal.svg)

The 18 divisors of 180 form a 3 × 3 × 2 box. A tiling colours every node except 1. (T2) is a closure rule on this box: if Φ_{p^a} and Φ_{q^b} both divide A, then so does Φ_{p^a q^b}. The open question for ℤ₁₈₀ is about which shadows can host a spectrum of the right size without such a colouring.

### 3d. Chaos dimensions: fractal spectra and their border

![Cantor spectra](figures/cantor.svg)

Fuglede's question extends to fractal measures. The quarter Cantor measure (base 4, digits {0, 2}, dimension 1/2) **is** spectral, with spectrum Λ = {Σ εₖ4ᵏ}. The middle-third Cantor measure (base 3, dimension log 2/log 3) is **not** (Jorgensen–Pedersen 1998, **proven**). The figure checks that every difference of Λ is a zero of the base-4 Fourier transform.

The dividing line is whether digit set, scale and spectrum form a **Hadamard triple**: a scaled character table that is a complex Hadamard matrix (Łaba–Wang 2002). The same Hadamard matrices drive the higher-dimensional counterexamples.

The discrete shadow of this picture is the digit tile {Σ εₖ4ᵏ} ⊂ ℤ_{4^K}, of density 2^{−K}, which tiles with complement 2·{Σ εₖ4ᵏ}. It is the same "doubling with digits" mechanism as our A402341 polynomial (1+x)(1+x²)(1+x⁴)(1+x⁸) = Φ₂Φ₄Φ₈Φ₁₆, the mask of the tile {0, …, 15}.

## 4. The T2 claim: what we checked

- **Statement (Alo's check, done).** `FullCovenMeyerowitz.arbitrary_integer_tile_T2` assumes Σ_{f∈F} c(t − f) = 1 for all t ∈ ℤ, with c : ℤ → ℕ. That forces c to be 0/1, so it is a genuine tiling of ℤ, with periodicity derived and not assumed. It concludes exactly (T2) for the minimum-normalised mask: if Φ_{q^{e_q}} divides the mask for every prime q in a nonempty set S, then Φ_{∏ q^{e_q}} divides it. A source scan finds no `sorry`, `axiom`, `native_decide` or `implemented_by` in the 43 modules.
- **Replay (not done).** Compiling it means running the repository's build and verify scripts under its pinned Lean 4.23.0 and Mathlib, which is third-party code, and Lean can execute code at compile time. This session's safety check blocked it, and we left it for ShadowAlzazel to decide. GitHub's web pages for that repository are not reachable from this session, so we could not read its CI result either.
- **Status:** **Claimed**, statement faithful on reading, kernel replay pending.

## 4b. Update, 2026-11-29: the T2 replay passed

ShadowAlzazel approved the replay on 2026-11-28. This section adds to section 4 and leaves its text as written then.

- **What ran.** [infinityscroll/coven-meyerowitz-t2](https://github.com/infinityscroll/coven-meyerowitz-t2) at commit `46d6973` (13 Sep 2026), folder `formal/`, through its own `verify_characterization.sh`. Toolchain: the official Lean 4.23.0 release (commit `50aaf68`); Mathlib from the standard `lake exe cache get`.
- **Safeguards.** We read the scripts and scanned every Lean source first: no `#eval`, `run_cmd`, `IO` or `initialize`. The compile step ran with every proxy variable removed, so the third-party code had no network access.
- **Result.** Receipt `status=PASS`, finished 2026-11-29 00:25 UTC. Five checks passed: the full T2 replay and the four characterization modules (definitions, T1, sufficiency, semantics audit).
- **Axioms.** `#print axioms` for the three headline theorems, `FullCovenMeyerowitz.integer_tile_cyclotomic_product`, `finite_integer_tiling_T2` and `arbitrary_integer_tile_T2`, reports only `propext`, `Classical.choice` and `Quot.sound`, Lean's standard axioms. None of the 176 axiom reports in the log contains `sorryAx`.

What this does and does not settle:

- The Lean kernel accepts (T2) for every finite tile of ℤ, in the form section 4 read as faithful. That is a machine check of the proof, not a referee report: the paper is still an unrefereed preprint, and faithfulness rests on our reading of the statement.
- **Tile ⇒ spectral in dimension 1 now follows on paper.** Every finite tile of ℤ satisfies (T1) (Coven–Meyerowitz 1999) and (T2) (this claim), and T1 + T2 imply spectral (Łaba 2002). The proven reduction in section 1 (Dutkay–Lai) carries this from ℤ to tiles of ℝ.
- **The open half is spectral ⇒ tile.** In ℤ₁₈₀ that was already the only open direction (section 1), so next steps 1 and 2 are unchanged and are now the live ones. Step 3 is done.
- **No credit yet.** The Left to Solve problem `dim_1` asks for both directions, and the chain above is not in Lean end to end.
- **Status:** **Claimed** (unrefereed), kernel replay **passed** on our machine.

## 5. Next steps

1. **ℤ₁₈₀, spectral ⇒ tile.** Search by shadow, not by set:
   - for each shadow S (2¹⁷ subsets of the 17 nontrivial divisors, reduced by dilations), compute the clique number ω(S) of its circulant graph, which bounds the size of any spectrum;
   - use an integer program to look for 0/1 masks of size ω(S) divisible by every Φ_d, d ∈ S, that fail to tile.
   
   A complete pass would verify ℤ₁₈₀ or find the first cyclic counterexample. Either is worth writing up.
2. **The rank border, reproduced.** Port the toolkit to ℤ_a × ℤ_b and reproduce a known counterexample (Mattheus in (ℤ/3)⁴, or Zhang's in ℤ₆₀ × ℤ₁₂). Then show the same tools find nothing in the cyclic group of the same order.
3. **Replay the T2 Lean development**, if ShadowAlzazel approves running it.
4. **Lean.** Newman's periodicity theorem and the shadow-clique criterion are both short, classical and formalizable. They would make reusable Office lemmas, though not Left to Solve credits as far as we can see.

## 6. Spectral ⇒ tile in ℤ₁₈₀, decided by shadows (started 2026-11-29)

Arbiter asked what a proof would take. Dimension 1 needs every ℤ_N, and nobody has that. So we took the first open order, ℤ₁₈₀ (section 1), and turned next step 1 into a finite computation that settles it either way. This section adds to section 5 and leaves its text as written then.

### Two facts that make it finite (Proven)

Write S_A for the shadow of A, and G_S for the circulant graph on ℤ₁₈₀ joining x and y when order(x − y) ∈ S.

1. **A is spectral ⇔ ω(G_{S_A}) = |A|.**
   - A spectrum of A is exactly a clique of G_{S_A} with |A| vertices.
   - No clique can be larger: the exponentials indexed by a clique are pairwise orthogonal nonzero vectors in ℂ^A, so there are at most |A| of them.
   - This sharpens next step 1, which only said the clique number bounds a spectrum.
2. **In ℤ₁₈₀, A tiles ⇔ (T1) and (T2) hold.**
   - ⇐ is Coven–Meyerowitz.
   - ⇒: (T1) holds for every tile (Coven–Meyerowitz). For (T2): a tiling of ℤ₁₈₀ is also a tiling of period 900 = (2·3·5)², where Łaba–Londner proved (T2) for all tilings (odd case, Invent. Math. 2023; even case [2207.11809](https://arxiv.org/abs/2207.11809)).

Both sides depend only on the pair (|A|, S_A). So spectral ⇒ tile in ℤ₁₈₀ becomes a statement about shadows: every shadow S that some set of size ω(G_S) has *exactly* must satisfy (T1) and (T2) at size ω(G_S). Tile ⇒ spectral already holds in ℤ₁₈₀ (fact 2 plus Łaba 2002), so a clean run gives **Fuglede's conjecture in ℤ₁₈₀, both directions**. It would rest on refereed theorems plus our computation, with no 2026 preprint.

### The computation ([lantern/z180/](lantern/z180/))

| Stage | What | How |
| --- | --- | --- |
| 1 | ω(G_S) for all 2¹⁷ = 131,072 shadows S ⊆ {d \| 180, d > 1} | C branch and bound with greedy colouring; each shadow starts from the best clique of its one-smaller subsets |
| 2a | *suspicious* shadows: ω(G_S) ≠ ∏_{p^j ∈ S} p (T1 fails) or (T2) fails | exact arithmetic on the shadow |
| 2b | keep those where ∏_{p^j ∈ S} p divides ω(G_S) | the factors Φ_{p^j} of the mask force \|A\| ≡ 0 mod ∏ p |
| 2c | is there A ∋ 0 with \|A\| = ω(G_S) and shadow **exactly** S? | CP-SAT integer model: Φ_d \| A for d ∈ S, Φ_d ∤ A for d ∉ S |

A set found in stage 2c would be a spectral set that does not tile: a counterexample to Fuglede in dimension 1. If stage 2c finds none, ℤ₁₈₀ is settled.

### Checks before trusting it (all passed)

- **Brute force.** Every subset of ℤ_N containing 0, for N = 12, 16, 18, 20: spectral ⇔ ω = |A| and tile ⇔ T1 ∧ T2, with 0 mismatches.
- **Negative controls.** The whole pipeline on ℤ₃₆, ℤ₆₀, ℤ₇₂ and ℤ₉₀, where Fuglede is proven: 78, 647, 665 and 632 shadows reach stage 2c, and none is realizable.
- **Positive control.** Given the shadow of a structured set (sums of progressions, up to 8 divisors), the solver rebuilds a set with exactly that shadow and size: 30 of 30 at N = 60, 90 and 180.
- **Second witnesses.** networkx recomputes the clique numbers on 818 sampled shadows of ℤ₆₀ and ℤ₇₂ (0 mismatches). HiGHS agrees with CP-SAT on 60 of 60 relaxed models. The parallel and serial clique programs give byte-identical output on ℤ₆₀, ℤ₇₂ and ℤ₉₀.
- **Nothing is lost.** Both stages checkpoint and resume. We tested a hard kill and resume of each on ℤ₉₀ and got identical results. A persister pushes the run data to branch `z180-run` every 5 minutes (see the lantern README).

### Status

**Running** (2026-11-29). The result will be appended here as a new subsection, whichever way it goes.

What it would and would not mean:

- A clean run proves Fuglede in ℤ₁₈₀ by computer. It is not dimension 1, which needs every N, and it is not in Lean. One solver's verdicts should be re-run independently (the referee role Alo usually takes), and the literature re-checked, before we call it new.
- The next open orders have the same shape, with 18 divisors and 2¹⁷ shadows: 252, 300, 396, 450, 468, 588, 612, 684, 700. After those come 2²³-shadow orders (360, 420, 504, …), which need a smarter enumeration than all subsets.

### The near misses in ℤ₉₀ (added 2026-11-29)

We classified how each suspicious shadow dies on ℤ₃₆, ℤ₆₀, ℤ₇₂ and ℤ₉₀ (2,022 shadows in all; `forced.py`-style models in the methods page). 2,014 die in one of three ways: no set of size ω_S has a shadow containing S at all; a missing prime power is forced (repairing T1); or a missing T2 product is forced (repairing T2). The 8 exceptions are all in ℤ₉₀ and form **one family**:

- each has size ω_S = 30, while ∏ p over its prime powers is 15 (the prime 2 is missing), so (T1) would fail;
- each contains the core {3, 5, 15, 18, 90} and lies between it and its closure {3, 5, 6, 10, 15, 18, 30, 90};
- the core forces the rest of the closure: every 30-element set whose shadow contains it vanishes at 6, 10 and 30 as well, which kills 7 of the 8;
- the closure itself is the one joint case: every 30-element set with that shadow also vanishes at 2, 9 or 45, but no single one of them is forced.

Had the closure been realized, it would have been a spectral set of size 30 failing (T1): a counterexample in ℤ₉₀. Fuglede is proven for ℤ₉₀ (the p²qr case in section 1), so this family is the closest the census comes to breaking there. **Observed**; the analogous families are the first place to look in the ℤ₁₈₀ results.

### Making the clique stage fast enough (added 2026-11-29)

The dense shadows (many divisors, large cliques) are where the time goes: the search finds the answer quickly and then must prove nothing larger exists.

- **In use: the clique-coclique bound.** G_S is vertex-transitive, so ω(G_S) · α(G_S) ≤ N, and α(G_S) = ω(G_{S^c}) for the complementary shadow. For a dense S the complement is sparse and already computed, so every dense shadow gets the upper bound ⌊180 / ω(G_{S^c})⌋ for free. Output is byte-identical on ℤ₆₀ to ℤ₁₂₀. On level 12 of ℤ₁₈₀ the bound settles 4,037 of 6,188 shadows outright; the other 2,151 still need a search.
- **Tested, mixed: unit symmetry.** Multiplication by a unit fixes 0 and preserves G_S, and moves any second clique vertex of order d onto N/d, so only |S| second vertices need trying (`omega_sym.c`). It is correct (byte-identical on ℤ₆₀ to ℤ₁₂₀) and fast on most hard level-12 shadows, but splitting the search loses the global colouring bound, so it is not uniformly faster. Not used in the run.
- **To try: the Delsarte LP bound.** Average the autocorrelation of a clique over the unit group. That gives a feasible point of a linear program with one variable g_d ≥ 0 per divisor d ∈ S: maximize 1 + Σ φ(d) g_d subject to 1 + Σ c_d(j) g_d ≥ 0 for every divisor j of N, where c_d(j) is Ramanujan's sum. Its optimum bounds ω(G_S). It has at most 17 variables, so it is cheap. To be part of a proof it needs exact rational dual certificates, not floating point.

### From exact clique numbers to bounds (added 2026-11-29)

On the dense levels even the bounded search was slow: level 12 ran for 90 minutes without finishing. Exact clique numbers turn out to be unnecessary there. A spectral set A with shadow S has |A| = ω(G_S), and k₀(S) = ∏_{p^j ∈ S} p divides |A| (the factors Φ_{p^j} of the mask). So for every shadow it is enough to check the multiples of k₀(S) between valid bounds lb ≤ ω ≤ ub, and only the sizes that would fail (T1) or (T2) need the exact realizability model.

- **lb** comes from exact smaller shadows, by monotonicity.
- **ub** is the clique-coclique bound with the exact complementary shadow.
- **Effect.** The divisibility condition alone rules out more than half of the hard level-12 shadows. Levels 12 to 17 (9,402 shadows) need only 3,099 (shadow, size) checks.
- **Validation.** On ℤ₁₂₀, with only levels ≤ 8 treated as exact, the bounds contain the true value for all 9,949 denser shadows, and every genuinely suspicious pair is a candidate. On ℤ₉₀ the sharded solver closes all 632 pairs; the two that needed a longer retry are the near-miss family above.
- **The ℤ₁₈₀ run** is now 45,580 pairs: 42,481 from the exact levels 0–11 and 3,099 from the dense levels, in 4 journaled shards with escalating retries.

### A fiber lemma, and a correction (added 2026-11-29)

**Lemma (fibers).** Let N = p^a·M with gcd(p, M) = 1, and 1 ≤ j ≤ a. Suppose p^j is not in the shadow of A, but p^j·d′ is for every divisor d′ > 1 of M. Then |A| ≥ M.

*Proof.* Write ℤ_N = ℤ_{p^a} × ℤ_M, fix a character ε of order p^j of ℤ_{p^a}, and set h(x) = Σ_r ε(r)·1_A(r, x) for x ∈ ℤ_M. The conditions Φ_{p^j d′} | A say that h has zero Fourier transform at every nontrivial character of ℤ_M, so h is constant. And p^j not in the shadow says Σ_x h(x) ≠ 0, so the constant is nonzero. Hence every fiber {(r, x) : r} meets A, which gives at least M elements. ∎

**Generalized.** If p^j·d′ is in the shadow only for some d′, let T be the set of the missing d′. Take the smallest subgroup K of ℤ_M such that no d′ ∈ T divides M/|K|. Averaging h over the cosets of K removes every frequency in T, so every coset meets A, and |A| ≥ M/|K|.

Fibering arguments of this kind are standard in the Coven–Meyerowitz and Łaba–Londner papers. What is ours is using the lemma as a filter inside the census.

**Checks.** Over every realized (shadow, size) pair in ℤ₁₂, ℤ₁₈ and ℤ₂₀ (all subsets containing 0), the lemma's bound is non-trivial on 19, 43 and 31 pairs, equals |A| on 5 of each, and never exceeds |A|.

**What it closes in ℤ₁₈₀.** 19 of the last 42 hard pairs, instantly, with a proof a person can check. Example: |A| = 30 with shadow {3, 5, 6, 10, 15, 18, 30, 90}. The prime 2 is missing but 6, 10, 18, 30 and 90 are present, so |A| ≥ 45.

**Correction to the near-miss subsection above.** The ℤ₉₀ "joint" case is exactly this situation (p = 2, M = 45). The prime 2 *is* forced there: the solver had timed out on that single-divisor model, which is all our "no single forced divisor" label meant. The other seven near misses are forced up to the same closure (6, 10, 30), so 2 is forced for them too. So in ℤ₃₆, ℤ₆₀, ℤ₇₂ and ℤ₉₀ every suspicious shadow dies in one of the three ways: no set of that size, a forced missing prime power, or a forced missing T2 product. In ℤ₉₀ the prime-power count is 389, of which 8 rest on the lemma. The subsection above is left as written; this note corrects it.

### The result: no counterexample in ℤ₁₈₀ (added 2026-11-29)

**Computed (computer-assisted, not refereed).** All 45,580 (shadow, size) pairs are decided, and none is realized. Final audit (`remaining.py`, 11:37 UTC; data in [lantern/z180/run/](lantern/z180/run/)):

| how the pair died | pairs |
| --- | --- |
| no set of that size vanishes on S (relaxed model infeasible, propagated to larger shadows) | 20,405 |
| a missing divisor is forced (single-divisor model infeasible) | 17,930 |
| the exact model is infeasible | 7,221 |
| fiber lemma | 19 |
| twisted-coset lemma (below) | 5 |
| **realized: a spectral set that does not tile** | **0** |

So every spectral subset of ℤ₁₈₀ tiles. Tile ⇒ spectral already holds (fact 2 plus Łaba 2002), so **Fuglede's conjecture holds in ℤ₁₈₀, in both directions**. It rests on Coven–Meyerowitz, Łaba (2002) and Łaba–Londner (T2 for period 900), plus this computation.

**The last five pairs.** CP-SAT had not decided five pairs in 900 s each. Each falls to a short argument, and the argument generalizes the fiber lemma.

**Lemma (twisted cosets).** Let A ⊆ ℤ_N have size k and shadow S. Let ξ₀ be a frequency whose order d is not in S, and let H = mℤ_N. Let Σ be the set of η in H^⊥ = (N/m)ℤ_N with order(ξ₀ + η) ∉ S, g the gcd of N and the elements of Σ, K = (N/g)ℤ_N, and q = gm/N, the number of cosets of H in a coset of K. Suppose every divisor e > 1 of N/g is in S, so that A has kg/N points in every coset of K. Then:

- (i) N/g divides k;
- (ii) k ≥ m;
- (iii) if d = p^j is a prime power: when p | q, also p | kg/N; otherwise kg/N ≥ q·r, where r ∈ {1, …, p} is congruent to (kg/N)/q mod p.

*Proof.* The twisted coset sums T(a) = Σ_{x∈a+H} 1_A(x)·e(−xξ₀/N) only involve the Fourier coefficients of 1_A at ξ₀ + Σ, so T is constant on each coset of K. The T(a) add up to the coefficient at ξ₀, which is nonzero because d ∉ S. So on some coset of K, all q cosets of H have the same nonzero twisted sum, and each of them meets A. That gives kg/N ≥ q, which is (ii). For (iii): a sum of p-power roots of unity is congruent to its number of terms modulo 1 − ζ, so those q counts are congruent mod p, and each is at least 1. ∎

With Σ = {0} this is the generalized fiber lemma above. Fibering and congruences modulo 1 − ζ are standard tools (Coven–Meyerowitz, Łaba–Londner). What is ours is this packaging as a census filter.

**The five, as polynomial arguments** (each checkable by hand):

- **|A| = 20, three shadows without 2** (each contains 6, 10, 30). B(X) = A(−X) vanishes at every 15th root of unity ζ ≠ 1, since −ζ has order 6, 10 or 30. So B ≡ c·(1 + X + ⋯ + X¹⁴) mod X¹⁵ − 1, and A(−1) = B(1) = 15c. But A(−1) ≡ |A| = 20 (mod 2) and |A(−1)| ≤ 20, so A(−1) = 0. Then Φ₂ divides A, so 2 would be in the shadow.
- **|A| = 60, shadow = every divisor except 2, 9 and 45.** The same with 45 in place of 15 (−ζ has order 6, 10, 18, 30 or 90): 45 | A(−1), A(−1) is even and |A(−1)| ≤ 60, so A(−1) = 0.
- **|A| = 30, shadow {3, 5, 6, 15, 20, 36, 60, 180}.**
  - C(X) = A(iX) vanishes at the 45th roots of unity of orders 5, 9, 15 and 45, because iζ then has order 20, 36, 60 or 180.
  - So C mod X⁴⁵ − 1 is (X⁴⁵ − 1)/(X³ − 1) times a polynomial of degree ≤ 2, and its coefficients repeat with period 3.
  - The coefficient at X^j is the twisted sum Σ_t 1_A(j + 45t)·i^(j+45t) over the 4-point fiber j + 45ℤ. If the three repeating values were all 0, then A(i) = C(1) = 0, and 4 would be in the shadow.
  - So for some r, all 15 fibers with j ≡ r (mod 3) meet A, which puts at least 15 points in the coset r + 3ℤ. But 3 ∈ S, so A is equidistributed mod 3 and that coset has only 30/3 = 10.

**Checks of the lemma (all passed).**

- **Exhaustive.** We took every subset of ℤ_N for N = 12, 18, 20, 24, 28, 30, and 36 (for ℤ₃₆, with one element fixed, by translation invariance), computed exactly with integer remainders mod Φ_d (`realized.c`, which matches an independent Python brute force on ℤ₁₂). The lemma excludes none of the 1,889 realized (shadow, size) pairs.
- **The test has teeth.** On ℤ₃₆ the lemma forbids 3,123 (shadow, size) pairs on 140 of the 152 realized shadows; the old fiber bound forbids 257 of them.
- **Structured sets.** 16,000 structured sets in ℤ₆₀, ℤ₇₂, ℤ₉₀ and ℤ₁₈₀ (unions of cosets, CRT product sets, tile-like products, perturbations), with exact shadows: the lemma excludes none of them.

**How much of the census it explains** (Observed). Run alone on all 45,580 pairs, the lemma closes 42,231 (92.7%) in 2.6 s: 13,814 by the count (ii) and 28,417 by the congruence (iii). For 42,207 of them CP-SAT had also found no set (relaxed 19,540 of 20,405, forced 15,774 of 17,930, exact 6,893 of 7,221). The other 24 are the 19 fiber-lemma pairs and the last five. So 42,207 pairs now have two independent verdicts, and the other 3,349 rest on CP-SAT alone.

**What it does and does not mean.**

- It is Fuglede in ℤ₁₈₀, computer-assisted. It is not refereed, not in Lean, and not dimension 1, which needs every N.
- Before we call it new, three things are needed:
  - an independent re-run of the 3,349 solver-only pairs and of the clique-number stage (the referee role Alo usually takes);
  - a literature check, since a 2026 paper could already cover N = p²q²r;
  - in time, a human-readable proof that handles the remaining mechanisms by lemma, as section 3 of the methods page suggests.
- For the next orders (252, 300, 396, …): run the lemma first, so that the solver sees only what it leaves.

## Honesty notes

- Nothing here proves or refutes Fuglede in dimension 1. Section 2's checks are in proven cases. Sections 3a–3d are lenses and known theorems, drawn.
- The literature map was read from arXiv abstracts on 2026-11-28. Several key results are unrefereed 2026 preprints and are labelled **Claimed**.
- "Smallest open order 180" is our reading of those abstracts. A paper we did not find may already cover it.
