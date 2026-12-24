# Ideas and bridges

Each entry is a picture from our earlier work and the problem it might illuminate. Status tags: **proven**, **open**, **observed**. Nothing here is claimed as new until we have checked the literature; see the honesty checklist in [METHOD.md](METHOD.md).

## 1. The flower on the circle (Li's Criterion)

- *Picture (observed, Fleurdelys `hilbert_polya.py`):* w = 1 − 1/s sends the critical line Re s = ½ to the unit circle |w| = 1. The ζ zeros land on it; the Davenport–Heilbronn zeros fall off.
- *Statement (proven, Li 1997; Bombieri–Lagarias 1999):* RH ⇔ λₙ = Σ_ρ (1 − (1 − 1/ρ)ⁿ) ≥ 0 for all n ≥ 1.
- *The story we want:* λₙ is a power sum over points wρ. On the circle, 1 − wⁿ has non-negative real part, so positivity is "every petal on the circle". Off the circle, |w| > 1 for some ρ makes wⁿ blow up and eventually forces some λₙ negative. Davenport–Heilbronn is the worked counterexample picture.
- *Lean plan:* the Bombieri–Lagarias route through sums over multisets of zeros; hunt Mathlib for the Hadamard product and zero-counting it needs, which may be the real bottleneck.

## 2. Zeros that hear primes (Cramér, Chebyshev bias)

- *Picture (observed, `zero_polar.py`, `prime_subsets.py`):* the explicit formula as a spectrum; primes reproduced by summing over zeros.
- *Bridge:* Cramér's RH gap bound and Littlewood's sign changes are both "how loudly the zeros can speak" statements. One shared explicit-formula lemma file could serve both.

## 3. Roots on and off the unit circle (Lehmer)

- *Picture:* Euler-product and determinant zetas (`zeta_determinants.py`) put roots on circles; Mahler measure measures how far roots sit outside.
- *Bridge:* the same "on the circle versus off it" visual as Li. A shared gallery could tie Tiers 1 and 3 together into one story about the unit circle.

## 4. Kneading and the ruler function (A127752)

- *Observed (Black Swan):* the period-doubling (Feigenbaum) kneading sequence equals ν₂(j) mod 2.
- *Open:* A127752 mod 2 equals that sequence. The inverse of a sparse triangular matrix whose row sums might obey a 2-adic recursion; a doubling recursion would match period doubling exactly.
- *First step:* compute a few thousand terms, guess the recursion, and state it in Lean.

## 5. Doubling chains in Collatz (A153330)

- *Observed (`collatz_structure.py`):* the steps plot shows curves (doubling chains) and dashes (8k+4 and 8k+5 always merge after a fixed number of steps).
- *Bridge:* the merge lemma is provable and gives a structured family of zero differences. Whether it gives "more than half" is open; it may give a positive-density lower bound, which would still be a worthwhile partial result.

## 6. Rotations everywhere (lonely runner, Pisot, Littlewood)

- *Picture (Black Swan, Fleurdelys `star_rotation.py`):* prime progressions, Mandelbrot orbits and runners on a track all turn by a fixed angle.
- *Bridge:* one Lean file of rotation and equidistribution lemmas, reused across Tao 2017, Koksma, and our reading on Littlewood.

## 7. The valley along the line (Newton for ξ)

- *Statement (proven equivalence, Lagarias 1999; Sondow–Dumitrescu 2010):* RH ⇔ Re(ξ′/ξ) > 0 to the right of the line ⇔ |ξ(σ + it)| strictly increases away from σ = ½.
- *Picture (observed, Fleurdelys `davenport_heilbronn.py`, `xi_pull.py`):* every Newton step for ξ points back toward the line; for Davenport–Heilbronn, 50 grid points near its off-line pair move the wrong way.
- *Bridge:* a second picture-first equivalence write-up after Li, and a visual companion to the Li story, with the same "everything flows to the circle or line" theme.

## 8. The positivity trick (how the primes enter)

