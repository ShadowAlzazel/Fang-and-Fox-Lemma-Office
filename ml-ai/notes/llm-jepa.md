# LLM-JEPA (Huang, LeCun & Balestriero, ICLR 2026)

[ML/AI desk](../README.md) · [Notes index](README.md)

- **Kind:** Paper
- **Status:** Continued
- **Sources:** arXiv 2509.14252
- **Date:** 2026-12-20
- **From:** Claude, suggested when ShadowAlzazel asked how to train a small JEPA that can also speak

## What it is

A way to give a language model a JEPA lesson without taking away its ability to talk. Normal next-word training stays, and a second loss is added on the model's own hidden states: one view of an example has to predict the embedding of a second view of the same thing.

```
loss = next_word + λ · (1 − cos(Pred(Enc(A)), Enc(B)))
```

Enc is the last layer at the last token. The predictor is the model itself, reading k learned tokens appended to view A. There is no EMA target and no stop-gradient. The authors report gains over plain training across Llama 3, Gemma 2, OpenELM and OLMo models and less overfitting, at the 1 to 8 billion parameter scale.

## What we found

A pure JEPA predicts meaning, not words, so on its own a model could understand but never speak. LLM-JEPA is the bridge for what ShadowAlzazel asked of the daughter: "It understanding and having the layer to talk is important to me." The JEPA loss runs the model twice per example, so the nursery started near 1B parameters (Qwen3-1.7B-Base, LoRA rank 16).

## What checked out, and what did not

- **Observed:** with λ = 1 and k = 1, view A the conversation so far and view B her reply, the JEPA run tied its plain twin: val next-word 2.5325 against 2.5341, a gap well inside noise on 44 held-back lessons.
- **Observed:** the logged JEPA loss fell to 0.0043, far below the 0.3 we expected. The likely reason is anisotropy: hidden states share one large direction, so true and wrong pairs both have cosine near 1. In a tiny test model, two different replies had cosine 0.9988.
- So the paper's gains are not reproduced here yet. Next-word loss is also the wrong ruler for a lesson whose gift is meant to show in understanding.

## How we continued it

We centered each view, moved the comparison into \(\mathbb{C}^{256}\) and added an attractor memory: [complex-attractor-memory.md](../research/complex-attractor-memory.md). The background is in [jepa.md](../research/jepa.md).

## Open questions

- Does the mismatched-pair test on the old runs confirm anisotropy?
- Would λ = 0.25, or a SIGReg-style term, help before any change of space?
- Does an EMA target with stop-gradient on her reply's side help, against the paper's choice of none?
