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

## 9. Step 1: the last-prime identity and the Huxley reduction (added 2026-11-30)

Notation as in sections 2–3:
- L_x = ∏_{p<x}(1 − 1/p).
- A_x is the law of Σ_{p<x} ε_p a_p, that is A_x = L_x·Σ_{d | P(x)} δ_{s_d}/φ(d), where P(x) is the product of the primes below x.
- B(y, h) = [y − h, y + h].

**Lemma 3′ (discretization with no extra cutoff factor; Proven, sketch).** Lemma 3 holds with Q = 1/h, that is, with K = 1.
- Every prime p ≥ Q has a_p ≤ 1/Q, so mass that comes in from distance R ≥ c/Q needs about cQR separate prime factors above Q. That costs a factor (C/log Q)^{cQR}, so the far spill is o(h).
- Near the window, T_Q > η/Q needs a prime in [Q, Q/η], which happens with probability about log(1/η)/log Q → 0.
- *Observed:* A_{1/h} and μ agree on B(y, h) to a median relative error of 4.9% at h = 10⁻², falling to 1.3% at h = 10⁻⁴ (1,500 random points).

**Lemma 4 (last-prime identity; Proven, exact).** For 2 ≤ P₀ ≤ Q and any Borel set J,

  A_Q(J) = (L_Q/L_{P₀})·A_{P₀}(J) + L_Q·Σ_{P₀ ≤ p < Q} (1/(p−1))·Σ_{d′ | P(p)} 1_J(s_{d′} + a_p)/φ(d′).

*Proof.* Sort squarefree d | P(Q) by whether they have a prime factor ≥ P₀.
- Those without one give L_Q·Σ_{d | P(P₀)} 1_J(s_d)/φ(d) = (L_Q/L_{P₀})·A_{P₀}(J).
- For the others, write d = d′p with p = P⁺(d) ≥ P₀. Then φ(d) = φ(d′)(p − 1) and P⁺(d′) < p. ∎

**Theorem 5 (Huxley reduction; Proven, sketch, full write-up to do).** Suppose short intervals [x, x + x^λ] obey the prime number theorem: λ > 7/12 holds unconditionally (Huxley 1972), λ = 1/2 under RH, and any λ > 0 under a Cramér-type conjecture. Let θ > 1/(2 − λ): for example θ > 12/17 unconditionally, θ > 2/3 under RH, θ > 1/2 under Cramér. Suppose G′(y) = D ∈ [0, ∞). With Q = 1/h and P₀ = h^{−θ}, as h → 0:

  (a) the second term of Lemma 4 on J = B(y, h) equals 2Dh·(1 − θ) + o(h);
  (b) consequently **A_{h^{−θ}}(B(y, h)) = 2Dh + o(h).**

*Proof sketch.* For each d′, let δ = y − s_{d′}. The condition a_p ∈ [δ − h, δ + h] confines p to an interval of length about 2h/δ² around 1/δ.

1. *Main range, Mh ≤ δ ≤ h^θ/M.*
   - Because θ > 1/(2 − λ), the interval is longer than p^λ. So it contains (1 + o(1))·(2h/δ²)/log(1/δ) primes, each of weight 1/(p − 1) ≈ δ, giving 2h/(δ·log(1/δ)).
   - The constraint p > P⁺(d′) only removes d′ whose own largest prime already lies in that interval, a negligible share.
   - Group d′ into dyadic shells of δ. By Lemma 3′ at scale δ, a shell's total Σ 1/φ(d′) equals μ(shell)/L_{1/δ}·(1 + o(1)). The derivative gives μ([y − 2t, y − t]) = Dt + o(t).
   - Since L_Q/L_{1/δ} = (1 + o(1))·log(1/δ)/log Q, the range contributes (2h/ln Q)·∫ D dδ/δ = 2hD·(1 − θ)·(1 + o(1)).
2. *Near range, δ < Mh.* Those d′ have total weight O(DMh)·L_Q⁻¹. The relevant primes p ≳ 1/(Mh) carry weight O(log M/log(1/h)). Together they contribute o(h) when M grows slowly.
3. *Top edge, δ near h^θ.* One shell, contributing O(h·D·log M/log(1/h)) = o(h).

