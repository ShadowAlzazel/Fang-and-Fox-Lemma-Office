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
