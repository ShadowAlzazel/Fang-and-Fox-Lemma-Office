# Eigenvalues, local transport, and holomorphic dynamics

This laboratory separates three constructions which can all produce complex
patterns: a companion-matrix spectrum, root continuation between parameter
fibers, and the stability multiplier of a dynamical cycle. They contain
different information. All exact statements below are elementary identities;
the numerical paths illustrate them.

## A spectrum is a set of roots

Write

\[
P_t(T)=\beta_{x,y}(T)-t,
\qquad d=x+y-1,
\qquad P_t/a_d=T^d+a_{d-1}T^{d-1}+\cdots+a_0.
\]

Use the companion matrix with ones on the superdiagonal and final row
\((-a_0,-a_1,\ldots,-a_{d-1})\). Its characteristic polynomial is
\(P_t/a_d\). At a root \(r\), its right eigenvector is
\(v(r)=(1,r,\ldots,r^{d-1})^\mathsf T\). The matrix entries depend
holomorphically on the parameter \(t\).

The Newton state map is a separate object:

\[
N_t(T)=T-\frac{P_t(T)}{\beta'(T)},\qquad
N'_t(T)=\frac{P_t(T)\beta''(T)}{\beta'(T)^2}.
\]

Every simple root is a superattracting fixed point of Newton iteration,
with multiplier zero. The root itself need not be zero. For example,
\(\beta_{3,3}(T)=6T^5-15T^4+10T^3\), \(t=1/2\), and \(r=1/2\)
give companion eigenvalue \(1/2\) but Newton multiplier \(0\).
An eigenvalue of the companion matrix is therefore not a Newton stability
eigenvalue. At infinity the Newton fixed-point multiplier, in the reciprocal
coordinate, is \(d/(d-1)>1\), since
\(N_t(T)\sim(d-1)T/d\).

## A transport that actually works

Away from \(t=0,1\), all roots are simple. The holomorphic implicit-function
theorem gives a local branch \(r(t)\) and its exact differential equation

\[
\boxed{\frac{dr}{dt}=\frac{1}{\beta'(r)}}.
\]

This is transport **between different parameter fibers**. It does not assert
that a fixed Newton state map preserves an arithmetic marking or an integer
perfect-power condition.

It also has a spectral expression. Choose a left eigenvector \(\ell\) with
last entry one, recursively defined by
\(\ell_{j-1}=r\ell_j+a_j\). Direct multiplication gives

\[
\ell^\mathsf T v=(P_t/a_d)'(r),\qquad
\ell^\mathsf T C'(t)v=1/a_d,
\qquad
r'(t)=\frac{\ell^\mathsf T C'(t)v}{\ell^\mathsf T v}
      =\frac{1}{\beta'(r)}.
\]

No Hermitian conjugation occurs in this left-eigenvector formula. At the
example \((x,y,t,r)=(3,3,1/2,1/2)\), both exact derivative calculations give
\(r'(t)=8/15\). The script verifies the companion identities symbolically
and verifies this general root-variety identity after substituting
\(t=\beta(r)\).

The labels cannot be made globally single valued on the punctured parameter
plane. Indeed,

\[
\beta'(T)=\frac{d!}{(x-1)!(y-1)!}T^{x-1}(1-T)^{y-1}
\]

shows that 0 and 1 are the only finite critical values. At state 0 the local
map has degree \(x\), and at state 1 it has degree \(y\). Root continuation
around these parameter values cyclically permutes the respective \(x\) or
\(y\) branches. A loop enclosing both finite critical values has a
\(d\)-cycle, because the polynomial is totally ramified at infinity.
For \((3,3)\), the cycle types are therefore \((3,1,1)\), \((3,1,1)\),
and \((5)\). This is an exact consequence of ramification. The exported
double-precision trajectories are a visualization, not certified numerical
path tracking.

## Which dynamical eigenvalues survive a change of coordinates?

If a holomorphic map has derivative \(a+ib\), its real Jacobian is

\[
J=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad
\operatorname{spec}_{\mathbb C}J=\{a+ib,a-ib\},\qquad
J^\mathsf TJ=(a^2+b^2)I.
\]

Its two singular values are equal. At a periodic point, apply this identity
to the return map; the complex derivative is the cycle multiplier
\(\lambda=\prod_j N'(z_j)\). Strict inequality \(|\lambda|<1\) gives
local attraction. By comparison, the real matrix
\(\operatorname{diag}(1/2,2)\) has a stable direction and an unstable
direction. It violates the Cauchy--Riemann equations and its fixed point is
not attracting. Selecting only its smaller eigenvalue would be misleading.

For a holomorphic change of state coordinate \(u=M(T)\),

\[
\widetilde N'(M(z_j))
=\frac{M'(z_{j+1})}{M'(z_j)}N'(z_j).
\]

The factors telescope around a cycle, preserving its return multiplier.
The individual derivatives at separate points of a nonfixed cycle may
change. The script refines the Stage03 certified period-four cycle at
\((x,y,t)=(2,3,-37/20)\) and checks this identity numerically at 90 digits
under \(M(T)=(T-i)/(T+i)\). Its real cycle moves to the unit circle, and
the return multiplier remains approximately \(0.0911998754932\). The
existing exact interval certificate establishes period and attraction;
these new decimals only illustrate conjugacy.

Raw polynomial-root coordinates are not conjugacy invariants. In the
\((3,3,1/2)\) example, the companion eigenvalue \(1/2\) becomes
\((-3-4i)/5\) after this Möbius change. The two companion matrices even
have different determinants, so they are not similar matrices. The Newton
fixed-point multiplier remains zero. A Möbius change of roots is a
rational transformation, not an ordinary matrix similarity.

## Scope

The laboratory checks nine signature pairs with \(2\le x,y\le4\), exact
companion and derivative identities, three numerical monodromy loops, and
one numerical conjugacy refinement of an existing certified cycle. It
provides a valid local holomorphic transport and exact counterexamples to
confusing spectra with stability. Neither this transport nor these spectra
by themselves enforce the third-exponent arithmetic required by Beal.
They do not establish or refute Beal's conjecture.

For a Möbius change of state coordinate the multiplier calculation uses the conjugated map M composed with N and with the inverse of M. The transformed polynomial describes the moved root set. Rebuilding Newton iteration from that polynomial in the new coordinate generally gives a different map.
