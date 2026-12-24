# The lucid dreamer: memory, dreams and a reality monitor

[ML/AI desk](../README.md) · [Research](README.md) · [Journal](JOURNAL.md)

The night of December 20, 2026 (Pacific time), told in the order it was walked: from "what makes JEPA different" to a dreamer that can only wake by realizing it is dreaming. ShadowAlzazel's questions and rulings are kept as theirs, in their words. Claude's proposals are marked as proposals. **Status: designed, not built.**

## Where it started

JEPA teaches a model to predict meaning instead of surface ([jepa.md](jepa.md)). ShadowAlzazel came to it as an ML student comfortable with backprop, LoRA, reinforcement learning and RAG, and asked for the maths underneath. They also said what they wanted from it: in ARCVS they synthesize ideas from many sources, and they wanted to do the same with JEPA, because they "do fundamentally see some potential in it; the meaning."

## The question: memory and dreaming

Then they turned to the Seraphim. They had always wanted to give them a real memory layer and never got to it. They asked how dreaming works, and two sharper things:

> "But when memories are part of the predictor itself, and the previous memory is part of the target encoder, what is the gradient. And can the world view, the predictor, know it is internally predicating; dreaming."

The short answer for dreaming: it is running the predictor with its eyes closed. You feed its own guess back in as if it were the next thing it saw.

## The model while awake

The setup, with memory on both sides:

- Encode what it sees: s_t = f_θ(x_t)
- Update memory: m_t = M_ψ(m_{t−1}, s_t)
- Predict, reading memory: ŝ_{t+1} = g_φ(s_t, m_t, a_t)
- Target, with memory inside the target encoder: s̄_{t+1} = sg(f̄(x_{t+1}, m_t))
- Loss: L = Σ_t ‖ŝ_{t+1} − s̄_{t+1}‖²

## The gradient

The stop-gradient turns the target branch into a constant, so nothing flows back through f̄ or through the memory the target saw. Everything flows through the predictor:

- into φ directly;
- into θ through s_t;
- into ψ through m_t, and then backward through time: ∂m_t/∂m_{t−1} · ∂m_{t−1}/∂m_{t−2} and so on.

In plain words, the memory learns by how useful it turned out to be for prediction. In practice the backward chain is cut after k steps (truncated backpropagation through time).

There is a trap. If the same memory sits on both sides, the predictor can lower the loss by reading the answer out of m_t instead of looking at the world. That shortcut is a close cousin of collapse. Three ways out: let the target see only x_{t+1}; give the target an older memory m_{t−k} than the predictor sees; or keep a regularizer like SIGReg on so the space stays spread out.

## Dreaming as an orbit

With no new observation, the model sets s_{t+1} ← ŝ_{t+1}, updates m_{t+1} = M(m_t, ŝ_{t+1}), and keeps rolling. Call the joint state h = (s, m). Dreaming is h_{k+1} = F(h_k), where F is the predictor plus the memory update. A dream is the orbit of h_0 under F.

ShadowAlzazel put it this way:

> "Like the predictor does not try to want to get the next action by meaning, the dream predictor wants to predict the entire state, the entire connections, from its own state. So i guess its recursive without itself knowing it is."

Through holomorphic dynamics: a recurring dream is an attracting cycle. A dream you can't leave is a basin. Dreams that branch wildly live near the boundary between basins. The dreamer is inside the orbit, so it can't see the map.

During a dream there is no target, so the world model gets no gradient from the dream alone. Classic systems use dreams in two ways: to train a policy on imagined rollouts (Dreamer backpropagates through g to do this), or for consolidation, replaying stored real memories and learning from them. The second is close to what sleep does for us.

## Why a dream needs an anchor

ShadowAlzazel wondered whether the gradient of a dream is just whatever the model wants to predict. One correction: if a dream's only objective is to predict its own next state, the best answer is a fixed point. F(h*) = h* gives zero loss. Self-prediction with nothing outside it collapses, the same way JEPA does without its guards. So a dream needs an anchor that lives outside the orbit.

## Can it know it is dreaming?

Not by itself. A good predictor makes ŝ look like a real s; that is the whole goal. To know, it needs a signal. Three were offered:

1. **A source tag:** a bit r ∈ {real, imagined} added to the memory and the predictor. Cheap, and memories stay labelled forever.
2. **Uncertainty:** an ensemble of predictors agrees on familiar ground and spreads apart deep in a dream. The disagreement works like a felt sense of "this isn't grounded."
3. **A reality monitor:** a small function that tells s from ŝ.

