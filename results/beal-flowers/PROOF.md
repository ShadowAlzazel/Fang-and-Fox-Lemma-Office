# Beal Flowers — The Story and the Certificate

**Office status:** written proofs and exact Python certificates; Lean receipt pending. The statement below concerns a rational dynamical family, not a solution of the Beal conjecture.

## The picture

The original idea asks whether an integer equation can be carried into a complex flower, whether a cycle can be detected there, and whether its derivative can be pulled back into an arithmetic obstruction. We can now carry out the cycle, transformation, and pullback for a concrete map. The arithmetic obstruction remains missing.

![Four Newton steps and a faithful complex lift](03_arithmetic_audit/stage03_cycle.png)

Let

\[
\beta(T)=6T^2-8T^3+3T^4,\qquad t=-\frac{37}{20},\qquad
N(T)=T-\frac{\beta(T)-t}{12T(1-T)^2}.
\]

The distinguished critical seed is `w=1/3`. This is the `(x,y)=(2,3)` beta model, used as an exponent-two control. No positive-integer Beal equality is asserted at this parameter.

## Statement

1. `N` has an attracting non-root cycle of least period four, with multiplier magnitude less than `0.091199880374`.
2. The rational orbit of `w` converges to that cycle in the usual complex absolute value. Its exact interval enclosure enters the certified basin after 28 steps.
3. For every `n>=1`, `v_5(N^n(w))=-1`.
4. The map `M(T)=(T-i)/(T+i)` carries the cycle to four points on the unit circle. Its state-conjugated map has the same cycle multiplier.

These facts coexist. A proof of Beal would require a further arithmetic implication connecting hypothetical primitive solutions to a forbidden property.

## Step 1 — The distinguished seed

Direct differentiation gives

\[
\beta'(T)=12T(1-T)^2,\qquad
\beta''(T)=12(1-T)(1-3T),\qquad
N'(T)=\frac{(\beta(T)-t)\beta''(T)}{\beta'(T)^2}.
\]

The additional non-pole critical seed is `w=1/3`, away from the exceptional root collision in the general family. Its first image is exactly

\[
N(1/3)=-899/960.
\]

## Step 2 — Four exact interval images

Start with the closed rational interval `I0` centered at
`0.33140686692482876036` with radius `10^-10`.

For an interval `I`, the program computes an exact rational enclosure `D(I)` of `N'(I)`. The poles are excluded. If `c` is its midpoint, the real mean value theorem gives

\[
N(I)\subseteq N(c)+D(I)(I-c).
\]

Outward rounding to multiples of `10^-24` preserves inclusion. Four applications produce intervals `I1,...,I4` satisfying `N(Ij) subset I(j+1)`. The exact fourth interval has endpoints

\[
0.331406866915708772327119,
\quad 0.331406866933948748401740,
\]

strictly inside `I0`. The product of the four derivative magnitude bounds is a rational number strictly less than `0.091199880374<1`.

All comparisons here are integer or rational comparisons, not comparisons of floating-point orbit samples. The exact endpoints, derivative bounds, and product are in [cycle_certificate.json](03_arithmetic_audit/cycle_certificate.json).

## Step 3 — Contraction, least period, and attraction

`N^4` is continuously differentiable on `I0`, maps it into itself, and is a contraction. The Banach contraction theorem supplies a unique fixed point of `N^4` in `I0`.

The intervals `I0,I1,I2,I3` are pairwise disjoint, so the four corresponding orbit points are distinct. Their least period is four. Their polynomial residual intervals exclude zero, so none is a polynomial root. The return-map derivative has magnitude less than one. The rational map is holomorphic near this cycle, so it is attracting as a complex cycle as well.

## Step 4 — Capture of the distinguished seed

Starting with the point interval `{1/3}`, the same exact enclosure method produces a finite interval orbit. Its 28th interval is

\[
[0.331406866974094051394752,
\ 0.331406866974094051394763]\subset I_0.
\]

All 29 interval enclosures, including the initial interval, are retained in the JSON certificate. Therefore the actual rational orbit enters the contraction basin and approaches the four-cycle.

## Step 5 — The same orbit is trapped at the prime five

Its first image `-899/960` has `5`-adic valuation `-1`. Write

\[
N(T)=\frac{9T^4-16T^3+6T^2+t}{12T(1-T)^2}.
\]

If `|T|_5=5`, the leading numerator term has norm `5^4`, strictly larger than every other numerator term, while the denominator has norm `5^3`. Hence `|N(T)|_5=5`. Induction proves

\[
v_5(N^n(w))=-1\qquad(n\ge1).
\]

This is consistent with complex attraction: convergence is being measured with a different absolute value. The general `p>d` version and homogeneous Green formulas are derived in [the Stage 01 audit](03_arithmetic_audit/STAGE01_AUDIT.md).

## Step 6 — The complex transformation and pullback

For real finite `T`,

\[
M(T)=\frac{T-i}{T+i},\qquad |M(T)|=1,\qquad
M^{-1}(u)=i\frac{1+u}{1-u}.
\]

Define `N_tilde=M o N o M^-1` and transform the seed as well. Iteration commutes with this state conjugacy, so periodic orbits correspond bijectively. Along a cycle the derivative factors telescope:

\[
\prod_{j=0}^{k-1}\widetilde N'(M(z_j))
=\prod_{j=0}^{k-1}
 \frac{M'(z_{j+1})}{M'(z_j)}N'(z_j)
=\prod_{j=0}^{k-1}N'(z_j).
\]

Thus the four-cycle moves to the unit circle with exactly the same multiplier. Replacing the parameter by `M(t)` with beta fixed is a different construction and is not this conjugacy.

## Other lemmas and the Lean handoff

| Written result | Exact code or derivation | Lean status |
|---|---|---|
| Beta coefficients, reflection, critical seed and collision | `audit_exact_checks.py`; `STAGE01_AUDIT.md` | Pending |
| Certified interval return and least period four | `cycle_certificate.build_certificate` | Pending; needs interval enclosure and contraction lemmas |
| Critical seed enters the basin | Same certificate, 28 interval steps | Pending |
| The five-adic sphere invariant | Step 5 above; `height_lab.local_sphere_audit` records the general formula | Pending |
| State conjugacy preserves cycle multipliers | Step 6 above | Pending |
| Homogeneous local Green formulas | `audit_exact_checks.check_green`; Stage 01 audit | Pending |
| Bézout height error bound | `height_lab.height_certificate`; `HEIGHT_NOTES.md` | Pending |
| Generic positive height on the rational interval | Stage 03 report and height comparison | Pending |
| Ordinary homogeneous resultant formula | `resultant_ledger.py` | Pending; no minimization over coordinates asserted |
| Weighted scaling preserves the parameter | `resultant_ledger.run`; idea/formula catalogs | Pending |

No placeholder Lean theorem or unverified axiom file is included. The exact Python certificate is a reproducible computer-assisted proof component; it has not been replayed by the Lean kernel. The next formalization task is a separate Office receipt.