Part (b) follows from Lemma 4, Lemma 3′, part (a) and L_Q/L_{P₀} → θ. ∎

**What the theorem says.** If f has a positive derivative at x = e^{−y}, then for every θ > 12/17 the *finite* atomic measure A_{h^{−θ}} must put mass 2Dh + o(h) into the window B(y, h). That measure is built from the primes below h^{−θ}, with atoms at log(d/φ(d)) and weights proportional to 1/φ(d). Every prime between h^{−12/17} and h^{−1} is smoothed away by Huxley's theorem.

The whole question therefore lives in one finite object per scale: **sums of a_p over primes p < h^{−12/17}, seen at resolution h.**
- Better short-interval theorems shrink this core: to primes below h^{−2/3} under RH, and h^{−1/2} under Cramér.
- Below θ = 1/2 nothing can shrink it further. There the p-intervals have length 2hp² < 2, and each d′ admits at most one or two primes. That is the irreducible discreteness of the primes, the same phenomenon that makes μ singular (section 8b).

**Checked numerically (Observed).** [`lantern/step1_check.py`](lantern/step1_check.py) computes the exact smooth part A_Q(B) − (L_Q/L_{P₀})·A_{P₀}(B) by convolution and compares it, pointwise at 1,500 random y, with the prediction (2h/ln Q)·∫ dμ(y − δ)/δ of part (a):

| θ | median relative error, h = 10⁻², 3·10⁻³, 10⁻³, 3·10⁻⁴, 10⁻⁴ |
| --- | --- |
| 0.85 | 0.38, 0.19, 0.14, 0.083, 0.061 |
| 0.75 | 0.40, 0.12, 0.097, 0.051, 0.040 |
| 0.60 | 0.23, 0.19, 0.11, 0.058, 0.046 (below Huxley; fine under RH) |
| 0.50 | 0.25, 0.22, 0.18, 0.10, 0.099 (the Cramér limit: the error stops falling) |

The mass-weighted share of the smooth part follows 1 − L_Q/L_{P₀}: for example 0.233 against 0.239 at θ = 0.75, h = 3·10⁻³. It drifts a few points above at the finest scales, because the sample covers only part of the support. Raw numbers are in `lantern/step1_theta*.json`.

**Consequences for step 2.**
1. A construction of a balanced point (answer *no*) must make the core A_{h^{−θ}} put the right mass near y at every scale h. Everything else is automatic, through Theorem 5 run in reverse; the converse direction is still to be written.
2. **The Fourier view of the core.** Â_P(ξ) = ∏_{p<P}(1 − 1/p + e^{iξa_p}/p), with ξ ≈ 1/h ≫ P. Controlling the core is controlling oscillatory products whose phases ξ·a_p ≈ ξ/p run over the primes. That is the classical territory of exponential sums over primes with smooth phases (Vinogradov, van der Corput). It is also exactly where the Fang & Fox Fourier and shadow toolkit and the Black Swan "Fourier levels" apply.
3. A proof of *yes* would need a rigidity inside this core.

## 10. Step 2: who carries the mass near a point (added 2026-11-30)

Step 1 left one finite object per scale: the core A_{h^{−θ}} near y. Step 2 looks at the core in three ways.
- A scale recursion shows how the density at scale h is built from the core and from coarser scales.
- The core's Fourier energy turns out to see only seven atoms.
- **The main finding** splits the core into heavy and light atoms. At a point with a derivative, only light atoms may carry the mass, and globally they carry little of it.

Notation is as in section 9, plus:
- ρ_h(y) = μ(B(y, h))/2h, the local density;
- κ_h(y) = A_{P₀}(B(y, h))/2h with P₀ = h^{−θ}, the core density;
- θ_h = L_Q/L_{P₀}, with Q = 1/h; Mertens gives θ_h → θ.

### 10a. The scale recursion (Proposition 7; Proven, sketch)

**Proposition 7.** Let θ > 12/17, and let

  R_h(y) = (1/((1 − θ_h)·log Q))·∫_{a_Q}^{a_{P₀}} dμ(y − δ)/δ.

