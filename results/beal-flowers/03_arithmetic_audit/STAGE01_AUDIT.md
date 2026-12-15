# Independent audit of the supplied Beal Stage 01

This audit preserves the useful two-anchor polynomial construction while separating exact identities, local arithmetic, and conclusions that need revision. The supplied script was inspected and run unchanged; every assertion passed. It checks selected identities and examples, rather than every theorem for all parameters.

## Algebra that survives

For `x,y >= 2`, put `d=x+y-1` and

\[
\beta'(T)=K T^{x-1}(1-T)^{y-1},\qquad
w=\frac{x-1}{d-1}.
\]

The integer coefficient formula, reflection identity, Newton derivative identity, and displayed polynomial discriminant are correct. The monotone convergence proof on `0<t<1` is also correct. The degree of the Newton map is exactly `d` for `t != 0,1`.

## The critical-point collision

There is one distinguished non-pole critical seed `w`, independent of `t`. It is a *distinct non-root* critical point only when `t != beta(w)`.

At `t=beta(w)`, `w` is a simple root of `P=beta-t` and `beta''(w)=0`. Since `beta'''(w) != 0`, the Newton expansion is

\[
N(w+h)=w+\frac{\beta'''(w)}{3\beta'(w)}h^3+O(h^4).
\]

Thus this root has local degree three and critical multiplicity two; `N''(w)=0`. The other `d-1` roots each have critical multiplicity one. The poles contribute `x-2` and `y-2`. The ledger still totals `2d-2`, but counting `d` distinct simple root-critical points plus a distinct free point is incorrect at the collision.

For `(x,y,t)=(3,3,1/2)`, the exact third derivative is `N'''(1/2)=-32`.

## The quotient need not be a field

The separable algebra `Q[T]/(beta-t)` is a product of number fields unless irreducibility has been established. For example,

\[
\beta_{3,3}(T)-\tfrac12
=(T-\tfrac12)(6T^4-12T^3+4T^2+2T+1).
\]

This parameter occurs in the exact nonprimitive Beal control `8^3+8^3=4^5`. A Dedekind zeta construction must choose an irreducible factor or use the product of the factor-field zeta functions. The roots need not all be conjugates of one field.

For general nonmonic `Q(T)=C^z beta(T)-A^x`, a root need not be integral. Therefore the displayed formula involving `[O_K:Z[theta]]` is not available without first choosing an integral generator/order. The polynomial discriminant formula itself remains valid.

## Ramification: repair the proof, retain the tame result

Assume an exact primitive equality. A prime dividing any two bases divides the third, so `gcd(A,B,C)=1` implies the bases are pairwise coprime.

For `p>d` dividing `A`, the reduction `f_A(U) mod p` has degree `x`, while the characteristic-zero polynomial has degree `d`. Its separability describes the `x` roots in the cluster at zero; degree drops, so this observation alone does not account for the other roots. To complete the argument: factor `beta(T)=T^x R(T)`. Modulo `p`, `R` has degree `d-x`, has no roots at zero or one, and its roots are simple because `beta'` has roots only at zero and one. The nonzero cluster is therefore unramified by Hensel lifting. The zero cluster becomes a separable unit binomial after `T=AU`, hence is also unramified. Reflection handles primes dividing `B`.

For `p>d` dividing `C`, the single Newton-polygon slope and the unit leading coefficient allow a tame extension followed by a separable residual binomial `W^d-unit`. All roots have ramification index

\[
e=d/\gcd(d,zv_p(C)).
\]

If the full polynomial is irreducible of degree `d`, the tame field discriminant exponent is `d-gcd(d,zv_p(C))`. If it is reducible, that formula describes the sum over the factor fields, with each factor degree used separately for its own discriminant. The ramification assertions need this qualification; a Newton polygon alone would usually supply divisibility rather than the exact index without the separable-binomial step.

## The local reduction is useful; the claimed p-adic fractal threshold is not established

The rescaling at a prime `p>d` dividing `A` correctly yields the residue map

\[
g_n(U)=\frac{(n-1)U^n+\alpha}{nU^{n-1}},\qquad n=x,
\]

with `alpha` a unit. The corresponding map at `B` has `n=y`. The quadratic case is Möbius-conjugate to squaring after adjoining `sqrt(alpha)`. For `n>=3`, zero is an additional critical pole of multiplicity `n-2`. This is a genuine change in critical portrait.

However, over the residue field there is no complex absolute value and no complex Julia set. For a characteristic-zero `p`-adic unit lift of `g_n`, use the homogeneous pair

\[
F=(n-1)X^n+\alpha Y^n,\qquad G=nX^{n-1}Y.
\]

When `p>n`, both leading constants and `alpha` are units, and `F,G` have no common projective root modulo `p`: `G=0` forces `X=0` or `Y=0`, at which `F` is nonzero. Therefore `g_n` has good reduction for **every** `n`, including `n>=3`. Its Berkovich Julia set over the completed algebraic closure is the Gauss point, rather than a branched complex fractal. The multiplier `n/(n-1)` at the classical point infinity has `p`-adic absolute value one, not greater than one. The Gauss point's local degree `n` is a separate Berkovich statement.

The original Newton map can have several meaningful reduction vertices. The above does not deny that structure. It does rule out presenting the complex-circle versus complex-fractal picture of the residual formulas as a proved `p`-adic obstruction separating exponent two from Beal.

## The outer-sphere trap and a local homogeneous Green formula

For **any** rational/algebraic parameter with `v_p(t)=-h<0`, `p>d`, and the normalized `p`-adic valuation `v_p(p)=1`, the supplied sphere argument gives

\[
v_p(T_n)=-h\quad(n\ge1),\qquad T_0=w.
\]

It does not require a Beal equality. It validly excludes periodicity of `w` at such a parameter. The consequence that critical-periodic parameters are integral outside primes at most `d` survives.

Bounded affine orbits do **not** determine the local homogeneous escape rate of a rational map. Fix the following degree-`d` homogeneous lift:

\[
\mathcal F_t(X,Y)=\bigl(H(X,Y)+tY^d,\ D(X,Y)Y\bigr),
\]

where `H` homogenizes `T beta'(T)-beta(T)` to degree `d`, and `D` homogenizes `beta'` to degree `d-1`. Put

\[
G_{\mathcal F_t,p}(w,1)=
\lim_{n\to\infty}d^{-n}\log\|\mathcal F_t^{\circ n}(w,1)\|_p.
\]

At the first iterate, the `t` term dominates, so the norm is `p^h`. Thereafter the affine coordinate has norm `p^h`. At a normalized representative `(T_n,1)`, the leading term of `H` has norm `p^{dh}`, strictly exceeding the parameter term, and the second coordinate has norm `p^{(d-1)h}`. Hence a homogeneous vector of norm `p^q` on this affine sphere maps to norm `p^{dq}`. It follows exactly that

\[
\|\mathcal F_t^{\circ n}(w,1)\|_p=p^{h d^{n-1}},\qquad
G_{\mathcal F_t,p}(w,1)=\frac{h}{d}\log p.
\]

For `t=a/b` in lowest terms, the integral lift `b mathcal F_t` changes a local Green value by `log|b|_p/(d-1)`. Thus at a denominator prime,

\[
G_{b\mathcal F_t,p}(w,1)
=-\frac{h}{d(d-1)}\log p.
\]

This negative local value is allowed. The sum over all places defining the global canonical height is independent of multiplying the lift by a nonzero rational constant, by the product formula. Any reported local height must specify the lift and coordinate convention.

## Canonical height positivity on the original real interval is generic

For rational `0<t<1`, the strict convexity/concavity inequalities in Stage 01 imply that if `t!=beta(w)`, every iterate lies strictly between the preceding iterate and the real root. Therefore the seed cannot hit the root in finitely many steps, cannot repeat, and has an infinite rational orbit.

For a degree-at-least-two rational map over `Q`, canonical height zero at a rational point is equivalent to preperiodicity: `h_hat=h+O(1)` and Northcott's finiteness theorem give this implication. Consequently,

\[
\widehat h_{N_t}(w)>0
\quad\text{for every rational }t\in(0,1)\setminus\{\beta(w)\},
\]

while `h_hat=0` at the fixed collision parameter. This is valid but does not distinguish primitive, nonprimitive, near-miss, or non-Beal rational parameters. A quantitative gap or arithmetic inequality needs a further theorem with genuinely arithmetic input.

## Remaining scope qualifications

- For the precursor exponential flower, periodic closure requires the surviving frequencies to be commensurate (rational rank one). Merely having the same set of prime divisors is insufficient; the prime-exponent vectors must be proportional in the required way. The two plotted equality controls have rank at least two and are nonperiodic.
- A generic one-parameter Newton family `N_{f-t}` is still one complex parameter even with many free critical points. The two-anchor construction simplifies the critical-orbit portrait; it does not, by itself, prove uniform control over all exponent signatures.
- Newton basins resemble a Voronoi partition visually, but are not generally nearest-center metric Voronoi cells and need not cover all Fatou components when extraneous attracting cycles occur.
- Forcing a derivative to have two anchors does not automatically give a faithful reduction of arbitrary SAT, four-term equations, or other Diophantine problems into that family. Each arithmetic correspondence needs its own proof.
- No minimal resultant has been computed in this audit. A reduction map or a displayed discriminant is not the minimum resultant over all local coordinate changes.
