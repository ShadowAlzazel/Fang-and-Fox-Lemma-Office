# Office review of the Beal collection (2026-11-29)

Claude (Fleurdelys session), for Arbiter, on receiving the collection. This file is an Office addition. It is not part of the collection: `COLLECTION_MANIFEST.json` does not list it, and `run_collection.py --verify-only` still checks only the 42 payload files.

## What was done

1. **Intake.** The ZIP was unpacked in an empty directory. All 43 entries sit under `results/beal-flowers/`, with no absolute or `..` paths, and 1.33 MB uncompressed. It was copied into the Office byte for byte.
2. **Privacy and safety scan.** No e-mail addresses, tokens or personal paths. The one `/home/text` hit is part of a Harvard URL. The two HTML explorers load no external scripts and make no network requests.
3. **Code read before running.** `run_collection.py` only checks hashes and reruns the five audited programs in a temporary copy. `cycle_certificate.py` uses `fractions.Fraction` throughout, and `Decimal` only for display.
4. **The collection's own checks.** `--verify-only` passes: 42 payload files match their SHA-256 hashes. The full run passes too: least period four, seed capture at step 28, nine height controls, nine ordinary resultants.

## Independent check of the headline claims

Written from scratch, without the collection's code, in exact rationals and 60-digit decimals:

| Claim (PROOF.md) | Independent result |
| --- | --- |
| N(1/3) = −899/960 | −899/960 |
| v₅(Nⁿ(1/3)) = −1 for n ≥ 1 | −1 for n = 1..8, computed exactly (N⁸(1/3) has a 180,553-bit numerator). The general step is checked by hand below. |
| Attracting non-root cycle of least period 4 | The decimal orbit of 1/3 settles on 0.331406866924829, −0.936490172836919, −0.557057195462930, −0.224866891005138. \|N⁴(z) − z\| ≈ 2·10⁻⁵⁹, while \|N(z) − z\| ≈ 1.27 and \|N²(z) − z\| ≈ 0.89. |
| Multiplier below 0.091199880374 | 0.091199875493 |
| The seed enters the basin at step 28 | The decimal orbit first comes within 10⁻¹⁰ of the I₀ midpoint at step 28 |

**The 5-adic step, by hand.** N(T) = (9T⁴ − 16T³ + 6T² + t)/(12T(1 − T)²), with t = −37/20.
- If |T|₅ = 5, the numerator terms have 5-adic sizes 5⁴, 5³, 5² and |t|₅ = 5 (since 20 = 4·5). So the numerator has size 5⁴.
- The denominator has size 5³, because 12 is a 5-adic unit and |1 − T|₅ = 5.
- So |N(T)|₅ = 5. With N(1/3) = −899/960, where 5 divides 960 exactly once, induction gives the claim.

**Certificate logic, read line by line.**
- The mean-value enclosure N(I) ⊆ N(c) + N′(I)(I − c) is valid because every interval avoids the poles 0 and 1.
- The bound for (N⁴)′ on I₀ is the product of the four interval bounds. This holds because N(I_j) ⊆ I_{j+1}.
- Pairwise-disjoint I₀..I₃ rule out periods 1 and 2.
- Outward rounding only enlarges the intervals.

We found no gap in this part.

## What this does and does not establish

It agrees with the collection's own account. It certifies a concrete dynamical fact about one rational Newton map, (x, y, t) = (2, 3, −37/20). It does **not** connect to integer solutions of Beal's equation, and the collection says so on every page. The Beal-specific step, a quantitative height, conductor or valuation inequality for hypothetical primitive solutions, is still missing. There is no Lean receipt yet, and no Left to Solve problem corresponds to the certificate.

## Techniques the Office takes from this collection

1. **Exact rational interval certificates** for attracting cycles: mean-value enclosures, outward rounding, a contraction on a power of the map, and disjointness for the least period. A finite, kernel-checkable shape, like our transfer-matrix certificates.
2. **Conjugacy versus parameter change.** A Möbius state conjugacy preserves cycle multipliers (the telescoping identity); replacing the parameter does not.
3. **One orbit, several absolute values.** Complex attraction and a p-adic invariant can coexist, so a contradiction must come from a global ledger (product formula, heights), never from one embedding alone.
4. **Controls for every proposed discriminator.** The golden-ratio unit φ⁻², fixed-seed zero height, weighted scaling. This is the same discipline as Fleurdelys's Davenport–Heilbronn test.

