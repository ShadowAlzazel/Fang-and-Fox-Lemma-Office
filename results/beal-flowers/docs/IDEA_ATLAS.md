# Fang and Fox Beal Journey — complete idea atlas

This atlas gathers the Beal sidetrack from the original sketch through the Stage 03 audit and certificates, prepared as a portable result collection for Fang and Fox Lemma Office with its Black Swan and Fleurdelys lineage retained. It preserves ideas that worked, ideas still worth testing, and ideas whose original interpretation needed correction. It does not present a proof of Beal, RH, GRH, or a complexity-class equality. A repository placement, Python certificate, or candidate lemma is not a completed Lean formalization or an issued verification receipt.

Read this alongside the [formula catalog](FORMULA_CATALOG.md), the [Stage 03 report](../03_arithmetic_audit/README.md), and the source notes preserved in [00_02_originals](../00_02_originals/). The original files are historical records: their `[PROVEN]` labels do not override the subsequent audit.

## Status key

| Tag | Meaning |
|---|---|
| **EXACT** | An identity or argument retained with its stated hypotheses |
| **CERTIFIED EXAMPLE** | A concrete computation backed by exact rational certificates |
| **FINITE / NUMERICAL** | A bounded check or numerical picture with no global conclusion |
| **BACKGROUND** | Established mathematical context cited by the source material; not a new discovery here |
| **OPEN IDEA** | A proposed direction with its missing implication left explicit |
| **CORRECTED** | A stronger statement in the original notes was revised |

## 1. The original fifteen-point sketch

The following is a readable transcription of the user's fifteen numbered ideas. The long first item is the conjecture itself; the subsequent items are an exploratory route rather than established implications.

| Point | Original intention | Where the journey reached |
|---|---|---|
| 1 | For positive integers, `A^x+B^y=C^z`, `x,y,z>2`, should force a common divisor of the bases. | This is the Beal conjecture; it remains the motivating open problem. |
| 2 | Use a zeta function and a flower. | Three routes were recorded: an exponential flower, a Frey-curve L-function, and zeta functions of factor fields of a Belyi specialization. |
| 3 | Turn the problem into a dimension. | Separate a complex state plane, a complex parameter plane, and the arithmetic data attached to them. |
| 4 | Build fractal flowers or parameter spaces. | Original HTML explorers and new complex-basin/flower figures are included; picture shape is not an arithmetic certificate. |
| 5 | Perhaps use a Voronoi-like partition. | Newton basins give an analogy; hyperbolic Dirichlet domains give a separate geometric connection. Neither is automatically a nearest-root Euclidean Voronoi diagram. |
| 6 | Allow a complex linear transformation before returning to positive integers. | Faithful state conjugacy is exact; arbitrary parameter replacement needs a new arithmetic correspondence. |
| 7 | Map bijectively onto a Beal object. | Weighted scaling shows the ratio/flower construction loses information about the original bases unless further data are retained. |
| 8 | Detect an attracting cycle. | An actual non-root attracting four-cycle was certified in the beta–Newton family. |
| 9 | Look for Mandelbrot sets. | Original parameter scans remain useful visual experiments; no particular Mandelbrot copy was certified by this work. |
| 10 | Try proof by contradiction. | The required bridge is now more specific: a hypothetical primitive Beal solution must force an arithmetic inequality that cannot hold. |
| 11 | Suppose a Mandelbrot structure occurs. | Its occurrence alone does not imply an arithmetic contradiction; universality makes such structures broadly available in dynamics. |
| 12 | Extract a cycle and its derivative. | The exact anchor-form multiplier identity and an interval-certified contraction provide concrete tools. |
| 13 | Pull the cycle from the “Super Beal flower” back to ordinary Beal. | A genuine Möbius conjugacy and inverse were demonstrated on the certified cycle, preserving its multiplier. |
| 14 | Or use a similar mechanism. | Heights, valuation patterns, discriminants, Euler factors, and local reduction are recorded as possible arithmetic carriers. |
| 15 | Try the idea, including whether it has been attempted. | The beta polynomial is an established conservative dynamical Belyi polynomial. No claim of a first-ever method or unexplored literature is made. |

## 2. The three inherited habits

