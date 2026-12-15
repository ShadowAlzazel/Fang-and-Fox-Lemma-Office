# Fang and Fox Beal Journey — formula catalog

This catalog records the formulas used or proposed during Stages 00–03, with their conditions and current status, for the Fang and Fox result collection. The Black Swan/Fleurdelys lineage is preserved in the [idea atlas](IDEA_ATLAS.md). This is a mathematical index to the material, not a new proof of Beal or a Lean formalization.

**Notation.** `A,B,C` are positive bases; `x,y,z` are exponents. The beta–Newton construction allows integer `x,y>=2` for controls, whereas Beal requires all three exponents greater than two. Put `d=x+y-1`. Use `κ` for the beta normalization constant and `K_h` for the height error integer, so those unrelated constants do not share a symbol here. Derivatives are in the state coordinate unless stated otherwise. Natural logarithms are used for heights.

## F01. The arithmetic equality and exact residual

**Status: conjecture plus exact definitions.**

\[
A^x+B^y=C^z,\qquad x,y,z>2,
\qquad R=A^x+B^y-C^z.
\]

Beal asserts that `R=0` forces `gcd(A,B,C)>1`. On an exact equality, a prime dividing any two bases divides the third. Consequently a primitive equality has pairwise coprime bases. That pairwise conclusion does not follow from the gcd of an arbitrary triple being one when the equality is absent.

## F02. Normalization and equality defect

**Status: exact.**

\[
u=\frac{A^x}{C^z},\qquad v=\frac{B^y}{C^z},\qquad
\delta=u+v-1=\frac{R}{C^z}.
\]

On the equality locus, `t=u`, `v=1-t`, and `0<t<1`. For near misses, retain `v` or `δ`. The substitutions involving `1-t` otherwise use an equality not satisfied by the data.

## F03. Signature geometry

**Status: background geometry; no new finiteness theorem proved here.**

\[
\chi(x,y,z)=\frac1x+\frac1y+\frac1z-1.
\]

Positive, zero, and negative values distinguish spherical, Euclidean, and hyperbolic triangle regimes. Beal signatures have `χ<=0`, with equality only at `(3,3,3)`. Fixed-signature finiteness in the hyperbolic regime, as cited in the original notes, does not assert zero solutions and does not provide uniformity in all exponent triples.

## F04. The direct exponential flower

**Status: exact construction; visual/arithmetic discriminator unproved.**

\[
F(s)=A^{xs}+B^{ys}-C^{zs},\qquad
F(1)=R.
\]

Using positive real logarithms of the bases,

\[
F(1+i\tau)=A^x e^{i\tau x\log A}
+B^y e^{i\tau y\log B}
-C^z e^{i\tau z\log C}.
\]

The corresponding Newton parameter family proposed in the precursor is

\[
\mathcal N_c(s)=s-\frac{F(s)-c}{F'(s)},\qquad
\mathcal N'_c(s)=\frac{(F(s)-c)F''(s)}{F'(s)^2},
\]

where denominators are nonzero. Zeros of `F''` can provide additional critical seeds. Neither this formula nor a root basin by itself detects integrality of the bases.

## F05. Frequency rank and periodic closure

**Status: exact condition with degeneracies handled separately.**

For surviving nonzero frequencies `ω_j` in a finite exponential sum, a common period `P>0` requires

\[
P\omega_j\in2\pi\mathbb Z\quad\text{for every surviving frequency.}
\]

In the nondegenerate case this is commensurability, or rational rank one. Equal prime supports do not suffice. Pairwise coprime bases greater than one give rationally independent logarithms by unique factorization. A base one contributes frequency zero; equal frequencies or canceled terms must first be combined.

## F06. Frey-curve and L-function route

**Status: proposed arithmetic attachment; no petal-density theorem.**

\[
E:\quad Y^2=X(X-A^x)(X+B^y).
\]

For a good-reduction prime, the standard local factor uses

\[
a_p=p+1-\#E(\mathbb F_p),\qquad
L_p(E,s)^{-1}=1-a_p p^{-s}+p^{1-2s}.
\]

