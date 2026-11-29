# Beal Flower Journey — Stage 03: Arithmetic Behind the Flower

Date: 2026-11-29. A Black Swan sidetrack continuing the supplied Stages 00–02.

**Result:** the two-anchor Belyi–Newton family is a useful mathematical laboratory. Its coefficient, derivative, discriminant, real-convergence, and outer-sphere calculations survive independent checks. Several stronger interpretations need revision. This addition makes those revisions and carries out the proposed canonical-height experiment with exact rational orbits and explicit error bounds.

Beal remains open. Nothing in this experiment proves Beal, RH, or a complexity-class equality. No RH or GRH assumption is used. The new ZIP contains only this stage; the seven supplied source files and earlier Black Swan experiments are not redistributed.

## 1. The object we retain

For integers `x,y >= 2`, put `d=x+y-1` and

\[
\beta_{x,y}(T)=\sum_{j=0}^{y-1}(-1)^j
 \binom d{x+j}\binom{x+j-1}j T^{x+j},\qquad
N_t(T)=T-\frac{\beta_{x,y}(T)-t}{\beta'_{x,y}(T)}.
\]

Then

\[
\beta'_{x,y}(T)=\frac{d!}{(x-1)!(y-1)!}
 T^{x-1}(1-T)^{y-1},\qquad
w=\frac{x-1}{d-1}.
\]

Away from the poles and fixed roots, `w` is the only possible additional critical seed. At `t=beta(w)`, it coincides with a root, which then has Newton local degree three. This collision must be allowed in the critical-point count.

The beta polynomial itself belongs to the established conservative dynamical Belyi family; see Anderson–Manes–Tobin, Definition 1.2. We make no novelty claim for that construction or for the general Belyi/arithmetic-dynamics route. The present contribution is the reproducible audit and the particular follow-up laboratory.

## 2. What the supplied work contributes, and what needs revision

| Item | Audit result |
|---|---|
| Integer coefficients, reflection, derivative, polynomial discriminant | Retained; exact identities and independent finite checks |
| Monotone Newton convergence for `0<t<1` | Retained, with a fixed seed at `t=beta(w)` |
| One distinct free critical point for every parameter | Qualify the root collision |
| `Q[T]/(beta-t)` is always a field | Replace by a finite separable algebra; factor before choosing a number-field zeta function |
| Tame cancellation at primes `p>d` | Retain after accounting for all root clusters and possible factor fields |
| Degree two versus higher degree in the local `g_n` model | A real change in critical portrait; the claimed Berkovich fractal obstruction is unsupported |
| A complex pre-transformation creates attractors for the same arithmetic map | A faithful conjugacy preserves cycles and multipliers; replacing the parameter selects another map |
| A terminal numerical recurrence is an attracting cycle or Mandelbrot copy | Require stronger numerical checks; a copy needs a separate mathematical argument |
| Product formula forbids an integral multiplier attracting at one embedding | All archimedean conjugates must be controlled |

Full derivations and corrections appear in [STAGE01_AUDIT.md](STAGE01_AUDIT.md) and [STAGE02_AUDIT.md](STAGE02_AUDIT.md). They are part of this stage, rather than edits to the supplied originals.

### A useful distinction between three transformations

For an invertible Möbius transformation `M`:

| Operation | Formula | What is preserved |
|---|---|---|
| Change the state coordinate | `M o N_t o M^-1`, seed `M(w)` | Orbits, periods, cycle multipliers |
| Change the displayed parameter coordinate | `u=M(t)`, displayed family `N_(M^-1(u))` | The selected arithmetic map |
| Replace the parameter | `N_(M(t))`, beta unchanged | A new parameter choice; an arithmetic correspondence must be proved |

For example, with `M(T)=iT`, `(x,y,t)=(3,3,1/9)`, the conjugated first iterate is `i*79/270`. Parameter replacement gives `7/30+i*8/135`. These are different operations. A rotated flower can be a faithful view without creating a new attractor.

### Two exact controls that catch information loss

For the near miss `5^3+6^3-7^3=-2`, set `u=125/343` and `v=216/343`. Then `u+v-1=-2/343`. Its actual cross-ratio transform is

\[
-u/(1-u)=-125/218,
\]

whereas `-A^x/B^y=-125/216`. They agree only on the equality locus. A near-miss experiment must retain the second coordinate or the equality defect.

For `(x,y,t)=(3,3,1/2)`:

\[
\beta_{3,3}(T)-\tfrac12
=(T-\tfrac12)(6T^4-12T^3+4T^2+2T+1).
\]

This parameter occurs at `8^3+8^3=4^5`. Thus the quotient is not a field even for a genuine, nonprimitive Beal equality. The associated zeta object would be a product of factor-field Dedekind zeta functions unless a specific factor is chosen.

## 3. A golden-ratio callback with arithmetic consequences

Let `phi=(1+sqrt(5))/2`. The algebraic integer

\[
\lambda=\phi^{-2}=\frac{3-\sqrt5}{2}\approx0.381966
\]

has minimal polynomial `L^2-3L+1` and conjugate `phi^2≈2.618034`. Its norm is one. It contracts in one real embedding while expanding in the other, consistently with the product formula. This is a control on the proposed multiplier argument, not a claim that this particular number is the multiplier of a cycle in this family.

A contradiction route using an integral multiplier would need attraction at **every** archimedean conjugate, or another inequality controlling the expanding places. Attraction in the one plotted complex embedding is insufficient.

## 4. The p-adic picture we can actually prove

The local model

\[
g_n(U)=\frac{(n-1)U^n+\alpha}{nU^{n-1}}
\]

has a special quadratic conjugacy to squaring. For `n>=3`, zero becomes an additional critical pole. However, for unit `alpha` and `p>n`, its homogeneous pair

\[
((n-1)X^n+\alpha Y^n,\ nX^{n-1}Y)
\]

has no common projective zero modulo `p`, so it has good reduction. By Benedetto, Proposition 6.23, its Berkovich Julia set is the Gauss singleton. This holds for both `n=2` and `n>=3`.

The complex Newton-basin images in the supplied explorer visualize these formulas using the complex absolute value. They do not render a p-adic Berkovich Julia set. The original degree-`d` map can still have interesting reduction vertices; the local model alone does not establish the proposed exponent-two obstruction.

![Complex basins and exponential flowers](stage03_flowers.png)

### A bounded sphere can still have homogeneous growth

Take `p>d` with `v_p(t)=-q<0`. With `T_0=w`, the exact outer-sphere argument gives

\[
v_p(T_n)=-q\quad(n\ge1).
\]

It applies to every such parameter, independently of Beal. It excludes periodicity of the distinguished seed and supports the integrality restriction on critical-periodic parameters. It does not force the orbit to be impossible.

Fix a specific rational-coefficient homogeneous lift:

\[
\mathcal F_t(X,Y)=
\left(XB_X-B+tY^d,\ YB_X\right),\qquad
B(X,Y)=Y^d\beta(X/Y).
\]

At `(w,1)`, the first iterate has p-adic norm `p^q`. The leading terms dominate thereafter, giving exactly

\[
\|\mathcal F_t^{\circ n}(w,1)\|_p=p^{q d^{n-1}},\qquad
G_{\mathcal F_t,p}(w,1)=\frac qd\log p.
\]

For `t=a/b` in lowest terms, multiplying the lift by `b` changes this local value to

\[
G_{b\mathcal F_t,p}(w,1)=-\frac{q}{d(d-1)}\log p.
\]

Both formulas refer to the same affine orbit. Local lift values depend on normalization; their global sum is independent of multiplying the lift by a nonzero rational number. The proof and exact finite checks are in `STAGE01_AUDIT.md` and `audit_exact_checks.py`.

## 5. The next experiment, completed: canonical heights

For reduced integers `(r,s)`, let `h(r:s)=log max(|r|,|s|)`. We compute

\[
\widehat h_{N_t}(w)=\lim_{n\to\infty}\frac{h(N_t^{\circ n}(w))}{d^n}.
\]

`height_lab.py` constructs a primitive integer homogeneous lift, performs exact integer iteration with gcd cancellation, and supplies exact Bézout identities. They give a computable integer `K>=1` such that

\[
\left|\widehat h_{N_t}(w)-\frac{h(N_t^{\circ n}(w))}{d^n}\right|
\le\frac{\log K}{(d-1)d^n}.
\]

The rational arithmetic, Bézout vectors, and positivity tests are exact. The displayed logarithms and interval endpoints use floating-point approximations. `HEIGHT_NOTES.md` proves the bound; the JSON retains its exact integer data.

| Control | Map parameter | Five-iterate height approximant | Symbolic error bound, approximately |
|---|---|---:|---:|
| Primitive exponent-two equality `13^2+7^3=2^9` | `(2,3),169/512` | 2.447504 | 0.008212 |
| Nonprimitive equality `3^3+6^3=3^5` | `(3,3),1/9` | 1.041277 | 0.001075 |
| Nonprimitive equality `7^3+7^4=14^3` | `(3,4),1/8` | 1.746065 | 0.0004555 |
| Certified four-cycle control | `(2,3),-37/20` | 1.908895 | 0.005288 |
| Distinguished seed is a fixed root | `(3,3),1/2` | 0.0002218 | 0.0008883 |

The last limiting height is exactly zero because the seed is fixed. Eight of the nine controls have strictly positive canonical height certified by the exact integer inequality `H_n^(d-1)>K`. This is a finite experiment, with no uniform exponent bound.

![Global heights and local homogeneous growth](stage03_heights.png)

### A general result explaining the positive heights

For every rational `0<t<1`, except `t=beta(w)`, the strict monotonicity proof places each Newton iterate strictly between the preceding iterate and the root. It never reaches the root or repeats, so the rational orbit is infinite. The height comparison then implies

\[
\widehat h_{N_t}(w)>0.
\]

For completeness: if the canonical height were zero, the error bound would bound the heights of every orbit point by `log(K)/(d-1)`. There are only finitely many reduced rational points of bounded height, forcing a repetition. This contradicts strict monotonicity.

Thus positivity occurs throughout the rational interval, including parameters unrelated to a Beal equality. A useful next height theorem must quantify an arithmetic distinction; positivity alone cannot supply it.

## 6. One attracting cycle, now certified

For `(x,y,t)=(2,3,-37/20)`, iteration at 100 decimal digits finds a period-four cycle with multiplier

\[
\lambda\approx0.0911998754932011306174083908373.
\]

`audit_dynamics.py` checks its numerical closure, multiplier, and separation from roots. We then upgrade this observation to an exact proof in `cycle_certificate.py`, using only standard-library rational arithmetic:

1. Start with a rational interval of radius `10^-10` centered at `0.33140686692482876036`.
2. Use exact interval derivative bounds and the mean value theorem to enclose four Newton images. Each domain avoids the poles.
3. The fourth image lies strictly inside the starting interval, with a contraction constant strictly less than `0.091199880374`.
4. The first four intervals are pairwise disjoint and exclude polynomial roots. Banach's theorem proves an attracting non-root orbit of **least period four**.
5. Exact interval iteration from the distinguished seed `w=1/3` enters the certified basin after **28 steps**.

This proves an actual dynamical result. It does not establish a Mandelbrot copy. The parameter is an arbitrary rational choice, with no Beal correspondence asserted.

There is a particularly instructive same-orbit control: `p=5>d=4` and `v_5(-37/20)=-1`. The first iterate is exactly `-899/960`, and the outer-sphere theorem gives `v_5(N_t^n(w))=-1` for every `n>=1`. Thus **complex attraction to this four-cycle and permanent p-adic sphere trapping coexist for the same distinguished orbit**. The rational-lift local Green value is `(1/4)log(5)`, while the denominator-cleared value is `-(1/12)log(5)`. The global height is positive. These facts are mutually consistent.

![Certified cycle and its complex conjugate view](stage03_cycle.png)

The right-hand image uses the genuine state conjugacy `M(T)=(T-i)/(T+i)` with inverse `M^-1(u)=i(1+u)/(1-u)`. It carries the real cycle to four points on the unit circle, with exactly the same multiplier. This implements the proposed complex pre-transformation and pullback for a concrete cycle, while keeping its arithmetic scope explicit.

The supplied precursor also proposes reading a Frey-curve conductor/discriminant discrepancy from L-function petal density. That suggested visual discriminator has not been derived or tested here; it remains a research question, rather than a consequence of the exact beta-polynomial identities.

The same audit reproduces false attracting labels in the supplied classifier: `(2,3,-2.072475)` is labelled period 27 despite its own computed multiplier magnitude exceeding three. Finite unresolved trajectories should remain unresolved; a large finite excursion is not a proof of divergence for a rational Newton map.

## 7. What would advance the contradiction route

The proposed map is not yet a bijection from integer sextuples to flowers. With `L=lcm(x,y,z)`, the weighted scaling

\[
(A,B,C)\mapsto(k^{L/x}A,\ k^{L/y}B,\ k^{L/z}C)
\]

preserves the equation, the signature, and `t=A^x/C^z`, while changing the common divisor. For example, `13^2+7^3=2^9` and `6656^2+448^3=8^9` give the identical `(2,3),t=169/512` map, with base gcds one and eight. This is an exponent-two control demonstrating information loss; it is not a Beal counterexample. A hypothetical primitive Beal solution would likewise share its flower with its nonprimitive weighted scalings. This does not prohibit a dynamical proof, but it specifies what a claimed bijection would need to retain.

1. Retain exact arithmetic data alongside the flower: `(x,y,z)`, the rational parameter, equality defect, and valuations. A genuine bijection must specify its inverse and what happens to positive integers and coprimality.
2. Study the **unchanged** arithmetic map in complex Möbius coordinates. Its cycle multipliers and canonical height under algebraic conjugacy remain invariants when the point is transformed too.
3. Formulate a quantitative inequality involving those data that hypothetical primitive Beal solutions would violate. Test it against every exponent-two and nonprimitive equality before pursuing a proof.
4. For the zeta route, factor the specialized Belyi polynomial first. Compute factor-field discriminants or Euler factors; require a specific arithmetic implication before treating flower shape as an obstruction.

We have not computed minimal resultants over all local coordinate changes. `resultant_ledger.py` computes ordinary homogeneous resultants of the chosen primitive lifts and verifies them against an independent exact determinant. Its values are model-dependent ledgers, not minimal-resultant or canonical-height-gap theorems.

## Reproduce

Python 3.11+ suffices for the exact arithmetic. Run from this directory:

```bash
python3 audit_exact_checks.py
python3 audit_dynamics.py
python3 cycle_certificate.py
python3 height_lab.py
python3 resultant_ledger.py
python3 -m pip install -r requirements-visuals.txt
python3 plot_stage03.py
```

`mpmath` enables the optional 100-digit numerical attractor check. NumPy and Matplotlib are used only for figures. The height program accepts `--iterations` and `--bit-cap`; reaching the cap reports `BIT_CAP` and preserves the last completed iterate. No finite cap is treated as a mathematical conclusion.

`INPUTS.json` records the seven supplied filenames and SHA-256 hashes. The original scripts were run unchanged and both HTML inline scripts passed syntax checking. No browser rendering test is claimed. `NEW_FILES.json` inventories only newly added files and their hashes, excluding itself.

## Primary sources

- Anderson, Manes, Tobin, [Some Applications of Dynamical Belyi Polynomials](https://doi.org/10.1007/s44007-024-00108-y), 2024, especially Definition 1.2. This establishes prior art for the conservative Belyi polynomial family, not the Beal obstruction claims in the supplied notes.
- Benedetto, [Non-Archimedean Dynamics in Dimension One](https://swc-math.github.io/aws/2010/2010BenedettoNotes-09Mar.pdf), 2010 AWS notes, Proposition 6.23. Good reduction gives a singleton Berkovich Julia set.
- Call and Silverman, [Canonical heights on varieties with morphisms](https://www.numdam.org/item/CM_1993__89_2_163_0/), 1993. Background reference for canonical heights; this stage supplies its own elementary rational-map error-bound proof.
- McMullen, [The Mandelbrot set is universal](https://people.math.harvard.edu/~ctm/home/text/papers/muniv/muniv.pdf), Theorem 1.1. Bifurcation loci contain copies of generalized Mandelbrot boundaries under the theorem's hypotheses. This does not certify a particular numerical picture or arithmetic implication.
- [Beal Bank's conjecture page](https://www.bealbank.com/who-we-are/our-founder/the-beal-conjecture/), checked 2026-11-29: the conjecture remains unsolved.