**From Fleurdelys:** critical-line traces, zeta/Dirichlet-L/elliptic-L flowers, Newton parameter planes, free critical seeds, Lyapunov estimates, Mandelbrot-like structures, and interest in Feigenbaum period doubling. Davenport–Heilbronn was the methodological callback: a visual feature should survive a look-alike control before it is used to support an arithmetic conjecture.

**From Black Swan:** complex views, Möbius transformations, tiling and jewel imagery, preservation of information under transformations, and explicit checks for hidden complexity or missing states. Golden-ratio, quasicrystal, tiling, and constant experiments are the broader project background; this Beal collection does not claim to have performed new Beal sweeps for every earlier Black Swan constant or tiling.

**From Fang and Fox:** small exact identities, transparent hypotheses, and certificates that could eventually become formal lemmas. The included exact Python certificates are not Lean proofs. No new Lean development is included.

## 3. Ideas and their current mathematical role

### I01. Preserve the arithmetic object before drawing it

**EXACT / DESIGN.** Keep the sextuple `(A,B,C,x,y,z)`, exact residual `A^x+B^y-C^z`, gcd, and prime valuations. The ratio `t=A^x/C^z` is useful on the equality locus. For a near miss, retain both normalized summands or retain the defect. One normalized ratio cannot silently enforce the equation.

See formulas F01–F03 and the [near-miss audit](../03_arithmetic_audit/STAGE02_AUDIT.md).

### I02. The exponent signature chooses a geometric regime

**BACKGROUND.** The quantity `1/x+1/y+1/z-1` links generalized Fermat signatures to spherical, Euclidean, or hyperbolic triangle geometry. For Beal signatures it is nonpositive, with equality only at `(3,3,3)`. The original notes cite fixed-signature finiteness in the hyperbolic regime. Finiteness is weaker than zero solutions and supplies no single bound uniform in all exponents.

The Poincaré-disk panel in the original Stage 01 explorer is a schematic illustration, not an implementation of a mathematically exact triangle-group Voronoi tessellation. Triangle fundamental domains and Dirichlet/Voronoi domains should not be conflated merely because both tile the hyperbolic plane.

### I03. The direct three-arm exponential flower

**EXACT OBJECT; OPEN DISCRIMINATOR.** The trace of `F(s)=A^(xs)+B^(ys)-C^(zs)` along `s=1+iτ` consists of three rotating complex terms. It passes through zero at `τ=0` exactly when the original equality holds. This makes a precise picture of the residual, but real noninteger triples also give such a zero.

The idea of applying Newton iteration to `F(s)-c` and scanning its free critical points is preserved. No general arithmetic obstruction or specific Mandelbrot-copy certificate for this exponential family was obtained.

### I04. Closure, frequencies, and prime support

**EXACT WITH CORRECTION.** Pairwise coprime bases greater than one have independent prime supports, giving rationally independent logarithms. Flower closure instead concerns commensurability of the surviving frequencies. Having the same set of prime divisors is insufficient for closure; rational rank one is the relevant condition.

`2^3+2^3=2^4` gives a periodic same-base control. `3^3+6^3=3^5` has a common divisor but a nonperiodic flower. Thus closure cannot classify all common-divisor equalities. Base one introduces a zero frequency and needs separate handling.

### I05. The Frey-curve L-function flower

**OPEN IDEA BUILT ON ARITHMETIC BACKGROUND.** Attach a Frey-type elliptic curve, compute its arithmetic invariants and local Euler factors, then inspect an L-function trace around its central line. The source proposal was to make prime divisibility visible through conductor/discriminant data.

The claim that a conductor/discriminant discrepancy produces a visible or decisive petal-density difference has not been established in this collection. A displayed curve discriminant must be distinguished from its minimal discriminant; special primes and local minimal models need care. No new complete Frey L-function computation is included.

### I06. Belyi specialization and a field-zeta flower

**EXACT CONSTRUCTION; CORRECTED FIELD CLAIM; OPEN ZETA TEST.** The beta polynomial specializes at the rational parameter. The resulting separable algebra can be a number field or a product of fields. Factor it before choosing a Dedekind zeta function; the full algebra naturally corresponds to a product of factor-field zeta functions.

