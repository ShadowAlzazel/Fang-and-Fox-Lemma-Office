# Stage 04 — The Arithmetic Lift of a Beal Flower

Fang & Fox Lemma Office · 2026-11-30

**Result:** the flower now has an exact arithmetic inverse on the primitive, fixed-signature subset. The chosen Newton map also has a specific blind spot: it remembers `(x,y,t)` but does not contain the right-hand exponent `z`. This stage tests that distinction, draws its prime-valuation skeleton, and makes it interactive.

Status: elementary written lemmas, exact integer/Python and BigInt calculations, bounded search, and finite numerical basin samples. No Beal proof or Lean receipt is claimed. The prime-multiplicity interpretation is classical; see the primary reference below.

## The updated Office baseline

We read the repository at [5ea5e70](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office/tree/5ea5e70fd35633d9f7c6fccba8c136f1d98ab838), including [OFFICE_REVIEW.md](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office/blob/5ea5e70fd35633d9f7c6fccba8c136f1d98ab838/results/beal-flowers/OFFICE_REVIEW.md). The Office has incorporated the complete Stages 00–03 and independently reviewed the four-cycle certificate, multiplier, critical capture, and five-adic invariant. It also identifies the missing Beal-specific arithmetic step.

This is a new Stage 04 folder. It leaves the older collection, its historical manifest, and the Office's review unchanged. Its own `NEW_FILES.json` describes only this addition.

## 1. The exact primitive lift

Fix integer exponents `x,y,z>=2`, retaining exponent-two controls. Reduce

\[
t=\frac ac\in(0,1),\qquad\gcd(a,c)=1,\qquad b=c-a.
\]

The positive integers `a,b,c` are pairwise coprime. There is a primitive positive-integer equality

\[
A^x+B^y=C^z,\qquad t=A^x/C^z
\]

at this signature **if and only if**

\[
a=A^x,\qquad b=B^y,\qquad c=C^z
\]

are all exact powers. If they are, the primitive lift is unique. Integer-root tests recognize these gates without factoring the inputs. One is allowed as a base and passes every power gate.

This is a recognition theorem for a supplied rational parameter and signature. It does not locate or exclude all parameters. Full proofs, including the role of nonprimitive scaling, are in [PROOF.md](PROOF.md).

## 2. A small same-flower control found in the bounded census

The census contains

\[
11^3+37^3=228^2.
\]

Multiplying all powered terms by `228^3` gives

\[
2508^3+8436^3=228^5.
\]

The first equality has coprime bases. The second has base gcd `228`. Both yield exactly

