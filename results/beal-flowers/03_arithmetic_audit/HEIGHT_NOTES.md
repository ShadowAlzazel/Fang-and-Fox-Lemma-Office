# Stage 03: rational heights and the bounded-sphere control

These are new exact-arithmetic experiments for the uploaded beta Belyi--Newton
family. They do not establish a Beal obstruction or a uniform height gap.

Run `python height_lab.py` with Python 3.11+. No external libraries are needed.
The default output is `height_results.json` next to the script. Importable APIs
are `beta_coeffs`, `primitive_lift`, `height_certificate`, `orbit_height`, and
`local_sphere_audit`.

## The lift, with scale recorded

Let `d=x+y-1`, let `B(X,Y)=Y^d beta(X/Y)`, and write `t=a/b` in lowest terms,
with `b>0`. An integer homogeneous lift is

\[
F=b(XB_X-B)+aY^d,\qquad G=bYB_X.
\]

The script divides a common integer content from all coefficients. The
projective map stays the same; local homogeneous Green functions change under
such scalar choices. The integer arrays in the results list coefficients of
`X^i Y^(d-i)` in ascending `i`.

## A computable global error bound

Exact rational Gaussian elimination supplies homogeneous integer forms
`A,B0,C,E` of degree `d-1` and an integer `D>0` satisfying

\[
AF+B_0G=DY^{2d-1},\qquad CF+EG=DX^{2d-1}.
\]

The script checks both identities coefficient by coefficient. Set

\[
M=\max(\lVert F\rVert_1,\lVert G\rVert_1),\quad
L=\max(\lVert A\rVert_1+\lVert B_0\rVert_1,
        \lVert C\rVert_1+\lVert E\rVert_1),\quad K=\max(L,M).
\]

For primitive integer coordinates `(r,s)`, put `H=max(|r|,|s|)` and
`g=gcd(F(r,s),G(r,s))`. The two identities imply `g` divides `D`, since `r,s`
are coprime. They also imply

\[
DH^d/L\le\max(|F(r,s)|,|G(r,s)|)\le MH^d.
\]

Dividing by `g` gives the exact integer inequalities

\[
H^d\le L H_{\mathrm{next}},\qquad H_{\mathrm{next}}\le M H^d.
\]

Thus `|h(N(P))-d h(P)| <= log(K)`, and telescoping yields the rigorous
symbolic enclosure

\[
\left|\widehat h_N(P)-\frac{h(N^n(P))}{d^n}\right|
\le\frac{\log K}{(d-1)d^n}.
\]

The script verifies the two integer inequalities on every computed iterate.
It can certify positivity without approximate logarithms:
`H_n^(d-1)>K` makes the lower endpoint strictly positive. All displayed
logarithms and interval endpoints are ordinary floating approximations; the
exact identities and symbolic logarithmic bound are the certificate.

## Positive height is already generic on the actual Beal interval

For rational `0<t<1` other than `t=beta(w)`, the established strict Newton
monotonicity from `w=(x-1)/(d-1)` produces infinitely many distinct rational
iterates. None reaches the limiting root exactly. The canonical-height
comparison and Northcott finiteness then imply `hat_h_N(w)>0`.

This assertion holds for **all** rational parameters in that interval except
the fixed-seed parameter. It does not single out primitive Beal triples.
At `t=beta(w)`, the seed is exactly fixed and its canonical height is zero.

## The bounded affine sphere has nonzero local homogeneous Green function

Assume `p>d` and `v_p(t)=-h<0`. For the rational lift

\[
\mathcal F=(XB_X-B+tY^d,\,YB_X),
\]

the input `(w,1)` has unit coordinates. Its first image has maximum `p`-adic
norm `p^h`. On all later affine iterates the norm stays `p^h`, while the norm
of the **homogeneous vector** is raised to the `d`th power at each step.
Consequently

\[
G_{\mathcal F,p}(w,1)=\frac hd\log p.
\]

For the primitive integer lift used here, its scalar differs from
`mathcal F` by `b/content` with `p`-valuation `h`. Therefore

\[
G_{(F,G),p}(w,1)=
\left(\frac hd-\frac h{d-1}\right)\log p
=-\frac{h}{d(d-1)}\log p.
\]

The script checks the exact finite local coefficients by tracking the
`p`-valuations of the common homogeneous factors removed during rational
reduction. Negative local values are allowed: the lift and normalization
matter, and the global height is obtained only after all places are combined.

Both `t=5/1331` and `t=6/1331` for `(x,y)=(3,3)` have the same sphere valuation
`-3` at `p=11` and the same rational-lift local Green value `(3/5) log(11)`.
They have different initial rational orbits. The computed global enclosures
overlap, so this experiment does not certify their limiting heights differ.

## Five-step results

The following centers and radii are rounded displays of the exact symbolic
enclosures in the JSON.

| Control | `(x,y)` | `t` | `h(N^5(w))/d^5` | Symbolic radius, approximately |
|---|---|---|---:|---:|
| Primitive exponent-2 equality | `(2,3)` | `169/512` | 2.447503726 | 0.00821 |
| Its changed parameter | `(2,3)` | `-169/343` | 1.705450553 | 0.00796 |
| Certified four-cycle control | `(2,3)` | `-37/20` | 1.908895357 | 0.00529 |
| Nonprimitive equality | `(3,3)` | `1/9` | 1.041276622 | 0.00108 |
| Exact fixed-seed collision | `(3,3)` | `1/2` | 0.000221807 | 0.000888 |
| Nonprimitive equality | `(3,4)` | `1/8` | 1.746065074 | 0.000455 |
| Its changed parameter | `(3,4)` | `8` | 1.374019280 | 0.000382 |
| Synthetic sphere control A | `(3,3)` | `5/1331` | 2.019669072 | 0.00230 |
| Synthetic sphere control B | `(3,3)` | `6/1331` | 2.019932479 | 0.00230 |

The exact fixed-seed case has limiting height zero, despite its positive
finite approximant. All eight other controls have a strictly positive
canonical-height lower bound certified by an integer comparison. Positive
height occurs for both the primitive exponent-2 control and the nonprimitive
Beal equalities.

These are the resultant/Bézout data of the displayed lift. No minimal
resultant, minimization over `PGL_2`, or new global height-gap theorem is
claimed.