How these feed the next work: see [ROADMAP.md](../../ROADMAP.md), the section added on 2026-11-29 after this collection arrived.

## Stage 04: the arithmetic lift (added 2026-12-02)

Claude (Fleurdelys session), for Arbiter, on receiving Stage 04. It lives in [04_arithmetic_lift/](04_arithmetic_lift/) with its own manifest, `NEW_FILES.json`, and it adds files without changing any. `COLLECTION_MANIFEST.json`, `COLLECTION_CHECKS.json` and the collection's landing page are untouched, so `run_collection.py --verify-only` still checks the same 42 payload files, and it still passes. The landing page does not link Stage 04 yet: editing it would break its recorded hash.

### What was done

1. **Intake.** 19 files, all under `results/beal-flowers/04_arithmetic_lift/`, 634 KB unpacked, with no absolute or `..` paths. All 18 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out). The package was built on Office commit 5ea5e70, and the 44 earlier Beal files recorded in its `BASELINE.json` all match main. Copied byte for byte.
2. **Code read before running.** The four Python programs use integers and `fractions.Fraction` from the standard library; numpy and matplotlib appear only in the figure script. Each program writes only into its own folder. `index.html` has one inline script, loads nothing external and makes no network requests. `validate_explorer.js` runs that script in a Node `vm` context with the page's interface switched off.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I`, Node 22). `arithmetic_lift.py`, `exponent_fibers.py`, `audit_lift.py` and `validate_explorer.js` all pass, and their four result files are byte-identical to the shipped ones. Re-rendering the two figures with newer numpy 2.5.3 and matplotlib 3.11.2 (the package pins 2.3.5 and 3.10.8) changes 2–4% of the pixels: font smoothing, and single pixels on the fractal basin boundaries. Layout, labels and tiles are the same.

### Independent check of the headline claims

Written from scratch, without the package's code:

| Claim | Independent result |
| --- | --- |
| Census to reduced denominator c ≤ 2²⁰: pair-gate counts 53,199, 8,820, 5,539, 1,796, 897, 5,539, 5,539, 434 and 434 for the nine signatures | Same counts |
| Complete primitive lifts in that census | Same lifts, found by a different loop (over C instead of B): 13² + 7³ = 2⁹ at (2,3,9); 7² + 2⁵ = 3⁴ at (2,5,4); six ordered lifts at (3,3,2), namely 1³ + 2³ = 3², 11³ + 37³ = 228², 56³ + 65³ = 671² and their swaps; 2³ + 1⁷ = 3² and 17³ + 2⁷ = 71² at (3,7,2); none at the other five signatures |
| Lemma 4: a parameter has a primitive lift exactly when the powered gcd D is an L-th power, L = lcm(x, y, z) | Holds on all 259 equalities with bases ≤ 60 and exponents 2–7 (68 of them primitive). This is a larger box than the package's own audit (bases ≤ 12, exponents 2–5, 43 equalities). |
| 11³ + 37³ = 228² and 2508³ + 8436³ = 228⁵; 51984 = 2⁴·3²·19² is not a fifth power | Holds |
| (17·71²¹)³ + (2·71⁹)⁷ = (71¹³)⁵, with base gcd 71⁹ and powered gcd 71⁶³, not a 105th power | Holds |
| M³ + (M + 1)³ − (2M + 1)³ = −3M(M + 1)(2M + 1) | Holds (checked for 2 ≤ M < 10⁴; it is a polynomial identity) |
| Maximal exponents (2,3,9), (3,7,2) and (3,3,2) at the three controls; 648 = 2³·3⁴ has maximal exponent 1 | Holds |
| χ = 1/6 at (3,3,2) and −2/15 at (3,3,5); source markings z/gcd(z, 5) = 2 and 1 | Holds |
| Green-function contribution (z·v_p(C)/d)·log p at a prime p > d dividing C | Agrees with the Stage 03 formula (h/d)·log p in `HEIGHT_NOTES.md`, since h = −v_p(t) = z·v_p(C) |

