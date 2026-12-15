# Stage 05 pullback review

## Findings checked

1. **Divisibility direction is explicit.** Throughout this material a compatible map satisfies `m_target(f(q)) | e_f(q)*m_source(q)`. The minimal compatible weight is the quotient by the gcd, not the target weight divided by the local degree without a gcd.
2. **Every fiber mark is retained.** Besides infinity, the source has `y-1` distinct points of order `x` and `x-1` distinct points of order `y`. Omitting these points changes the object and invalidates the characteristic calculation.
3. **Weighted Riemann–Hurwitz is derived from the ordinary theorem.** Its local defect is `e/m_target - 1/m_source`, or `(e*m_source/m_target-1)/m_source`. The source-weight denominator is essential. The beta defect is exactly `(d-gcd(z,d))/z`, concentrated at infinity.
4. **The no-go has a precise hypothesis.** A compact finite-integer-marked curve of negative orbifold characteristic has no degree-greater-than-one holomorphic self-map under this divisibility convention. The proof is the elementary inequality `chi <= degree*chi`. It does not assert a general impossibility for complex dynamics.
5. **The beta source is hyperbolic for every Beal signature.** In fact `x,y>=3` alone implies `chi<=-2/3`, independent of `z`. Every other finite beta-compatible marking has at least these weights and an at least equally negative characteristic. Finitely adding marks cannot repair global Newton compatibility.
6. **Local counterexamples are exact.** At `(3,3,3)`, any nondegenerate Newton map sends unmarked zero to infinity of weight three with local degree two. The failed condition is `3 | 2`. At `(3,3,5)` the pole test passes but the global theorem still rules out a self-map, illustrating that passing a necessary local test is inconclusive.
7. **Controls prevent an overbroad conclusion.** Power maps on a two-point marking of positive Euler characteristic satisfy the morphism condition with a positive weighted defect. A degree-four Lattes map on the four-point marking of zero Euler characteristic also satisfies it, with zero defect. Both are exact controls.
8. **Infinity uses its own local coordinate.** Newton has affine leading slope `(d-1)/d`, but the multiplier at its fixed point infinity is `d/(d-1)`, using `w=1/T`. Local degree at infinity is one. Slope, multiplier, and local degree are different quantities.

## Reproducibility

Run from this directory:

```bash
python counterexample_probe.py
python weighted_controls.py
```

Both use only the Python standard library and overwrite their own matching JSON result files. The first checks 1,000 pole-test signatures and two finite rational witnesses. The second checks 6,400 target-order/local-degree pairs, 7,644 characteristic cases, and exact Lattes polynomial factorizations, disjointness, and ramification. All assertions pass. These finite checks are regression and example certificates; the written classical arguments give the general statements.

## Limits

* No Beal solution or counterexample is obtained or excluded by these dynamics tests.
* A local transport violation is a counterexample to the proposed global self-morphism statement; it is not a counterexample to Beal.
* The global theorem applies to finite positive-integer markings on compact curves, with one fixed source and target marking for the self-map. It does not settle different marked spaces, correspondences, infinite markings, or a statement restricted to a specified arithmetic subset.
* The usual canonical orbifold of a postcritically finite rational map may use a different divisibility relation. Such maps do not contradict the theorem proved here.
* A faithful geometric cover does not automatically give rational lifts of rational points. Field extensions and twists must be tracked in any later arithmetic claim.
* This package contains written proofs and exact Python calculations, not machine-checked formal proofs. The Riemann–Hurwitz consequence and the marked-curve construction are classical; no novelty claim is made.

## Decision

Reject the proposed **global Newton self-morphism of the full finite beta pullback**. Retain the full pullback as faithful geometric bookkeeping and use its explicit source marks when evaluating a different transport. A future Beal argument still needs an arithmetic implication that distinguishes hypothetical primitive Beal parameters from ordinary parameters.