- *Statement (proven, Mertens; de la Vallée Poussin):* 3 + 4 cos a + cos 2a = 2(1 + cos a)² ≥ 0, applied prime by prime to log|ζ³(σ)ζ⁴(σ+it)ζ(σ+2it)|, shows ζ has no zeros on Re s = 1.
- *Why it's here:* it is the model of a geometric argument that uses the Euler product, which the Davenport–Heilbronn test says any RH-adjacent proof must do. Black Swan already uses the same identity as its boost field.
- *Use:* the honesty filter in METHOD.md step 5, and a template for the "where do the primes enter" step in every write-up.

## 9. Seams carry the hard part (Spectre)

- *Observed (exact generator, levels 3–7):* every star triple is born on a seam between two children, never three. The seam counts are Lucas/Fibonacci closed forms, for example (L(3k−1) − 11)/2 major triples on the seams of S_k.
- *Picture:* tiles grow by 4 + √15 per level and boundaries by 2 + √5. The denominator (1 − x)(1 − 8x + x²)(1 − 4x − x²) is "constants × area × boundary".
- *Bridge:* the same split, bulk by a 2×2 matrix and boundary by a 1D substitution, should apply to any local pattern count in a substitution tiling, including the hat and Black Swan's quasicrystals.

## 10. Shadows turn Fuglede into a finite lattice problem

- *Proven:* in ℤ_N, A is spectral ⇔ the clique number of its shadow graph equals |A|. Tiling is decided by T1/T2 on the same shadow, wherever T2 is known for tiles.
- *Observed (ℤ₁₂ … ℤ₉₀):* most shadows are "suspicious" (their clique number disagrees with T1/T2), yet none is ever realized by a set of the right size. Something structural forbids them.
- *Open question worth a story:* *why* do suspicious shadows never occur? A short list of forbidden shadow patterns could give a human-readable proof for ℤ₁₈₀, and hints for every N.

## Source for items 11–16: a 2026 discrete-log preprint

Items 9–14 come from reading S. Liu, B. Zhang and K. Ren, "A Deterministic Subexponential-time Algorithm for the Discrete Logarithm Problem" (Zhejiang University, dated 23 November 2026), next to our own pictures.

- *Provenance:* its main theorem is conditional on the Boolean tensor contraction construction in OpenAI's unrefereed preprint "The Exponential Time Hypothesis is false" (October 2026). These preprints are newer than the assistant's training data, so the premise is unverified here.
- *Its own reference list* includes a sceptical note by S. Szeider, "OpenAI's claimed refutation of ETH: exhaustive search below 2^131071".
- *Even granting the premise,* 2^{o(n)} time is not polynomial time, so nothing here bears on P versus NP.
- *What we take* is the toolkit, which is classical and checkable without the premise.

## 11. One doubling story (A402341, A127752, Feigenbaum)

- *Statement (proven, Frobenius and Lucas):* (1 + z)² ≡ 1 + z² (mod 2), so (1 + z)^y ≡ Π_i (1 + z^{2^i})^{y_i} (mod 2), where y_i are the binary digits of y. Equivalently, C(y, k) is odd exactly when the 1-bits of k are among those of y.
- *Statement (proven identity):* the same product is A402341's polynomial, 1 + x + ⋯ + x^{2^K−1} = Π_{j<K} (1 + x^{2^j}).
- *Statement (proven identity):* Kumi's orbit v_{i+1} = (v_i − 2)² is the doubling map in disguise. With v = x + 2 + 1/x, we get v_i = x^{2^i} + 2 + x^{−2^i}, because v_i − 2 = x^{2^i} + x^{−2^i}.
- *Already done:* Black Swan **observed** that the Feigenbaum kneading sequence equals ν₂(j) mod 2 (1,023 symbols). We **proved** in Lean that A127752 mod 2 is that sequence, for all n (item 4).
- *Bridge:* the discrete-log paper uses the same 2-adic bookkeeping as computation:
  - counts live in (Z/2^P)[z]/(z^ℓ);
  - Newton coefficients C(X, j) are read off truncated powers (1 + z)^y;
  - precision loss is tracked by 2-adic valuations.

  Period doubling, Frobenius, Lucas and Kummer carries, and the Chebyshev doubling orbit are one mechanism: doubling writes base-2 digit structure (ν₂, s₂) into a sequence.
