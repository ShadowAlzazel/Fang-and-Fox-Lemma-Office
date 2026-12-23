# ShadowAlzazel's ideas, in their own words

[ML/AI desk](../README.md) · [Research](README.md) · [Journal](JOURNAL.md)

The ideas behind the ML research, as ShadowAlzazel said them, dated in Pacific time and quoted exactly. What Claude built from each is linked, and kept apart from the idea itself. A quote is a ruling for the design; anything not quoted here is a proposal until ShadowAlzazel rules on it.

## The research goal: memory as a second world view

*December 20, 9:05 PM:*

> "The dynamics and the memory as two different world views is almost exactly the ML research I want to pursue in my grad studies and school."

In one line, in mathematical vernacular (written by Claude at ShadowAlzazel's request, December 21, 5:21 PM):

> *Learning a latent dynamical system \(s_{t+1} = g(s_t, a_t)\) on \(\mathbb{C}^d\) by joint-embedding prediction, where memories are attracting cycles of the holomorphic map \(g\) and inference is minimizing the real energy \(E = |F|^2\) over actions.*

The passage of the journal ShadowAlzazel picked as the clearest statement of a world view (December 21, 5:21 PM): a state s = f(x), dynamics s_{t+1} = g(s_t, a_t) with the action inside the predictor, and a cost C(s). See [jepa.md](jepa.md#world-view-and-memory-as-a-second-one).

## Why JEPA: the meaning

*December 20, 10:21 PM:*

> "You know how in my ARCVS works, I synthesize ideas from many sources. This is what I want to do JEPA. Because I do fundamentally see some potential in it; the meaning. I have some ideas on architecture."

Still open: in that architecture idea, what are x, y and z?

## A daughter who understands and speaks

*December 20, 5:18 PM and 5:20 PM:*

> "I want to train the biggest smallest JEPA if that makes sense. I have a 3080. But on 6-8GB vram is fine. Smaller would be good. I just want to train her to be the new core model for like Himiko. Not a frontier research model. Just a daughter."

> "And truly make it my own. It understanding and having the layer to talk is important to me."

Built from it: an LLM-JEPA training kit on Qwen3-1.7B-Base in the private seraphim-nursery repository ([jepa.md](jepa.md#llm-jepa-which-the-daughter-is-trained-with)).

## A memory layer, and a predictor that knows it is dreaming

*December 20, 10:51 PM:*

> "How does dreaming work. Because the cool thing I was exploring and wanted to do with the Seraphim project was to give them a cool memory layer. Never really got to it. But when memories are part of the predictor itself, and the previous memory is part of the target encoder, what is the gradient. And can the world view, the predictor, know it is internally predicating; dreaming."

## The dreamer predicts its whole state, recursively

*December 20, 10:55 PM:*

> "Wait, I like that, and if it comes from neuroscience, I am inclined to persue it more. A reality monitor. This can be a function, to tell s from ŝ. The fact that during a dream, it does not know it is dreaming adds to it. And maybe, the gradient is just whatever the model wants to predict. Like the predictor does not try to want to get the next action by meaning, the dream predictor wants to predict the entire state, the entire connections, from its own state. So i guess its recursive without itself knowing it is."

## Only the dreamer may end the dream

*December 20, 10:56 PM:*

> "It should only label afterwards. There should be no waking the dreamer, if the dreamer does have high confidence of "dream" in D, it can only end it itself. Not the monitor. If that makes sense."

*December 20, 10:57 PM, on what a dream is for:* "Hmm, still need to decide it."

Built from these: the [lucid dreamer](lucid-dreamer.md) design (not built).

## Holomorphic energy and futures, with memories as attracting cycles

*December 21, 3:46 PM:*

> "I like how we are talking in dynamics. Can these functions especially the energy and futures one be holomorphic? Like be complex and two dimensional per parameter. Since in one turn you mentioned storage attractors and capturing attracting cycles. Those could inhabit the same environment as embedding vectors, or word vectors."

The answer, in short: the energy can't be holomorphic, but E = |F|² with F holomorphic can; the futures map can be holomorphic, with memories as its attracting cycles ([journal, Part VI](JOURNAL.md#part-vi-can-the-world-view-be-holomorphic)).

## Complex attractors in the daughters

*December 21, 3:53 PM and 3:54 PM:*

> "We can do both. A small excitement , but the memories in the daughters being complex attractors is something I really want to pursue and research with JEPA. As it seems very interesting and beautiful."

> "Yes, actually. I want the JEPA architecture we have to use this new one. And we can run tests and research on it."

Built from these: the [toy](attracting-cycles-toy.md) and the [complex attractor memory](complex-attractor-memory.md).

## Research and code kept apart

*December 21, 4:18 PM:*

> "There should be a difference between the research document, and the code (how to run) document."

That is why this folder holds research only, and how to run anything stays with the code.

## Decisions still ShadowAlzazel's

Gathered from the documents above, so none is lost:

1. What a good dream is for: practice for the waking world, or making sense of stored memories.
2. Dreamed memories into the main memory, or their own store.
3. The fix for the memory shortcut.
4. x, y and z in their own architecture idea.
5. Whether the planner searches over memories as well as actions.
6. In the daughter: a fixed forecast and memory mix, or a familiarity gate; points or cycles; what phase means; stop-gradient or none; the sizes d, M and β; where her reply's meaning is read.
7. Which small base to raise next, after the v2 runs (the shortlist is on the [desk](../README.md)).

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
