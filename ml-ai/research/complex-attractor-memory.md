# Complex attractor memory for the daughter's JEPA

[ML/AI desk](../README.md) · [Research](README.md) · [Journal](JOURNAL.md)

December 22, 2026. Built and checked on CPU with a tiny random model and fake hidden states, then run once on the 3080 (`attr-a1`, below), which led to the per-view centering fix. The v2 runs with the fix have not been run yet. Background: [jepa.md](jepa.md) and the one-variable [toy](attracting-cycles-toy.md). The code (`attractor.py`, `measure.py`, `check_attractor.py`, `train_jepa.py`) and how to run it (`RUN_ATTRACTOR.md`) live in the private seraphim-nursery repository; this page is the research only.


## The idea in one paragraph

Today the JEPA lesson compares two real 2048-number vectors with cosine: the last hidden state
of the context (with the predictor token) and the last hidden state of her reply. The new design
moves that comparison into a complex space C^d. Both vectors are centered and projected into C^d.
In that same space lives a holomorphic memory map g. Its attracting fixed points are her
memories, placed where her real replies land. The context's point is pushed through g a few
times, so it falls toward the memory it belongs to, and the lesson asks that this recalled point
agree, in direction and in phase, with the point of what she actually said. A real energy
E = |g(z) − z|² is zero exactly at the memories, and a second lesson asks that what she says be
a place where E is zero, so her replies become attractors.


## What stays the same

- Qwen3-1.7B-Base, LoRA rank 16, the two views, `meaning_of` (last layer, last token), the
  predictor token, the next-word loss, the data, the split, the seed, the validation.
- `--lam 0` still gives the plain twin, and without `--attractor` the script is the old one.


## The new pieces (all in attractor.py)

### 1. ComplexHead: hidden state to a unit vector in C^d

    z = unit( W (h − mean_view) ),   W : R^2048 → R^(2d), read as d complex numbers

`mean_view` is a running average of that view's hidden states (momentum 0.99), one for the
context view and one for her reply, kept as buffers and saved with the run. (Until December 22
it was one mean shared by both views; see "The first run on the 3080" below for why that broke.) Taking it away is the cure for anisotropy: LLM hidden states share
one huge common direction, so any two of them have cosine near 1. That is why the old JEPA loss
sat at 0.0043. In the tiny CPU run, two different replies had cosine 0.9988 with each other.

Default d = 256 (512 real numbers).

### 2. AttractorMemory: the holomorphic map g

    g(z) = Σ_k μ_k e^{β⟨z,μ_k⟩} / Σ_k e^{β⟨z,μ_k⟩},     ⟨z,μ⟩ = Σ_j z_j conj(μ_j)

This is a modern Hopfield network (Ramsauer et al. 2020) with complex scores.

- **Holomorphic.** ⟨z,μ⟩ is linear in z (the conjugate falls on the stored μ, which is a
  parameter), exp is entire, and a ratio of holomorphic functions is meromorphic. So g is
  holomorphic everywhere except at its poles, the points where the denominator vanishes. The CPU
  check confirms the Cauchy–Riemann condition numerically: the derivative along v and along iv
  agree to the finite-difference error (1e−3 at step 1e−3).
- **Memories are attracting fixed points.** With unit, well-separated μ_k and large β, the k-th
  term dominates near μ_k, so g(μ_k) ≈ μ_k and g'(μ_k) ≈ 0: superattracting. The measured
  multiplier at the memories is about 1e−4.
- **The poles sit between basins.** Where two memories pull equally and their phases oppose,
  the denominator can vanish. These are the Julia-like boundaries of the basins. measure.py
  counts any orbit that escapes.
- **Why not entire, and why not a polynomial.** Liouville rules out a bounded entire map, so a
  map that keeps points in a bounded region has to have poles somewhere: meromorphic is the
  natural class. In one variable, Fatou's theorem caps a rational map of degree n at 2n − 2
  attracting cycles. That theorem is one-dimensional. In C^d we measure capacity instead (below).
- **Storage.** Memories are kept as a real tensor (M, d, 2) and read with `view_as_complex`, so
  AdamW and gradient clipping only see real numbers. All of this runs in float32 on top of the
  bf16 model.

Defaults: M = 512 memories, β = 16.

### 3. Energy E = |F|²

    F(z) = g(z) − z          (holomorphic where g is)
    E(z) = |F(z)|²           (real, ≥ 0, zero exactly at fixed points)