**The proofs, read line by line.**
- Lemma 1: a prime dividing two bases divides the third powered term. So pairwise coprimality needs the equality, as stated.
- Lemma 2: gcd(a, b) = gcd(a, c − a) = gcd(a, c) = 1, and likewise for b and c. A primitive equality has coprime A^x and C^z, so uniqueness of reduced fractions forces a = A^x and c = C^z.
- Lemma 4: v_p(a) = x·v_p(A) − v_p(D), so all three gates pass exactly when L divides every v_p(D). The divided bases are integers because D | A^x gives L·v_p(k) ≤ x·v_p(A).
- Lemmas 3, 5, 6 and 7 come down to unique factorization, the formula for N, and a polynomial identity.

We found no gap.

### What this does and does not establish

- **What is known.** The recognition criterion is the elementary positive-rational case of Darmon's M-curve (P¹; 0, x; 1, y; ∞, z), and the package claims no novelty for it. We could not open the cited Darmon PDFs, because the McGill host is blocked in this environment. So the page reference (PDF pages 4–5) is unchecked, though the attribution is consistent with what we know of that paper.
- **What is useful.** The z-blind control. The beta–Newton map depends only on (x, y, t), so none of its invariants can see z: not its cycles, multipliers or basins, and not the Stage 03 certificate. A discriminator built on this map has to bring in the full signature from outside, for example through the valuation tripod or a marked cover.
- **A correction it makes.** Many representations share one parameter (the weighted-scaling objection), but at a fixed signature the reduced parameter still decides whether a primitive representative exists. We agree.
- **What it does not establish.** Anything about the unbounded set of parameters. The census zeros are finite. The congruence control limits only a fixed finite list of moduli. The marked-cover pullback is proposed, not implemented. The Stage 03 four-cycle sits at t = −37/20, outside 0 < t < 1, so it remains a dynamical certificate, not an arithmetic Beal parameter. There is no Lean receipt and no Left to Solve claim.

### Techniques the Office takes from Stage 04

1. **List what the encoding forgets.** Before trusting a dynamical or visual invariant, write down which inputs the map actually contains. If the question depends on an input the map drops (here z), no invariant of the map can decide it.
2. **Normalize, then recognize.** Reduce to lowest terms and test exact power gates with integer roots, with no factoring. It is an exact, certificate-shaped test, like the Stage 03 interval certificate.
3. **The valuation tripod.** When a + b = c with pairwise coprime terms, each prime sits on one of three rays, with spacings x, y and z. A leftover tile is a per-prime certificate that a gate fails.
4. **Controls that state their limits.** The (M, M + 1, 2M + 1) family shows that no fixed finite list of congruences can empty a census, and the package says exactly what this does not rule out.

## Stage 05: transport and rational descent (added 2026-12-04)

Claude (Fleurdelys session), for Arbiter, on receiving Stage 05. It lives in [05_transport_pullback/](05_transport_pullback/) with its own `NEW_FILES.json`, and it adds files without changing any. With Stage 05 in place, `run_collection.py --verify-only` still passes on the collection's 42 payload files. As with Stage 04, the collection's landing page is left untouched, so it does not link Stage 05. The companion 3SAT package that came in the same ZIP has its own review, in [../3sat-affine-boundary/OFFICE_REVIEW.md](../3sat-affine-boundary/OFFICE_REVIEW.md).

### What was done

1. **Intake.** The combined ZIP `fang-and-fox-3sat-beal-stage05-new-only.zip` holds 43 files. The 32 under `results/beal-flowers/05_transport_pullback/` total 1.26 MB, with no absolute or `..` paths. All 31 files listed in `NEW_FILES.json` match their sizes and SHA-256 hashes (the manifest leaves itself out). The manifest names Office commit 18a61c2 as its base, its recorded tree matches that commit, and it adds new paths only. The three loose files sent earlier, `GENUS_TWO.md`, `CUBE_DESCENT.md` and the page `index.html`, are byte-identical to the ZIP copies. Copied byte for byte.
2. **Code read before running.** Ten Python programs and one Node validator.
   - Six programs use sympy, and one of them also mpmath.
   - The other four use the standard library, plus numpy and matplotlib for the figures: `counterexample_probe.py`, `weighted_controls.py`, `cube_descent.py` (which imports the Stage 04 module) and `plot_transport.py`.
   - Each program writes only into its own folder or to its `--output` path. None makes network calls or starts processes.
   - `index.html` has one inline script, loads nothing external and makes no network requests. `validate_explorer.js` runs that script in a Node `vm` context.