The explicit `(3,3,t=1/2)` factorization is included as an exact counterexample to universal irreducibility. No Dedekind-zeta flower or zero-location theorem was computed in Stage 03. RH for the Riemann zeta function is not a license to assume generalized RH for every newly attached arithmetic L-function.

### I07. The beta polynomial and two-anchor design

**EXACT; BACKGROUND FAMILY.** The regularized incomplete beta integral has integer polynomial coefficients and derivative supported at two anchors, zero and one. It supplies a canonical, simple family for many exponent pairs. This belongs to the existing conservative dynamical Belyi polynomial family; the collection's contribution is its exploration and audit, not a claim to have invented that family.

### I08. The distinguished critical seed — “the Gift”

**EXACT WITH A COLLISION.** The logarithmic derivative of `beta'` gives one distinguished non-pole critical seed `w=(x-1)/(x+y-2)`. It is a distinct non-root seed except when `t=beta(w)`. At that parameter the seed is itself a fixed root with Newton local degree three. The poles still carry forced critical multiplicities.

This simplifies critical-orbit bookkeeping. It does not remove degree dependence from every height constant, discriminant, local model, or proof.

### I09. The m-anchor pattern

**EXACT ALGEBRA; OPEN APPLICATIONS.** If a polynomial derivative has `m` distinct anchors, its logarithmic derivative has a numerator of degree at most `m-1`. This bounds additional non-pole Newton critical seeds. The original notes suggest Catalan/Pillai differences, four-term equations, and SAT-energy constructions as analogues.

Those applications are proposals. No bijective arithmetic reduction of arbitrary SAT or four-term Diophantine equations into a two- or three-anchor family was proved. Also, the one-parameter family `N_(f-t)` remains one parameter even when it has many critical seeds: seed count and parameter-space dimension are different quantities.

### I10. Newton basins as jeweled/Voronoi-like pictures

**FINITE / NUMERICAL; CORRECTED INTERPRETATION.** Root basins can create striking colored partitions of the complex state plane. They are generally not Euclidean nearest-center Voronoi cells. Other Fatou components, including non-root attracting cycles, can occur. The certified period-four example makes that distinction concrete.

The two complex basin pictures in Stage 03 are not p-adic Berkovich images. Dark or unresolved pixels are finite numerical outcomes, not proofs that an orbit has a particular infinite behavior.

### I11. Three different transformations

**EXACT DISTINCTION.** State conjugacy `M o N_t o M^-1` changes the coordinate and transforms the seed; parameter relabeling `u=M(t)` uses the displayed map `N_(M^-1(u))`; replacement `N_(M(t))` selects another parameter. Only the first two are automatically faithful descriptions of the same selected dynamics.

The Stage 03 unit-circle view implements an actual state conjugacy and supplies its inverse. It preserves periodic multipliers. A Möbius change cannot create a new attractor for an unchanged dynamical system.

### I12. Real cross-ratio views and the omega view

**EXACT MAPS; CORRECTED LABEL.** The six anharmonic coordinates permute the three branch values zero, one, and infinity. Equality is needed to identify expressions such as `-t/(1-t)` with `-A^x/B^y`. The near-miss control catches that hidden use of equality.

The supplied `M_omega(t)=(t+omega)/(omega*t+1)` is a valid Möbius transformation, but it is not an order-three map merely because `omega^3=1`. Its “C3” label in the historical explorer should be read as an erroneous label, not a proved symmetry.

### I13. Real monotonicity and the parity split

**EXACT ORBIT STATEMENTS; STRONGER CLAIMS CORRECTED.** On `0<t<1`, the distinguished seed converges monotonically to the unique root in that interval, or is already fixed. If `x` is odd and `t<0`, the seed enters the negative root's monotone regime unless it lands on a pole; reflection gives the corresponding statement for odd `y` and `t>1`.

For even–odd pairs, a negative real parameter has no real polynomial roots; a real orbit therefore cannot converge to one. This does not imply an attracting cycle, chaos, a Feigenbaum cascade, or a Mandelbrot copy at every parameter. The written parity proof also does not certify blanket statements about the intersections of whole Mandelbrot copies with the real axis or exceptional pre-pole boundaries.

For even–even pairs, `t<0` has a unique real root above one, while `t>1` has a unique real root below zero. That opposite-side root geometry motivates studying pole crossings; it does not itself classify every seed orbit or certify a copy.

