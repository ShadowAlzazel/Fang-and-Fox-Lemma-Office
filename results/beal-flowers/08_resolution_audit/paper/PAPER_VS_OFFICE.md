# Stage 08: the OpenAI Beal paper against the Office's Stages 05–06

Source: OpenAI, "Beal's conjecture and primes of order three" (Dec 14, 2026), `build/main.tex` and its `verification/` folder. Office: `results/beal-flowers/05_transport_pullback`, `06_prime_orders`. Checks: `recheck_family.py` → `recheck_family.out` (standard library, exact integers and Fractions).

Tags: **[proven]** checked here by exact computation; **[observed]** read in the files, or a computation that is not a proof; **[claim]** asserted by the paper or the Office and not re-proven here.

## 1. The paper's proof in steps

1. **Definitions (§1.1).** A *primitive sum* is T1+T2+T3=0 with pairwise coprime nonzero integers. A nonzero integer is *r-full* if every prime dividing it has order ≥ r. M = max|Ti|, H = log M, and P(T) = ∏ p over primes p ≥ 5 with v_p(T) = 3 exactly ("primes of order three"). A Beal counterexample gives a primitive sum of 3-full terms. [observed]
2. **Theorem 1.2 exactly as stated.** "In every primitive sum of 3-full integers, M < 2^65 P(TiTj)^{37500/5027} (i≠j), M < 2^42 P(T1T2T3)^{17550000/4362877}. If in at least two of these terms every prime divisor other than 3 occurs to order at least four, then M < 2^57." Theorem 1.3: every primitive sum of 4-full Eisenstein integers has H < 37.54, M < 2^55. [observed]
3. **How the height bound kills a counterexample (§2.1, §2.4).** If at most one of i, j, k is 3, two terms are 4-full, so M < 2^57 (third clause of Thm 1.2). **Lemma 2.1** enumerates every such sum below 2^57: |S| = 23,299 powers b^e with e ≥ 4, |T| = 546,773 with cubes added, 271,433,350 pairs; 167 sum hits and 258 difference hits, **0 primitive**. [claim; code in `verification/direct`, not run]
4. **Two or three cubes (§2.2–2.4).** Rewrite as x³+y³=z^k. **Lemma 2.2** factors over ℤ[ζ]: S=x+y, β=ζx+ζ²y, Q=x²−xy+y², j=[3|S]. Then v3(Q)=j, Q/3^j is coprime to 6S, every prime ℓ | Q/3^j has ℓ ≡ 1 mod 3 (so ℓ ≥ 7), and S/ρ^j, β/ρ^j, β̄/ρ^j is a primitive Eisenstein sum. For k ≥ 4 it is 4-full, so Thm 1.3 gives 7^k ≤ Q/3^j < e^75.08 and **k ≤ 38**. Then β/ρ^j = εα^k (eq. 2.1).
   - k=3: **Lemma 2.3**, the Euler/Gauss descent (α=u+vζ gives u, v, u−v all cubes with a smaller product).
   - Prime k=p ≥ 7: **Lemma 2.4**. Take the trace of ρ^jα^p, so S = T·B with gcd(T,B)=1 and |T| < 804. That leaves (p≥11, j=0, |T|=1), (7,0,1 or 128), (7,1,729). Congruences mod 3p, 8, 9 and 13 exclude all of them.
   - Reduced exponent d=4 (k a power of two) or d=5: Bruin's theorems. The paper also notes k ≤ 38 is inside Chen–Siksek's range. [claim]
5. **Height machinery (§3–6).** Covers D (degree 6) and X (degree 12) of ℙ¹ turn divisibility into closeness to the targets U⁶=1. The companion spectral height inequality bounds local gains by the mean height. Tests read one or two *layers* (eq. 4.9). §5 gives rates per prime order, and §6 handles the primes 2 and 3. [claim]
6. **What Section 7 computes.** Lemma 7.1 combines the D and X inequalities, Lemma 7.2 bounds the archimedean terms, then the pair bound and the product bound follow. **Corollary 7.3**: at least two terms carry a prime p ≥ 5 of order exactly three, so there is no primitive sum of three 4-full integers. The searches: Case I N=2^57, |S_x|=|S_y|=176,552, |T|=2,332,938, 15,585,392,628 pairs; Case II N=2^65, 110,224×188,136, |T|=4,436,106, 20,737,102,464 pairs; all hits imprimitive. **Proposition 7.4**: infinitely many primitive m³=n³+9h³ with v919(m)=v271(n)=v73(h)=v2(h)=v3(h)=1. [claim]
7. **Section 2 conclusion.** Two cubes are moved to one side and k is reduced to an odd prime divisor d or d=4. Then Lemma 2.3, Lemma 2.4 or Bruin finishes. FLT follows the same way. [claim]

