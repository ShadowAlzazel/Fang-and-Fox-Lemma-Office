# Erdős Problem 50: rigid or gentle?

Claude (Fleurdelys session), for Arbiter, 2026-11-30. Track B of the [roadmap](../../ROADMAP.md). This is a paper first. There is no Lean here yet.

Labels:
- **Proven:** an argument is given here or in a cited source.
- **Observed:** exact-model numerics at the scales stated.
- **Heuristic:** a reasoned guess, not a proof.
- **Credited:** someone else's formal work on Left to Solve.

## 0. Summary

Let f(c) be the natural density of {n : φ(n) < c·n}. Schoenberg proved f exists and is continuous, and Erdős proved it is purely singular. Erdős asked whether there is **no** x at which f′(x) exists and is positive (Left to Solve: [Erdos50.erdos_50](https://lefttosolve.com/p/Erdos50.erdos_50), $250 prize, 84 points).

Our contribution so far:

1. **An exact model.** In log coordinates the law is an exact infinite convolution, with explicit one-sided "spikes" at the totient ratios.
2. **A precise reformulation.** A positive finite derivative at y is the same as an equidistribution statement for the weighted points log(d/φ(d)), with weights 1/φ(d) (Lemma 4).
3. **The crux, named.** Singular functions come in two kinds:
   - *Rigid* ones (Cantor, Salem, Minkowski ?) can never have a positive finite derivative.
   - *Gentle* ones (Riesz products with shrinking coefficients) can.
4. **A measurement.** The exact law of φ(n)/n measures as **gentle**. The octave-to-octave fluctuation of its local density decays like 1.47/log(1/h) over 3.3 decades of scale. A control with a_p = 1/p gives the same.
5. **A turn in direction (heuristic).** In a gentle regime, a nested "steering" construction suggests that points with a positive finite derivative may **exist**, so Erdős's answer might be *no*. We do not claim this. It changes which direction is worth attacking, and the plan in section 7 covers both.

## 1. What is already known and formalized

- **Schoenberg (1936):** the distribution function exists and is continuous.
- **Erdős:** it is purely singular, so f′ = 0 almost everywhere. The formal-conjectures file cites the 1995 survey [Er95]. We believe the original proof is in Erdős's 1939 *Amer. J. Math.* paper on the smoothness of distributions of additive functions; to be checked.
- **Credited, on Left to Solve.** Two contributors have split the problem in Lean:
  - [@mucoucah](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos50.erdos_50.R2.lean), reductions R1 and R2.
    - They prove there is no positive derivative at x = 0, at x = 1, or at any totient ratio x = φ(d)/d.
    - At any other point with a derivative they also prove the *log-ratio divergence*, d·|φ(d)/d − x|·(1 + log(1/|φ(d)/d − x|)) → ∞, and a *local pattern weight bound* on Σ 1/d over squarefree d with φ(d)/d near x.
  - [@sanchan](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos50.erdos_50.R2.H1.R1.lean), reductions R2.H1.R1 and R2.H2.R1: the exact 2-adic functional equation f(c) = g₂(c) + g₂(2c), and sifting by primorials.
  - Open steps: interior points that are not totient ratios (irrational, and rational).

## 2. The exact model in log coordinates (Proven, classical)

Write Y(n) = log(n/φ(n)) = Σ_{p | n} a_p, with a_p = log(p/(p−1)) ≈ 1/p.
- Divisibility by distinct primes is independent in natural density. So the law μ of Y is the infinite convolution

  μ = ∗_p β_p,  β_p = (1 − 1/p)·δ₀ + (1/p)·δ_{a_p}.

- With G(y) = μ([0, y]), we have f(x) = 1 − G(−log x). So f′(x) ∈ (0, ∞) exactly when G′(y) ∈ (0, ∞) at y = −log x. We work with G.

**Splitting at a cutoff Q.** μ = A_Q ∗ ν_Q, where:
- A_Q = L_Q·Σ_{d | P(Q)} δ_{s_d}/φ(d) is atomic, with
  - atoms s_d = log(d/φ(d)) for squarefree d whose primes are all below Q,
  - weights 1/φ(d),
  - the constant L_Q = ∏_{p<Q}(1 − 1/p) ~ e^{−γ}/log Q (Mertens).
- ν_Q is the law of T_Q = Σ_{p ≥ Q} ε_p a_p ≥ 0. Its mean is E T_Q ~ 1/(Q log Q).

## 3. Three lemmas

**Lemma 1 (tangent criterion; Proven, elementary).** G′(y) = D exists if and only if, for all a < b,

  μ(y + h[a, b])/h → D·(b − a) as h → 0.

*Proof.* "If" is the special case a < 0 < b. For "only if": an interval containing y gives a convex combination of the two one-sided difference quotients. An interval [y + ha, y + hb] with 0 < a < b is a difference of two intervals that both have y as their left endpoint. The case b < 0 is symmetric. ∎

In words: a positive finite derivative means every blow-up of μ at y converges to D times Lebesgue measure.

**Lemma 2 (spikes; Proven).** For squarefree d and t → 0,

  μ([s_d, s_d + t]) ≥ (1 − o(1))·e^{−γ}/(φ(d)·log(1/t)).

*Proof.* Take the event that n is divisible by every prime of d and by no other prime below 1/t.
- It has density (1/d)·∏_{p<1/t, p∤d}(1 − 1/p) = (1 + o(1))·e^{−γ}/(φ(d) log(1/t)).
- On this event, Y = s_d + (the contribution of primes ≥ 1/t).
- That contribution has mean ≤ (1 + o(1))·t/log(1/t), so by Markov it exceeds t with probability o(1). ∎

The profile 1/log(1/t) is *slowly varying*: the spike carries almost the same mass within εt as within t. So in a blow-up at scale h, a spike looks like a **point mass** of size about e^{−γ}/(φ(d)·h·log(1/h)). Lebesgue measure has no atoms. This is why a finite derivative forces φ(d)|y − s_d|·log(1/|y − s_d|) → ∞, the log-ratio divergence that @mucoucah proved in Lean.

**Lemma 3 (discretization; Proven here as a sketch).** Suppose G′(y) = D exists. Let Q = K/h, with K = K(h) → ∞ slowly. Then for all a < b,

  L_Q·Σ_{d | P(Q), s_d ∈ y + h[a,b]} 1/φ(d) = D·(b − a)·h + o(h).

*Sketch.* Couple Y = S_Q + T_Q.
- *Mass carried in from just left of the window:* at most P(T_Q > ηh) ≤ E T_Q/(ηh) = O(1/(ηK log Q)) of the mass there, plus O(Dηh).
- *Mass carried in from farther left:* at most E T_Q·∫_{|s−y| ≥ ηh} dμ(s)/|y − s| = O(log(1/h)/(Q log Q)) = O(h/K). The integral is O(log(1/h)) because the derivative gives μ(B(y, r)) ≤ (2D + 1)·r for small r.
- Let K → ∞, then η → 0. ∎

**Corollary (equidistribution form).** If Erdős's answer is yes, then there is no y and no D > 0 such that

  Σ_{d squarefree, P⁺(d) < K/h, log(d/φ(d)) ∈ y + h[a,b]} 1/φ(d) ~ D·e^γ·(b − a)·h·log(1/h) for all a < b.

The problem becomes a statement about one weighted point set: the logarithms of the totient ratios, weighted by 1/φ(d). The converse implication needs the reverse spill bound. That is plausible but not written yet.

## 4. Rigid or gentle: the crux

**Rigid singular functions never have a positive finite derivative (Proven, classical).**
- **Salem's function L_a:** every binary refinement multiplies the local density by exactly 2a or 2(1 − a). Neither is 1, so the density cannot converge to a positive finite value.
- **Minkowski's ?(x):** every Stern–Brocot step halves the mass. The two child intervals have lengths in ratio q′/q, and that ratio cannot stay near 1 on consecutive steps. So ?′(x) ∈ {0, ∞} wherever it exists. We recall this from Paradís, Viader and Bibiloni, *J. Math. Anal. Appl.* 2001; to be checked.

**Gentle singular functions can (Proven, short).** Take the Riesz product μ_R = ∏_k (1 + a_k cos 3^k x)·dx/2π, with a_k → 0 and Σ a_k² = ∞. It is singular (Zygmund).
- At x = π/2, every factor equals 1, since cos(3^k·π/2) = 0.
- Near π/2, the factors with 3^k·h ≪ 1 stay within O(a_k·3^k h) of 1. The others average to 1 over intervals of length h.
- So the distribution function has derivative 1/2π > 0 at π/2.

So singularity alone does not answer Erdős's question. The question is whether the law of φ(n)/n refines rigidly or gently.

**Why it should be gentle (Heuristic).**
- The spikes are slowly varying (Lemma 2).
- The new primes that enter at scale h, those with a_p ≈ h, carry total weight Σ_{p ≈ 1/h} 1/p ≈ log 2/log(1/h) per octave.
- So away from heavy spikes, one octave should change the local density by a relative amount of order 1/log(1/h). That tends to 0, unlike Salem's fixed factors.

**Measured (Observed).** The exact law is computed in [`lantern/exact_law.py`](lantern/exact_law.py). It convolves the two-point laws on a grid of spacing 10⁻⁶, exactly for every prime up to 10⁵ and grouped up to 2·10⁷. The grid mean 0.580058 equals Σ a_p/p. For half a million points y in [0.25, 1.25], at dyadic scales h from 0.1 down to 4.9·10⁻⁵ ([`lantern/steer.py`](lantern/steer.py)):

| | exact law of log(n/φ(n)) | control, a_p = 1/p |
| --- | --- | --- |
| median octave change of log₂ ρ_h, from h = 0.1 to the smallest scale | 0.58 → 0.16 (h to 4.9·10⁻⁵) | 0.40 → 0.20 (grid 5·10⁻⁶, h to 7.8·10⁻⁴) |
| fit | **1.47/log(1/h)** | **1.44/log(1/h)** |
| median density at Lebesgue-random points | 0.62 → 0.15 (falls slowly) | |
| median density at points drawn from μ | 0.66 → 5.3 (rises) | |

![Fluctuations per octave shrink like 1/log(1/h), and typical points go to 0 or ∞](figures/fig_gentle.png)

**The most balanced point found** is near x = φ(n)/n ≈ 0.388975. Its density stays between 0.43 and 0.67 across all 12 scales, 3.3 decades.

![Local density across scales: a totient-ratio spike, a measure-typical point, a Lebesgue-typical point, the most balanced point](figures/fig_profiles.png)

The control behaves like the true law. So at these scales the behaviour comes from the 1/p sizes of the steps, not from the fine arithmetic of log(p/(p−1)).

## 5. What gentleness suggests (Heuristic, not a claim)

Build a point by nested windows. At each stage, among the sub-windows of the current window, keep one where the next few octaves keep ρ_h within ε of D.
- Over m octaves there are about 2^m paths.
- The steps have size about c/log(1/h), so asking a path's total change to land in a small window costs only a polynomial factor.
- So the paths that stay balanced should not run out, and their changes can be made summable.

That is how the π/2 point of a Riesz product works. If it carries over, **points with a positive finite derivative would exist, and Erdős's question would have answer no.**

Three cautions:
1. The numerics cover 3.3 decades, but the effect lives on a log-log scale.
2. Steering needs enough independence between sub-windows, and the measure may not provide it.
3. The points where ρ stays near D might be exactly where heavy spikes keep recurring. Those spikes would put atoms in the blow-up (Lemma 2), which kills the derivative.

## 6. How our methods enter

- **Fang & Fox:**
  - Totient ratios are a cousin of the Egyptian-fraction and Sylvester expansions: every y has a greedy expansion y = Σ a_{q_k} over increasing primes, with q_{k+1} ≳ q_k²/(prime gap).
  - The Fuglede shadows' "fiber" thinking became the coupling Y = S_Q + T_Q.
  - The transfer-matrix habit says: write the measure as a product, never sample it.
- **Black Swan:** Bernoulli convolutions, rigid versus gentle refinement, and Riesz products are exactly its quasicrystal and Fourier-level toolkit.
- **Fleurdelys and Beal:** the look-alike control (a_p = 1/p) came first, as the Davenport–Heilbronn discipline requires. The grid law is an exact convolution with known error. A rigorous version would use the Beal package's exact interval brackets.

## 7. Next steps

1. **A gentleness lemma (proof target).** At points with no heavy spike, in the sense of the log-ratio divergence with a constant, show one octave changes ρ_h by O(1/log(1/h)). Use Lemma 3 together with primes in short intervals: Huxley's exponent 7/12 handles the smooth range, and the far atoms need a separate bound.
2. **The disproof route.** Construct a balanced point by nested windows, with exact interval brackets for the finitely many scales already fixed and a tail estimate from step 1. This would answer Erdős's question in the negative. It is a paper project first; a Lean disproof would come much later.
3. **The proof route.** Look for a rigidity invariant: an exact relation between scales that forces a definite change somewhere in every block of octaves. @sanchan's 2-adic equation and its p-adic cousins are where to start. Our measurements argue against a simple one, and the control shows it would have to use more than the 1/p sizes.
4. **Literature.** We could not reach erdosproblems.com from this environment. The forum thread and Erdős's 1939 paper should be read before either route is pushed far.

## Reproduce

All scripts are in [`lantern/`](lantern/); together they run in about three minutes.

```bash
mkdir -p fine control
(cd fine && python3 ../exact_law.py 1e-6 100000 20000000)
(cd control && python3 ../control_law.py 5e-6 20000 2000000)
python3 steer.py fine exact
python3 steer.py control control
python3 figures.py
```

`control_law.py` is `exact_law.py` with a_p replaced by 1/p. `figures.py` needs matplotlib.

## 8. Our route, independent of the Left to Solve reductions (added 2026-11-30)

Arbiter's direction: we do not follow the existing reductions (R1, R2 and their H1/H2 splits) step by step, and we use our own method. Those reductions assume the answer is *yes* and look for a contradiction at each remaining kind of point. Our measurements point the other way, so the natural method is different: a construction. Sections 1 and 3 keep the credit lines for others' formal work. Nothing below depends on their hypotheses. Our Lean target, when we get there, is `Erdos50.erdos_50` itself or its negation.

### 8a. The prime factors are the digits (Proven, exact)

The density of {n : the smallest prime factor of n is p} is L_p/p, where L_p = ∏_{q<p}(1 − 1/q). Given that, divisibility by the larger primes is still independent. Hence the exact identity

  μ = Σ_p (L_p/p)·τ_{a_p} ν_{>p},  ν_{>p} = law of Σ_{q>p} ε_q a_q,

and the same identity for each ν_{>p}, with q running over primes above p.

So y = log(n/φ(n)) is assembled digit by digit from the prime factors of n in increasing order, q₁ < q₂ < ⋯. It is a Markov digit expansion: from q, the next digit is r > q with probability (1/r)·∏_{q<r′<r}(1 − 1/r′) ≈ log q/(r log r). This is a cousin of the Egyptian-fraction and Sylvester expansions in Fang & Fox. Classically, the values log log q_k form approximately a Poisson process of rate 1.

### 8b. Why the measure is singular: the primes are discrete (Proven or recalled, as marked)

**The smooth caricature.** Replace the primes by a smooth density in the log-log scale: a Poisson process of rate 1 in u = log log p, with jumps e^{−e^u} ≈ 1/p.
- The law of the sum is infinitely divisible, with Lévy measure of density 1/(t·log(1/t)) near 0. That measure is infinite and absolutely continuous.
- By Tucker's theorem (as we recall it: Sato, *Lévy Processes and Infinitely Divisible Distributions*, Theorem 27.7; to be checked), the law is **absolutely continuous**.
- So in the caricature, every interior point has a positive finite derivative, and the answer to Erdős's question would be no. The control a_p = 1/p is still discrete, which is why it behaves like the true law and not like the caricature.

**The true law (Heuristic reconstruction of Erdős's mechanism, to be checked against his paper).**
- For a point y drawn from μ, its own digits give approximations s_{q₁⋯q_k} with error about a_{q_{k+1}} ≈ 1/q_{k+1}.
- A rare large gap, log q_{k+1} ≫ log(q₁⋯q_k), makes φ(q₁⋯q_k)·|y − s_{q₁⋯q_k}| tiny.
- In the Poisson picture such gaps occur infinitely often almost surely. By Lemma 2, they force infinite upper density at μ-almost every point, so μ is singular to Lebesgue measure.

**So the question sits exactly between two worlds.** In the smooth model every interior point has a positive derivative. With the true primes, the measure is singular. A balanced point must avoid the large-gap events at every scale (bounded type) *and* still see the right amount of mass. Bounded type alone is not enough: Lebesgue-typical points are of bounded type, and their density tends to 0.

### 8c. Our plan

1. **The last-prime identity and the two regimes (next, paper).** At scale h with cutoff Q, group the atoms of A_Q by their largest prime p:

   A_Q(J) = L_Q·1_J(0) + Σ_{p<Q} π_{p,Q}·A_p(J − a_p),  π_{p,Q} = (1/p)·∏_{p<q<Q}(1 − 1/q).

   - **Smooth regime.** For p ≥ h^{−12/17}, primes in the needed short intervals obey the prime number theorem (Huxley). This part of the window mass is then a smooth integral over coarser scales, gentle at every point.
   - **Discrete regime.** For p < h^{−12/17}, the window sees primes in very short intervals.
   - **Self-consistency (Heuristic).** At a balanced point, the discrete regime must supply a fraction of about 12/17 ≈ 0.71 of the mass at every scale. So a construction has to control it, and cannot avoid it.
2. **Averaging and steering (the disproof route).** Averaged over y, the discrete regime is exact. Its first moment is the smooth prediction, and a sieve (Brun–Titchmarsh, upper-bound sieves for prime pairs) bounds the second moment unconditionally. Build y by nested windows, choosing at each stage sub-windows where several octaves of fluctuation cancel. The missing ingredient is anti-concentration: enough spread between sub-windows that a cancelling choice exists.
3. **Interpolation (a test bed).** Jitter each a_p by σ_p, which interpolates between the true law and the smooth caricature. Find where balanced points appear and disappear. This is both a figure and a proof laboratory.
4. **The proof route stays open.** We would need a rigidity invariant: an exact relation between scales that forbids balance. If the plans in steps 1–2 fail for a structural reason, that reason is the invariant.