Bad-prime factors require their appropriate local definitions. The proposed flower is a trace `L(E,1+iτ)` in the conventional elliptic-curve normalization. The precursor suggests using conductor/discriminant arithmetic to distinguish triples. No assertion equating petal density with a Beal obstruction has been derived. Model and minimal discriminants must be distinguished.

## F07. The beta–Belyi polynomial

**Status: exact; established conservative dynamical Belyi family.**

\[
d=x+y-1,\qquad
\kappa=\frac{d!}{(x-1)!(y-1)!},
\]

\[
\beta_{x,y}(T)=\kappa\int_0^T u^{x-1}(1-u)^{y-1}\,du
=\sum_{j=0}^{y-1}(-1)^j
\binom d{x+j}\binom{x+j-1}j T^{x+j}\in\mathbb Z[T].
\]

The integral expression is a polynomial antiderivative with the stated value at zero. The leading coefficient and lowest coefficient are

\[
a_d=(-1)^{y-1}\binom{d-1}{y-1},\qquad
c_x=\binom d x=\frac\kappa x,\qquad
d a_d=(-1)^{y-1}\kappa.
\]

## F08. Beta derivatives, boundaries, and reflection

**Status: exact.**

\[
\beta'(T)=\kappa T^{x-1}(1-T)^{y-1},\qquad
\frac{\beta''(T)}{\beta'(T)}
=\frac{x-1}{T}-\frac{y-1}{1-T}
=\frac{(x-1)-(d-1)T}{T(1-T)},
\]

where the displayed quotient excludes the anchors.

\[
\beta_{x,y}(0)=0,\qquad\beta_{x,y}(1)=1,\qquad
1-\beta_{x,y}(T)=\beta_{y,x}(1-T).
\]

## F09. Low-degree examples

**Status: exact.**

\[
\begin{aligned}
\beta_{2,2}(T)&=3T^2-2T^3,\\
\beta_{2,3}(T)&=6T^2-8T^3+3T^4,\\
\beta_{3,3}(T)&=10T^3-15T^4+6T^5,\\
\beta_{3,4}(T)&=20T^3-45T^4+36T^5-10T^6,\\
\beta_{5,3}(T)&=21T^5-35T^6+15T^7.
\end{aligned}
\]

## F10. Newton map and distinguished seed

**Status: exact for `t!=0,1`.**

\[
P_t(T)=\beta(T)-t,\qquad
N_t(T)=T-\frac{\beta(T)-t}{\beta'(T)},\qquad
w=\frac{x-1}{d-1}.
\]

The map has degree `d`. The seed `w` is the only possible additional non-pole critical location outside fixed roots. The poles at zero and one have orders `x-1` and `y-1`, contributing critical multiplicities `x-2` and `y-2`. Infinity is fixed with multiplier `d/(d-1)` in its local reciprocal coordinate; this is repelling over the complex absolute value.

If `t!=beta(w)`, the `d` root-critical points are simple and distinct from `w`. At `t=beta(w)`, that seed coincides with one root and has critical multiplicity two. The total multiplicity remains `2d-2`.

## F11. The critical-root collision

**Status: exact correction.**

At `t=beta(w)`, `beta'(w)!=0`, `beta''(w)=0`, and

\[
N_t(w+h)=w+\frac{\beta'''(w)}{3\beta'(w)}h^3+O(h^4).
\]

For `(x,y,t)=(3,3,1/2)`, `w=1/2`, `N''(w)=0`, and `N'''(w)=-32`. The seed is fixed and its canonical height is zero.

## F12. The m-anchor identity

**Status: exact polynomial identity; applications require separate reductions.**

\[
f'(T)=c\prod_{i=1}^m(T-a_i)^{e_i}
\quad\Longrightarrow\quad
\frac{f''(T)}{f'(T)}=\sum_{i=1}^m\frac{e_i}{T-a_i}.
\]

After multiplication by the distinct-anchor denominator, the numerator has degree at most `m-1`. Thus there are at most `m-1` additional non-pole critical locations in the Newton family, allowing collisions. This does not prove a faithful reduction from another arithmetic problem or a uniform bound in the degree.

## F13. Anchor-form derivative and cycle multiplier

**Status: exact away from poles.**

\[
N'_t(T)=\frac{(\beta(T)-t)\beta''(T)}{\beta'(T)^2}
=\bigl(T-N_t(T)\bigr)
\frac{(d-1)(w-T)}{T(1-T)}.
\]

For a finite `k`-cycle avoiding the poles,

\[
\lambda=(N_t^{\circ k})'(T_0)
=(d-1)^k\prod_{j=0}^{k-1}
\frac{(T_j-T_{j+1})(w-T_j)}{T_j(1-T_j)},
\quad T_k=T_0.
\]

The cycle points depend on `t`, despite the latter product having no explicit parameter symbol. Fixed polynomial roots are always superattracting; the search for an additional non-root cycle must distinguish them.

## F14. Pole-landing thresholds and corrected table

**Status: exact.**

\[
N_t(w)=w+\frac{t-\beta(w)}{\beta'(w)},\qquad
t^- =\beta(w)-w\beta'(w),\qquad
t^+=\beta(w)+(1-w)\beta'(w).
\]

Then `N_(t^-)(w)=0`, `N_(t^+)(w)=1`, with `t^-<0<1<t^+`.

| `(x,y)` | `w` | `beta(w)` | `beta'(w)` | `t^-` | `t^+` |
|---|---:|---:|---:|---:|---:|
| `(2,3)` | `1/3` | `11/27` | `16/9` | `-5/27` | `43/27` |
| `(3,3)` | `1/2` | `1/2` | `15/8` | `-7/16` | `23/16` |
| `(3,4)` | `2/5` | `1424/3125` | `1296/625` | `-1168/3125` | `5312/3125` |
| `(3,5)` | `1/3` | `313/729` | `560/243` | `-247/729` | `1433/729` |

## F15. Three distinct coordinate operations

**Status: exact distinction.**

\[
\widetilde N_t=M\circ N_t\circ M^{-1},\qquad
\widetilde w=M(w)
\]

is state conjugacy. It preserves cycle periods and multipliers. If `M` is algebraic, the canonical height also satisfies `hhat_(MNM^-1)(M(P))=hhat_N(P)` with normalized number-field heights.

\[
u=M(t),\qquad\mathcal N_u=N_{M^{-1}(u)}
\]

is parameter relabeling. In contrast, `N_(M(t))` with the beta polynomial held fixed is a different parameter selection.

The concrete test at `(3,3,t=1/9)` is

\[
N_{1/9}(1/2)=79/270,\qquad
N_{i/9}(1/2)=7/30+(8/135)i.
\]

For `M(T)=iT`, the genuine state-conjugate first iterate is `i*79/270`.

## F16. Anharmonic and omega Möbius maps

**Status: exact maps; one historical group label corrected.**

\[
t,\quad1-t,\quad\frac1t,\quad\frac1{1-t},\quad
-\frac{t}{1-t},\quad-\frac{1-t}{t}
\]

are the six branch-value cross-ratio coordinates. Denominators must be nonzero. The historical omega view is

\[
M_\omega(t)=\frac{t+\omega}{\omega t+1},\qquad
\omega=e^{2\pi i/3}.
\]

It is not an order-three Möbius map. At the near miss `125+216-343=-2`, the true transform of `t=125/343` is `-125/218`, while the independently formed ratio `-125/216` agrees with it only on the equality locus.

## F17. Real convergence and parity — the supported claims

**Status: exact orbit arguments, with exceptional pole parameters excluded where necessary.**

For `0<t<1`, the seed converges monotonically to the unique root `r` in that interval. If `r!=w`, all inequalities between successive iterates and `r` are strict.

For odd `x` and `t<0`, on `T<0`:

\[
\beta'(T)>0,\qquad\beta''(T)<0.
\]

The seed steps left out of `(0,1)` unless it hits a pole, and enters the negative root's monotone regime. Reflection treats odd `y` and `t>1`. Thus odd–odd pairs have no additional attracting critical cycle at ordinary real parameters covered by the argument.

For even `x`, odd `y`, and `t<0`, `beta(T)>=0` on the real line. There are no real roots of `beta(T)=t`, so a real orbit cannot converge to a polynomial root. This is not a proof of chaos, a cascade, or a Mandelbrot copy. Mirror statements follow from beta reflection.

For even–even pairs, `t<0` has a unique real root `r>1`, and `t>1` has a unique real root `r<0`. This describes root locations; a complete classification of pole-crossing critical orbits is not supplied by that observation.

## F18. The separable algebra and its zeta object

**Status: exact correction to universal-field language.**

For rational `t!=0,1`,

\[
\mathcal A_t=\mathbb Q[T]/(\beta(T)-t)
\simeq\prod_i K_i
\]

after factorization into distinct irreducibles. It is a single number field only if the specialization is irreducible. A corresponding full-algebra zeta object is `prod_i zeta_(K_i)(s)`, and the proposed critical-line flower is

\[
\tau\longmapsto\prod_i\zeta_{K_i}(\tfrac12+i\tau).
\]

This product trace was proposed, not numerically constructed or proved to be a Beal discriminator in this collection.

The exact example

\[
\beta_{3,3}(T)-\tfrac12
=(T-\tfrac12)(6T^4-12T^3+4T^2+2T+1)
\]

occurs at `8^3+8^3=4^5`. Treating all roots as Galois conjugates within one degree-five field would be incorrect here.

## F19. Polynomial discriminants

**Status: exact.** Define

\[
\epsilon=(-1)^{d(d-1)/2+(x-1)+(y-1)(d-1)}.
\]

Then

\[
\operatorname{Disc}(\beta(T)-t)
=\epsilon d^d\binom{d-1}{y-1}^{d-1}
t^{x-1}(1-t)^{y-1}.
\]

On an exact equality, for `Q(T)=C^z beta(T)-A^x`,

\[
\operatorname{Disc}(Q)
=\epsilon d^d\binom{d-1}{y-1}^{d-1}
A^{x(x-1)}B^{y(y-1)}C^{z(d-1)}.
\]

These are polynomial discriminants. Passing to field discriminants requires the arithmetic of factor fields and an appropriate integral order; a root of nonmonic `Q` need not be integral.

## F20. Tame prime cancellation and the last-base index

**Status: retained local result with repaired root-cluster argument.** Assume an exact primitive integer equality and `p>d`. At primes dividing `A`, write `beta(T)=T^x R(T)` and substitute `T=AU`:

\[
Q(AU)=A^x\bigl(C^zU^xR(AU)-1\bigr).
\]

The zero cluster reduces to a separable unit binomial; the other roots reduce to the simple nonzero roots of `R`. This accounts for all clusters and gives unramified factor fields at such primes. Reflection handles primes dividing `B`.

At `p|C`, put `m=v_p(C)`. The one-slope Newton polygon and the tame residual binomial give

\[
e=\frac d{\gcd(d,zm)}.
\]

If the full specialization is an irreducible degree-`d` field, its local discriminant exponent is `d-gcd(d,zm)`. For the separable product, this formula describes the sum of local discriminant exponents of the factor fields; use each factor's degree when stating its own contribution. If `d|z`, these large last-base primes are also unramified. This does not settle primes at most `d` or uniformity across signatures.

At a prime `p>d` not dividing `ABC`, the original Newton map itself has good reduction: its numerator takes unit values at both derivative anchors, and its degree does not drop. This good-prime statement is separate from the rescaled unit models at primes dividing a base.

## F21. The local pure-power Newton map

**Status: exact local reduction formula with stated prime hypotheses.**

\[
g_n(U)=\frac{(n-1)U^n+\alpha}{nU^{n-1}},\qquad
g'_n(U)=\frac{n-1}{n}\left(1-\frac\alpha{U^n}\right).
\]

At a primitive equality and `p>d` dividing `A`, the rescaling `T=AU` gives `n=x` and unit `alpha=x/(κ C^z)` in the reduction. At a prime dividing `B`, reflection gives `n=y`.

For `n=2`, after adjoining a square root,

\[
M(U)=\frac{U-\sqrt\alpha}{U+\sqrt\alpha},\qquad
M(g_2(U))=M(U)^2.
\]

For `n>=3`, zero is an additional critical pole of multiplicity `n-2`. Over a p-adic field with `p>n` and unit `alpha`, the homogeneous forms

\[
((n-1)X^n+\alpha Y^n,\ nX^{n-1}Y)
\]

have no common root modulo `p`, giving good reduction and a singleton Berkovich Julia set. The complex Julia pictures of these formulas are a different absolute-value setting. The classical infinity multiplier `n/(n-1)` has p-adic absolute value one under these hypotheses.

## F22. Outer-sphere trapping and critical-periodic integrality

**Status: exact for arbitrary rational parameters satisfying the condition.** Let `p>d`, `q=-v_p(t)>0`, and `T_0=w`. Then

\[
v_p(T_n)=-q\quad(n\ge1).
\]

On this sphere, `|N'_t(T_n)|_p=1`. By the polynomial Newton polygon, the roots instead have valuation `-q/d` over an algebraic closure, so the critical orbit sphere is strictly outside their common root sphere. Rescaling to the root radius produces a degree-`d` pure-power Newton residual model after a suitable local extension. This does not transfer a complex Julia-set picture into the p-adic setting.

The first iterate is dominated by `t`; later the leading coefficient `(d-1)/d` is a p-adic unit. Since `v_p(w)=0`, the seed cannot return to itself. Consequently a parameter where the distinguished seed is periodic must be integral at every prime greater than `d`.

This is a statement about periodicity of that seed. It does not say that root fixed points cease to be superattracting, and it does not by itself rule out complex attraction to an additional cycle.

## F23. Specified homogeneous lifts

**Status: exact.** Put

\[
B(X,Y)=Y^d\beta(X/Y),\qquad
\mathcal F_t=(XB_X-B+tY^d,\ YB_X).
\]

For `t=a/b` reduced, `b>0`, an integer lift is

\[
F=b(XB_X-B)+aY^d,\qquad G=bYB_X.
\]

The program removes the common scalar content from all coefficients. In the stored integer arrays, index `i` is the coefficient of `X^iY^(d-i)`. A global scalar change preserves the projective map but changes individual local Green values.

## F24. Homogeneous local Green values

**Status: exact formula and finite exact checks.** For the rational lift just specified,

\[
G_{\mathcal F_t,p}(w,1)
=\lim_{n\to\infty}d^{-n}
\log\|\mathcal F_t^{\circ n}(w,1)\|_p.
\]

Under `p>d` and `q=-v_p(t)>0`,

\[
\|\mathcal F_t^{\circ n}(w,1)\|_p=p^{q d^{n-1}},\qquad
G_{\mathcal F_t,p}(w,1)=\frac qd\log p.
\]

For any nonzero scalar `c`,

\[
G_{c\mathcal F_t,p}(w,1)
=G_{\mathcal F_t,p}(w,1)+\frac{\log|c|_p}{d-1}.
\]

In particular, for the denominator-cleared lift,

\[
G_{b\mathcal F_t,p}(w,1)
=-\frac q{d(d-1)}\log p.
\]

The same formula holds at such denominator primes after primitive integer content removal, since that content is a unit at those primes. The all-place sum is invariant under rational rescaling by the product formula.

## F25. Rational height and its canonical limit

**Status: exact definitions and computable comparison.** For coprime integers `r,s`,

\[
h(r:s)=\log\max(|r|,|s|),\qquad
\widehat h_N(P)=\lim_{n\to\infty}d^{-n}h(N^{\circ n}(P)).
\]

The code evaluates a homogeneous lift exactly, divides by `gcd(F(r,s),G(r,s))`, and then computes a finite height approximant. A small positive finite approximant does not imply a positive limiting height.

## F26. Bézout certificate and an explicit height error bound

**Status: exact certificate.** For the primitive integral lift, find integer homogeneous forms of degree `d-1` and `D>0` such that

\[
AF+B_0G=DY^{2d-1},\qquad CF+EG=DX^{2d-1}.
\]

Let

\[
\begin{aligned}
M_h&=\max(\|F\|_1,\|G\|_1),\\
L_h&=\max(\|A\|_1+\|B_0\|_1,\|C\|_1+\|E\|_1),\\
K_h&=\max(L_h,M_h).
\end{aligned}
\]

For primitive input of integer height `H` and reduced output height `H_next`, the gcd cancellation divides `D`, and

\[
H^d\le L_h H_{\rm next},\qquad
H_{\rm next}\le M_h H^d.
\]

Telescoping gives

\[
\left|\widehat h_N(P)-\frac{h(N^{\circ n}(P))}{d^n}\right|
\le\frac{\log K_h}{(d-1)d^n}.
\]

All integer forms and inequalities are stored exactly. Displayed logarithms and decimal interval endpoints are floating-point approximations of this symbolic bound. The exact integer test

\[
H_n^{d-1}>K_h
\]

certifies strictly positive canonical height without trusting approximate logarithms.

## F27. Generic positivity on the rational interval

**Status: exact general result.**

\[
0<t<1,\ t\in\mathbb Q,\ t\ne\beta(w)
\quad\Longrightarrow\quad
\widehat h_{N_t}(w)>0.
\]

Strict monotonicity gives an infinite rational orbit that never reaches the root. If the canonical height were zero, the comparison in F26 would bound all ordinary orbit heights, leaving only finitely many possible reduced rational points and forcing a repetition. At `t=beta(w)`, the seed is fixed and its canonical height is zero. This distinguishes preperiodicity, not Beal primitivity.

## F28. The certified four-cycle and its critical capture

**Status: certified concrete example.**

\[
\beta(T)=6T^2-8T^3+3T^4,\quad t=-37/20,\quad
N_t(T)=T-\frac{\beta(T)+37/20}{12T(1-T)^2}.
\]

An initial interval of radius `10^-10` centered at `0.33140686692482876036` is mapped strictly inside itself by `N_t^4`. Exact derivative bounds give

\[
\sup_{I_0}|(N_t^{\circ4})'|<0.091199880374<1.
\]

The four intervals are pairwise disjoint and avoid poles and polynomial roots, proving least period four and non-root attraction by contraction. The numerical multiplier is approximately `0.0911998754932011306`; the rigorous bound is the interval statement above. Exact interval iteration certifies that the distinguished seed `w=1/3` enters `I_0` after 28 steps.

The complete rational intervals are in [cycle_certificate.json](../03_arithmetic_audit/cycle_certificate.json), with a standalone verifier in [cycle_certificate.py](../03_arithmetic_audit/cycle_certificate.py). This is not a certificate of a Mandelbrot copy or a Beal equality.

## F29. The unit-circle conjugacy and same-orbit p-adic control

**Status: exact formulas with the certified example.**

\[
M(T)=\frac{T-i}{T+i},\qquad
M^{-1}(u)=i\frac{1+u}{1-u},\qquad
\widetilde N_t=M\circ N_t\circ M^{-1}.
\]

Real finite cycle points map to the unit circle and have the same cycle multiplier. At the F28 parameter,

\[
N_t(1/3)=-899/960,\qquad
v_5(N_t^{\circ n}(1/3))=-1\quad(n\ge1).
\]

The very same critical orbit is complex-attracted to the certified cycle and p-adically trapped on a constant-norm sphere. Its rational-lift local Green value is `(1/4)log(5)`; the denominator-cleared one is `-(1/12)log(5)`. Neither fact contradicts the other or the positive global canonical height.

## F30. Ordinary homogeneous resultant of the chosen lift

**Status: explicit exact formula; independent exact determinant checks on nine controls.** For the unnormalized integral lift of F23,

\[
|\operatorname{Res}(F,G)|
=\left|(b\kappa)^d a^{x-1}(a-b)^{y-1}
b(d-1)a_d\right|.
\]

The factorization `G=bκ X^(x-1)(Y-X)^(y-1)Y` reduces the resultant to values of `F` at zero, one, and infinity, namely `a`, `a-b`, and `b(d-1)a_d`, up to irrelevant signs. Removing scalar coefficient content `c` changes the absolute resultant by division by `c^(2d)`.

This is an ordinary resultant of a specified model. It is not the local minimal resultant obtained by minimization over coordinate changes. See [resultant_ledger.py](../03_arithmetic_audit/resultant_ledger.py) and [resultant_results.json](../03_arithmetic_audit/resultant_results.json).

## F31. Product formula and the golden-ratio unit control

**Status: exact arithmetic control.** For nonzero `λ` in a number field, with normalized absolute values and local weights,

\[
\prod_v|\lambda|_v^{n_v}=1.
\]

Let

\[
\phi=\frac{1+\sqrt5}{2},\qquad
\lambda=\phi^{-2}=\frac{3-\sqrt5}{2},\qquad
\lambda'=\phi^2=\frac{3+\sqrt5}{2}.
\]

Then `lambda^2-3lambda+1=0`, `0<lambda<1<lambda'`, and `lambda*lambda'=1`. These are conjugate algebraic units. Contraction at one embedding does not contradict integrality. Contraction at all archimedean embeddings would contradict the product formula for a nonzero integral element. No particular cycle is asserted to have this golden-unit multiplier.

## F32. Weighted scaling and loss of a bijection

**Status: exact.** Put `L=lcm(x,y,z)` and choose integer `k>=2`:

\[
(A,B,C)\mapsto(k^{L/x}A,\ k^{L/y}B,\ k^{L/z}C).
\]

Every powered term is multiplied by `k^L`, so equality, signature, and `t=A^x/C^z` are unchanged. The scaled bases have a common factor. For example,

\[
13^2+7^3=2^9,\qquad 6656^2+448^3=8^9,
\]

give the same `(2,3),t=169/512` map but base gcds one and eight. This is an exponent-two control for information loss. The normalized map alone is not an inverse encoding of the original bases.

## F33. Numerical diagnostics proposed or used

**Status: numerical diagnostics only unless supplemented by a certificate.** A cycle candidate may be tested with a recurrence residual and product multiplier. A finite Lyapunov-style estimate has the form

\[
\frac1m\sum_{j=0}^{m-1}\log|N'_t(T_j)|.
\]

Its interpretation depends on convergence, transients, precision, and the treatment of poles. A positive finite estimate is not a chaos theorem. The original scans do not establish a Feigenbaum scaling law, and a finite nonconvergence label does not establish a Mandelbrot copy. The exact interval certificate F28 is the model for upgrading one numerical observation.

## F34. Exceptional pre-pole parameters

**Status: exact definition; no blanket Mandelbrot-boundary conclusion.** On either exterior real ray, the original notes consider

\[
\mathcal P^\pm=\{t\in I^\pm:\ N_t^{\circ k}(w)\in\{0,1\}
\text{ for some }k\ge1\},\qquad
I^-=(-\infty,0),\quad I^+=(1,\infty).
\]

For the nondegenerate Newton maps, an anchor maps to infinity and infinity is fixed. These exceptional parameters need separate treatment in real convergence statements. The first pole landings are F14. Their presence does not justify certifying an entire nearby Mandelbrot copy from a finite plot.

## Source and implementation map

| Subject | Narrative or implementation |
|---|---|
| Original rationale, zeta/Frey/tiling proposals, proof walls | [Stage 00 original](../00_02_originals/beal_journey_stage_00_precursor_rationale.md) |
| Beta, critical-point identity, discriminants, local models | [Stage 01 original](../00_02_originals/beal_journey_stage_01_derivation_the_gift.md), then [Stage 01 audit](../03_arithmetic_audit/STAGE01_AUDIT.md) |
| Real parity, thresholds, multipliers, cross-ratio views | [Stage 02 original](../00_02_originals/beal_journey_stage_02_log.md), then [Stage 02 audit](../03_arithmetic_audit/STAGE02_AUDIT.md) |
| Exact beta and local-Green checks | [audit_exact_checks.py](../03_arithmetic_audit/audit_exact_checks.py) |
| Numerical regressions and multiplier control | [audit_dynamics.py](../03_arithmetic_audit/audit_dynamics.py) |
| Exact cycle and capture proof | [cycle_certificate.py](../03_arithmetic_audit/cycle_certificate.py) |
| Bézout identities, integer heights, local lift values | [height_lab.py](../03_arithmetic_audit/height_lab.py), [HEIGHT_NOTES.md](../03_arithmetic_audit/HEIGHT_NOTES.md) |
| Ordinary resultants and scaling controls | [resultant_ledger.py](../03_arithmetic_audit/resultant_ledger.py) |
| Basin/flower, height, and unit-circle figures | [plot_stage03.py](../03_arithmetic_audit/plot_stage03.py) |

The source originals and current audit are both preserved so an interesting abandoned or corrected idea is not lost, while its present evidentiary status remains visible.
