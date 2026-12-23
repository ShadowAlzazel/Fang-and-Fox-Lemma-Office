# Sparse Reward Subsystem in Large Language Models (Xu, Yuksekgonul & Zou, 2026)

[ML/AI desk](../README.md) · [Notes index](README.md)

- **Kind:** Paper
- **Status:** Explored
- **Sources:** [arXiv:2602.00986](https://arxiv.org/abs/2602.00986) · [zou-group/reward_subsystem](https://github.com/zou-group/reward_subsystem) · [X post by @simplifyinAI](https://x.com/simplifyinAI/status/2135668830525354352)
- **Date:** 2026-12-23

Guowei Xu (Tsinghua University), Mert Yuksekgonul and James Zou (Stanford University). The code repository describes the work as NeurIPS 2026.

## What it is

Earlier work showed that LLM hidden states carry reward-related information, such as whether an answer is correct or how confident the model is, but usually by fitting probes on the full hidden state. This paper asks how that information is organized across neurons, and finds it concentrated in a small subset of them. With simple linear probes it identifies two kinds:

- **Value neurons**, whose activations predict the expected value of the current state.
- **Dopamine neurons**, whose activations encode the temporal-difference (TD) error at each reasoning step.

Together the authors call these a sparse reward subsystem. They state plainly that the names are an analogy with neuroscience, where biological value and dopamine neurons encode value and reward prediction errors.

## Main findings

- Value neurons are robust and transfer across datasets and models.
- Interventions give causal evidence that these neurons carry reward-related information.
- Value neurons work as predictors of model confidence.
- Dopamine neurons can serve as a process reward model to guide inference-time search.

## What the post says

The post is mostly faithful: it describes "dopamine neurons" that emerged during training and were not explicitly programmed, and the analogy with dopamine signalling when an outcome is better than expected. Two cautions. "Dopamine" here is a label for probe-identified neurons, not a claim that the model feels reward. And the work has a Tsinghua lead author alongside the Stanford authors, so "Stanford researchers" is only part of the credit.

## Why it matters to us

It is a concrete, mechanistic link between reinforcement-learning ideas (value, prediction error) and what a trained language model represents internally. That bears directly on how reward shapes learning in models compared with biological memory and reward systems.

## Open questions

- How sparse is the subsystem across model families and sizes, and does it appear before reinforcement learning?
- Can the dopamine-neuron signal be used as a cheap step-level reward outside the benchmarks in the paper?