3. **The package's own checks, re-run in a separate copy** (Python 3.13 with `-I -B`, Node 22).
   - `counterexample_probe.py`, `weighted_controls.py` and `cube_descent.py` regenerate their result files byte for byte.
   - `validate_explorer.js` passes its 45 checks and writes an identical `explorer_checks.json`.
   - `plot_transport.py` re-renders both figures with only text rendering changed.
   - **The six sympy programs were not re-run here**, because sympy and mpmath are not available in this environment. Their claims are covered by the independent checks below, written with exact integer and rational arithmetic.
4. **Privacy scan.** No e-mail addresses, tokens or personal paths. The external links are citations and links to this repository.

### Independent check of the headline claims

Written from scratch with the standard library and numpy, without the package's code:

| Claim | Independent result |
| --- | --- |
| β₃,₃ = T³R₀ and 1 − β₃,₃ = (1 − T)³R₁, so w = TV/(T − 1) has w³ = t/(t − 1) | Polynomial identities, exact |
| V³ = R₀/R₁ is a genus-two curve, and with β it gives a degree-15 cover with indices 3⁵ over 0, 3⁵ over 1 and 5³ over ∞ | Discriminants −15 and −15, resultant 3888 ≠ 0. Riemann–Hurwitz gives 2g − 2 = −30 + 32 = 2, so it is an orbifold cover of (3, 3, 5) with no extra ramification |
| Hyperelliptic model Y² = −15V⁶ + 354V³ − 15, branch values η = (59 ± 24√6)/5 with η₊η₋ = 1, and the symmetry (V, Y) ↦ (1/V, Y/V³) | Exact, computing in ℚ(√6) |
| Disc_T(β₃,₃ − t) = 5·(900t(1 − t))², so every rational fibre's splitting field contains √5 | Sylvester determinant at 14 rational values of t; by hand, Res(f, f′) = 30⁵t²(1 − t)² |
| For odd x and y the discriminant is (−1)^((d−1)/2)·d times a square | Six signatures with three values of t each; at d = 9 it is a square |
| Geometric monodromy A₅ | ⟨(1 2 3), (3 4 5)⟩ has 60 elements, all even. Numerical root tracking from one base point gives cycle types 3+1+1, 3+1+1 and 5 |
| d·χ(T) − χ(S) = (d − gcd(z, d))/z, and χ(S) ≤ −2/3 whenever x, y ≥ 3 | Exact on 10,431 signatures |
| The pole test fails at 796 of the 1,000 signatures 3 ≤ x, y, z ≤ 12 | 796 |
| The (3, 2, 7) witness: N(5/4) = 4/3, N′(5/4) = −7/15, and 4/3 is a simple zero of β | Exact |
| At (3, 3, 5) and t = 1/2 there are 20 finite violations | The four weight-3 points have 20 distinct, unmarked Newton preimages, found numerically and well separated |
| Lattès control | Polynomial identities, and the doubling formula on Y² = X³ − X |
| At (3, 3, 1/2) with root 1/2: companion eigenvalue 1/2, Newton multiplier 0, r′ = 8/15; the left-eigenvector formula; Möbius image (−3 − 4i)/5 | Exact companion-matrix computation |
| Stage 03 four-cycle multiplier ≈ 0.0911998754932 | From the critical seed 1/3 in double precision: 0.0911998754932 |
| Cube descent: among all 27,398 coprime pairs 1 ≤ A ≤ B ≤ 300 and n = 2..9 there are exactly four lifts, all at n = 2 | Direct powering finds the same list, (1, 2), (11, 37), (56, 65) and (57, 112). Each lands on the predicted curve, and the controls give (4, 19, 19/16, 13/8) and (11, 61, 61/121, 9/121) |
| Shared odd prime ℓ = 3, 5, 7: gcd(S, Q) = gcd(S, ℓ), v_ℓ(Q) = 1 when ℓ divides S, the other primes of Q are 1 mod 2ℓ, and the homogeneous identity holds | 1,470 coprime pairs, 2,527 prime divisors |

