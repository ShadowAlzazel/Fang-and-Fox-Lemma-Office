# Stage 05: full beta pullback and a transport obstruction

**Status.** These are written elementary arguments using the classical Riemann–Hurwitz theorem, with exact reproducible checks. They are not new theorems about Beal, and they are not a Lean or other proof-assistant receipt. The counterexamples below concern a proposed marked-curve transport condition, not Beal's conjecture.

## 1. Convention and the minimal source

Let a finite marking on a compact Riemann surface be a function `m` into the positive integers, equal to one except at finitely many points. Its orbifold Euler characteristic is

\[
\chi(X,m)=\chi_{\rm top}(X)-\sum_q\left(1-\frac1{m(q)}\right).
\]

For a nonconstant holomorphic map `f:X -> Y`, of local degree `e_q` at `q`, this note uses the compatibility condition

\[
 m_Y(f(q))\mid e_qm_X(q). \tag{C}
\]

This is the divisibility direction in the marked-curve/M-curve definition used in the previous stage. Do not silently reverse it when comparing with conventions for canonical orbifolds in complex dynamics.

Fix target weight `m` and local degree `e`, and put `g=gcd(m,e)`. Condition `m | e*n` is equivalent to `(m/g) | n`, because `m/g` and `e/g` are coprime. Consequently

\[
 m_{\min}=\frac{m}{\gcd(m,e)} \tag{1}
\]

is the unique smallest compatible source weight **in the divisibility order**. Every compatible weight is a positive integer multiple of it. This observation applies independently at each source point, including points whose minimal weight is one.

## 2. All the beta pullback marks

For integers `x,y >= 2`, let

\[
 d=x+y-1,\qquad
 \kappa=\frac{d!}{(x-1)!(y-1)!},\qquad
 \beta_{x,y}(T)=\kappa\int_0^T u^{x-1}(1-u)^{y-1}\,du.
\]

This polynomial has degree `d`, satisfies `beta(0)=0`, `beta(1)=1`, and has derivative

\[
 \beta'(T)=\kappa T^{x-1}(1-T)^{y-1}.
\]

It maps `0` to `0` with local degree `x`, `1` to `1` with local degree `y`, and infinity to infinity with local degree `d`. Its only finite critical points are `0,1`. Hence all other roots in the fibers of `0,1` are simple and disjoint.

Take the target

\[
 \mathcal T=(\mathbb P^1;0:x,\ 1:y,\ \infty:z),\qquad z\ge2,
\]

and put `g=gcd(z,d)`, `r=z/g`. Applying (1) to **every point** in the three target fibers gives the minimal compatible source `S`:

| Source location | Number of distinct points | Local degree of beta | Minimal source weight |
|---|---:|---:|---:|
| `0` | 1 | `x` | 1 |
| Other zeros of beta | `d-x=y-1` | 1 | `x` |
| `1` | 1 | `y` | 1 |
| Other zeros of beta minus one | `d-y=x-1` | 1 | `y` |
| Infinity | 1 | `d` | `r=z/gcd(z,d)` |
| All other points | — | 1 | 1 |

The nonreal roots are included, even when a plot shows only the real line. A weight of one means an unmarked point.

The resulting characteristic is

\[
\boxed{\chi(\mathcal S)=
2-(d-x)\left(1-\frac1x\right)
 -(d-y)\left(1-\frac1y\right)
 -\left(1-\frac gz\right).} \tag{2}
\]

The target characteristic is

\[
 \chi(\mathcal T)=\frac1x+\frac1y+\frac1z-1. \tag{3}
\]

These characteristics need not have the same sign.

## 3. Weighted Riemann–Hurwitz, derived directly

Let `f:X -> Y` have degree `D`, with finite integer markings as above. Ordinary Riemann–Hurwitz and `sum_{q in f^{-1}(p)} e_q=D` give