### I14. Pole thresholds and the cycle multiplier

**EXACT.** The first iterate of the distinguished seed is affine in `t`. This yields exact first pole-landing thresholds. The anchor-form derivative factors the cycle multiplier into step lengths and distances from the seed and anchors. Corrected rational threshold tables are supplied in the formula catalog and the Stage 02 audit.

This multiplier formula is a concrete part of the original “cycle, derivative, pullback” plan. The fact that a formula displays no `t` explicitly does not make its value independent of `t`: the cycle points still depend on the parameter.

### I15. Mandelbrot universality as a control

**BACKGROUND; OPEN CERTIFICATION HERE.** The cited universality theorem for holomorphic rational-map families explains why generalized Mandelbrot boundaries appear widely in bifurcation loci under its hypotheses. It does not make every nonconvergent pixel a copy, nor does it turn the presence of a copy into a Beal obstruction.

No particular Mandelbrot copy, renormalization, or straightening equivalence was certified by this collection. The exact four-cycle is a smaller statement that was proved directly.

### I16. Feigenbaum and Lyapunov ideas

**OPEN / FINITE NUMERICAL.** The source explorers include bifurcation views and Lyapunov-style estimates. Feigenbaum's constant was an inspiration for studying period-doubling patterns. This collection does not claim a measured Feigenbaum scaling law or a rigorous universality class for the beta–Newton parameter family. A finite Lyapunov estimate is not a proof of chaos.

### I17. Product formula and all embeddings

**EXACT; GOLDEN-RATIO CORRECTION.** A nonzero algebraic integer cannot be strictly contracting at every archimedean embedding. Attraction at one embedding is compatible with expansion at another. The unit `phi^-2=(3-sqrt(5))/2` and its conjugate `phi^2` provide a precise callback to the golden-ratio experiments.

This is a control on the logic of a multiplier obstruction. No claim is made that this golden unit is the multiplier of a cycle in the tested family. A proof by contradiction would have to control all relevant embeddings and finite places, or prove some stronger arithmetic property such as a nonzero rational-integer multiplier.

### I18. Exact discriminants and tame ramification

**EXACT WITH HYPOTHESES; REPAIRED PROOF.** The polynomial discriminant formula is retained. Under an exact primitive equality and `p>d`, the clusters at primes dividing the first two bases can be shown unramified after rescaling and accounting for the remaining roots. At primes dividing the last base, the tame binomial analysis gives an explicit ramification index.

The original argument using a reduced polynomial of smaller degree did not account for every root until the other cluster was checked. Field-discriminant claims must be interpreted factor by factor or for the full étale algebra. A nonmonic polynomial root need not be an algebraic integer, so an index formula involving `Z[theta]` cannot be inserted without an appropriate order or integral generator.

### I19. Local pure-power Newton models

**EXACT LOCAL MODEL; CORRECTED FRACTAL OBSTRUCTION.** Rescaling near a base-dividing prime gives a Newton map for a pure-power equation. The quadratic case is Möbius-conjugate to squaring after adjoining a square root; degrees at least three have an extra critical pole.

For a unit coefficient and `p>n`, however, every such unit-coefficient local model has good reduction. Its Berkovich Julia set is a Gauss singleton. The genuine difference in critical portrait therefore does not establish the claimed “smooth versus fractal” p-adic obstruction separating exponent two from Beal.

### I20. The outer p-adic sphere

**EXACT, MORE GENERAL THAN BEAL.** For `p>d` and negative `v_p(t)`, the distinguished orbit stays on the sphere with that valuation after its first iterate. This applies to arbitrary parameters satisfying the valuation condition; it does not require an integer Beal equality.

It rules out a return of the distinguished seed to itself, and hence restricts critical-periodic parameters to be integral away from small primes. It does not forbid complex attraction or exclude every eventually periodic orbit solely from this valuation statement.

### I21. A bounded affine orbit can have homogeneous growth

**EXACT; CERTIFIED CONTROLS.** For a specified homogeneous lift, the local Green value is nonzero even though the affine p-adic norm is constant. Clearing the denominator changes the local value by an explicit amount. Negative local Green values are allowed under this normalization; the global sum is invariant under nonzero rational rescaling of the lift.