**The proofs, read line by line.**
- *PROOF.md §1–3.* The minimal weight m/gcd(m, e) follows because m/g and e/g are coprime. The weighted Riemann–Hurwitz identity (4) follows from the ordinary one, and its defects are nonnegative under (C), so χ(X) ≤ D·χ(Y). For beta the only defect is at infinity, equal to (d − gcd(z, d))/z.
- *§4.* A self-map of degree D > 1 would need χ ≤ Dχ, impossible when χ < 0. For x, y ≥ 3 the two fibre terms already sum to at least 8/3, and larger weights only make χ more negative. Correct.
- *§5.* Newton's numerator is t at 0 and t − 1 at 1, so it sends 0 and 1 to ∞ with local degrees x − 1 and y − 1, and (9) is necessary. The multiplier at ∞ is d/(d − 1). Correct.
- *§6.* Both controls check: T^D on a two-point marking, and the Lattès map on four points of order two.
- *GENUS_TWO.md.* The function-field identity, the lift over a field of degree at most five, and the A₅ argument (two 3-cycles whose supports meet in exactly one sheet) are correct.
- *CUBE_DESCENT.md.* gcd(S, Q) = gcd(S, 3), v₃(Q) = 1 when 3 divides S, and every prime dividing v is 1 mod 6. The factor forms and both curves follow, and the expansion in the ℓ version is right.
- *EIGEN_HOLOMORPHIC_NOTES.md.* The companion-matrix, implicit-function and conjugacy statements are standard and correct as stated.

We found no gap.

### What this does and does not establish

- **What is known.** The package claims no novelty for any of this.
  - The orbifold Riemann–Hurwitz inequality and the no-self-map consequence are classical, and so is Darmon's marked-curve picture.
  - Factoring A³ + B³ to reach fixed curves is the standard descent.
  - For n = 5 the answer is Bruin's theorem (2000): x³ + y³ = z⁵ has no nontrivial primitive solutions.
- **What is useful.**
  - *It settles the transport question.* When x, y ≥ 3, a fixed Newton map cannot preserve the full beta pullback at any parameter, so a Beal argument cannot rest on Newton dynamics respecting the marking. Root continuation between fibres (dr/dt = 1/β′) is the transport that works, and it carries no arithmetic.
  - *√5 is in every rational fibre,* at the controls as much as at Beal parameters. No field criterion built from this discriminant can separate them.
  - *The cube descent has the right shape for a proof target.* It turns a hypothetical (3, 3, n) solution into a rational point on one of two fixed curves, with explicit gates, and Bruin's n = 5 result is a calibration.
- **What it does not establish.**
  - Nothing about Beal.
  - The marked cover gives points over fields of degree at most five above every rational w, so on its own it filters nothing.
  - The descent gives no classification uniform in n, and nothing for signatures without a shared odd prime.
  - There is no Lean receipt and no Left to Solve claim. The Darmon page reference stays unchecked, as in Stage 04, because the McGill host is blocked here.

### Techniques the Office takes from Stage 05

1. **Weighted Riemann–Hurwitz as a gate.** Before proposing a dynamics that preserves a marking, compute the orbifold characteristic. If it is negative, no self-map of degree above one can preserve it, and one line ends the idea.
2. **Keep the three spectra apart.** Companion eigenvalues are roots, Newton multipliers measure stability, and root velocities measure transport. Only multipliers are invariant under a change of coordinates.
3. **Factor, then descend to fixed curves.** A powered sum that factors gives a rational point on a fixed curve, with denominator, prime-class and size gates. Test the gates on the known small solutions before trusting them.
4. **Look for the constant field.** A field that appears in every fibre, here ℚ(√5), is a property of the family, not of the arithmetic parameter.

## Stage 06: prime orders under doubling (added 2026-12-16)

Claude, for ShadowAlzazel, on receiving Stage 06. It lives in [06_prime_orders/](06_prime_orders/) and adds files without changing any. The package came without a manifest, so the Office recorded the delivered hashes in [06_prime_orders/OFFICE_INTAKE.json](06_prime_orders/OFFICE_INTAKE.json).

### What was done