\[
\begin{aligned}
 \chi(X,m_X)-D\chi(Y,m_Y)
 &=\sum_q\left(\frac1{m_X(q)}-
                   \frac{e_q}{m_Y(f(q))}\right),\\
 \chi(X,m_X)
 &=D\chi(Y,m_Y)
   -\sum_q\frac{e_qm_X(q)/m_Y(f(q))-1}{m_X(q)}. \tag{4}
\end{aligned}
\]

All sums are finite after zero terms are omitted: outside finitely many marked or ramified fibers both weights and the local degree equal one. Under condition (C), each number `e_q*m_X(q)/m_Y(f(q))` is a positive integer, so every defect in (4) is nonnegative. Thus

\[
 \chi(X,m_X)\le D\chi(Y,m_Y). \tag{5}
\]

The denominator `m_X(q)` in (4) matters. One must not replace the defect by an unweighted sum of those integers minus one.

For a minimal pullback weight, the individual defect simplifies to

\[
 \frac{e_q}{m_Y(f(q))}-\frac1{m_X(q)}
 =\frac{e_q-\gcd(m_Y(f(q)),e_q)}{m_Y(f(q))}. \tag{6}
\]

For beta every defect over `0` and `1` is zero. Its only defect is at infinity, equal to `(d-g)/z`. Therefore

\[
\boxed{d\chi(\mathcal T)-\chi(\mathcal S)=\frac{d-\gcd(z,d)}z.} \tag{7}
\]

In particular, beta is an orbifold covering, meaning all defects in (4) vanish, precisely when `d | z`. Merely satisfying (C) does not imply it is a covering.

Equation (4) is derived here from ordinary Riemann–Hurwitz. It is not a verbatim quotation or claimed correction of a displayed formula in a secondary exposition.

## 4. A precise no-go for the proposed self-transport

**Classical consequence.** A compact connected Riemann surface with a finite positive-integer marking and negative orbifold characteristic admits no nonconstant self-map of degree greater than one satisfying (C).

Indeed, a self-map of degree `D>1` would force `chi <= D*chi` by (5), which is impossible for `chi<0`.

For the beta source, if `x,y>=3`, then

\[
 (y-1)\left(1-\frac1x\right)
 +(x-1)\left(1-\frac1y\right)\ge\frac83.
\]

The infinity contribution is nonnegative, so

\[
 \chi(\mathcal S)\le -\frac23<0. \tag{8}
\]

Consequently **no degree-greater-than-one holomorphic self-map can globally preserve this source under (C), for any Beal signature** `x,y,z>2`. This conclusion precedes any choice of arithmetic parameter `t`; it cannot distinguish a putative Beal point from another point.

The claim also cannot be repaired by adding finitely many marks or increasing finite integer weights. Every beta-compatible source weight is a multiple of its minimal weight. Increasing weights makes each `1-1/m` larger, so its characteristic is at most (2), still negative. The same self-map obstruction applies.

This is a rejection of one strong global transport requirement. It is not an obstruction to all dynamics, all maps between different marked curves, correspondences, analytic continuation of fibers, arithmetic subsets of orbits, or Beal solutions.

## 5. Apply the test to the actual Newton map

Let