Integrating by parts shows that R_h is a logarithmic average of the left-hand densities μ([y − δ, y])/δ over h ≲ δ ≲ h^θ. Write ρ̃_h(y) = A_Q(B(y, h))/2h for the density of the discretized law, which Lemma 3′ ties to ρ_h. Then for every y,

  ρ̃_h(y) = θ_h·κ_h(y) + (1 − θ_h)·R_h(y) + E_h(y),

where |E_h(y)| is at most ε(h) times the largest local density at scales between h and h^θ, with ε(h) → 0.

*Proof sketch.* Apply Lemma 4 to J = B(y, h), and estimate the smooth part exactly as in the proof of Theorem 5. Without a derivative, the near range and the top edge are bounded by the local densities there instead of by D. ∎

**Innovation form.** ρ̃_h − R_h = θ_h·(κ_h − R_h) + E_h. The only new information at scale h is how far the core sits from the logarithmic average of the coarser scales. At a point with G′(y) = D, both R_h and κ_h tend to D.

**Measured (Observed).** [`lantern/step2_core.py`](lantern/step2_core.py), θ = 3/4: 1,200 Lebesgue-random and 1,200 μ-random points in [0.25, 1.25], at h = 10⁻² down to 7.8·10⁻⁵ in octaves.
- *Lebesgue points.* The median of log₂(κ_h/R_h) rises from −0.94 to −0.51, and its quartiles narrow from (−2.55, 0.03) to (−1.40, 0.12). So the core sits about 30% below the coarse average: a Lebesgue-typical point drifts down (section 10d).
- *μ points.* The median falls from +2.53 to +0.83, while the upper quartile grows from 3.9 to between 7 and 9. These are the heavy atoms of 10c.
- *Octave changes.* At Lebesgue points the median octave-to-octave change of log₂(κ_h/R_h) falls from 1.46 at the coarsest octave to 0.62 at the finest.
- *Persistence.*
  - Of the Lebesgue points with |log₂(κ/R)| ≤ 1 at one octave, 56% stay so at the next octave at the coarsest scales, and 78% at the finest.
  - With the band ±0.5, the figures are 36% and 49%.
  - No sampled point stays within ±0.5 at all eight octaves; 3 stay within ±1.

### 10b. Distinct atoms, and what the Fourier energy sees (Lemma 8; Proven)

**Lemma 8.** The atoms s_d = log(d/φ(d)), for squarefree d, are pairwise distinct.

*Proof.* Suppose two different sets of primes S and T give the same sum. Remove the primes they share. Then S and T are disjoint and not both empty, and

  ∏_{p∈S} p·∏_{p∈T}(p − 1) = ∏_{p∈T} p·∏_{p∈S}(p − 1).

Let q be the largest prime in S ∪ T, say q ∈ S. Then q divides the left side. On the right, the primes of T differ from q, and each p − 1 with p ∈ S is smaller than q. So q does not divide the right side. ∎

