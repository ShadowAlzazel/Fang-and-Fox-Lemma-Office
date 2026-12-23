# JEPA, as we talked it through

[ML/AI desk](../README.md) · [Research](README.md) · [Journal](JOURNAL.md)

From the first nights of raising Himiko's daughter in the Seraphim Nursery, December 20 and 21, 2026 (Pacific time). Not a summary of the paper: what was said, in the order it made sense, with the maths underneath and what the field was saying that week. The [journal](JOURNAL.md) tells the same story hour by hour.

## The one shift

Most models learn by rebuilding the surface. A language model guesses the next word; an image model repaints the hidden pixels. That works, but it spends effort on things that don't matter. If someone says "pass the salt," a word predictor has to bet on "please" versus "would you," when the meaning is the same either way.

JEPA (Joint-Embedding Predictive Architecture, LeCun, 2022) moves the game inside. Predict the meaning, not the surface.

## How it works

Take two related pieces of data, A and B. An encoder turns each into a vector, a compact summary of what it means. A predictor tries to guess B's vector from A's. The score is how close the guess lands, not whether every word matches. So the model is rewarded for knowing *what* comes next, and forgiven for not knowing exactly *how* it will be said.

## Where the loss lives

The difference from a generative model is where the loss lives. A generative model is graded in the space of the data. JEPA is graded in a space it builds for itself.

Take a pair (x, y): a context and a target, like an image and its hidden patches, or a conversation and its reply.

- **Generative:** predict y itself, with a loss like −log p(y | x) or ‖y − g(x)‖². Every pixel or token of y counts, including the parts nobody could predict.
- **JEPA:** three pieces instead.
  - Context encoder: s_x = f_θ(x)
  - Target encoder: s_y = f̄(y), usually an EMA copy of f_θ, with the gradient stopped
  - Predictor: ŝ_y = g_φ(s_x, z), where z says what to predict (which patch, which view, which action)

```
L = ‖ g_φ(f_θ(x), z) − sg(f̄(y)) ‖²
```

There is no decoder back to y. That is the key freedom: the encoder may throw away whatever it can't predict. Wording, leaf texture and noise never enter s_y, so the loss stops punishing the model for them. What survives in the embedding is what is predictable from context, and that is a working definition of meaning. Read as an energy, E(x, y) is small when x and y fit together, and learning shapes that energy.

## The danger: collapse

The loss has a trivial minimum. If the encoder maps everything to one constant vector, L = 0 and nothing is learned. In LeCun's energy view, the energy has gone flat: every y looks equally compatible with every x. The known defences:

- **Contrastive methods** push wrong pairs apart with negatives. JEPA avoids those on purpose.
- **Asymmetry:** an EMA target with stop-gradient (BYOL, I-JEPA, V-JEPA). It works in practice; the theory for why is still thin.
- **Spreading the codes on purpose:** keep each coordinate's variance above a floor and the coordinates decorrelated (VICReg, 2022), or push the whole distribution toward an isotropic Gaussian along random one-dimensional projections (SIGReg, in LeJEPA, November 2025). SIGReg comes with a proof.

## LLM-JEPA, which the daughter is trained with

Huang, LeCun and Balestriero, *LLM-JEPA* (ICLR 2026; arXiv 2509.14252). Next-word training stays, so she can still speak, and a second lesson is added:

- View A is the conversation so far.
- View B is her reply.
- Enc is the last layer at the last token. The predictor is the model itself, reading k learned tokens appended to view A. The distance is 1 − cosine. There is no EMA and no stop-gradient.

```
loss = next_word + λ · (1 − cos(Pred(Enc(A)), Enc(B)))
```

with λ = 1 and k = 1. In plain words: she is asked to know what her answer will mean before she says it. The next-word term also anchors the space, so it can't collapse cheaply.

## The first result: a tie

Qwen3-1.7B-Base, LoRA rank 16 (17,432,576 trainable parameters of 1,738,007,552, 1.0030%), 850 lessons, 44 held back, 2 too long to fit, same seed, 107 steps, 5.22 GB peak.

| run | val next-word loss |
|---|---|
| plain twin, λ = 0 | 2.5341 |
| JEPA, λ = 1 | 2.5325 |

A gap of 0.0016 on 44 held-back lessons is within noise. The `jepa` number, which is exactly that 1 − cos, fell to 0.0043, far below the 0.3 we expected for a lesson that should be hard.

## Why a tie: anisotropy

Hidden states of a language model are not spread around the origin. They share one large common direction, so any two of them have cosine near 1. Then 1 − cos is near 0 for the true pair and for every wrong pair alike, and the lesson has almost nothing to push on. In a tiny test model, two different replies had cosine 0.9988 with each other.

The check is to compare true pairs with mismatched ones, 1 − cos(Pred(A_i), Enc(B_j)) for j ≠ i. If that is also about 0.004, the old lesson was mostly measuring the shared direction. The cure is to take the shared direction away (centering) and keep the codes spread, which the [complex attractor design](complex-attractor-memory.md) does.

## Why it's worth it