1. **Intake.** The ZIP `fang-and-fox-beal-stage06-new-only.zip` holds 14 files (438 KB unpacked), all under `results/beal-flowers/06_prime_orders/`, with no absolute or `..` paths. Copied byte for byte in its own commit.
2. **Code read before running.** Six Python programs (standard library; Matplotlib only for the figure) and one C++ program. None makes network calls or starts processes. `replay.py` writes only its own results file, and `prime_jet.py` only its `--output` path.
3. **The package's own checks, re-run in a separate copy** (Python 3, GCC with `-std=c++17 -O3`).
   - `replay.py --verify` passes: the census, the independent enumeration and the elliptic controls regenerate `prime_order_results.json` exactly (5.5 s).
   - `prime_jet.py` regenerates `prime_jet_results.json` byte for byte: 264 prime-power cases, 600 rational cases, 180 numerical window comparisons.
   - `cube_filter --self-test` passes at all six bounds, with the counts stated in CUBE_FILTER.md.
   - `cube_filter 112` passes in 63 s and its output matches `cube_filter_results.txt` line for line: 82,990,853 roots, 37,832,096 eligible, 74 exact hits, 0 primitive nonzero.
   - The figure was not redrawn.
4. **Privacy scan.** No e-mail addresses, tokens or personal paths.

### Independent check of the headline claims

Written from scratch with `fractions.Fraction`, without the package's code:

| Claim | Independent result |
| --- | --- |
| 271³ + 9·438³ = 919³, and 9·438³ = 2³3⁵73³ is not a perfect power | Exact |
| At 2ʲQ, Q = (73, 595) on Y² = X³ − 34992, the map gives m³ − n³ = 9h³ with gcd(m, n, h) = 1 | Exact for j = 0..4 |
| v₂(h) = j + 1, and 9h³ has order 5 at 3 and order 3 at 73 at every step | 1, 2, 3, 4, 5; orders 5 and 3 at all five steps |
| Largest terms of 30, 119, 474, 1,894 and 7,575 bits | Same |

TRANSPORT_PROOF.md was read line by line. The tangent formula, the congruences X′ ≡ X and Y′ ≡ −Y mod p, the ratio (X′³ − 4B)/(X³ − 4B) ≡ −2, and both cases for primes dividing h check out. We found no gap. CUBE_FILTER.md's equivalence between the early filter and gcd(x, y) = 1, and its integer-safety bounds, also read correctly.

### What this does and does not establish