From the §7 decimals (G3, G4, g0, g1, rate differences) I get α=1933/4680, 3/β=37500/5027 and 3/γ=17550000/4362877 exactly. [proven: arithmetic only, not the decimals themselves]

## 2. Number check table

| Stage 06 quote | In the paper / supplement | Verdict |
|---|---|---|
| Thm 1.2: 2^65, 37500/5027 (pair) | Thm 1.2, identical | **matches** [observed; exponent re-derived, proven] |
| Thm 1.2: 2^42, 17550000/4362877 (total) | Thm 1.2, identical | **matches** [same] |
| P3(Ti)P3(Tj) vs paper's P(TiTj) | equal by coprimality | matches. Stage 06 omits the M<2^57 clause [observed] |
| "Proposition 7.4", Q=(73,595) on Y²=X³−34992 | Prop. 7.4 (number confirmed in PDF), E9: Y²=X³−34 992, Q=(73,595) | **matches**. Q is on the curve [proven] |
| x=(Y+324)/(6X), y=(Y−324)/(6X) | identical; x³−y³=9, X=108/(x−y), Y=324(x+y)/(x−y) | **matches** [proven at Q…16Q] |
| Q ↦ 919/438, 271/438 | stated in the proof of Prop. 7.4 | **matches** [proven] |
| v2(X(2^jQ)) = −2j | in the proof of Prop. 7.4 (infinite order) | **matches** [proven j=0..3] |
| Two-cube search 4≤k≤40, N(α)^k<2^112 | **not in main.tex.** It is in `verification/finite/README.md` §2, an *independent check*. The paper's own bound is \|β/ρ^j\|<2^55, k≤38; the supplement relaxes it to 2^56, i.e. N(α)^k<2^112 | differs in attribution: "the paper's finite reduction" is the supplement's. The proof itself uses Lemma 2.4 and Bruin, not this search [observed] |
| Root count 82,990,853 | supplement: "82,990,853 root choices"; log rows sum to 82,990,853 for j=0 (and again for j=1) | **matches** the supplement [proven by summing the log] |
| 74 hits, 0 primitive (Office filter) | supplement: 62,689 exact matches; 22,493 with xy≠0, all at (k,j)=(4,1), all imprimitive | **differs in count only**. The Office filters primitive roots first. Both find zero primitive solutions [observed] |
| 10^10 census: 8,348 3-full numbers, one primitive sum | **not in paper** (the paper cites Browkin–Brzeziński Remark 6 for the example) | Recomputed: 8,348 including 1, and exactly one sum [proven] |
| 271³+9·438³=919³, middle term 2³3⁵73³ | §1.1: 919³−271³=9·438³=2³3⁵73³ | **matches** [proven] |
| Clipped order d=m−1 (p∤m), m (p\|m); I₂=min(λ,d,2c−λ) | d_v in the companion "Absolute spectral height", §"What the two layers detect"; I₂ is Beal paper eq. (4.9) | **matches** [observed] |
| "Andrew Sutherland's independent kernel checks" | no mention in main.tex, README or lean/docs/385.md | **not in paper or repo** (external link, unverified) [observed] |

No numerical mismatch was found. The one inaccuracy is attribution: the 2^112, 4≤k≤40 search belongs to the verification supplement, not to the paper's proof.

## 3. The elliptic family against Theorem 1.2