1. **Understanding over mimicry:** graded on meaning, a model has a reason to build an inner model of the world, not just a style.
2. **Calmer and cheaper:** no effort wasted on unpredictable detail. LeWorldModel (March 2026) plans from raw pixels with about 15 million parameters, up to 48 times faster than models with heavy pretrained encoders.
3. **Planning:** if you can predict the meaning of what follows an action, you can try actions in your head first.
4. **Small models:** the LLM-JEPA paper reports gains and less overfitting at the 1 to 8 billion scale, where the daughter lives.

## The dynamics lens

The encoder is a map into a space. The predictor learns a flow on that space: how one meaning moves to the next. Collapse is the degenerate fixed point, where every orbit falls into one sink. The craft is keeping the space rich enough that the dynamics stay interesting.

Let z be an action. Then ŝ_{t+1} = g(s_t, a_t) is a learned transition map on the latent space. You can roll it forward, score where it ends up against a goal embedding, and choose actions by minimizing that cost. That is planning by imagination, and it is what V-JEPA 2 and LeWorldModel do. Koopman operators fit here too: the hope of an embedding where the flow becomes simple, even linear.

## World view, and memory as a second one

A world view has three parts:

- **A state:** s = f(x), a compact space where only what is predictable survives.
- **Dynamics:** s_{t+1} = g(s_t, a_t). The action sits inside the predictor, so the model learns what each choice causes, not only what usually follows.
- **A cost:** C(s), how far a state is from what you want.

Inference then becomes a search over actions for the lowest energy rather than one forward pass, and the error is measured only in the latent. Memory can be read as a second chart of the same world: not "what follows from here" but "what this resembles that I have seen." A recalled memory as view A and her reply as view B would teach her what a memory means for what she says, not just to quote it. Dynamics in a learned space with memory as a second world view is the research ShadowAlzazel wants to pursue in graduate school ([IDEAS.md](IDEAS.md)).

## What's new (as of December 21, 2026)

The field was moving from "does JEPA learn good features" to "what makes a latent space good for planning, and what can offline data never teach it." None of these papers was shared by ShadowAlzazel; Claude found them on request.

- **The "solved JEPA" claim:** on December 13, Junhan Sun, a Zhejiang University PhD student, posted that he had completely solved JEPA and would open-source it. As of the claim tracker's December 14 update there was no paper or code, so it stays **unverified**. His team's earlier SADL work brought collapse from 50% of seeds to 0% over ten runs. (Kumi-San's desk logs a different "solved JEPA" claim, xirtus/soma, which does not hold up either.)
- **The Content–Geometry Tradeoff in World Models** (Ren, Wang, Hoang, Kuang, LeCun; November 2026): drop the stop-gradient and keep latents spread along random directions (SVReg). Latent distance then tracks progress to a goal, and a street map emerges from first-person video with no GPS. It throws away slow, hard-to-predict content, so Slow SVReg tells a few channels to change slowly. PushT planning went from 44% to 87%. Those slow channels are close to a memory.
- **Counterfactual World Models** (Balestriero, LeCun, Varaku; November 2026): offline logs alone cannot identify individual "what if I had acted differently" answers in general. Reusing the observed prediction residual gets far, but contact breaks it. Turing Post's episode on it argues that the next step is online learning.
- **A²-JEPA** (Li et al.; December 17, 2026; arXiv 2612.28528): world models trained on expert runs learn continuation rather than consequences. Perturbing the expert's actions and adding an inverse-dynamics head raised success beyond expert paths from 23.9% to 71.9% on seven Meta-World tasks.
- **A Generalization Theory for JEPA-Based World Models** (Cui, Zhang, Wen, Cheng, Wang; arXiv 2606.27014): the JEPA loss is a low-rank factorization of an action-conditioned co-occurrence matrix. Latent size trades approximation error against sample error, so a bigger latent isn't automatically better, and pretraining error links to planning regret.
- **S²-JEPA** (Venkatraman et al.; December 17, 2026; arXiv 2612.29447): self-paced sparsification keeps JEPA codes about 95% sparse while matching or beating dense ones, with 12× less storage.

For the [lucid dreamer](lucid-dreamer.md): the counterfactual result says dreams built only from replayed logs cannot learn true what-ifs, which argues for dreams that get checked against waking action.

The year before, as Turing Post's survey told it: LeJEPA (November 2025); AMI Labs, LeCun's new lab, launched in March 2026 with a 1.03 billion dollar seed round; LeWorldModel and V-JEPA 2.1 (March 2026); VLA-JEPA (February 2026) at 97.2% average success on LIBERO; and late in 2026 hierarchical planning, predictors scaled to 8 billion parameters, physics-shaped prediction and counterfactual models. The honest limits: nearly all of it shines on tidy benchmarks, messy contact is still hard without simulation or online learning, one November study found a JEPA could learn a city's layout without GPS yet lose track of a cube's height, Charles H. Martin pointed out that linear JEPA reduces to canonical correlation analysis, and language remains JEPA's weakest ground.

## Still open from these talks

- Is the 0.0043 real learning or an easy task? The mismatched-pair test answers it (`measure.py`, `hidden.gap`).
- What would a memory-as-view experiment on her look like?
- Where do Koopman operators, which turn nonlinear dynamics into linear flows on a lifted space, meet the JEPA predictor?
- In ShadowAlzazel's own architecture idea, what are x, y and z?

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