\[
 N_t(T)=T-\frac{\beta(T)-t}{\beta'(T)}
       =\frac{T\beta'(T)-\beta(T)+t}{\beta'(T)},\qquad t\ne0,1.
\]

At `0,1` its numerator has the nonzero values `t,t-1`, so it has no common factor with its denominator. Its degree is `d=x+y-1`. Its local data include:

| Source point | Newton image | Newton local degree | Source weight | Required divisibility |
|---|---|---:|---:|---|
| `0` | Infinity | `x-1` | 1 | `r | (x-1)` |
| `1` | Infinity | `y-1` | 1 | `r | (y-1)` |
| Infinity | Infinity | 1 | `r` | Always holds |

At infinity `N_t(T)=((d-1)/d)T+O(1)`. Its derivative in the local coordinate `w=1/T` is `d/(d-1)>1`. The affine slope `(d-1)/d` is not the multiplier at infinity.

Thus a quick necessary test for a marked Newton self-map is

\[
 \boxed{\frac z{\gcd(z,d)}\mid\gcd(x-1,y-1).} \tag{9}
\]

Passing (9) is not sufficient. In fact (8) rules out the complete marked self-map for all `x,y>=3`, including every pass of (9).

### Exact local failures

* For `(x,y,z)=(3,3,3)`, `d=5`, `r=3`, `chi(S)=-4/3`. The point `0` is unmarked, but Newton sends it to the point of weight three with local degree two. The required `3 | 2` is false for **every** `t != 0,1`.
* The same argument works at `(3,3,7)`, where `r=7` and `chi(S)=-32/21`: `7` does not divide `2`.
* At `(3,3,5)`, `r=1`, so both pole tests pass. Nevertheless `chi(S)=-2/3` and the degree-five map cannot satisfy (C) everywhere. A missing violation must occur at another point.
* An entirely rational finite witness is `(x,y,z)=(3,2,7)`, `t=25/256`, `q=5/4`. Here `beta(T)=4T^3-3T^4`, `N_t(q)=4/3`, and `N_t'(q)=-7/15`. The point `q` is unmarked; `4/3` is a simple zero of beta and has source weight three. Thus `3` does not divide the local degree one. This is an exponent-two control, not an all-exponents-greater-than-two arithmetic example.

The standard-library program `counterexample_probe.py` verifies these statements exactly. Its finite pole grid has 796 failures in 1,000 signatures `3<=x,y,z<=12`. The remaining 204 pass only the necessary pole check; the classical theorem already rules out a global marked self-map for all 1,000.

## 6. Controls and boundaries of the theorem

The negative-characteristic hypothesis is essential.

**Spherical control.** Mark `0,infinity` with the same finite order `n>=2`, giving characteristic `2/n>0`. The map `f(T)=T^D`, `D>=2`, satisfies (C). At the two marked points the condition is `n | D*n`; elsewhere the target is unmarked. Its total weighted defect is `2(D-1)/n`, precisely `D*chi-chi`.

**Euclidean control.** Mark `0,1,-1,infinity` with order two, giving characteristic zero. The degree-four Lattes map

\[
 L(T)=\frac{(T^2+1)^2}{4T(T^2-1)}
\]

satisfies (C) with zero defect everywhere. Its preimages of `0,1,-1` are respectively the roots of

\[
 (T^2+1)^2,\qquad
 (T^2-2T-1)^2,\qquad
 (T^2+2T-1)^2.
\]

They are six unmarked points, each of local degree two. The four preimages of infinity are the four marked points, each of local degree one. This also exhibits an actual degree-greater-than-one holomorphic dynamics compatible with a finite marking. The map is the `x`-coordinate map of doubling on `Y^2=X^3-X`.

For the particular finite beta-pullback family, there are no zero-characteristic sources with `x,y,z>=2`: put `r=z/gcd(z,x+y-1)`. The `(2,2)` source has characteristic `1/r>0`; the `(2,3)` and `(3,2)` sources have characteristic `1/r-2/3`, positive only for `r=1` and negative for `r>=2`; all remaining cases are negative. The Euclidean control above therefore checks the theorem outside this particular beta family.

## 7. What remains open in this experiment

The target keeps the third-exponent label. The minimal source records only `z/gcd(z,d)` at infinity. At degree five both `z=3` and `z=15` yield source weight three. Keep the target and the map as part of the marked data. The global preservation conjecture for their combination fails. A future transport must state what it preserves, on which space, and for which arithmetic subset; passing finitely many local tests or observing an attracting cycle does not supply that statement.

Background on the M-curve convention: H. Darmon, *Faltings plus epsilon, Wiles plus epsilon, and the Generalized Fermat Equation*, September 9, 2007 transcription of a 1997 lecture, [PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/04.Aisenstadt-prize/paper.pdf), especially the marked-curve definition. The characteristic calculation and weighted identity above are supplied with their own derivations. No claim of novelty is made.
