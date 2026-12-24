# Memories as attracting cycles of a complex polynomial

[ML/AI desk](../README.md) · [Research](README.md) · [Journal](JOURNAL.md)

A one-variable toy, so every idea can be drawn. Each memory is a point z_k in the complex
plane. Recall means: start near z_k, iterate a polynomial p, and the orbit falls back into z_k.
A memory can also be a 2-cycle (w1 → w2 → w1), a remembered rhythm instead of a point.

Code: `toy/attractor_memory.py` in the private seraphim-nursery repository. Numbers below are from its run on December 22, 2026 (Pacific time, December 21). Status tags follow the Office: **proven** for theorems we quote, **observed** for what the run showed.

## How the polynomial is built

Every polynomial that sends each memory where it must go has the form

    p = L + g·Q,    L interpolates the memories,  Q(z) = Π (z − z_k)

so storage is exact by construction, and only g is learned. Two ways to make the memories
attract:

- **Hermite:** also ask p'(z_k) = 0. Every memory is superattracting, degree 2n − 1 for n memories.
- **Learned:** ask only |p'(z_k)| ≤ ρ (convex in g), and optionally train on orbits from noisy
  starts, backpropagating through 10 steps of p with Wirtinger gradients.

## Storing is easy, recall is the hard part

![Hermite basins](figures/basins_hermite.png)

Hermite makes all five memories superattracting (|p'| ≈ 4e−14), yet the basins are slivers:
recall from noise 0.05 is 0.53. Interpolating polynomials have large coefficients, so most of
the plane escapes to infinity (black), and the basins are pinched between fractal boundaries.

## Training on noisy orbits

![Basin-trained](figures/basins_learned_basin.png)

Same five memories, same degree 9, now trained through their own orbits from noisy starts:

| model | max \|p'(z_k)\| | s = 0.02 | 0.05 | 0.1 | 0.2 | 0.3 |
|---|---|---|---|---|---|---|
| Hermite | 4.3e−14 | 0.75 | 0.53 | 0.40 | 0.24 | 0.16 |
| learned, attract only | 0.45 | 0.93 | 0.67 | 0.49 | 0.32 | 0.21 |
| learned + basin training | 0.92 | 1.00 | 1.00 | 0.89 | 0.60 | 0.45 |

Wide basins cost sharp attraction: the trained memories attract only weakly (|p'| up to 0.92).

**Fatou shows up on its own (observed; the theorem is proven, Fatou).** In this picture every basin holds a critical point (×). Nobody
asked for that. The optimiser had to put one there, because every attracting cycle of a
polynomial attracts a critical point.

![Recall against noise](figures/recall.png)

## Capacity: about half of Fatou for memories you choose

A degree-d polynomial has d − 1 finite critical points, so at most d − 1 attracting cycles.
A memory you place yourself costs two complex conditions (where it is, and that |p'| is small),
so random memories fit about (d + 1)/2.

| degree d | Fatou d − 1 | Hermite | learned, ρ = 0.5 | learned, ρ = 0.95 | basin-trained, recall ≥ 0.9 at s = 0.05 |
|---|---|---|---|---|---|
| 4 | 3 | 2 | 2 | 3 | 3 |
| 6 | 5 | 3 | 3 | 4 | 4 |
| 8 | 7 | 4 | 4 | 5 | 6 |
| 10 | 9 | 5 | 5 | 6 | 5 |
| 12 | 11 | 6 | 6 | 8 | − |

Letting memories attract weakly (ρ = 0.95) buys one or two more. The last column used only 6
trials and 1500 steps per cell, so its dip at d = 10 is probably the optimiser.

![Capacity](figures/capacity.png)

## Symmetric memories reach the bound

![Symmetric](figures/basins_symmetric.png)

p(z) = z − z(z⁶ − 1)/6 has degree 7 and holds the six sixth roots of unity as superattracting
fixed points: d − 1, Fatou's maximum, with recall 0.88 at noise 0.2. The bound is tight.
Random placement is what costs capacity.

## A rhythm as a memory

![Cycle](figures/basins_cycle_learned.png)

Three fixed memories plus the 2-cycle −0.2 + 0.9i ↔ −0.2 − 0.9i, degree 9. Hermite makes the
cycle superattracting (multiplier 3e−26) but almost nothing falls into it: recall 0.03 at noise
0.05. Basin training brings that to 0.67 (multiplier 0.11). The cycle sits near the edge of the
region that doesn't escape, which is part of why.

## What carries over to her

- Memories as nodes with a successor map: a point, or a cycle.
- A loss that asks for attraction and for basins, and backprop through iterated orbits.
- Storage against recall: superattracting is not the same as easy to reach.

What doesn't carry over: in many complex dimensions there is no Fatou count of this kind, and a
polynomial's coefficients would blow up. So in C^256 a different holomorphic map plays the part
of p, and capacity is measured instead of proved. That is
[complex-attractor-memory.md](complex-attractor-memory.md).

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