**Does the paper discuss it?** Yes. Prop. 7.4 uses the same curve, map and Q (Walsh's curve at p=3). By compactness it picks points close to Q in E(ℝ)×∏_{p∈{2,3,73,271,919}}E(ℚ_p), so all five orders are preserved, including **v2(h)=1**. It concludes only that P(Ti)P(Tj)→∞ and that 9h³ is never a perfect power. It also names the Nitaj, Cohn and Walsh families. It checks no multiples of Q against Thm 1.2. [observed]

**Stage 06's sequence is not the paper's family.** Doubling sends Q 2-adically toward the identity: v2(h)=j+1 (1,2,3,4,5 for Q…16Q). It also swaps 919 and 271 between m and n at each doubling. So 2^jQ for j≥1 violates v2(h)=1 and is outside Prop. 7.4's conditions. It is a different, explicit sequence of points on the same curve. [proven for Q, 2Q, 4Q; v2(h) through 16Q]

**Is the inequality used exactly as stated?** Yes. `prime_order_results.json` uses M = max term, P counting only p ≥ 5 at exact order 3 (2³ at Q and 3⁵ are excluded), strict inequalities, and the scanned primes as a lower bound for P. That direction is valid, since unseen primes only raise P. [proven by recomputation]

**Recomputation from scratch** (point doubling with Fractions, the map, h = lcm of the denominators, a primitivity check, deterministic trial division):

| Point | m, n, h | Order-3 primes ≥5 (m³ / n³ / 9h³) | M bits | Pair margins (log2) | Total margin |
|---|---|---|---|---|---|
| Q | 919, 271, 438 | 919 / 271 / 73 | 30 | 169.19, 155.08, 141.93 | 109.48 |
| 2Q | 415280564497, −676702467503, 348671682660 | 53,107,271,270217 / 919,2267,324811 / 5,7,17,73,307,2179 | 119 | 527.88, 494.00, 499.25 | 376.96 |
| 4Q | 48-digit bases | 919,2267,3889,324811 / 53,107,271,270217 / 5,7,11,17,37,73,83,307,349,2179,11087 (scan ≤10^6) | 474 | 261.79, 508.64, 414.42 | 218.43 |

- At Q and 2Q the factorizations are complete and deterministic. Every pair inequality was checked as an **exact integer comparison** M^5027 < 2^(65·5027)·R^37500. The total inequality was checked with certified log intervals from bit lengths of 4096th powers. All hold. [proven]
- At 4Q the pair comparisons are exact integers. They use only primes ≤10^6 found by trial division, which is a valid lower bound for P. All four inequalities hold. [proven] Pollard–Brent plus Miller–Rabin finds further order-3 primes, e.g. 1053004213 and 10066971028897. [observed, probabilistic]
- Every Office margin sits slightly below mine (e.g. Q (n,h) 141.87 vs 141.93), as expected from their coarser 64th-power logs. **No disagreement.** [proven]
- The Office's transport rule held on Q→2Q→4Q: order-3 primes of m move to n, those of n move to m, and those of h stay on h. 73‖h, v3(9h³)=5 and the bit lengths 30/119/474/1894/7575 also check. [proven on these points; the general proof in TRANSPORT_PROOF.md is a claim not re-audited here]
- The 8Q and 16Q rows only bound the unscanned radical *assuming* Thm 1.2. [observed]

These are consistency checks only. Every margin here is hundreds of bits. [observed]

## 4. Lineage

| Office idea | In the paper? | Form |
|---|---|---|
| Stage 05 cube factor split: S=3^{(n−1)δ}u^n, Q=3^δv^n, primes of v ≡ 1 mod 6, the Bruin calibration | **Yes, closely** | Lemma 2.2: v3(Q)=j, Q/3^j coprime to 6S, ℓ ≡ 1 mod 3. Lemma 2.4 writes v=αᾱ, v^p=Q/3^j, 3^jS=(z/v)^p. That is the Office's δ, u, v. Bruin is cited for k=4, 5. [observed] |
| Stage 05 fixed curves 3Y²=4X^n−1, Y²=4X^n−3^{2n−3}, general odd-ℓ split, genus-two and beta covers, Newton transport | **No** | The paper lifts to ℤ[ζ], takes the k-th root, uses the trace and bounds the height instead. It does use covers of ℙ¹ (D, X), but they are different covers, measuring local proximity, not marked Darmon covers. [observed] |
| Stage 06 u³v⁴w⁵ enumeration | **Yes, in a looser form** | Cor. 7.3: F_r(L) = ∏_{i=r}^{2r−1} b_i^i, i.e. b3³b4⁴b5⁵ for r=3, with repetitions discarded rather than made unique by squarefree/coprime conditions. Search ranges 2^57 and 2^65 versus the Office's 10^10. [observed] |
| Order-three transport along 2^jQ | **Partly** | The curve, the map, Q and the 2-adic doubling valuations appear (Prop. 7.4). The p≥5 swap/persist rule and the dyadic sequence do not. The paper preserves orders by p-adic closeness to Q instead. [observed] |
| Two-layer local window | **Yes** | Eq. (4.9) I₂(x)=min{x,d,2c−x}, with d from the companion paper. The paper applies two layers only at small frequencies, mainly at 2 and 3, and on covers D and X, not on the tripod t, 1−t, 1/t directly. [observed] |
| Finite two-cube root search | **Supplement only** | `verification/finite` cubes.cpp. It is not used by the proof. [observed] |