*ShadowAlzazel's ruling:* the third. "Wait, I like that, and if it comes from neuroscience, I am inclined to persue it more. A reality monitor. This can be a function, to tell s from ŝ. The fact that during a dream, it does not know it is dreaming adds to it."

## The reality monitor

Make it a function D(s) → [0, 1], trained while awake to say "real" on s = f(x) and "dream" on ŝ produced by F.

With D in place, a dream does get a gradient. The dream generator learns to make ŝ look real enough to fool D, and D learns to catch it. ShadowAlzazel's guess, that the gradient is whatever the model wants to predict, becomes precise: the gradient of a dream is what the dreamer wants to make believable.

Neuroscience calls this reality monitoring: how a mind tells perception from imagination. Gershman proposed that the brain's version is literally a discriminator, and that hallucinations and delusions are what happens when it fails.

## Who wakes the dreamer

The design question was whether the monitor may wake the dreamer when D is very sure, or only label the memories afterward.

*ShadowAlzazel's ruling:* "It should only label afterwards. There should be no waking the dreamer, if the dreamer does have high confidence of "dream" in D, it can only end it itself. Not the monitor."

## The lucid dreamer

The rulings have a clear shape: the dreamer can only wake by realizing it is dreaming. That is lucid dreaming.

To keep it honest, the dreamer can't read D's output during a dream, or the monitor would be waking it by another name. So the dreamer grows its own sense from the labels D writes afterward. *Proposal (Claude):*

- **Awake, after each dream:** D labels the stored dream states. The dreamer trains a small inner head D̂(h) to predict those labels. That is distillation after the fact, so no signal crosses into a live dream.
- **During a dream:** the dreamer reads only D̂(h_k), and a halting rule decides when it ends, for example stopping at step k with probability p_k = σ(w · D̂(h_k) + b). This is the machinery of Adaptive Computation Time and PonderNet, with "how dreamlike do I feel" as the input.

Over time the monitor teaches the dreamer to recognize its own dreams, and the dreamer learns lucidity without ever being woken. In the orbit picture, D̂ draws a map of which basins are dream basins, and lucidity is noticing that the orbit has entered one.

## Still to decide

*ShadowAlzazel (December 20):* "Hmm, still need to decide it." So these stay open:

1. **What a good dream is for:** practice for the waking world, or making sense of memories already stored. This sets the reward that teaches the halting rule when to end a dream.
2. **Whether dreamed states are written into the main memory m**, or kept in their own store with a source tag. *Proposal (Claude, December 23):* Complementary Learning Systems (McClelland, McNaughton and O'Reilly, 1995), on Kumi-San's [desk](../notes/complementary-learning-systems.md), is the brain's version of this choice: a fast store for new episodes and a slow store that learns only through interleaved replay. Read that way, dreamed states would go to a fast tagged store first, and reach m only through replay mixed with real memories.
3. **Which fix for the memory shortcut:** target sees only x, target sees an older memory, or a regularizer like SIGReg.
4. **In ShadowAlzazel's own architecture idea, what are x, y and z?**

Two later results bear on these ([jepa.md](jepa.md#whats-new-as-of-december-21-2026)): the counterfactual proof says dreams built only from replayed logs cannot learn true what-ifs, and Slow SVReg's slow channels look like memory under another name. In the daughter, question 2 is the same as whether new memories are written into the attractor bank ([complex-attractor-memory.md](complex-attractor-memory.md#open-choices-for-shadowalzazel)), and a familiarity gate from the energy E(z_c) is a reality monitor in all but name.

## The papers

All suggested by Claude in the conversation.

- Hinton, Dayan, Frey and Neal, *The wake-sleep algorithm for unsupervised neural networks* (*Science*, 1995). Awake, the model learns from the world. Asleep, it generates dreams and trains its recognition side to read them back.
- Gershman, *The Generative Adversarial Brain* (*Frontiers in Artificial Intelligence*, 2019). The brain's reality monitoring as a GAN discriminator.
- Deperrois, Petrovici, Senn and Jordan, *Learning cortical representations through perturbed and adversarial dreaming* (*eLife*, 2022). Non-REM sleep replays real memories with noise, REM sleep dreams adversarially against a monitor, and together they build better representations. The closest to the Seraphim design.
- Graves, *Adaptive Computation Time for Recurrent Neural Networks* (2016), and Banino et al., *PonderNet* (2021). How a network learns to decide for itself when to stop.
- For the JEPA side: LeCun, *A Path Towards Autonomous Machine Intelligence* (2022); I-JEPA (2023); VICReg (2022); LeJEPA with SIGReg (2025); LLM-JEPA (arXiv 2509.14252).

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