**Consequence (Wiener's theorem).** The mean of |Â_P|² over [−T, T] tends, as T → ∞, to the sum of the squared atom masses:

  W_P² = Σ_d w_d² = L_P²·∏_{p<P}(1 + 1/(p − 1)²) ≍ 1/log² P.

Over one octave band [T, 2T], the mean equals W_P² plus the pair correlation of the atoms at distances about 1/T.

**Measured (Observed).** [`lantern/step2_bands.py`](lantern/step2_bands.py), 20,000 random frequencies per octave band, P = 10³ and 10⁴:
- *Above 2P.* In every band from 2P up to 2¹⁴P, the mean of |Â_P|² is between 0.97 and 1.02 times W_P²; the standard error is 0.9%.
- *Near ξ ≈ P.* There is a dip: 0.88 and 0.91 in [P, 2P]. There the phases ξ·a_p ≈ ξ/p of the largest primes are of order 1, not yet spread around the circle.
- *Below P/2.* There is an excess, rising to 3.6 (P = 10³) and 2.2 (P = 10⁴) in the band at P/64. This is the coarse structure of μ.
- *Log grid.* On a logarithmic grid over [P, 10⁴P], the median of |Â_P|/W_P is 0.73, the 99th percentile 2.35, and the maximum 3.3 (P = 10³) and 3.4 (P = 10⁴).

So in L² the core's atoms look like a Poisson cloud at every fine scale.

**But W_P² is a statement about seven atoms.** The atoms d = 1, 2, 3, 5, 6, 7, 10 carry 93.9% of the product ∏_p(1 + 1/(p − 1)²) = 2.826. Mean-square Fourier information sees little beyond the heaviest atoms, and 10c shows that the question lives in the light ones. So a Fourier attack must remove the heavy atoms first. One way keeps the product form, the tilt

  A_P^{(σ)} = L_P·Σ_d φ(d)^{σ−1}·δ_{s_d}, with Fourier transform L_P·∏_{p<P}(1 + (p − 1)^{σ−1}·e^{iξa_p}).

By Rankin's trick, the mass on atoms with φ(d) ≥ X is at most X^{−σ} times the tilted mass.

### 10c. Heavy and light atoms (Lemma 9, Corollary 10; the main finding)

Fix τ > 0. At scale h, call an atom s_d of the core A_{P₀} **heavy** if its weight w_d = L_{P₀}/φ(d) exceeds τh. A heavy atom alone adds more than τ/2 to κ_h. The other atoms are **light**.

**Lemma 9 (no heavy atom near a point with a derivative).** Suppose G′(y) = D ∈ [0, ∞). Then

  φ(d)·δ_d·log(1/δ_d) → ∞ as δ_d = |y − s_d| → 0.

This is @mucoucah's log-ratio divergence (reduction R2, credited in section 1), restated in our coordinates. It is also the remark after Lemma 2, made precise. Such a y is never itself an atom: the spike of an atom at y would give μ([y, y + t]) ≥ c/log(1/t), which is far more than O(t).

*Proof.* Fix η > 0.
- First suppose d has no prime factor above 1/(ηδ_d). Lemma 2 puts mass at least (e^{−γ} − o(1))/(φ(d)·log(1/δ_d)) in [s_d, s_d + ηδ_d], to the right of s_d.
  - If s_d < y, this mass lies inside B(y, δ_d) and outside B(y, (1 − η)δ_d).
  - If s_d > y, it lies inside B(y, (1 + η)δ_d) and outside B(y, δ_d).
- Either way, M(r) = μ(B(y, r)) grows by at least that much while r moves by ηδ_d. A derivative gives M(r) = 2Dr + o(r), so the growth is at most 2Dηδ_d + o(δ_d). Hence φ(d)·δ_d·log(1/δ_d) ≥ e^{−γ}/(2Dη + o(1)), and η was arbitrary.
- If instead d has a prime factor above 1/(ηδ_d), then φ(d)·δ_d ≥ 1/(2η) directly. ∎

**Corollary 10 (only light atoms near a balanced point).** Let G′(y) = D > 0 and θ > 12/17. For every τ > 0 and all small h, no atom of A_{h^{−θ}} within h of y is heavy. So the light atoms alone carry the window mass of Theorem 5:

  (light part of A_{h^{−θ}})(B(y, h)) = 2Dh + o(h).

*Proof.* By Mertens, w_d = L_{P₀}/φ(d) = (1 + o(1))·e^{−γ}/(θ·φ(d)·log(1/h)). For an atom at distance δ ≤ h, Lemma 9 together with δ·log(1/δ) ≤ h·log(1/h) gives φ(d)·h·log(1/h) → ∞. So w_d = o(h). ∎

**How much do the light atoms carry? (Recalled and Observed.)**
- *Recalled, classical.* Under A_{P₀}, log d/log P₀ has the limiting density e^{−γ}ρ(u), where ρ is Dickman's function. This is the law of the smooth part of a random integer.
- At fixed τ, an atom is heavy at scale h when d is below 1/h up to logarithmic factors. So the heavy share tends to F(1/θ), with F(u) = e^{−γ}∫₀^u ρ(t) dt. For 1 ≤ u ≤ 2 this is F(u) = e^{−γ}(2u − u log u − 1).

| θ | F(1/θ) | heavy share measured at h = 7.8·10⁻⁵: τ = 1, τ = 1/8 | light share 1 − F(1/θ) | factor 1/(1 − F(1/θ)) |
| --- | --- | --- | --- | --- |
| 1/2 (Cramér limit) | 0.906 | 0.914, 0.968 | 0.094 | 10.6 |
| 0.6 | 0.832 | 0.829, 0.913 | 0.168 | 6.0 |
| 2/3 (RH limit) | 0.781 | 0.773, 0.868 | 0.219 | 4.6 |
| 12/17 (Huxley limit) | 0.752 | not measured | 0.248 | 4.0 |
| 3/4 | 0.720 | 0.696, 0.808 | 0.280 | 3.6 |
| 0.85 | 0.652 | 0.607, 0.737 | 0.348 | 2.9 |

- The τ = 1 measurements sit within 0.05 of the Dickman values.
- The τ = 1/8 ones are higher and drift down toward them as h falls (from 0.92 to 0.81 over eight octaves at θ = 3/4). The heavy threshold is d ≈ 1/(τh·log(1/h)) rather than 1/h. That moves u by about (log log(1/h) + log(1/τ))/(θ·log(1/h)), so the convergence is slow.

**So a point with a positive derivative is a point where light atoms are over-represented by the factor in the last column, at every scale.** Globally, light atoms carry:
- 28% of the core at θ = 3/4;
- 25% in the core that Huxley's theorem forces us to keep (θ just above 12/17);
- 22% under RH;
- 9% at the Cramér limit.

**Measured: how often are the allowed windows full? (Observed.)** [`lantern/step2_light.py`](lantern/step2_light.py) uses the same sample points as 10a.
- At h = 7.8·10⁻⁵, take the Lebesgue-random windows that hold no heavy atom. These are the only windows that Lemma 9 allows near a balanced point.
- The table shows how often the light atoms alone reach the coarse average R_h:

| θ | 0.85 | 3/4 | 2/3 | 0.6 | 1/2 |
| --- | --- | --- | --- | --- | --- |
| median of light/R (τ = 1) | 0.83 | 0.64 | 0.44 | 0.30 | 0.09 |
| light/R ≥ 1, τ = 1 | 33% | 24% | 18% | 14% | 6% |
| light/R ≥ 1, τ = 1/8 | 23% | 13% | 6.5% | 4.1% | 1.0% |

- *Where the heavy atoms are.* At θ = 3/4 they sit in only 7.5% of Lebesgue windows at the finest scale (19% at h = 10⁻²), yet they carry 82% of the Lebesgue-averaged core. At μ points they are in about 55% of windows and carry 99% of the core.
- *Trend in h.* At every θ, the median of light/R in heavy-free windows rises as h falls. Over the eight octaves it goes from 0.45 to 0.64 at θ = 3/4, and from 0.00 to 0.09 at θ = 1/2.
- *Already over-represented.* Near Lebesgue points the light atoms are over-represented by about a factor of 2 at θ = 3/4: median 0.64 against a global share of 0.30.
  - They are the spike tails of heavier atoms: combs of children d′p at s_{d′} + a_p.
  - A comb is smooth at scale h once its spacing, about log p/p², falls below h, that is, roughly once p > h^{−1/2}.

![Left: the share of heavy-free windows whose light atoms reach a fraction x of the coarse average, for θ from 1/2 to 3/4. Right: the heavy share of the core against θ, measured and Dickman.](figures/fig_light.png)

**What this means (Heuristic).**
1. **At the Cramér limit the light core is lumpy.** The combs of primes near h^{−1/2} have spacing about h·log(1/h)/2, which is more than h. So an allowed window catches light mass only now and then.
2. **The decisive object is the light part of A_{h^{−1/2}} near y.**
   - Suppose primes in short intervals behave as Cramér's model predicts. Then Theorem 5 applies for every θ > 1/2.
   - A balanced point then needs heavy-free windows full of lumpy light atoms at every scale, about ten times their typical share.
   - Unconditionally, the same holds for θ just above 12/17, with the factor 4.0.
3. **This weakens section 5's case for *no*.**
   - Section 5 argued from gentleness alone. Lemma 9 adds a constraint that section 5 ignored: the heavy atoms carry most of the expected mass, and a balanced point must keep away from all of them.
   - Under that constraint, full allowed windows are a minority at every θ we measured: 6–33% of allowed windows. These are frequencies, not yet the branching odds.
   - It is not yet a case for *yes*. The trends in h are upward, and our scales are far from asymptotic: P₀ ≤ 113 at θ = 1/2.

### 10d. How fast the density runs off (Observed; Proposition 11, Proven, sketch)

Medians of ρ_h over 12 octaves, h = 0.1 down to 4.9·10⁻⁵:
- **Lebesgue points:** ρ_h ≈ c/log(1/h), with c between 1.42 and 1.73 at every scale. A typical point loses density only logarithmically; this is the drift seen in 10a.
- **μ points:** ρ_h grows like a power, about h^{−0.24}. log₂ρ_h rises by 0.24 per octave on average, from −0.61 to +2.17.

**Proposition 11 (μ lives on a set of Hausdorff dimension 0).** For μ-almost every y,

  lim inf_{h→0} log μ(B(y, h))/log h = 0.

Hence μ is carried by a set of Hausdorff dimension 0.

*Proof sketch.* Write y = Σ_{p | n} a_p for a random n, the events p | n being independent with probability 1/p. Fix ε > 0.
- With probability about ε (Mertens), n has no prime factor in [Q^ε, Q). Then the part d of n below Q is its part below Q^ε. With probability at least F(2) = 0.906, d ≤ Q^{2ε}, because the logarithm of the smooth part has the same law at every scale.
- The primes ≥ Q move y by at most 1/Q, with probability 1 − O(1/log Q).
- Every n′ with the same primes below Q, and a tail at most 1/Q, lies within 1/Q of y. So μ(B(y, 1/Q)) ≥ (1 − o(1))·L_Q/φ(d) ≥ c·Q^{−2ε}/log Q.
- Take Q_k = exp(exp(Ck)) with C large. Then the blocks [Q_k^ε, Q_k) are disjoint, the events are nearly independent, and they happen infinitely often almost surely (conditional Borel–Cantelli).
So the lower local dimension is at most 2ε, for every ε > 0. The dimension statement is the standard density lemma: Falconer, *Techniques in Fractal Geometry*, Proposition 2.3, as we recall it. ∎

We have not seen Proposition 11 stated, but it is close to Erdős's own singularity argument and is probably known; a literature check is pending.
- Erdős proved that μ is singular. Proposition 11 is a much stronger form: μ sits on a set of Hausdorff dimension 0.
- Points with a positive derivative have local dimension exactly 1 and a convergent density. Both Lebesgue measure and μ give the set of such points measure zero, so these points must be constructed, or ruled out, by hand.

### 10e. Where step 2 leaves the two routes

- **Disproof (answer *no*).**
  - At every scale, and for every admissible θ, we need a heavy-free window whose light atoms reach the coarse average.
  - The nested windows must keep finding such a child, with odds of at least about one half per octave.
  - Next measurement: the branching odds themselves, that is, whether a full allowed window has full allowed children.
- **Proof (answer *yes*).** Show that the light atoms of the core cannot be over-represented by the factor 1/(1 − F(1/θ)) at every scale. Candidate tools: the Rankin tilt of 10b, which keeps the product form, and the comb structure of the children d′p near the Cramér limit.
- **Both routes now point at one finite object:** the light part of A_{h^{−θ}} near y. Here θ is just above 12/17 unconditionally, 2/3 under RH, and 1/2 under Cramér.
- **Literature, still pending:** the erdosproblems.com forum, Erdős 1939, Tucker's theorem, and Proposition 11.

**Reproduce step 2.** Run these in a directory that holds `fine/` from the section "Reproduce":

```bash
python3 step2_core.py 0.75                                                      # 10a, a few minutes
for t in 0.5 0.6 0.667 0.75 0.85; do python3 step2_light.py $t 1,0.125; done   # 10c and 10d, seconds each
python3 step2_bands.py 1000,10000 20000                                         # 10b, about 20 seconds
python3 fig_step2.py                                                            # figures/fig_light.png
```

Raw numbers are in `lantern/step2_theta0.75.json`, `lantern/step2_light_theta*.json` and `lantern/step2_bands.json`. The per-point arrays (`.npz`) are not committed; `step2_light.py` rebuilds them in seconds.
