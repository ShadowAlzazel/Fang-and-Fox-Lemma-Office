# Stage 02 dynamics audit

The beta-polynomial derivative, distinguished critical seed, first pole-landing
thresholds, anchor-form derivative, and the real-variable convergence argument
are useful material. The uploaded programs execute, but several labels are
stronger than their calculations establish. Uploaded originals were preserved.

## Exact corrections

| Pair | beta(w) | beta'(w) | t− | t+ |
|---|---|---|---|---|
| (3,4) | 1424/3125 | 1296/625 | −1168/3125 | 5312/3125 |
| (3,5) | 313/729 | 560/243 | −247/729 | 1433/729 |

The Stage 02 log, lines 84–87, contains inconsistent hand calculations; the
uploaded Python computes the thresholds correctly.

For the near miss 5³+6³−7³=−2, t₀=125/343 gives the actual cross-ratio
transformation −t₀/(1−t₀)=−125/218. The script's −125/216 uses B³ instead;
these agree only on the equality locus. Keep the second coordinate Bʸ/Cᶻ, or
the defect (Aˣ+Bʸ−Cᶻ)/Cᶻ, when testing near misses. See the Stage 02 log lines
28–29 and 115, and Python lines 280–288.

At (x,y,t)=(3,3,1/2), w=1/2 is already a root. Thus the distinguished critical
seed is not always distinct from the fixed critical roots. The two poles also
have forced critical multiplicities x−2 and y−2. “One distinguished non-pole
critical seed, allowing collisions” is a safer description than a blanket
count of all free critical points.

## Three different transformations

1. State conjugacy: M∘N_t∘M⁻¹, with seed M(w). Cycles correspond bijectively
   and their multipliers are unchanged by the chain rule.
2. Parameter display: u=M(t), with displayed family N_(M⁻¹(u)). This is the
   same family in different coordinates.
3. Parameter replacement: N_(M(t)), leaving beta and the seed convention
   unchanged. This selects a different map and needs a new arithmetic bridge.

For M(z)=iz and (x,y,t)=(3,3,1/9), N_t(1/2)=79/270. The state-conjugate first
iterate is i·79/270. Replacing the parameter instead gives
N_(i/9)(1/2)=7/30+(8/135)i. A complex change of display coordinates cannot
turn a root-convergent orbit into a non-root attractor.

The supplied M_omega(t)=(t+omega)/(omega*t+1), omega³=1, is a valid Mobius map
but is not an order-three transformation: M_omega³(0) is approximately
−0.928571−0.371154i. Calling it an “omega Mobius view” avoids the C₃ claim.

## Finite-iteration classification

The Python checks one tail-point recurrence, then returns CYCLE without
requiring |multiplier|<1 (lines 175–187). It labels all remaining finite
orbits CHAOTIC (line 190). The HTML repeats these rules (lines 585–603), then
prints “ATTRACTING … (Mandelbrot copy!)” (line 1074).

The supplied classifier itself produces the following counterexamples:

| Pair | t | Returned period | Computed multiplier magnitude |
|---|---:|---:|---:|
| (2,3) | −2.072475 | 27 | 3.01367 |
| (2,3) | −0.0684250000000004 | 18 | 595889.22 |
| (3,4) | 5.961245 | 18 | 1.89898 |

These terminal near recurrences do not establish attracting periodic orbits.
Use ROOT_CANDIDATE, ATTRACTING_CYCLE_CANDIDATE, POLE_OR_NUMERICAL_FAILURE, and
UNRESOLVED, checking several consecutive tail repetitions, least period,
residuals, and |multiplier|<1. A mathematical certificate additionally needs
an interval/contraction or equivalent argument. Establishing a Mandelbrot
copy requires a renormalization/straightening argument beyond cycle detection.

The positive numerical control (2,3,t=−37/20) has a robust period-four
attractor: at 100 decimal digits, its multiplier is approximately
0.0911998754932011306174083908373. Its points are far from polynomial roots.
This is an interesting dynamical object; it does not encode a Beal solution.
Stage 03 additionally upgrades this numerical observation to a proof using
`cycle_certificate.py`: four exact interval images form a contraction with
bound less than 0.091199880374 and have disjoint domains, proving least period
four. This separate certificate does not establish a Mandelbrot copy.

There is also a useful golden-ratio control for the precursor's multiplier
argument. The nonzero algebraic integer lambda=(3−sqrt(5))/2=phi⁻² is smaller
than one at one real embedding; its conjugate phi² is larger than one, and
their product is one. Integrality plus attraction at one complex embedding
does not contradict the product formula. One needs all archimedean
conjugates to contract, or the stronger condition that lambda is a nonzero
rational integer.

## What the parity proof supports

For odd x, a critical orbit with t<0 steps left out of (0,1), unless it hits a
pole exactly, then converges to the negative root by concavity. The mirrored
statement holds for odd y and t>1. The (0,1) monotone-convergence proof is
also sound. Therefore odd–odd pairs have no non-root attracting critical
cycles at ordinary real parameters.

For even–odd pairs and t<0 there are no real roots, so a real critical orbit
cannot converge to a root. This alone does not prove an attracting cycle,
chaos, a Feigenbaum cascade, or a Mandelbrot copy at each such parameter.
The supplied numerical examples support studying these possibilities.
The written proof does not establish the blanket “no copy intersects the
real axis” claim, especially at exceptional pre-pole parameters; retain the
precise orbit statement until a stronger renormalization result is supplied.

## Productive next experiment

Study exact rational orbit heights for the unchanged arithmetic map at t₀,
retaining the equality defect and all prime valuations. A complex Mobius
view can display this same data. Separate rational projective height
estimates from local homogeneous-lift Green functions: a bounded affine
p-adic orbit can still have nonzero local lift growth. This preserves the
arithmetic information needed for an eventual obstruction.

Run `python3 audit_dynamics.py` to regenerate `dynamics_audit_results.json`.
Standard-library checks always run; installing mpmath adds the 100-digit
positive-cycle control. Floating-point regression details can vary by host.