The exact finite checks and formulas are in the [Stage 01 audit](../03_arithmetic_audit/STAGE01_AUDIT.md) and [height notes](../03_arithmetic_audit/HEIGHT_NOTES.md). Any local-growth plot must specify its lift and input-coordinate convention.

### I22. Exact rational canonical heights

**EXACT BOUND; FINITE CONTROL SET.** The height lab performs reduced projective iteration with exact integers, records gcd cancellations, and constructs exact Bézout identities. These give a computable symbolic error bound for finite canonical-height approximants. The stored decimal logarithms and interval endpoints are approximate displays; the integer identities carry the guarantee.

Nine parameters were tested. Eight have strictly positive height certified by an integer comparison. The root-collision parameter has limiting height zero although its finite approximants are positive. Equal valuation data for two synthetic parameters do not by themselves make their global heights equal; the computed intervals for that pair overlap, so no difference was certified either.

### I23. Positive height is generic on the rational Beal interval

**EXACT GENERAL RESULT.** For rational `0<t<1`, except `t=beta(w)`, strict monotonicity gives an infinite rational orbit. The height comparison and finiteness of rational points of bounded height then imply positive canonical height.

This applies to parameters with no Beal interpretation as well as those coming from nonprimitive equalities. Therefore positivity alone is not a Beal discriminator. The open target is a quantitative inequality involving arithmetic data, not merely a positive numerical height.

### I24. One actual attracting four-cycle

**CERTIFIED EXAMPLE.** For `(x,y,t)=(2,3,-37/20)`, rational interval arithmetic proves a non-root cycle of least period four. Four image intervals form a contraction with bound below `0.091199880374`; the first four intervals are disjoint and avoid poles and polynomial roots. The distinguished seed `1/3` is certified to enter the basin after 28 steps.

The high-precision multiplier `0.09119987549...` motivated the certificate, but the proof does not rely on floating-point equality of two orbit values. This is an exponent-two dynamical control at an arbitrary rational parameter, not a Beal solution.

### I25. A faithful complex lift and pullback

**EXACT CONJUGACY; CERTIFIED CYCLE.** The Cayley-type map `(T-i)/(T+i)` carries the real four-cycle to the complex unit circle and has an explicit inverse. The multiplier is preserved by conjugacy. This realizes a concrete part of the proposed Super-Beal-to-ordinary-coordinate pullback.

The missing Beal implication is the arithmetic bridge from a hypothetical primitive positive-integer solution to a forbidden invariant. A coordinate change alone does not supply that bridge.

### I26. The same orbit passes complex and p-adic controls

**EXACT / CERTIFIED EXAMPLE.** For the four-cycle parameter, `p=5>d=4` and the first iterate is `-899/960`. The distinguished orbit is complex-attracted to the certified cycle while `v_5` stays at `-1` after the first step. The rational-lift local Green value is `(1/4)log(5)` and the denominator-cleared value is `-(1/12)log(5)`.

This is a useful counterexample to the proposed shortcut “complex attraction plus a p-adic sphere trap is already a contradiction.” Both behaviors coexist for the same orbit.

### I27. Ordinary resultants and the missing minimization

**EXACT FORMULA; FINITE CHECKS.** The ledger compares an explicit homogeneous-resultant formula with independent exact determinants for nine controls. It records the chosen primitive integer lift and its scalar content.

No minimal resultant over all local coordinate changes was computed. An ordinary model resultant, a polynomial discriminant, and a local minimal resultant are different quantities. The original minimal-resultant proposal remains an open next experiment.

### I28. Weighted scaling exposes a missing inverse

**EXACT.** Multiplying the bases by suitable unequal powers of a common integer preserves the signature, equality, and normalized ratio, while changing their common divisor. Thus the unadorned ratio or beta–Newton map cannot reconstruct the original integer sextuple.

The included primitive exponent-two control and its nonprimitive scaling have the same flower parameter. A hypothetical primitive Beal solution would likewise share its flower with its nonprimitive weighted scalings. This specifies an information-retention requirement; it does not establish that every dynamical approach is impossible.

### I29. Numerical labels need a certificate layer