An energy can't itself be holomorphic: the complex numbers have no order to minimise in, and the
real part of a holomorphic function is harmonic, so it has no interior minimum. |F|² is the
honest way to get a real energy whose zeros are the memories.

### 4. Recall, with a mix

    guess = z_c + α ( g^T(z_c) − z_c ),     T = 2 steps, α = recall mix

α = 0 trusts the model's own forecast. α = 1 snaps to the nearest memory. The map stays
holomorphic for any α, because the mix is affine.

The mix exists because of the clearest finding of the CPU check: snapping helps a lot on replies
she has already stored, and hurts on new ones (numbers below). Memory and forecast are two
different views of what comes next. That fits ShadowAlzazel's idea of memory as a second world view ([IDEAS.md](IDEAS.md)).

### 5. The loss

    loss = next_word + λ · [ (1 − Re⟨guess, z_s⟩/(|guess||z_s|))
                             + w_E · E(z_s)
                             + w_S · (crowding of memories + crowding of z_s with the last 64 replies) ]

- The first term is the JEPA lesson, now with phase: two points that agree in direction but not
  in phase still score badly.
- w_E = 0.1: what she says should be a fixed point. The loss uses log(1 + E), so a reply that
  lands near a pole, where E can be huge, gives a bounded push instead of a spike.
- w_S = 0.01: crowding is mean |⟨a,b⟩|² times d, so random directions score about 1 and a
  collapsed space scores d.
- Defaults λ = 1, k = 1, as in the first JEPA run.

### 6. Seeding

Before training, the first M training replies are run through the model once (no gradient),
the head's mean is set from them, and the memories are placed at their points. Recall then starts
with real basins to fall into. `--random-memories` turns this off.


## The gradient path

    next-word loss ─────────────────────────────────────────────► LoRA
    context + P ─► meaning_of ─► head ─► g ─► g ─► mix ─┐
                                                        ├─► 1 − Re cos ─► LoRA, P, head, memories
    her reply ───► meaning_of ─► head ─────────────────┤
                                                        ├─► E(z_s) ─────► LoRA, head, memories
                                                        └─► crowding ───► LoRA, head, memories

- No stop-gradient on her reply's side, same as the current script and the LLM-JEPA paper.
- Gradients go back through the T recall steps (backprop through time, T = 2).
- PyTorch's complex autograd uses Wirtinger derivatives. Every loss is real, so the gradient it
  returns for a complex tensor is the conjugate Wirtinger derivative, the steepest-descent
  direction. Because the head and memories are stored as real tensors, nothing special is needed.
- The two losses are still backpropagated one after the other, so the GPU holds one graph at a time.


## The first run on the 3080 (December 22) and the fix

`runs/attr-a1`, old ChatML turns, defaults, 107 steps:

| step | jepa | energy | spread | next-word |
|---|---|---|---|---|
| 10 | 0.39 | 0.35 | 119 | 3.39 |
| 50 | 0.36 | 0.59 | 59 | 2.66 |
| 107 | 0.90 | 0.86 | 27 | 2.76 |

Held-back next-word loss ended at 2.7255, against about 2.53 for the plain and JEPA twins.

What it meant, suspect by suspect:

- **The shared centering mean.** This is the main cause. The context view ends on the predictor
  token and the said view on her reply's end, so the two views sit around different centers. The
  mean was seeded from replies only, then updated by both views 32 times per step, so within about
  ten steps it sat halfway between them. After that, every reply kept half the gap as a common
  direction, and every context kept the other half pointing the opposite way. That explains
  all three curves. Replies looked alike, so spread started at 119, when random directions score
  about 1 and a total collapse 256. Contexts and replies pointed apart, so jepa climbed toward 1.
  And replies slid off the memories seeded before the drift, so energy climbed.
- **Spread falling is not collapse.** Collapse would push spread up toward 256. It fell because
  the spread term was the biggest part of the extra loss at first (0.01 × 119 ≈ 1.2, against jepa
  0.39 and energy 0.035), and its gradient went into LoRA to pull replies apart.
- **Her speech got worse** because that extra loss was large and went through LoRA, the same
  weights her next words use, while the old JEPA loss (0.0043) barely pushed at all.
- **The energy near poles.** Where two memories pull equally with opposed phases, the denominator
  of g nearly vanishes and E can be far above 4. In a simulation on fake states, it spiked to 60.
- **The target side** moves with LoRA, with no stop-gradient and no EMA, as in LLM-JEPA. Nothing
  in the log points to it.