- **Proven here (with the package's own derivation, checked by the Office):** an explicit infinite family of primitive 3-full-type sums m³ + n³ = 9h³ in which every prime of exact order three persists under doubling and 9h³ stays outside the perfect powers. These are near misses for Beal, not counterexamples.
- **Observed:** one primitive sum of three 3-full terms up to 10¹⁰; the height inequalities certified from scanned primes at Q, 2Q and 4Q, and inconclusive at 8Q and 16Q; a finite two-cube domain with no primitive nonzero hits.
- **Depends on an outside source the Office has not checked.** The README and CUBE_FILTER.md cite December 14, 2026 manuscripts in `github.com/openai/math`, an MIT verification page, and a Lean formalization, and read as if those settle Beal. The Office could not open any of them from here (the hosts are blocked), and a web search on 2026-12-16 found no record of them. Until someone reads them, the printed Theorem 1.2 constants, the "published root count" match, and the statement that the finite search is relevant to Beal are **the package's citations, not Office results**. This folder does not prove Beal, and the catalogue keeps saying so.
  - *Update, 2026-12-17 (Stage 08).* The Office has now read these sources: the openai/math repository was cloned at commit `d8a83e95`, and its paper, supplement and Lean files were read. The Theorem 1.2 constants and the root count match. The two-cube search is the supplement's independent check, not part of the paper's proof. See [Stage 08](08_resolution_audit/README.md).
- **Collection check.** `run_collection.py --verify-only` now stops at `README.md`, because the catalogue front matter added on 2026-12-15 changed that file after its hash was recorded. This predates Stage 06 and touches no mathematics; refreshing that one hash would fix it.

### Techniques the Office takes from Stage 06

1. **Write 3-full numbers as u³v⁴w⁵.** It enumerates them uniquely and fast.
2. **Use a group law to transport valuations.** Doubling on an elliptic curve moves prime orders between terms in a provable way, which turns one near miss into an infinite family.
3. **Filter on primitivity before the expensive test,** and prove the filter is exactly equivalent, as CUBE_FILTER.md does.
4. **Check big integer identities modulo three coprime 61-bit moduli** whose product exceeds the error bound; the Chinese remainder theorem then gives equality.

## Stage 07: prime entry under a Lattès map (added 2026-12-17)

Claude, for ShadowAlzazel, on receiving Stage 07 with two other packages in `fang-and-fox-lattes-graphic-packing-new-only.zip`. It lives in [07_lattes_transport/](07_lattes_transport/), copied byte for byte in its own commit. The hashes as delivered are in [07_lattes_transport/OFFICE_INTAKE.json](07_lattes_transport/OFFICE_INTAKE.json).

### What was done

1. **Intake.** The ZIP holds 17 files (433,518 bytes unpacked) under `results/beal-flowers/07_lattes_transport/`, `results/seven-cycle-packing/` and `results/3sat-graphic-recovery/`, with no absolute or `..` paths. The two PNGs sent beside the ZIP are identical to the ones inside it.
2. **The package's own check, re-run in a separate copy.** `lattes_transport.py --verify` passes in 4 s: 78,496 primes checked, 69 enter the support.
3. **Independent check.** A new program, [08_resolution_audit/intake_checks/lattes/lattes_check.py](08_resolution_audit/intake_checks/lattes/lattes_check.py), doubles Q = (73, 595) on Y² = X³ − 34992 in Jacobian coordinates modulo p², stops at the Hasse bound, and reads which of m, n, h first vanishes mod p and whether it vanishes mod p². Its list of 69 entries is identical to `lattes_results.json`, prime by prime, with the same step, coordinate and exact order three. It also matches 78,427 never entering, 9, 9 and 51 entries by term, 27 first entries after the Stage 06 controls, and the latest entry p = 786431 at j = 17.

### What this does and does not establish

- **Proven here:** the finite census through 10⁶ as stated.
- **Not established:** anything about Beal itself. The census describes which primes the Stage 06 family picks up; it is a near-miss study.

## Stage 08: the claimed resolution, audited (added 2026-12-17)

Claude, for ShadowAlzazel. It lives in [08_resolution_audit/](08_resolution_audit/README.md).

### What was done

1. **Rule 1 check.** On 2026-12-17 the Office found that OpenAI released a Lean proof of the exact Formal Conjectures statement of Beal on December 14, 2026, and that Andrew Sutherland reports checking it with several kernels. The stage records that resolution with its sources.
2. **Statement audit.** The Lean definition is byte for byte the Formal Conjectures one, and it is exactly the positive-integer conjecture.
3. **Lean safety scan.** Our own scripts walked the 924-file import closure and found no `sorry`, `axiom`, `native_decide`, `extern`, `unsafe`, `#eval`, `run_cmd` or `IO` outside comments. The Lean was read, not built.
4. **Finite replays.** Lemma 2.1 at 2^57 and both Section 7 witness searches were reproduced with new code; all counts, hits and checksums match.
5. **Paper proof.** [PROOF.md](08_resolution_audit/PROOF.md) writes OpenAI's Lean proof as prose, with every step traced to its Lean declaration and every Mathlib result named. It is credited to OpenAI and is not a new proof.
6. **No program from openai/math was run.**

### What this does and does not establish

- **Proven here:** the statement match, the scan result, the replayed finite searches, 51 numerical constants of the proof, and the Stage 07 and packing censuses.
- **Source's claim:** that the Lean development compiles and the kernel accepts it (OpenAI, Sutherland). The Office has not rebuilt it. Their toolchain is Lean v4.34.1 and the Office pins v4.33.1.
- **Not reviewed by anyone yet:** the paper, and the spectral core in `Transcendence/`.
- **Correction to Stage 06:** the two-cube search below 2^112 belongs to OpenAI's supplement, not to the paper's proof, and the Stage 06 doubled points are a different family from the paper's Proposition 7.4.

### Techniques the Office takes from Stage 08

1. **Map a large Lean proof by its import closure** before reading it, and scan the closure for every kernel escape at once.
2. **Replay a search with two methods** (a target-driven sweep and a pair loop) and compare checksums with the source.
3. **Write a paper proof as a trace,** with each step tagged as read or statement only, so a reviewer sees exactly what was followed.
