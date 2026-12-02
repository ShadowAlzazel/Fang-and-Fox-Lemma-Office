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