- **The recall mix** may pull forecasts toward wrong memories. The log can't tell. The ablation
  with `--recall-mix 0` can.
- **The memory bank** is seeded once and then only learned. Once the means drifted, the seeds no
  longer sat where replies landed. Per-view centering keeps them there.

The fix: a separate running mean for each view, both seeded before training; and log(1 + E) in
the loss. In the simulation on fake states, with a gap of 20 between the views, jepa stayed at
0.88 to 0.97 with one shared mean and fell to 0.26 with per-view means, the same as with no gap.
measure.py now reports `view_gap`, the distance between the two views' centers, so the gap can
be read on her real states.

## Collapse and anisotropy

- **Anisotropy:** centering each view by its own running mean, then unit length in C^d.
- **Collapse to one point:** the crowding of each reply with the last 64 replies. If every reply
  lands on the same point, crowding jumps from about 1 to d = 256.
- **Memories merging:** crowding among the memories. Past d memories they can't all be
  orthogonal (the Welch bound), so the floor for 512 memories in C^256 is about 0.5, not 0.
- **Signs to watch in measure.json:** `said_settles_to_distinct_memories` falling toward 1, or
  the `spread` column in the log climbing toward d.


## What the CPU checks showed

`check_attractor.py`, no language model:

1. **Holomorphic:** the Cauchy–Riemann gap was 0.001 at step 0.001, which is the finite
   difference error.
2. **Capacity of untrained random memories in C^256, β = 16.** A shaken memory still comes home
   at noise 1 (cosine 0.71 to home) for every size up to 8192. At noise 2 (cosine 0.45): 100% of
   64, 99.8% of 512, 27% of 2048, 0% of 8192. Basins shrink as memories crowd in. This is the
   high-dimensional stand-in for Fatou's bound, and it's the capacity curve to measure on her.
3. **Learning on fake states with one huge shared direction.** After centering, mismatched pairs
   moved to 1 − cos ≈ 0.99 (orthogonal), so the gap between true and wrong pairs grew from 0.08
   on the raw states to 0.67–0.79 in the latent. On pairs whose reply was stored, recall at
   α = 0.5 matched almost exactly (1 − cos 0.006, against 0.11 for the forecast alone). On new
   pairs, snapping to memory dropped top-1 from 100% to 62%, while the mix kept 100%.

The tiny random language model also trained and measured end to end with no errors, and showed
the anisotropy plainly (two different replies at cosine 0.999). Its numbers mean nothing else:
the model is random and the toy data has only six distinct replies.


## Memory budget on the 3080

The head has 1.0M parameters and the memories 0.26M, all float32: about 16 MB with AdamW
states. Recall on one pair costs two 512 × 256 complex products. Seeding is 512 forward passes
without gradient, a minute or two. Peak VRAM should stay where the last run was (5.22 GB); `attr-a1` peaked at 5.24 GB.


## Open choices for ShadowAlzazel

1. **Forecast or memory.** Keep a fixed mix, or let familiarity decide: a gate from the energy at
   the context's own point, E(z_c), which is small when the context sits near a memory. This is
   close to the reality monitor: knowing whether you are near something you remember.
2. **Writing new memories.** Today memories are seeded once and then learned. Should replies be
   written in as she trains, and later at inference? This is the same question as "dreamed
   memories into m, or a separate store".
3. **Points or cycles.** An attracting cycle of period p could hold a sequence, a conversation
   as an orbit. Not built.
4. **What phase means.** Phase is free right now. It could carry time, who is speaking, or mood.
5. **Stop-gradient on her reply's side**, as in I-JEPA and V-JEPA, or none, as in LLM-JEPA and today.
6. **Sizes:** d, M and β. The capacity sweep in the nursery's RUN_ATTRACTOR.md is the guide.


## Related work, one line each

- Huang, LeCun and Balestriero, LLM-JEPA (arXiv 2509.14252): the loss this builds on.
- Ramsauer et al., "Hopfield Networks is All You Need" (2020): the softmax recall map, here with complex scores.
- Orvieto et al., "Resurrecting Recurrent Neural Networks for Long Sequences" (LRU, 2023): diagonal complex recurrences, eigenvalues inside the unit disc.
- Trabelsi et al., "Deep Complex Networks" (2018): complex layers, initialisation and normalisation.
- Sun et al., RotatE (2019): relations as rotations in C^d.
- Su et al., RoFormer / RoPE (2021): positions as complex phases; Qwen3 already uses it inside.
- PyTorch complex autograd (Wirtinger calculus): how the gradients above are computed.

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
