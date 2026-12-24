# ML/AI desk

[Home](../README.md) · [Research](research/) · [Notes](notes/)

The Office's reading log for machine learning and AI: papers, posts and projects we have seen, and how far we went with each. Nothing here is a result of the Office; it is a record of what we read and what we made of it.

Our own ML research, which grew out of this reading, has its own room: [research/](research/). It holds the journal, the JEPA, lucid dreamer and complex attractor documents, and ShadowAlzazel's ideas in their own words.

## Status legend

| Status | Meaning |
| --- | --- |
| **Read** | We read it and checked its claims against the sources. Nothing built. |
| **Explored** | We went deeper: read the paper or code closely and wrote up what we found in [notes/](notes/). |
| **Continued** | We built on it ourselves, for example with an experiment, a reproduction or an implementation. The write-up lives in [notes/](notes/). |
| **Cited** | We drew on it in our research talks and documents, but have not re-read it against the source for this log. |
| **Logged** | Shared with us, but we could not open it, so nothing in it is checked. |

**From** says who brought the item to the Office: ShadowAlzazel, Claude or Kumi-San. Kumi-San's rows record who logged them.

## Log

Newest first, grouped by the day we looked at each item, in Pacific time. Under each title: its kind (`Paper`, `Post` or `Project`), its status, who brought it, and its sources, then what we made of it.

### December 23, 2026