**CORRECTED; FINITE REGRESSIONS.** The original classifier accepts one terminal near-recurrence as a cycle without requiring an attracting multiplier and labels the remaining finite trajectories chaotic. Reproducible cases return “cycle” with multiplier magnitude above one. The historical HTML goes further and calls such a result a Mandelbrot copy.

Use candidate, unresolved, and numerical-failure labels until the corresponding stronger statement is established. A finite large excursion is not necessarily divergence for a rational map: infinity is repelling for these Newton maps. The new exact four-cycle certificate shows how one interesting candidate can be upgraded.

### I30. The three proof walls remain

**OPEN TARGETS.** Arithmetic fidelity requires integrality and prime data rather than an archimedean zero alone. The exponent-two controls require any proposed mechanism to distinguish their valid primitive equalities from the Beal regime. Free-exponent uniformity requires control over all exponent signatures, even when the critical-seed bookkeeping is simple.

The two-anchor construction helps organize these questions. It does not by itself clear the three walls, prove an abc-type bound, or make the fixed-signature finiteness result uniform.

## 4. The complete control palette

| Control | Exact property | Main purpose |
|---|---|---|
| `13^2+7^3=2^9` | Primitive, hyperbolic, one exponent two | Prevent an obstruction from accidentally excluding valid exponent-two equalities |
| `7^2+2^5=3^4` | Primitive, hyperbolic, one exponent two | A higher second exponent in the same control class |
| `17^3+2^7=71^2` | Primitive, hyperbolic, squared right side | Avoid treating a privileged term order as the Beal distinction |
| `3^3+6^3=3^5` | Common divisor three; nonperiodic exponential flower | Test closure and arithmetic discrimination |
| `7^3+7^4=14^3` | Common divisor seven; mixed parity | Test nonprimitive equality with another parity portrait |
| `2^3+2^3=2^4` | Common divisor two; commensurate frequencies | Periodic-flower control |
| `8^3+8^3=4^5` | `t=1/2`; beta specialization reducible | Field claim and critical-root collision |
| `5^3+6^3-7^3=-2` | Pairwise coprime near miss | Equality defect and cross-ratio normalization |
| `C=341^(1/3)` for `A=5,B=6,x=y=z=3` | Continuous real equality with noninteger last base | Integrality blindness |
| `(2,3,t=-37/20)` | Certified non-root period four and critical capture | Exact complex dynamics and same-orbit p-adic comparison |
| `(3,3,t=5/1331)` and `(3,3,t=6/1331)` | Same `v_11(t)=-3` | Local versus global height information |
| `phi^-2` and `phi^2` | Conjugate algebraic units of norm one | All-embedding requirement in a product-formula argument |

## 5. What is implemented and what is only proposed

The preserved originals contain two interactive HTML explorers and two Python programs, in addition to three source narratives. Stage 03 supplies exact beta checks, corrected dynamics checks, a cycle-and-capture certificate, rational height certificates, a resultant ledger, three figures, and machine-readable results.

The collection does **not** contain a Beal proof, a certified Mandelbrot-copy construction, a general Feigenbaum theorem, a minimal-resultant minimizer, a new Frey or Dedekind zeta flower computation, a Lean formalization, or a proof-preserving reduction of arbitrary SAT into the beta family. These ideas are retained above so they remain visible as ideas rather than being silently converted into achievements.

## 6. Suggested reading order

1. Read the [Stage 03 report](../03_arithmetic_audit/README.md) for the current conclusions.
2. Use the [formula catalog](FORMULA_CATALOG.md) for definitions and hypotheses.
3. Read the [Stage 01 audit](../03_arithmetic_audit/STAGE01_AUDIT.md) and [Stage 02 audit](../03_arithmetic_audit/STAGE02_AUDIT.md) before relying on historical theorem labels.
4. Run [cycle_certificate.py](../03_arithmetic_audit/cycle_certificate.py), then inspect [cycle_certificate.json](../03_arithmetic_audit/cycle_certificate.json).
5. Run [height_lab.py](../03_arithmetic_audit/height_lab.py) and read the [height notes](../03_arithmetic_audit/HEIGHT_NOTES.md).
6. Return to the original narratives and explorers to follow the creative lineage and choose a new, explicitly stated arithmetic target.