\[
(x,y,t)=(3,3,1331/51984),\qquad
N_{x,y;t}(T)=T-\frac{\beta_{x,y}(T)-t}{\beta'_{x,y}(T)}.
\]

The Newton map is identical because its formula does not contain `z`. At `z=2`, the reduced denominator is an exact square. At `z=5`, it is not a fifth power, so that signature has no primitive lift at this parameter. The nonprimitive equality remains valid.

This is a concrete limitation of the selected encoding. It does not preclude a dynamical approach that also retains the full arithmetic signature. The example is a control from an elementary finite search, not a claimed new number-theoretic solution.

![The same flower with different arithmetic annotations](same_flower_arithmetic.png)

The top panels reuse the same numerical image array. The lower panels tile exact prime valuations in blocks set by the exponents. A leftover tile witnesses failure of a power gate.

## 3. The three-ray valuation picture

For each prime `p`, the pair `(v_p(t),v_p(1-t))` lies on one of three rays, or at the origin:

| Where the prime occurs | Valuation pair | Exact condition for a primitive lift |
|---|---|---|
| `p` divides `a` | `(r,0)` | `x` divides `r` |
| `p` divides `b` | `(0,r)` | `y` divides `r` |
| `p` divides `c` | `(-r,-r)` | `z` divides `r` |
| None of `a,b,c` | `(0,0)` | Automatic |

Only primes dividing `abc` need to be recorded for a supplied rational point. For the small control:

\[
a=11^3,\quad b=37^3,\quad c=228^2=2^4\,3^2\,19^2.
\]

The denominator valuations `4,2,2` tile in blocks of two, and fail in blocks of five. The positive rays remain unchanged. This supplies a precise version of a jewel with prime-labelled arithmetic tiles.

![Prime valuation rays](valuation_tripod.png)

The marked curve is the classical object

\[
(\mathbb P^1;0,x;1,y;\infty,z).
\]

Darmon's exposition explicitly describes its integer points using these valuation divisibilities. Our contribution here is connecting that established interpretation to the tested flower, its missing third-exponent label, exact implementations, and visual controls. The scalar `1/x+1/y+1/z-1` also changes between the two signatures even though this Newton map does not.

## 4. All exponent choices at one parameter

For `n>1`, let `e(n)` be the gcd of its prime valuations. Then `n` is a perfect `k`th power exactly when `k` divides `e(n)`. A unit term permits every exponent. The allowable signatures at a fixed reduced `(a,b,c)` are the corresponding divisor choices in three coordinates.

Examples checked by `exponent_fibers.py`:

| Parameter | Maximal exponents of `(a,b,c)` | Signatures with exponents at least two |
|---|---|---|
| `1331/51984` | `(3,3,2)` | Only `(3,3,2)` |
| `169/512` | `(2,3,9)` | `(2,3,3)` and `(2,3,9)` |
| `4913/5041` | `(3,7,2)` | Only `(3,7,2)` |
| `1/9` | `(unit,3,2)` | Every `x>=2`, with `y=3,z=2` |

The factorization-based explanatory module is bounded at `10^8`; the fixed-signature integer-root test does not need this factorization. Having all prime valuations at least three is weaker than being a perfect power: `648=2^3*3^4` has maximal power exponent one.

## 5. Exact finite census

The search enumerates ordered coprime powered summands `a=A^x`, `b=B^y`, then tests `a+b=C^z`. Its bound is the **reduced powered denominator `c=a+b<=2^20`**, not the base `C`. Bases equal to one and the inclusive endpoint are retained.

| Signature | Coprime pairs passing the first two gates | Complete primitive lifts |
|---|---:|---:|
| `(2,3,9)` | 53,199 | 1 |
| `(2,5,4)` | 8,820 | 1 |
| `(3,3,5)` | 5,539 | 0 |
| `(3,4,3)` | 1,796 | 0 |
| `(3,5,7)` | 897 | 0 |
| `(3,3,3)` | 5,539 | 0 |
| `(3,3,2)` | 5,539 | 6 |
| `(3,7,2)` | 434 | 2 |
| `(3,7,5)` | 434 | 0 |

The same pair sets are reused at different third-exponent labels in some rows. These are not nine disjoint collections of rational points. Zero hits concern only this bound and these signatures; for a large `z`, the corresponding bound on `C` is small. The JSON retains every complete lift and twelve closest nonzero residual examples per signature. No global absence or quantitative height obstruction follows from this census.

## 6. A control on fixed finite congruence filters

For every fixed `M>=2`, the pairwise coprime positive bases `(M,M+1,2M+1)` satisfy the equation modulo `M` for every signature: their residues are `(0,1,1)`.

For signature `(3,3,3)`, their exact residual is always the nonzero integer `-3M(M+1)(2M+1)`. A fixed finite list of unrestricted congruence tests therefore always has such false positives after taking a common multiple of its moduli.

This does not rule out congruences used with input-dependent moduli, a residual bound, descent, or stronger arithmetic information. The control changes with `M`; no single non-solution is claimed to survive every modulus.

## 7. Run and explore

Open [index.html](index.html) locally. Its exact arithmetic uses BigInt, with exponents 2–12 and integer input strings up to 120 digits. Change only `z` to see the arithmetic gates change while the same state-plane raster is reused. Basin samples are finite floating-point calculations and are labelled accordingly.

From this folder:

```bash
python3 arithmetic_lift.py
python3 exponent_fibers.py
python3 audit_lift.py
node validate_explorer.js
```

The arithmetic uses Python 3.11+ standard-library integers and fractions. The independent audit checks 43 small equalities, including 20 primitive exponent-two controls, using separate bounded power recognition. The engine also checks integer-root neighbors, reflection, exact input types, and a small rational-box census. The JavaScript validator executes the actual inline source and checks arithmetic and identical sampled images under a change of `z`; it does not claim browser layout testing.

Optional figures:

```bash
python3 -m pip install -r requirements-visuals.txt
python3 plot_arithmetic_lift.py
```

## 8. What this changes for the next experiment

We now know how to pull a **given** admissible primitive parameter back to integers, and how to detect precisely when it is inadmissible. This corrects an overly broad reading of the earlier many-to-one objection: nonprimitive representations share a parameter, but primitive solutions at a fixed signature have an exact inverse.

The remaining hard step is an exclusion or quantitative inequality across the unbounded set of marked rational points. A future cycle, height, discriminant, or zeta discriminator must carry the full `(x,y,z)` and respect the valuation conditions. The existing four-cycle at negative `t` remains valid dynamics but lies outside the positive primitive-parameter interval.

A concrete next construction is to pull the markings back through the beta cover. If a target point has multiplicity `m` and the cover has local ramification `e`, the minimal positive compatible source multiplicity is `m/gcd(m,e)`, because compatibility requires `m` to divide `e*m_source`. At infinity the polynomial beta cover has `e=d`, giving `z/gcd(z,d)`. For the identical degree-five flower in our control, that source marking is two when `z=2` and one when `z=5`. This distinguishes this control as marked data. It is not an orbit invariant or a Beal obstruction, and the full target signature must still be retained: different signatures can have the same minimal source marking. Pullback dynamics is proposed, not implemented here.

## Sources and provenance

- [The Office review](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office/blob/5ea5e70fd35633d9f7c6fccba8c136f1d98ab838/results/beal-flowers/OFFICE_REVIEW.md): current independent review of Stages 00–03.
- Henri Darmon, [Faltings plus epsilon, Wiles plus epsilon, and the Generalized Fermat Equation](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/04.Aisenstadt-prize/paper.pdf), the motivating M-curve example on PDF pages 4–5. This explicitly gives the valuation-marked parameter interpretation used here. The PDF is dated 2007 and transcribes a 1997 lecture. No novelty claim for this criterion is made.
- Darmon–Granville, [On the equations z^m=F(x,y) and Ax^p+By^q=Cz^r](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/paper.pdf): background on primitive generalized Fermat equations and fixed-signature finiteness. This stage uses elementary proofs for its own recognition lemmas; no new finiteness theorem is asserted.

The source implementations and exact results are supplied in full. No RH or GRH assumption, minimal-resultant computation, Beal proof, or Lean receipt is part of this stage.