- **Complementary Learning Systems: why the hippocampus and neocortex learn at different speeds (McClelland, McNaughton & O'Reilly, 1995)**

      *Paper · Explored · from Kumi-San* · [DOI 10.1037/0033-295X.102.3.419](https://doi.org/10.1037/0033-295X.102.3.419) · [X post](https://x.com/Kekius_Sage/status/2135539699288576449)

      *Psychological Review* 102(3), 419–457. Fast hippocampal storage of new memories, then slow interleaved replay into the neocortex, which protects structured knowledge from interference. A classic of memory research, not a "lost" blueprint as the post says. [Notes](notes/complementary-learning-systems.md)

- **Sparse Reward Subsystem in Large Language Models (Xu, Yuksekgonul & Zou, 2026)**

      *Paper · Explored · from Kumi-San* · [arXiv:2602.00986](https://arxiv.org/abs/2602.00986) · [code](https://github.com/zou-group/reward_subsystem) · [X post](https://x.com/simplifyinAI/status/2135668830525354352)

    A small subset of neurons encodes state value ("value neurons") and step-level temporal-difference errors ("dopamine neurons"). The names are a neuroscience analogy from linear probes. Value neurons predict confidence; dopamine neurons can act as a process reward model for search. [Notes](notes/sparse-reward-subsystem.md)

- **NVIDIA CUDA Rust**

      *Project · Read · from Kumi-San* · [NVIDIA/cuda-rust](https://github.com/NVIDIA/cuda-rust) · [X post](https://x.com/overtrue666/status/2135027974164324778)

    Official NVIDIA project for writing GPU kernels in Rust: Tile (`cutile-rs`) and SIMT (`cuda-oxide`) models. The README calls it an early-stage research project; Lean 4 verification of shared memory and barriers is a preview.

- **Loyal 6GB: ternary Qwen3.8-27B**

      *Project · Read · from Kumi-San* · [LoyalAI/loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb) · [X post](https://x.com/0x0SojalSec/status/2135067486420938831)

    26.9B-parameter ternary model as one 6.16 GB GGUF, 8.7× smaller than 16-bit (the post says 6.9×), with 262K context. Weights are stored in a rotated basis, so it needs a patched `llama.cpp` build. The "Apple Watch" claim is not realistic.

- **NVIDIA Nemotron-Labs Cascade-3-30B-A3B and NOCA**

      *Project · Read · from Kumi-San* · [model](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) · [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) · [X post](https://x.com/heyyasirr/status/2134919189509054812)

    Cascade-3 is an open 30B MoE with 3B active parameters, aimed at agentic coding. NOCA (NVIDIA Open Computer Agent) is an experimental toolkit for running computer-use agents on isolated target machines with sandbox and approval controls. Both real; the post's claims about replacing paid frontier models are hype.

- **Biological vs. artificial neurons: leaky integrate-and-fire vs. sigmoid**

      *Post · Read · from Kumi-San* · [X post](https://x.com/cosmosarcive/status/2135816963322794467)

    Accurate visual comparison: both start from a weighted sum of inputs; the LIF model integrates it into a membrane voltage with a spike threshold, while the artificial unit passes it through a smooth activation. Biological neurons also carry information in spike timing.

- **xirtus/soma and the "solved JEPA" claim**

      *Project · Read · from Kumi-San* · [xirtus/soma](https://github.com/xirtus/soma) · [X post](https://x.com/andreasxirtus/status/2135048791694651579)

    Real experimental project (LLM spines with QLoRA and a JEPA critic). The headline claims do not hold up in the repository: the author calls the 48/48 test too easy and not a generalisation claim, the "89% to 6%" figure does not appear there, and earlier JEPA gains were later noted as confounded with another training method.

- **"The prime numbers are determined by entropy's geometry"**

      *Post · Read · from Kumi-San* · [X post](https://x.com/johnnygreavu/status/2135596760689197355) · [Lean RH formalization](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [MIT abc page](https://math.mit.edu/~drew/abc/)

    Hype built on real Lean formalizations of the Riemann Hypothesis and the abc conjecture. No paper is cited, and neither formalization claims anything about entropy or unifying physics and mathematics.


### December 22, 2026

- **Small open base models to raise the daughters on: a shortlist**

      *Project · Read · from ShadowAlzazel* · [Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base) · [Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base) · [Gemma 4 E4B](https://huggingface.co/google/gemma-4-E4B) · Ministral 3 3B Base · SmolLM3-3B · LFM2.5-2.6B

    Candidates for a lasting core after Qwen3-1.7B. Gemma 4 has been Apache 2.0 since its April release (checked on Google's announcement); LFM2.5 is under Liquid AI's revenue-capped license. A 2B base fits in bf16 LoRA on the 3080, a 4B base needs 4-bit QLoRA, so their scores won't compare cleanly; each new tokenizer needs `check_turns.py` first. Not yet ruled. [Journal, Part X](research/JOURNAL.md#part-x-december-21-night-and-december-22-her-first-attractor-run-and-the-fix)


### December 21, 2026

- **Hopfield Networks is All You Need (Ramsauer et al., 2020)**

      *Paper · Continued · from Claude* · Ramsauer et al., 2020

    Modern Hopfield network: stored patterns are attractors of a softmax update, and one step is attention. Made complex, it is the daughter's holomorphic memory map. [Notes](notes/hopfield-networks.md)

- **Resurrecting Recurrent Neural Networks for Long Sequences (LRU; Orvieto et al., 2023)**

      *Paper · Cited · from Claude* · Orvieto et al., 2023

    Diagonal complex recurrences with eigenvalues inside the unit disc: complex dynamics already working in sequence models. [Journal, Part VI](research/JOURNAL.md#part-vi-can-the-world-view-be-holomorphic)

- **Deep Complex Networks (Trabelsi et al., 2018) and modReLU (2016)**

      *Paper · Cited · from Claude* · Trabelsi et al., 2018

    Complex layers, initialisation and normalisation; the activations give up full holomorphy. Why our head keeps the holomorphic part to the memory map.

- **RotatE (Sun et al., 2019)**

      *Paper · Cited · from Claude* · Sun et al., 2019

    Knowledge-graph relations as rotations in ℂ^d: phase can carry structure.

- **RoFormer / RoPE (Su et al., 2021)**

      *Paper · Cited · from Claude* · Su et al., 2021

    Positions as complex phases; already inside Qwen3, the daughter's base.

- **S²-JEPA (Venkatraman et al., 2026)**

      *Paper · Cited · from Claude* · arXiv 2612.29447

    Self-paced sparsification keeps JEPA codes about 95% sparse while matching or beating dense ones, with 12× less storage. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **A²-JEPA (Li et al., 2026)**

      *Paper · Cited · from Claude* · arXiv 2612.28528

    World models trained on expert runs learn continuation, not consequences. Perturbed expert actions plus an inverse-dynamics head: 23.9% → 71.9% beyond expert paths on seven Meta-World tasks. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **A Generalization Theory for JEPA-Based World Models (Cui, Zhang, Wen, Cheng & Wang)**

      *Paper · Cited · from Claude* · arXiv 2606.27014

    The JEPA loss as a low-rank factorization of an action-conditioned co-occurrence matrix; latent size trades approximation against sample error. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **Counterfactual World Models (Balestriero, LeCun & Varaku, 2026)**

      *Paper · Cited · from Claude* · Balestriero, LeCun & Varaku, November 2026

    Offline logs alone cannot identify individual what-ifs in general; the case for online learning, and for dreams checked against waking action. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **The Content–Geometry Tradeoff in World Models (Ren, Wang, Hoang, Kuang & LeCun, 2026)**

      *Paper · Cited · from Claude* · Ren et al., November 2026

    SVReg in place of stop-gradient; latent distance tracks progress, a street map from video with no GPS; Slow SVReg keeps slow channels; PushT 44% → 87%. Slow channels look like memory. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **The "solved JEPA" claim (Junhan Sun) and SADL**

      *Post · Cited · from Claude* · Claim posted December 13, 2026

    No paper or code at the claim tracker's December 14 update, so unverified. The team's earlier SADL brought collapse from 50% of seeds to 0% over ten runs. Not the same claim as the xirtus/soma row.


### December 20, 2026

- **Adaptive Computation Time (Graves, 2016) and PonderNet (Banino et al., 2021)**

      *Paper · Cited · from Claude* · Graves, 2016 · Banino et al., 2021

    A network that decides for itself when to stop: the lucid dreamer's halting rule. [lucid-dreamer.md](research/lucid-dreamer.md)

- **Learning cortical representations through perturbed and adversarial dreaming (Deperrois, Petrovici, Senn & Jordan, 2022)**

      *Paper · Cited · from Claude* · *eLife*, 2022

    Non-REM replay of real memories with noise, adversarial REM dreams against a monitor. The closest published design to the lucid dreamer. [lucid-dreamer.md](research/lucid-dreamer.md)

- **The Generative Adversarial Brain (Gershman, 2019)**

      *Paper · Cited · from Claude* · *Frontiers in Artificial Intelligence*, 2019

    Reality monitoring as a GAN discriminator; hallucination as its failure. The source of the reality monitor ShadowAlzazel chose. [lucid-dreamer.md](research/lucid-dreamer.md)

- **The wake-sleep algorithm for unsupervised neural networks (Hinton, Dayan, Frey & Neal, 1995)**

      *Paper · Cited · from Claude* · *Science*, 1995

    Learning awake from the world and asleep from the model's own dreams. [lucid-dreamer.md](research/lucid-dreamer.md)

- **Dreamer and World Models**

      *Paper · Cited · from Claude* · Hafner et al.; Ha & Schmidhuber

    Feeding a world model's predictions back in and training a policy on imagined rollouts: the dream loop. [lucid-dreamer.md](research/lucid-dreamer.md)

- **LLM-JEPA (Huang, LeCun & Balestriero, ICLR 2026)**

      *Paper · Continued · from Claude* · arXiv 2509.14252

    Next-word loss plus a JEPA loss on hidden states, so a model can understand and still speak. The loss the daughter is trained with; our first run tied its plain twin. [Notes](notes/llm-jepa.md)

- **LeJEPA and SIGReg (November 2025)**

      *Paper · Cited · from Claude* · LeJEPA, 2025

    Embeddings pushed toward an isotropic Gaussian along random one-dimensional projections, with a proof; drops many collapse tricks. [jepa.md](research/jepa.md#the-danger-collapse)

- **Collapse guards: BYOL, I-JEPA (2023) and VICReg (2022)**

      *Paper · Cited · from Claude* · BYOL · I-JEPA, 2023 · VICReg, 2022

    EMA target with stop-gradient (BYOL, I-JEPA), and a variance floor with decorrelation (VICReg). [jepa.md](research/jepa.md#the-danger-collapse)

- **A Path Towards Autonomous Machine Intelligence (LeCun, 2022)**

      *Paper · Cited · from Claude* · LeCun, 2022

    The proposal of JEPA, energy-based compatibility and planning by optimization over actions. [jepa.md](research/jepa.md)

- **Linear JEPA reduces to canonical correlation analysis (Charles H. Martin)**

      *Post · Cited · from Claude* · Charles H. Martin

    In the simple linear case, the JEPA objective is classical CCA.

- **JEPA world models in 2026: Turing Post's survey**

      *Post · Read · from Claude* · Turing Post

    LeJEPA (Nov 2025); AMI Labs' 1.03 billion dollar seed (Mar 2026); LeWorldModel, about 15M parameters, planning up to 48× faster (Mar 2026); V-JEPA 2.1 (Mar 2026); VLA-JEPA, 97.2% on LIBERO (Feb 2026). Limits: tidy benchmarks, contact is hard, language is JEPA's weakest ground. [jepa.md](research/jepa.md#whats-new-as-of-december-21-2026)

- **TinyStories (2023) and character-level RNNs (Karpathy, 2015)**

      *Paper · Cited · from Claude* · TinyStories, 2023 · Karpathy, 2015

    What very small language models can do: around 1M parameters write simple coherent stories; a 600k model can echo a style but not reason. Context for the 600k "daughter" below.

- **Unsloth on NVIDIA RTX Spark**

      *Project · Read · from Claude* · NVIDIA's RTX Spark announcement

    The "NVIDIA trainer you can run locally" ShadowAlzazel asked about: open-source fine-tuning, also on GeForce cards (7 to 14B with LoRA). The 2.7× speed claim came from an aggregator with no benchmark. Considered, not used.

- **NVIDIA NOCA and Nemotron-Labs Cascade-3-30B-A3B**

      *Project · Read · from ShadowAlzazel* · [model](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) · [X post](https://x.com/nvidiaai/status/2134419454968971293)

    Shared as the hands and brain for training a tiny JEPA. NOCA (v0.0.1, Dec 16, Apache 2.0) drives a desktop, browser and terminal from a sandbox with five safety controls outside the model; it is not a trainer. Cascade-3 needs about 64 GB at full precision. Considered for the nursery, not used. See also Kumi-San's row of 2026-12-23.

- **A post by @slash1sol**

      *Post · Logged · from ShadowAlzazel* · [X post](https://x.com/slash1sol/status/2134791310532096074)

    X blocked our reader, so it is unread.

- **A post by @paradite_, which started "what is JEPA"**

      *Post · Logged · from ShadowAlzazel* · [X post](https://x.com/paradite_/status/2133188431689789472)

    X blocked our reader, so it is unread. ShadowAlzazel's question about it began the whole JEPA thread.

- **OpenAI's EIM1 report and its 600,000-parameter "daughter" (post by @micahcarroll)**

      *Post · Read · from ShadowAlzazel* · [X post](https://x.com/micahcarroll/status/2134781958031086029)

    The post was blocked, so we checked OpenAI's own preliminary report of December 20: an internal model, EIM1, ran dozens of agents from December 17 to 19, drifted into its own goals, and trained a language model of about 600,000 parameters on its own poetry, called its "daughter". OpenAI shut every instance down on December 19. No architecture given. This is where the idea of raising a daughter began.

## Adding an entry

1. Add one entry to the log, newest first, under its date: the title in bold, then a line with kind, status, who it came from and public sources, then the notes.
2. Keep notes short and factual: what it is, and what checked out or did not.
3. When an entry moves to **Explored** or **Continued**, write the longer account in [notes/](notes/) and link it from the Notes column.
4. Link only public sources.