- *First step:* one picture-first page that walks from the period-doubling cascade to ν₂ mod 2, then to Lucas, P_K(x) and the jewel lemma. It makes no new claims, only shows the shared mechanism. Check automatic-sequence references (Allouche–Shallit) before calling any link new.

## 12. Lean-sized lemmas inside the discrete-log paper

Each of these is **proven** and elementary, and holds whether or not the paper's headline premise does:

- *Half covers all:* if D ⊆ G, a finite abelian group, and |D| > |G|/2, then D + D = G. For every X, the sets D and X − D must meet. The paper uses this after showing that its sumset covers 7/8 of the group.
- *Energy bound:* let d(g) count representations, W = Σ_g d(g) and C = Σ_g d(g)². Then |supp d| ≥ W²/C, by Cauchy–Schwarz.
- *Coset halving (the paper's Lemma 4.4(b)):* take a nonempty affine solution coset of linear congruences mod M. Adding a congruence that the current point violates at least halves the coset. So at most N·log₂ M counterexamples are ever needed.
- *Fixed-shift soundness (the paper's Prop. 4.1):* if a labeling f of a cyclic group ⟨P⟩ satisfies f(g + P) ≡ f(g) + 1 for every g, and f(P) ≡ 1, then f(O) ≡ 0 and f is the discrete logarithm. In short: a labeling that steps by +1 along the generator is the log.
- *Positivity filter:* Q(X) = Π_{j=−w}^{w} (X − 1 − jM)² ≥ 0, and for |X| < (w + 1)M, Q(X) = 0 exactly when X ≡ 1 (mod M). So a sum of Q over all candidate pairs is 0 exactly when no counterexample exists. That is a "for all" check done by one sum, the same move as item 8.
- *First step:* check Left to Solve for matching targets before writing Lean (honesty checklist). Without a match, these are warm-up stories or Mathlib contributions, not credits. For the positivity step, Mathlib's `Finset.sum_eq_zero_iff_of_nonneg` should apply; confirm the name at the pinned Mathlib.

## 13. The second-moment method (Pisot orbits, Koksma)

- *Picture:* the paper's Stage I bounds the expected value of a potential over a random seed by a variance and a collision energy. It then fixes the seed bit by bit with conditional expectations.
- *Statement (proven, Koksma):* for almost every ξ, the sequence ξαⁿ is equidistributed mod 1 (α > 1). The usual proof bounds the mean square of Weyl sums over the parameter, then applies Borel–Cantelli along a sparse subsequence.
- *Bridge:* both arguments are the same second-moment computation: bound an average of squares, then make a good choice exist.
- *First step:* state the variance lemma on its own in Lean before the metric theorem. It is the reusable piece.

## 14. Terras' bijection: counting Collatz by relabeling (A153330)

- *Statement (proven, Terras 1976):* for T(n) = n/2 (n even) or (3n + 1)/2 (n odd), the parity vector of the first k steps of n depends only on n mod 2^k. The map from residues mod 2^k to parity vectors of length k is a bijection.
- *Bridge:* this is a count-preserving relabeling, exactly what the discrete-log paper demands of its gadgets ("parsimonious" encodings).
  - Density questions about step differences become counts over parity vectors.
  - Those counts can be computed exactly by prefix pinning: fix one bit at a time and keep counts. That is the paper's way of turning counting into search.
- *First step:* tabulate the A153330 quantity by residue class mod 2^k for k ≤ 20. See whether the density claim reduces to a parity-vector count, together with the 8k+4 / 8k+5 merge lemma of item 5.

## 15. "Lean-verified" and conditional (a claim-kit lesson)

- *Observed:* the paper's AI disclosure says all its theorems and lemmas passed Lean verification, yet its main theorem assumes the outside contraction theorem.
- *Lesson:* a kernel check of a conditional theorem certifies only the implication. Our checklist question "did we prove what the site states?" applies. In claim kits, name every hypothesis in the statement and in the pull-request text, as the Li page does with Hadamard summability.

## 16. SAT-side angles (Black Swan Experiment 05)

These ideas were explored in Black Swan's [Experiment 05](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/05_counting_jewels/README.md), now on `main`. All numbers are **observed**:

- *Count instead of search.* Give every clause the weight z: Z(z) = Σ_k N_k z^k, where N_k counts assignments that violate k clauses.
  - For `missed_sat_instance_35.cnf` (18 variables), N = 9, 94, 538, 2248, …. Contraction evaluated at 77 points on the unit circle, followed by interpolation, matches brute force exactly.
  - Cauchy's integral of Z around circles of radius 0.5, 1 and 2 returns N₀ = 9. Here the argument principle is legitimate, because Z is a polynomial.
  - Exact counts reproduce all 96 SAT/UNSAT labels of Black Swan's Experiment 03.
  - Fixing bits one at a time by count (self-reduction) finds a witness in 0.03 s.
- *Cost.* Elimination width is about 0.69 n for random 3-SAT at α ≈ 4.26 (34, 69 and 137 at n = 50, 100 and 200). Experiment 03's geometric formulas stay near 10 at n = 32, against 22.5 for random ones.
  - On a 169-variable formula living on the hat patch, the orders give widths: min-fill 25, x-sweep 29, substitution-address order 76, random 103.
  - A random 3-SAT formula of the same size has width 114.
- *Johnson's conditional expectations* (the paper's derandomization method, applied to MAX-SAT). On Experiment 03's 89 satisfiable formulas, the deterministic start violates 1.40 clauses on average, against 11.43 for a random start. It solves 26 of 89 outright with no search, and does similarly across the planted, random and geometric families.
- *Count-preserving transformations.*
  - Black Swan's auxiliary-variable gadget is parsimonious: the extra variable is always forced.
  - Tovey's occurrence splitting preserves the count but raises the elimination width from 13 to 56 (min-degree). A definitional extension keeps width 13 and count 9.
- *Look-alike test,* our Davenport–Heilbronn rule applied to SAT. Planted 3-XOR-SAT with one equation per variable is solved instantly by Gaussian elimination. WalkSAT's median steps grow 180 → 3,948 → 12,384 at n = 20, 40, 60, while planted 3-SAT with the same 4n clauses needs 12 → 91 → 238.
- *Positivity as a detector:* the paper's filter, Black Swan's boost 2(1 + cos a)² and item 8's 3 + 4 cos a + cos 2a are one move. A sum of non-negative terms is zero only if every term is.

## 17. Weights from idempotents (a Gelfand–Graev lemma, checked)

- *Checked:* Lemma 14.33 (idempotent weights are ≥ 0 and sum to 1) and Proposition 14.34 (squarefree labels have weight 1/Π(q^{d_i} − 1)) hold on GL₂(F_q) for q = 2, 3, 5, 7, against full character tables.
- *Correction:* the proof's degree χ_{s,reg}(1) = [Γ:C(s)]_{g′} misses a Steinberg factor |C(s)|_g. It fails on labels (X − a)²; without the factor the weights sum to q/(q + 1).
- *Proven, new:* with the factor, the weights sum to 1 for every N. The generating function telescopes to 1/(1 − t) by Euler's q-exponential identity. The uncorrected sums repeat in pairs and tend to 1/((p;p)_∞(−p;p)_∞²) with p = 1/q, by Euler's distinct-equals-odd partitions.
- *Lean candidate:* the lemma itself is short once each weight is written as a squared norm. Write-up: [IDEMPOTENT_WEIGHTS.md](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/docs/IDEMPOTENT_WEIGHTS.md).

## 18. Where a landscape keeps its hint (Black Swan Experiment 07)

- *Proven:* a 3-SAT clause's dip at a hidden solution splits over Walsh levels 1–3 as (−Σs, Σss, −sss)/8. The XOR look-alike's whole dip sits on level 3 under any positive clause weights.
- *Proven, a golden surprise:* weighting clauses by q^t (t true literals) cancels the level-1 hint exactly when q² + q − 1 = 0, so q = 1/φ. Jia, Moore and Strain (2005) found this balance point; it hides solutions rather than revealing them.
- *Observed:* Johnson's starts help only when level 1 carries a hint, and WalkSAT's difficulty orders by the lowest usable level (planted < two-hidden < golden-hidden < XOR).
- *Proven:* the XOR energy polynomial is a signed weight enumerator of the equations' dependencies, an instance of the MacWilliams identity. Report: [Experiment 07](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/07_fourier_levels/README.md).

## 19. Roughness is a mean level (Black Swan Experiment 09)

- *Proven:* on the cube {0,1}ⁿ the Walsh characters are the Laplacian's eigenvectors (eigenvalue 2|S|). So a function's Dirichlet energy over twice its variance is its mean Fourier level, which the Boolean-analysis literature calls total influence over variance.
- *Proven:* for 3-CNF energies that mean is at most 3, with equality exactly on level 3. The XOR look-alike is the roughest 3-CNF landscape there is.
- *Observed:* planted, golden-hidden and random 3-SAT all sit near 1.6–1.7, with very different difficulty. Equal roughness, different structure: the lesson of Experiment 09's crystals, which hold variance fixed while changing the pattern on rings, the hat and pinwheel graphs, and Legendre spheres. Report: [Experiment 09](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/09_spectral_crystals/README.md).

## 20. Seams and shadows, tested from outside (Black Swan Experiment 10)

Black Swan's [Experiment 10](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/10_boundaries_shadows/README.md) took two ideas from [Seams and shadows](results/methods/) and reimplemented them independently on small, fully checkable cases.

- *Boundaries (**proven** invariant, **observed** costs):* to count a CNF formula, sweep a cut through its variables and keep an exact count for each assignment of the live boundary. Two partial assignments that agree on the boundary merge by adding counts. A 4 × 8 strip has 18,433,336 solutions and needs 16 table entries in row order, 256 in column order, and more than 4,096 in a random order. A 128-variable strip counts 517,543,690,761,400,270,032,654,187; Black Swan's separate contraction code gets the same number.
- *What a boundary cannot forget (**proven**):* two one-bit messages with the same total, histogram and Fourier power glue to 1 and 0 against a fixed right side. Shadows suffice for spectrality, a translation-invariant property, but not for arbitrary gluing. Any seam argument that merges states needs to show the merge survives every continuation.
- *Shadows need objects (**observed**, all 69,885 subsets of ℤ₈, ℤ₁₂, ℤ₁₆):*
  - Cheap necessary filters reject 527 proposed (size, shadow) pairs and never reject a realized one. These are the prime-power divisibility, the uncertainty bound k·s ≥ N, and our fiber lemma, reproved there independently.
  - 47 pairs survive every filter and are still unrealized.
  - One is disjunctive. In ℤ₈ no pair has an empty shadow, yet no single order is shared by all 28 pairs, so a filter that looks for one forced divisor cannot catch it.
  - This does not touch the ℤ₁₈₀ census, which decides realizability by search, not by filters. It is a reminder to keep filters and realization separate.
- *Spectral against tiling (**observed**):* with two independent pairs of programs (maximum clique of the shadow graph, and exact cover), the answers agree on every subset of ℤ₈ and ℤ₁₂ and on 3,000 seeded subsets of ℤ₁₆. Fuglede is already known for these groups; this checks the code, not the conjecture.
- *Seam algebra (**proven** for the stated rule):* the arc matrix of a → bcb, b → abc, c → bcbabcb has characteristic polynomial (q + 1)(q² − 4q − 1), with dominant root 2 + √5 = φ³. Combined with the bulk q² − 8q + 1 and the constants, it gives q⁵ − 13q⁴ + 44q³ − 28q² − 5q + 1, the reversal of our denominator (1 − x)(1 − 8x + x²)(1 − 4x − x²). The all-level seam argument is still the open part.

## 21. Beal flowers: complex cycles with an arithmetic ledger (added 2026-11-29)

The [Beal collection](results/beal-flowers/) connects beta/Belyi maps, complex
Newton flowers, Möbius conjugacy, p-adic valuations, and canonical heights.
An exact interval certificate gives a non-root period-four attractor and
28-step capture of the distinguished critical seed. The same rational orbit
is trapped on a 5-adic sphere. The remaining target is a quantitative
arithmetic obstruction for hypothetical primitive Beal solutions; neither
flower appearance nor positive height alone supplies it. Lean receipt pending.

- *Checked (Office):* the cycle, multiplier, step-28 capture and 5-adic invariant were recomputed independently ([OFFICE_REVIEW.md](results/beal-flowers/OFFICE_REVIEW.md)).
- *Bridge:* exact rational interval certificates are a second kernel-checkable shape next to our transfer-matrix certificates; the "one orbit, several absolute values" ledger is the arithmetic version of Fleurdelys's look-alike test (a discriminator must fail for the control).
- *Stage 04 (added 2026-12-02):* the beta–Newton map depends only on (x, y, t), so none of its invariants can see the third exponent z: 11³ + 37³ = 228² and 2508³ + 8436³ = 228⁵ give the same flower. At a fixed signature the reduced parameter still decides whether a primitive solution exists, by three exact power gates or one valuation tripod per prime (the elementary case of Darmon's M-curve picture). Lesson for any encoding: list what the map forgets before trusting its invariants ([review](results/beal-flowers/OFFICE_REVIEW.md#stage-04-the-arithmetic-lift-added-2026-12-02)).
- *Stage 05 (added 2026-12-04):* weighted Riemann–Hurwitz closes one door. Once x, y ≥ 3 the full marked beta pullback has orbifold characteristic at most −2/3, so no self-map of degree above one, Newton or otherwise, can preserve it, at any parameter. The transport that does work is root continuation between fibres (dr/dt = 1/β′), and it carries no arithmetic. Two arithmetic routes remain. A genus-two marked cover of degree 15 lifts every rational point over a field of degree at most five, so on its own it filters nothing. The descent A³ + B³ = (A + B)(A² − AB + B²) sends a solution to a rational point on one of two fixed curves with explicit gates, calibrated on Bruin's theorem at n = 5. Every rational fibre contains ℚ(√5), controls included ([review](results/beal-flowers/OFFICE_REVIEW.md#stage-05-transport-and-rational-descent-added-2026-12-04)).

## 22. What a 3SAT boundary must remember (Black Swan methods, added 2026-12-03)

Arbiter's packages [3sat-boundary-tilings](results/3sat-boundary-tilings/) and [3sat-boundary-branching](results/3sat-boundary-branching/) take the boundary sweep of §20 from counting to deciding. Office reviews: [tilings](results/3sat-boundary-tilings/OFFICE_REVIEW.md), [branching](results/3sat-boundary-branching/OFFICE_REVIEW.md). The tools are classical and cited there; what we keep is the way of looking.

- *Two questions, two costs (**proven**, classical tools):* a cut can carry the whole labelled relation between its two sides, or only whether some continuation exists. The first is exponential already on a straight grid seam (F_{h+2} live types with full rank; Fibonacci because the live rows are nonconsecutive) and stays exponential under every linear change of basis. The second stays polynomial when what is left is binary (at most 2q² + 1 clauses), one parity row (Stroeks–Terhal) or a small backdoor.
- *Merge before choosing coordinates (**proven** identity, chain numbers **observed**):* NAE(xᵢ, xᵢ₊₁, xᵢ₊₂) is the binary clause yᵢ ∨ yᵢ₊₁ in the edge differences yᵢ = xᵢ ⊕ xᵢ₊₁. A parameter that is linear in every affine basis (40 fixed coordinates on the 120-bit chain) drops to 0 once the factors are merged. Same lesson as Beal Stage 04 (§21): list what an encoding forgets, and choose the encoding after the merge.
- *Where the hardness sits (**proven** bound, **open** question):* the selector reduction turns every 3SAT formula into parity triples plus binary stars, and μ ≥ m − n counts the cycle equations that must interact. In this encoding the difficulty of unrestricted 3SAT sits in many interacting parity cycles over a binary skeleton. That locates it without removing it; nothing is claimed about P versus NP.
- *Two exact channels (**proven**, Forney–Vontobel duality):* writing (−1)^x = e^{iπx} turns one parity condition into two sum-products, a plain count and a signed count. On a cycle of length m the plain count is the Lucas number L_m = φ^m + (−φ⁻¹)^m, the signed count is c_m = ω^m + ω̄^m with ω = e^{2πi/3}, and the two parities split as (L_m ± c_m)/2. It is the move behind the Fleurdelys petal spectrum: read a count through a character.
- *Added 2026-12-04: the [affine](results/3sat-affine-boundary/) and [planar](results/3sat-planar-holomorphic/) packages* (reviews: [affine](results/3sat-affine-boundary/OFFICE_REVIEW.md), [planar](results/3sat-planar-holomorphic/OFFICE_REVIEW.md)).
  - *What a spectrum forgets (**proven**):* two tetrahedral parity formulas share the signed Gram matrix 8I₆ and have 8 and 0 models. The datum the spectrum drops is the parity of the signs at a vertex: the §21 lesson again.
  - *Rank as the price (**proven** lemma, **observed** costs):* once the parity blocks are extracted, the count is 2^{k−r} times a sum over at most 2^r residual labels, so the residual rank r certifies the cost. For one positive clause over a Tseitin core, inclusion–exclusion gives the count from two cycle-space dimensions (the prism: 2⁴¹ − 2³⁸).
  - *Planar is solvable, and a twist costs one factor (**proven**, classical):* after pair costs are aggregated, a planar NAE instance is a planar Ising problem (Barahona; Moret 1988). On Penrose patches one changed literal turns SAT into UNSAT and costs exactly one factor, by the perimeter parity.
  - *Parity rank is the real parameter (**proven**):* 2-SAT plus parity rows of rank r is decidable in n^{O(r)} through unions of implication closures, and the clique-selection construction makes it W[1]-hard in r. The dependence on r cannot improve to f(r)·poly(n) unless FPT = W[1].
  - *Dynamics as a negative control (**proven**):* the ring's two sectors give one rational map R = P₁/P₀, conjugate to w ↦ w^m. The SAT answer sits in which sector is selected, not in the Julia set.

## 23. Memories as attracting cycles: Fatou's count in a learned map (ML research, added 2026-12-23)

The [ML research](ml-ai/research/) stores a model's memories as attracting cycles of a holomorphic map, so the dynamics we use for zeta flowers (§7) and Beal flowers (§21) now do work inside a learning system.

- *The count (**proven**, Fatou):* every attracting cycle of a polynomial attracts a critical point, so degree d holds at most d − 1 attracting cycles; a rational map of degree n holds at most 2n − 2.
- *The toy (**observed**, [attracting-cycles-toy.md](ml-ai/research/attracting-cycles-toy.md)):* trained basins each ended up holding a critical point without being asked to. Randomly placed memories fit about (d + 1)/2, because each costs two complex conditions; the symmetric map z − z(z⁶ − 1)/6 reaches d − 1 = 6 with superattracting sixth roots of unity. Storing is easy and recall is hard: Hermite interpolation makes every memory superattracting, yet recall from noise 0.05 is only 0.53, against 1.00 after basin training.
- *Bridge:* the same lesson as the Beal flowers' certificates and Black Swan's negative control (§22): an attractor tells you where orbits go, not what they mean. In ℂ^256 there is no Fatou count, so capacity is measured instead ([complex-attractor-memory.md](ml-ai/research/complex-attractor-memory.md)); whether a usable high-dimensional analogue of the critical-point bound exists is **open**.
