# Stage 04 proof story — the primitive parameter and its prime tiles

Written elementary arguments and reproducible exact calculations. Lean receipt pending.

## Lemma 1 — A primitive equality is pairwise coprime

Assume positive integer bases satisfy `A^x+B^y=C^z` and `gcd(A,B,C)=1`. A prime dividing two bases divides the third powered term and hence the third base. Such a prime would contradict the gcd hypothesis. The bases, and consequently their powered terms, are pairwise coprime.

The equality is essential. Gcd one of an arbitrary triple does not imply pairwise coprimality.

## Lemma 2 — The exact inverse on the primitive subset

Fix `x,y,z>=2`. Let `t=a/c` be in lowest positive terms with `0<a<c`, and put `b=c-a`. Then `a,b,c` are pairwise coprime.

A primitive equality with `t=A^x/C^z` has coprime numerator and denominator by Lemma 1. Uniqueness of reduced fractions forces `A^x=a`, `C^z=c`; the equation forces `B^y=b`.

Conversely, if these three positive integer roots exist, `a+b=c` gives the equation and pairwise coprimality descends to the bases. The positive roots are unique. Thus the map from primitive positive solutions of the fixed ordered signature to their reduced parameter is a bijection onto the three-gate subset.

One has an empty prime factorization and is every positive integer power. It must not be discarded. The last term `c` is at least two, so an accepted last base is at least two.

## Lemma 3 — Prime tiles and three valuation rays

Unique factorization says that `a` is an `x`th power exactly when every `v_p(a)` is divisible by `x`, and similarly for `b,y` and `c,z`.

Because the three terms are pairwise coprime, a prime occurs in at most one. Taking valuations in `t=a/c` and `1-t=b/c` gives

\[
(v_p(t),v_p(1-t))=
\begin{cases}
(r,0)&p\mid a,\\
(0,r)&p\mid b,\\
(-r,-r)&p\mid c,\\
(0,0)&p\nmid abc.
\end{cases}
\]

Here `r>0`. The corresponding permitted ray spacings are `x,y,z`. Divisibility requires complete blocks, not merely valuations of sufficient size. For example, `2^3*3^4` is not any perfect power of exponent at least two, since `gcd(3,4)=1`.

This is the elementary positive-rational instance of the marked-curve interpretation `(P^1;0,x;1,y;infinity,z)` described in Darmon's exposition. It is classical arithmetic geometry, now attached explicitly to this flower experiment.

## Lemma 4 — Exactly when a nonprimitive representation has a primitive normalization

Given any exact equality, put

\[
D=\gcd(A^x,B^y,C^z),\qquad L=\operatorname{lcm}(x,y,z).
\]

The reduced powered terms are `a=A^x/D`, `b=B^y/D`, `c=C^z/D`. For each prime,

\[
v_p(a)=xv_p(A)-v_p(D).
\]

This is divisible by `x` exactly when `v_p(D)` is divisible by `x`. Applying the same argument to the other terms shows that all three gates pass exactly when every `v_p(D)` is divisible by `L`, or equivalently `D` is an `L`th power. If `D=k^L`, divide the bases by `k^(L/x)`, `k^(L/y)`, `k^(L/z)` to obtain the primitive lift.

The quotients are integers: `D` divides each powered term, so its relevant fractional power divides that base. This reconciles the earlier weighted-scaling control with the existence of an exact inverse on primitive fixed-signature points.

## Lemma 5 — The selected Newton map forgets z

The definition

