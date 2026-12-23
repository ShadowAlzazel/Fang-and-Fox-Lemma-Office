# ML/AI desk

[Home](../README.md) · [Notes](notes/)

The Office's reading log for machine learning and AI: papers, posts and projects we have seen, and how far we went with each. Nothing here is a result of the Office; it is a record of what we read and what we made of it.

## Status legend

| Status | Meaning |
| --- | --- |
| **Read** | We read it and checked its claims against the sources. Nothing built. |
| **Explored** | We went deeper: read the paper or code closely and wrote up what we found in [notes/](notes/). |
| **Continued** | We built on it ourselves, for example with an experiment, a reproduction or an implementation. The write-up lives in [notes/](notes/). |

## Log

Newest first. **Kind** is `Paper`, `Post` or `Project`. Dates are the day we looked at the item.

| Date | Title / Subject | Kind | Status | Source | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-23 | Complementary Learning Systems: why the hippocampus and neocortex learn at different speeds (McClelland, McNaughton & O'Reilly, 1995) | Paper | Explored | [DOI 10.1037/0033-295X.102.3.419](https://doi.org/10.1037/0033-295X.102.3.419) · [X post](https://x.com/Kekius_Sage/status/2135539699288576449) | *Psychological Review* 102(3), 419–457. Fast hippocampal storage of new memories, then slow interleaved replay into the neocortex, which protects structured knowledge from interference. A classic of memory research, not a "lost" blueprint as the post says. [Notes](notes/complementary-learning-systems.md) |
| 2026-12-23 | Sparse Reward Subsystem in Large Language Models (Xu, Yuksekgonul & Zou, 2026) | Paper | Explored | [arXiv:2602.00986](https://arxiv.org/abs/2602.00986) · [code](https://github.com/zou-group/reward_subsystem) · [X post](https://x.com/simplifyinAI/status/2135668830525354352) | A small subset of neurons encodes state value ("value neurons") and step-level temporal-difference errors ("dopamine neurons"). The names are a neuroscience analogy from linear probes. Value neurons predict confidence; dopamine neurons can act as a process reward model for search. [Notes](notes/sparse-reward-subsystem.md) |
| 2026-12-23 | NVIDIA CUDA Rust | Project | Read | [NVIDIA/cuda-rust](https://github.com/NVIDIA/cuda-rust) · [X post](https://x.com/overtrue666/status/2135027974164324778) | Official NVIDIA project for writing GPU kernels in Rust: Tile (`cutile-rs`) and SIMT (`cuda-oxide`) models. The README calls it an early-stage research project; Lean 4 verification of shared memory and barriers is a preview. |
| 2026-12-23 | Loyal 6GB: ternary Qwen3.8-27B | Project | Read | [LoyalAI/loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb) · [X post](https://x.com/0x0SojalSec/status/2135067486420938831) | 26.9B-parameter ternary model as one 6.16 GB GGUF, 8.7× smaller than 16-bit (the post says 6.9×), with 262K context. Weights are stored in a rotated basis, so it needs a patched `llama.cpp` build. The "Apple Watch" claim is not realistic. |
| 2026-12-23 | NVIDIA Nemotron-Labs Cascade-3-30B-A3B and NOCA | Project | Read | [model](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) · [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) · [X post](https://x.com/heyyasirr/status/2134919189509054812) | Cascade-3 is an open 30B MoE with 3B active parameters, aimed at agentic coding. NOCA (NVIDIA Open Computer Agent) is an experimental toolkit for running computer-use agents on isolated target machines with sandbox and approval controls. Both real; the post's claims about replacing paid frontier models are hype. |
| 2026-12-23 | Biological vs. artificial neurons: leaky integrate-and-fire vs. sigmoid | Post | Read | [X post](https://x.com/cosmosarcive/status/2135816963322794467) | Accurate visual comparison: both start from a weighted sum of inputs; the LIF model integrates it into a membrane voltage with a spike threshold, while the artificial unit passes it through a smooth activation. Biological neurons also carry information in spike timing. |
| 2026-12-23 | xirtus/soma and the "solved JEPA" claim | Project | Read | [xirtus/soma](https://github.com/xirtus/soma) · [X post](https://x.com/andreasxirtus/status/2135048791694651579) | Real experimental project (LLM spines with QLoRA and a JEPA critic). The headline claims do not hold up in the repository: the author calls the 48/48 test too easy and not a generalisation claim, the "89% to 6%" figure does not appear there, and earlier JEPA gains were later noted as confounded with another training method. |
| 2026-12-23 | "The prime numbers are determined by entropy's geometry" | Post | Read | [X post](https://x.com/johnnygreavu/status/2135596760689197355) · [Lean RH formalization](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [MIT abc page](https://math.mit.edu/~drew/abc/) | Hype built on real Lean formalizations of the Riemann Hypothesis and the abc conjecture. No paper is cited, and neither formalization claims anything about entropy or unifying physics and mathematics. |

## Adding an entry

1. Add one row to the log, newest first, with the date, kind, status and public sources.
2. Keep notes short and factual: what it is, and what checked out or did not.
3. When an entry moves to **Explored** or **Continued**, write the longer account in [notes/](notes/) and link it from the Notes column.
4. Link only public sources.