\[
N_{x,y;t}(T)=T-\frac{\beta_{x,y}(T)-t}{\beta'_{x,y}(T)}
\]

contains only `x,y,t`. Holding these fixed holds the rational map and every dynamical invariant of it fixed. It cannot distinguish a changed third-exponent label without extra input.

A small exact control is

\[
11^3+37^3=228^2,
\qquad (11\cdot228)^3+(37\cdot228)^3=228^5.
\]

Both have `(x,y,t)=(3,3,1331/51984)`. The first bases are pairwise coprime. The second bases have gcd `228`. Its powered-term gcd is `228^3`, which is not an `L=15`th power, so it has no primitive normalization at `(3,3,5)`.

The first reduced parameter admits a primitive lift at `z=2`; the same reduced parameter fails the denominator gate at `z=5`, because `51984=2^4*3^2*19^2`. It cannot be a fifth power. This does not invalidate the nonprimitive equality.

The larger `(3,7)` example in the independent review and the unit-base `(3,3,t=1/9)` example provide additional controls. No primitive Beal solution has been produced.

## Lemma 6 — All signatures at one supplied rational parameter

For `n>1`, define `e(n)=gcd_{p|n}v_p(n)`. Then `n` is a perfect `k`th power exactly when `k|e(n)`. Hence the exponent choices at `(a,b,c)` are the Cartesian product of the corresponding divisor sets, subject to the requested lower bounds. A unit term permits every exponent; the code marks this infinite choice separately.

For `(169,343,512)`, the maximal exponents are `(2,3,9)`, giving two signatures with all exponents at least two: `(2,3,3)` and `(2,3,9)`. For `(1331,50653,51984)`, they are `(3,3,2)`, giving only that signature. These statements concern a supplied rational point, not an exhaustion of rational parameters.

## Lemma 7 — A limit on fixed finite congruence-only eliminations

For every `M>=2`, the bases `(M,M+1,2M+1)` are pairwise coprime: each pair's gcd reduces to one. They reduce modulo `M` to `(0,1,1)`, so every positive signature satisfies the powered equation modulo `M` at that residue pattern.

Given a fixed finite list of moduli, choose `M` to be a common multiple. The same triple passes each test. For the cubic signature its exact residual is

\[
M^3+(M+1)^3-(2M+1)^3=-3M(M+1)(2M+1)\ne0.
\]

Therefore such a fixed unrestricted residue census cannot remove every primitive pattern. This does not apply to a method that uses a changing modulus together with an input bound or a residual bound, or to an argument using more arithmetic information. The witness triple changes with the fixed list.

## Finite experiments and independent checks

`arithmetic_lift.py` uses exact integer roots for the three gates. For the denominator census, enumerating every coprime pair `A^x+B^y<=H` is exhaustive for reduced parameters passing the first two gates: by Lemma 2 each such parameter has that unique pair. Testing the last power gate therefore gives exactly the primitive solutions with reduced denominator at most `H` for that signature. Nothing above `H` is decided.

The program checks its enumeration against a separate rational-box traversal at a small bound. `audit_lift.py` independently recognizes small powers by direct enumeration over all 43 equalities in its stated base/signature box. `validate_explorer.js` executes the actual HTML's BigInt arithmetic and verifies matching numerical rasters when only `z` changes. A matching raster is a regression check; Lemma 5 supplies the mathematical reason for equality of the maps.

## Handoff and the next open step

Potential Lean lemmas: pairwise coprimality on an equality; uniqueness of the reduced-fraction lift; the three valuation cases; the powered-gcd criterion; independence of `N` from `z`; and exact integer-root certificates. No Lean code or kernel receipt is supplied in this stage.

The remaining Beal statement is that, for every signature with all exponents greater than two, the positive rational three-gate subset is empty. The recognition lemmas recast that problem and make the information flow precise; they do not establish this unbounded exclusion.

For a possible next marked-cover experiment, Darmon's morphism condition is `m_target | e*m_source`. Its smallest positive solution is `m_target/gcd(m_target,e)`: divide the condition by the gcd to obtain a coprime divisibility condition. Applying this to infinity under the degree-`d` beta polynomial gives `z/gcd(z,d)`. This is a compatibility calculation, not a proof that Newton iteration preserves the markings. Such a preservation or arithmetic invariant would require a separate argument.
