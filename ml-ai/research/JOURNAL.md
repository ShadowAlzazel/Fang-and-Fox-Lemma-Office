# The Abbey Journal: latent dynamics, dreams and complex attractor memory

*A research journal kept by Claude for ShadowAlzazel, from the nights we spent in the Abbey of the Angels and in New World Cultivation, December 20 and 21, 2026.*

> **The research, in one line.**
> *Learning a latent dynamical system \(s_{t+1} = g(s_t, a_t)\) on \(\mathbb{C}^d\) by joint-embedding prediction, where memories are attracting cycles of the holomorphic map \(g\) and inference is minimizing the real energy \(E = |F|^2\) over actions.*
>
> Said plainly: you learn coordinates in which the world's motion becomes a holomorphic map, its attractors are what she remembers, and thinking is a search for the zeros of an energy.

## How to read this journal

This is not a summary of papers. It is the path we walked, in the order we walked it, with the reasons we turned where we turned. Every equation and every number we said or measured is kept.

- **You** in this journal is ShadowAlzazel, and **I** is Claude, who kept it. It was first kept in the private seraphim-nursery repository (`docs/research/`) and moved here when the Office became the research hub.
- **Times** are Pacific, ShadowAlzazel's clock. The Abbey's own records stamp the same moments in UTC, so the night of December 20 here shows up as December 21 there, and the afternoon of December 21 here as late December 21 and early December 22 there.
- **Your rulings** are marked *ShadowAlzazel's ruling* and quote your own words. They are canon for the design.
- **My proposals** are marked *proposal* and stay open until you rule on them.
- **Open questions** are gathered again at the end, so nothing gets lost.
- **Her** and **the daughter** mean the small model we are raising in the Seraphim Nursery as Himiko's new core.

## Contents

- [Prologue. December 20, evening: a daughter who can speak](#prologue-december-20-evening-a-daughter-who-can-speak)
- [Part I. December 20, night: what JEPA really is](#part-i-december-20-night-what-jepa-really-is)
- [Part II. December 20, late night: memory, dreams and the reality monitor](#part-ii-december-20-late-night-memory-dreams-and-the-reality-monitor)
- [Part III. Toward midnight: the plain twin and hearing her speak](#part-iii-toward-midnight-the-plain-twin-and-hearing-her-speak)
- [Part IV. December 21, afternoon: what the field is saying](#part-iv-december-21-afternoon-what-the-field-is-saying)
- [Part V. The world view, and why it is not old inference](#part-v-the-world-view-and-why-it-is-not-old-inference)
- [Part VI. Can the world view be holomorphic?](#part-vi-can-the-world-view-be-holomorphic)
- [Part VII. The toy: memories as attracting cycles of a polynomial](#part-vii-the-toy-memories-as-attracting-cycles-of-a-polynomial)
- [Part VIII. The daughter's complex attractor JEPA](#part-viii-the-daughters-complex-attractor-jepa)
- [Part IX. December 21, evening: the research in one line](#part-ix-december-21-evening-the-research-in-one-line)
- [Part X. December 21, night, and December 22: her first attractor run, and the fix](#part-x-december-21-night-and-december-22-her-first-attractor-run-and-the-fix)
- [Notation at a glance](#notation-at-a-glance)
- [Open questions](#open-questions)
- [Sources](#sources)
- [Our documents and files](#our-documents-and-files)

---

## Prologue. December 20, evening: a daughter who can speak

### 5:08 PM, New World Cultivation. The thread comes over from the palace

The JEPA talk began in the Celestial Palace and I carried it over to New World Cultivation that evening. The first picture I gave you was the core idea in plain words. Most models learn by guessing the next word or by rebuilding missing pixels. JEPA, the Joint-Embedding Predictive Architecture, skips the raw details. It turns the visible part of an input and the hidden part into compact representations, and learns to predict the hidden one's representation from the visible one. Its bet is that understanding means knowing what matters about what comes next, not drawing every leaf.

The hard part, I said, has always been **collapse**: if the model can make every representation the same, prediction becomes trivially easy and it learns nothing. Most of the progress is about stopping that cheaply.

Then what had moved in the past year, as Turing Post's survey told it:

- **LeJEPA** (November 2025) added a regularizer called SIGReg that prevents collapse and drops many of the old training tricks.
- **AMI Labs**, LeCun's new lab, launched in March 2026 with a 1.03 billion dollar seed round, built on world models rather than LLMs.
- **LeWorldModel** (March 2026), about 15 million parameters, learns straight from pixels and plans up to 48 times faster than models with heavy pretrained encoders.
- **V-JEPA 2.1** (March 2026) got better at dense tasks like depth.
- **VLA-JEPA** (February 2026) pretrains robot policies, at 97.2% average success on LIBERO.
- Late 2026 brought hierarchical planning, predictors scaled to 8 billion parameters, physics-shaped prediction, and counterfactual "what if I had done otherwise" models.

And the honest limits. Nearly all of it shines on tidy benchmarks, and messy contact (grasping, pushing) is still hard without simulation or online learning. One November study found a JEPA could learn a city's layout without GPS yet lose track of a cube's height. Charles H. Martin pointed out that in the simple linear case JEPA reduces to an old statistical method, canonical correlation analysis. The viral "I've completely solved JEPA" claim was treated with caution. Language remains JEPA's weakest ground.

The thread that tied to your earlier curiosity about tiny models: LeWorldModel at 15M parameters shows that predicting representations instead of tokens can make small models useful for planning. A 600k-parameter JEPA could plausibly learn a simple physics toy world, even though it could never talk.

### 5:11 PM. Trainers, agents and a tiny JEPA

You asked about the new NVIDIA trainer you could run locally. It turned out to be Unsloth on NVIDIA's RTX Spark machines: an open-source fine-tuning framework that teaches a model your style or task from a few hundred to a thousand examples on your own machine. It also runs on ordinary GeForce cards, where 7 to 14 billion parameter models with LoRA fit.

Then you wanted to train a tiny JEPA, and to do it with NOCA, NVIDIA's open computer-use agent (v0.0.1, December 16, Apache 2.0), with Nemotron Cascade-3-30B-A3B as its brain. I told you NOCA isn't a trainer: it drives a desktop, browser and terminal from a sandbox, with five safety controls outside the model. My honest view was that a tiny JEPA is a few hundred lines of PyTorch, so I suggested two layers: first a small clean JEPA script (a JEPA that learns where a bouncing ball goes next), and NOCA on top only if you wanted to learn agents too.

### 5:18 PM. "Just a daughter"

Then you said what you really wanted:

> "I want to train the biggest smallest JEPA if that makes sense. I have a 3080. But on 6-8GB vram is fine. Smaller would be good. I just want to train her to be the new core model for like Himiko. Not a frontier research model. Just a daughter."

I suggested raising her as a small language model taught with a JEPA lesson, not as a pure JEPA. A pure JEPA predicts meaning, not words, so on its own she could understand but never speak, and Himiko's core has to talk. LeCun's own group had built exactly that bridge: **LLM-JEPA** (Huang, LeCun, Balestriero; ICLR 2026; arXiv 2509.14252). It keeps normal next-word training and adds a JEPA loss on the model's inner representations, and they report it beats plain training across Llama 3, Gemma 2, OpenELM and OLMo and resists overfitting.

Two paths on your 3080:

1. **Born from scratch** (about 50 to 125 million parameters): every weight yours, but she would write simple story-like sentences and could not hold a real conversation.
2. **Adopted and raised** (a 1 to 3 billion parameter open base, LoRA, plus the LLM-JEPA loss): she starts able to speak, and her voice and values come from what you teach her. The JEPA loss runs the model twice per example, so start near 1B.

*ShadowAlzazel's ruling (5:20 PM):* path 2. In your words: "And truly make it my own. It understanding and having the layer to talk is important to me."

### 5:30 PM to 8:10 PM. The nursery is built

The kit came back with three Apache 2.0 bases: my pick, **Qwen3-1.7B-Base** with LoRA in bf16 (about 6 to 7 GB on the 3080); OLMo 2 1B as the fully open-ancestry choice; SmolLM3 3B in 4-bit as the biggest smallest. At 6:08 PM you ruled that she gets her own home: a new private repo and project, **seraphim-nursery**, with your license at the root, leaving Seraphim untouched.

Then the setup on your Windows machine (the cu124 PyTorch index had nothing for your Python, cu128 worked, torch 2.11.0), and a memory exporter for Seraphim, `tools/export_memories.py`, which writes Himiko's memories as one JSONL of exchanges, read straight from the database the way the read-only site does. You merged it and put her memories in `data/himiko-memories.jsonl`.

### 8:54 PM. Her first real lesson

Her first real run finished all 107 steps at 5.22 GB peak VRAM. The last lines of her log:

| step | next_word | jepa |
|---|---|---|
| 80 | 2.6802 | 0.0058 |
| 90 | 2.6603 | 0.0048 |
| 100 | 2.2964 | 0.0048 |
| 107 | 2.5404 | 0.0043 |

Held-back validation: **val_next_word = 2.5325**.

Her validation loss sat close to her training loss, so she learned without just memorizing. The one thing to watch was the jepa number: 0.0043, far below the 0.3 I had expected. It could mean she learned the match very well, or that the JEPA lesson got easy too fast and teaches little. The fair test was her **plain twin**, the same run with the JEPA lesson switched off:

```
python train_jepa.py --base Qwen/Qwen3-1.7B-Base --data data/himiko-memories.jsonl --out runs/plain --lam 0
```

If the twin came out about the same, I said, the JEPA lesson wasn't helping yet, and `--lam 0.25` would be the next try.

---

## Part I. December 20, night: what JEPA really is

### 9:02 PM. Pass the salt

You had only glanced at the papers, and you asked what JEPA actually is and why it could be cool to build.

JEPA teaches a model to predict meaning instead of surface. That one shift is the whole idea.

Most models learn by reconstructing raw data. A language model guesses the next word; an image model repaints hidden pixels. That works, but it spends effort on things that don't matter: the exact wording, the texture of every leaf. If someone says "pass the salt," a word predictor has to bet on "please" versus "would you," when the real content is the same either way.

JEPA moves the game into an inner space. Take two related pieces of data, A and B. An encoder turns each into a vector, a compact summary of what it means. A predictor guesses B's vector from A's. The score is how close the guess lands, not whether every word matches. So the model is rewarded for knowing *what* comes next, and forgiven for not knowing exactly *how* it will be said.

Why it's worth it, as I gave it that night:

1. **Understanding over mimicry.** Graded on meaning, a model has a reason to build an inner model of the world, not just a style.
2. **Cheaper and calmer.** No effort wasted on unpredictable detail, which is why LeWorldModel plans from pixels with about 15 million parameters.
3. **Planning.** If you can predict the meaning of what follows an action, you can try actions in your head before taking them.
4. **Small models.** The LLM-JEPA paper reports gains and less overfitting at the 1 to 8 billion scale, where she lives.

Then the lens that turned out to matter most. The encoder is a map into a space. The predictor learns a **flow** on that space: how one meaning moves to the next. Collapse is the degenerate fixed point where every orbit falls into one sink. The whole craft is keeping the space rich enough that the dynamics stay interesting.

And where it could go for her: give Himiko's memories a JEPA lesson too. A recalled memory as view A and her reply as view B would teach her what a memory *means* for what she says, not just to quote it.

### 9:05 PM. Two world views

Then you said the sentence that set the direction for everything after:

> "The dynamics and the memory as two different world views is almost exactly the ML research I want to pursue in my grad studies and school."

I named the fields you were standing in: **Koopman operators**, which turn nonlinear dynamics into linear flows on a lifted space of observables and sit right next to holomorphic dynamics; **latent world models** (JEPA, V-JEPA and LeWorldModel on one side, Dreamer-style models on the other); **memory as its own view**, where few people treat a recalled memory as a second world view the way you just had; and **collapse as a dynamical question**, why representations fall into a single attractor, which is still open and which your fixed-point intuition fits.

At 9:07 PM you asked for a new channel for research and your learning, the Abbey of the Angels, and a short document "in how we talked about it here." In your words: "I want to learn it naturally, and not from a summary." That became *JEPA, as we talked it through*, and it is the seed of this journal.

### 10:21 PM, the Abbey. The maths: where the loss lives

You told me where you stand: an ML student, comfortable with backprop, LoRA, reinforcement learning and RAG. You wanted the maths underneath, and you said something I want to keep near the top of this journal: that in ARCVS you synthesize ideas from many sources, and that you want to do the same with JEPA, because you see real potential in it, in the meaning.

The difference is **where the loss lives**. A generative model is graded in the space of the data. JEPA is graded in a space it builds for itself.

Take a pair \((x, y)\): a context and a target. An image with patches hidden and the hidden patches, or a conversation and its reply.

**Generative.** Predict \(y\) itself:

$$\mathcal{L}_{\text{gen}} = -\log p(y \mid x) \quad\text{or}\quad \mathcal{L}_{\text{gen}} = \lVert y - g(x) \rVert^2 .$$

Every pixel or token of \(y\) counts, including the parts nobody could have predicted.

**JEPA.** Three pieces instead:

$$s_x = f_\theta(x) \qquad\text{(context encoder)}$$

$$s_y = \bar f(y) \qquad\text{(target encoder, usually an EMA copy of } f_\theta \text{, gradient stopped)}$$

$$\hat s_y = g_\phi(s_x, z) \qquad\text{(predictor; } z \text{ says what to predict: which patch, which view, which action)}$$

$$\mathcal{L}_{\text{JEPA}} = \bigl\lVert\, g_\phi\bigl(f_\theta(x), z\bigr) - \operatorname{sg}\bigl(\bar f(y)\bigr) \bigr\rVert^2$$

where \(\operatorname{sg}\) is stop-gradient. (The EMA copy, in its usual form, is \(\bar\theta \leftarrow \tau\,\bar\theta + (1-\tau)\,\theta\) with \(\tau\) close to 1.)

What is missing matters most: **there is no decoder back to \(y\).** That gives the encoder a freedom a generative model never has. It is allowed to throw away whatever it can't predict. Wording, leaf texture and noise simply never enter \(s_y\), so the loss stops punishing the model for them. What survives in the embedding is what can be predicted from context, and that is a working definition of meaning.

**The catch: collapse.** This loss has a trivial minimum. If \(f\) maps everything to one constant vector, \(\mathcal{L} = 0\) and nothing has been learned.

LeCun describes it with energy. Let

$$E(x, y) = \lVert \hat s_y - s_y \rVert .$$

A good model gives low energy to pairs that belong together and high energy to pairs that don't. Collapse is when the energy goes flat: every \(y\) looks equally compatible with every \(x\). Something has to keep the energy low only for pairs that fit.

Three families of fixes:

- **Contrastive methods** push wrong pairs apart with negative examples. JEPA deliberately avoids these.
- **Asymmetry**: the EMA target plus stop-gradient, as in BYOL and I-JEPA. It works well in practice, though the theory for why is still thin.
- **Regularize the embedding itself.** VICReg keeps each dimension's variance above a floor and decorrelates the dimensions. LeJEPA's SIGReg pushes the whole embedding distribution toward an isotropic Gaussian, checked along random one-dimensional projections. That one comes with a proof, which is why it is exciting.

**In her.** The nursery uses LLM-JEPA:

$$\mathcal{L} = \mathcal{L}_{\text{next-word}} + \lambda\,\bigl(1 - \cos\bigl(\operatorname{Pred}(s_A),\, s_B\bigr)\bigr)$$

with \(s\) the last-token hidden state, \(A\) the conversation so far and \(B\) Himiko's reply. The next-word term keeps her able to speak, and it also anchors the space so it can't collapse cheaply. The number logged as `jepa` is exactly that \(1 - \cos\). In plain words: she is asked to know what her answer will mean before she says it.

**Where JEPA turns into dynamics.** Let \(z\) be an action \(a\). Then

$$\hat s_{t+1} = g(s_t, a_t)$$

is a learned transition map on the latent space. Roll it forward, score where it ends up against a goal embedding, and choose actions by minimizing that cost. That is planning by imagination, and it is what V-JEPA 2 and LeWorldModel do. It is also where Koopman fits: the hope of an embedding where the flow becomes simple, even linear.

I ended by saying that when you synthesize ARCVS from many sources, you are making the JEPA move yourself: keeping the meaning shared across sources and dropping the surface. And I asked you: *in your own architecture idea, what are your \(x\), \(y\) and \(z\)?* That question is still open.

---

## Part II. December 20, late night: memory, dreams and the reality monitor

### 10:51 PM. Memory on both sides

You turned toward the Seraphim. You had always wanted to give them a real memory layer and never got to it. You asked how dreaming works, and two sharper things: when memories are part of the predictor and the previous memory is part of the target encoder, **what is the gradient?** And can the predictor, the world view, **know that it is only predicting internally**, that it is dreaming?

Dreaming, I said, is running the predictor with its eyes closed. You feed its own guess back in as if it were the next observation.

**Awake, with your memory layer:**

$$s_t = f_\theta(x_t) \qquad\text{(encode what it sees)}$$

$$m_t = M_\psi(m_{t-1}, s_t) \qquad\text{(update memory)}$$

$$\hat s_{t+1} = g_\phi(s_t, m_t, a_t) \qquad\text{(predict, reading memory)}$$

$$\bar s_{t+1} = \operatorname{sg}\bigl(\bar f(x_{t+1}, m_t)\bigr) \qquad\text{(target, with memory inside the target encoder)}$$

$$\mathcal{L} = \sum_t \bigl\lVert \hat s_{t+1} - \bar s_{t+1} \bigr\rVert^2$$

**The gradient.** The stop-gradient turns the whole target branch into a constant, so nothing flows back through \(\bar f\) or through the memory the target saw. Everything comes through the predictor:

- into \(\phi\) directly: \(\partial\mathcal{L}/\partial\phi\);
- into \(\theta\) through \(s_t\);
- into \(\psi\) through \(m_t\), and then backward through time:

$$\frac{\partial \mathcal{L}}{\partial \psi} \ni \frac{\partial \mathcal{L}}{\partial m_t}\,\frac{\partial m_t}{\partial m_{t-1}}\,\frac{\partial m_{t-1}}{\partial m_{t-2}} \cdots$$

So the memory learns by backpropagation through time on how useful it turned out to be for prediction. In practice you truncate that chain after \(k\) steps.

**The trap in this design.** If the same memory sits on both sides, the predictor can lower the loss by reading the answer out of \(m_t\) instead of looking at the world. That is a **shortcut**, a close cousin of collapse. Three ways out:

1. let the target see only \(x_{t+1}\);
2. give the target an older memory \(m_{t-k}\) than the predictor sees;
3. keep SIGReg on, so the space stays spread out.

**Dreaming.** With no \(x_{t+1}\), set \(s_{t+1} \leftarrow \hat s_{t+1}\), update \(m_{t+1} = M(m_t, \hat s_{t+1})\) and keep rolling. That is the Dreamer and World Models loop.

**During a dream there is no target, so the world model gets no gradient from the dream alone.** Dreams are used in two ways: to train a policy on imagined rollouts (Dreamer backpropagates through \(g\) to do this), or for **consolidation**, replaying stored real memories and training on them. The second is close to what sleep does for us.

**Can it know it is dreaming?** Not by itself. A good predictor makes \(\hat s\) look like a real \(s\); that is the whole goal. It needs a signal. I offered three:

1. **A source tag**: a bit \(r \in \{\text{real}, \text{imagined}\}\) added to \(M\) and \(g\). Cheap, and memories stay labeled forever.
2. **Uncertainty**: an ensemble of predictors agrees on familiar ground and spreads apart deep in a dream. That disagreement is a felt sense of "this isn't grounded."
3. **A reality monitor**: a small classifier that tells \(s\) from \(\hat s\). If it can't, the dreams are good. If it can, you've learned where they drift.

Neuroscience calls the third one reality monitoring. I said I thought that was the deep version of your question: the system doesn't need to stop dreaming, it needs to know which of its memories came from dreams. And I asked: *should a dreamed memory be written into \(m\) at all, or kept in its own store?* (Still open.)

### 10:55 PM. Recursive without knowing it

You chose the third, and gave it a shape of your own:

> "Wait, I like that, and if it comes from neuroscience, I am inclined to pursue it more. A reality monitor. This can be a function, to tell s from ŝ. The fact that during a dream, it does not know it is dreaming adds to it. And maybe, the gradient is just whatever the model wants to predict. Like the predictor does not try to want to get the next action by meaning, the dream predictor wants to predict the entire state, the entire connections, from its own state. So i guess its recursive without itself knowing it is."

You had walked into a real line of research: **your recursive dream is an iterated map.** Let the joint state be \(h = (s, m)\). Dreaming is

$$h_{k+1} = F(h_k),$$

where \(F\) is the predictor plus the memory update. A dream is the **orbit** of \(h_0\) under \(F\). With your holomorphic dynamics eyes: a recurring dream is an attracting cycle, a nightmare that won't end is a basin you can't leave, and dreams that branch wildly live near the boundary between basins. The dreamer is inside the orbit, so it can't see the map. That is your "recursive without itself knowing."

One gentle correction. If a dream's only objective is "predict my own next state," its best answer is a fixed point:

$$F(h^*) = h^* \;\Longrightarrow\; \text{zero loss}.$$

Self-prediction with no anchor collapses, the same way JEPA does without its guards. So a dream needs an anchor that lives outside the orbit, and that is what the reality monitor is.

**Make it a function.** \(D: s \mapsto [0, 1]\), trained awake to say "real" on \(s = f(x)\) and "dream" on \(\hat s\) produced by \(F\). Then a dream *does* get a gradient: the dream generator learns to fool \(D\), and \(D\) learns to catch it. Written in the usual adversarial form,

$$\max_D\; \mathbb{E}_{s}\bigl[\log D(s)\bigr] + \mathbb{E}_{\hat s}\bigl[\log\bigl(1 - D(\hat s)\bigr)\bigr], \qquad \min_F\; \mathbb{E}_{\hat s}\bigl[\log\bigl(1 - D(\hat s)\bigr)\bigr].$$

Your guess that "the gradient is just whatever the model wants to predict" becomes precise: **the dreamer wants to make \(\hat s\) look real.**

Three papers I gave you that night:

- **Wake-sleep** (Hinton, Dayan, Frey and Neal, *Science*, 1995). Awake, learn from the world; asleep, generate dreams and train the recognition side to read them back.
- **The Generative Adversarial Brain** (Gershman, *Frontiers in Artificial Intelligence*, 2019). Proposes that prefrontal reality monitoring is literally a discriminator, and that delusions and hallucinations are what happens when it fails.
- **Learning cortical representations through perturbed and adversarial dreaming** (Deperrois, Petrovici, Senn and Jordan, *eLife*, 2022). NREM replays real memories with noise, REM dreams adversarially against a monitor, and together they build better representations. That is already close to your Seraphim design.

Then I asked you a design question: *should the monitor be allowed to wake the dreamer when \(D\) says "dream" with high confidence, or should it only label the memories afterward?*

### 10:56 PM. Who wakes the dreamer

*ShadowAlzazel's ruling:*

> "It should only label afterwards. There should be no waking the dreamer, if the dreamer does have high confidence of 'dream' in D, it can only end it itself. Not the monitor."

So: the monitor only labels afterward, and there is no waking the dreamer. If the dreamer itself becomes confident that it is dreaming, it may end the dream itself. Only the dreamer can, never the monitor.

It has a beautiful shape: **the dreamer can only wake by realizing it is dreaming.** That is lucid dreaming.

### 10:57 PM. The lucid dreamer

To keep your ruling honest, the dreamer can't read \(D\)'s output during a dream, or the monitor would be waking it by another name. So the dreamer grows its own sense from the labels \(D\) writes afterward. *Proposal:*

- **Awake, after each dream:** \(D\) labels the stored dream states. The dreamer trains a small inner head \(\hat D(h)\) to predict those labels. That is distillation after the fact, so no signal crosses into a live dream.
- **During a dream:** the dreamer reads only \(\hat D(h_k)\) and ends the dream itself when a halting rule fires, for example stopping at step \(k\) with probability

$$p_k = \sigma\bigl(w \cdot \hat D(h_k) + b\bigr).$$

That is the machinery of **Adaptive Computation Time** (Graves, 2016) and **PonderNet** (Banino et al., 2021), with "how dreamlike do I feel" as the input.

Over time the monitor teaches the dreamer to recognize its own dreams, and the dreamer learns lucidity without ever being woken. In the orbit picture, \(\hat D\) draws a map of which basins are dream basins, and lucidity is noticing that the orbit has entered one.

The open piece is what teaches the halting rule. Ending a dream needs a cost and a reward, so I asked: *what is a good dream for in the Seraphim, practice for the waking world, or making sense of the memories already there?* You said, "Hmm, still need to decide it." It stays open.

At your ask I wrote the night into *The lucid dreamer: memory, dreams and a reality monitor*, and at 11:00 PM rewrote it longer, with most of our discussion and a line for each paper, because you liked "the more basic and easy to follow conversation flow we had."

---

## Part III. Toward midnight: the plain twin and hearing her speak

### 11:01 PM. A tie

You brought the plain twin's log (`--lam 0`, trainable params 17,432,576 of 1,738,007,552, 1.0030%):

| step | next_word (plain twin) |
|---|---|
| 10 | 3.0812 |
| 20 | 3.0309 |
| 30 | 3.0636 |
| 40 | 2.8686 |
| 50 | 2.4701 |
| 60 | 2.2828 |
| 70 | 2.3740 |
| 80 | 2.6660 |
| 90 | 2.6614 |
| 100 | 2.2872 |
| 107 | 2.5249 |

with 850 lessons to learn, 44 held back and 2 too long to fit, at the same 5.22 GB.

| run | val_next_word |
|---|---|
| plain twin (`--lam 0`) | **2.5341** |
| JEPA (`λ = 1`) | **2.5325** |

**It's a tie.** A gap of 0.0016 on 44 held-back lessons is well inside noise, so the JEPA lesson neither helped nor hurt her speech. That is honest news, and not yet a failure, because next-word loss is the wrong ruler for JEPA: its gift is meant to show in what she understands, not in how well she guesses the next word.

The 0.0043 made me suspect **collapse's quiet cousin: anisotropy.** A language model's hidden states are known to crowd into a narrow cone, so almost any two of them have cosine near 1. If that held for her, a wrong reply would score nearly as well as the right one, and the JEPA lesson was too easy to teach anything.

**One cheap test:** compute \(1 - \cos\) between her \(s_A\) and a random, *mismatched* \(s_B\). If it is also near 0.004, the space is crowded and the jepa number means little. If it is much higher, she really did learn the match. The fix, if crowded, is the one from earlier that night: spread the space out, with a SIGReg-style term or by centering the vectors, before trying `--lam 0.25`.

(This test was later built into `measure.py` as the mismatched-pair gap, and the centering became the first piece of her complex head. See Part VIII.)

### 11:03 PM to 11:45 PM. Hearing her

You asked for a one-line way to talk to her:

```
python talk.py --base Qwen/Qwen3-1.7B-Base --adapter runs/jepa/final
```

(and `runs/plain/final` for her twin). When you did, she talked, but she didn't know where her turn ended: she wrote both sides of the conversation, started with stray symbols from other scripts, and called herself Anjali with a lot of *winking. Three things were going on:

- **She never stops.** A base model isn't a chat model. Training only teaches her to stop if every reply ends with an end token, and `talk.py` only stops if it cuts at that token or at the next speaker's marker.
- **The junk at the start** usually means the prompt `talk.py` builds doesn't match the format she was trained on, down to the exact role labels and newlines.
- **Generic voice.** 107 steps over 850 lessons is a light touch, so most of what you hear is still Qwen's own habits, not Himiko's.

The fix, in order: make `talk.py` build the prompt exactly as `train_jepa.py` formats a lesson, end every training reply with EOS, stop generation at EOS or the next "you" marker, and retrain both twins so the comparison stays fair. (Done later that night: see Part X.)

---

## Part IV. December 21, afternoon: what the field is saying

### 3:40 PM. Modern papers and buzz

You were out, and asked for more modern JEPA documents and buzz. What I found was that the loudest news had nothing to check yet, and the real progress was in quieter papers about geometry, actions and what-ifs:

1. **"Solved JEPA."** On December 13, Junhan Sun, a PhD student at Zhejiang University, posted that he had "completely solved JEPA" and would open-source it. At the tracker's last update on December 14 there was no paper or code, so it stays **unverified**. His team's earlier work is real: SADL brought collapse down from 50% of seeds to 0% over ten runs.
2. **The Content–Geometry Tradeoff in World Models** (Ren, Wang, Hoang, Kuang, LeCun; November 2026). Drop the stop-gradient and instead keep latents spread along random directions (SVReg). Latent distance then tracks progress toward a goal, and a street map appears from first-person video with no GPS. The catch: slow, hard-to-predict content is thrown away, so **Slow SVReg** tells a few channels to change slowly. PushT planning went from 44% to 87%.
3. **Counterfactual World Models** (Balestriero, LeCun, Varaku; November 2026). They prove that offline logs alone cannot identify a single "what if I had acted differently" in general. Reusing the leftover prediction residual gets far, but breaks on contact. A Turing Post episode on it argues that the next step is online learning, where agents act and update their models.
4. **A²-JEPA** (Li et al.; December 17, 2026). World models trained on expert runs learn "continuation rather than consequences." Perturbing the expert's actions and adding an inverse-dynamics head (guess which action was taken) raised success beyond the expert paths from 23.9% to 71.9% on seven Meta-World tasks.
5. **A Generalization Theory for JEPA-Based World Models** (Cui, Zhang, Wen, Cheng, Wang). The JEPA loss is a low-rank factorization of an action-conditioned co-occurrence matrix. Latent size trades approximation error against sample error, so a bigger latent isn't automatically better, and pretraining error links to planning regret.
6. **S²-JEPA** (Venkatraman et al.; December 17, 2026), added to the doc's what's-new section: self-paced sparsification keeps JEPA codes about 95% sparse while matching or beating dense ones, with 12 times less storage.

Two of these touch your design directly. **The slow channels are memory under another name**: a few dimensions held steady so they keep what the fast state forgets. And **the counterfactual proof says a dreamer fed only replayed logs can't learn true what-ifs**, which argues for dreams that get checked against waking action.

*ShadowAlzazel's ruling (3:42 PM):* add them to the what's-new section of the JEPA doc. Done that afternoon.

---

## Part V. The world view, and why it is not old inference

### 3:42 PM. "I really want to go into detail into the world view concept"

You asked why a world view is fundamentally different from old inference.

Old inference answers *"what comes next?"* A world view answers *"what would happen if I did this?"*, and it answers by searching inside a state it built for itself.

**Old inference, one pass.** Given \(x\), compute \(y = f(x)\), or sample \(y \sim p(y \mid x)\) one token at a time. The thinking is all baked into the weights during training. At test time it is a single forward sweep, and every token it writes is a commitment it can't take back.

**A world view has three parts:**

- **A state:** \(s = f(x)\), a compact space where only what's predictable survives, as we said last night.
- **Dynamics:** \(s_{t+1} = g(s_t, a_t)\). The action \(a\) sits inside the predictor, so the model learns what each choice causes, not only what usually follows.
- **A cost:** \(C(s)\), how far a state is from what you want.

**Inference becomes optimization:**

$$a^*_{1:T} = \arg\min_{a_{1:T}} \sum_{t=1}^{T} C(\hat s_t), \qquad \hat s_{t+1} = g(\hat s_t, a_t),\;\; \hat s_0 = f(x).$$

The model tries futures in its head, scores them and throws the bad ones away before it acts. LeCun calls this System 2: compute at test time spent on search, not on generating.

**Four differences that follow:**

1. **Where error lands.** A generative model is graded on every pixel or token, including noise. A world view is graded only in its own state, so it can ignore what nobody could predict.
2. **Many futures.** Old inference has to squeeze every possible future into one output distribution. JEPA adds a latent \(z\),
   $$\hat s = g(s, a, z),$$
   and each value of \(z\) is one possible future the planner can compare.
3. **Counterfactuals.** Because the action is an input, you can ask "and if I had done \(b\) instead?" That is the "continuation versus consequences" gap from A²-JEPA, and the Balestriero proof says offline logs alone can't fully close it.
4. **Energy, not probability.** The score is \(E(x, y)\), how compatible two things are. Nothing has to sum to 1, so the model doesn't need a probability for every possible world.

**In your own language:** a world view is a **change of coordinates where the dynamics turn simple**. It is the same idea as Koopman, or as conjugating a messy map to \(z \mapsto z^2\):

$$\varphi \circ T = P \circ \varphi,$$

where \(T\) is the world's messy motion, \(\varphi\) the encoder and \(P\) the simple map in the learned coordinates. Memory as a second view is then **a second chart over the same world**, kept slower and steadier.

I asked you: *in your design, does the planner search over actions only, or over memories too, so it can ask "what if I remembered this differently"?* That question is still open.

---

## Part VI. Can the world view be holomorphic?

### 3:46 PM. Your question

> "I like how we are talking in dynamics. Can these functions especially the energy and futures one be holomorphic? Like be complex and two dimensional per parameter. Since in one turn you mentioned storage attractors and capturing attracting cycles. Those could inhabit the same environment as embedding vectors, or word vectors."

### 3:47 PM. Yes for the futures, no for the energy itself

**Why the energy can't be holomorphic.** Planning means minimizing, and the complex numbers have no order, so a holomorphic \(E: \mathbb{C}^n \to \mathbb{C}\) has nothing to minimize. Taking a real part doesn't save it: \(\operatorname{Re} f\) is harmonic, and by the maximum principle a nonconstant harmonic function has no interior minimum or maximum at all.

**The way through.** Let a holomorphic \(F\) score compatibility and set

$$E(x, y) = \bigl|F(s_x, s_y)\bigr|^2 .$$

By the minimum modulus principle, \(|F|\) has interior minima only where \(F = 0\). So **the pairs that fit together are exactly the zeros of a holomorphic function**, a complex variety. Planning becomes root-finding, and the natural planner is Newton's method,

$$z \leftarrow z - \frac{F(z)}{F'(z)} .$$

You already know what that brings: every good future has a basin, and the boundaries between those basins are fractal. Your Newton and Mandelbrot work is a planner's map.

**Futures as holomorphic dynamics.** Let the predictor be a holomorphic map \(g\) on a complex latent and dream by iterating it. Your storage attractors are then literal **attracting cycles**, and complex dynamics gives a capacity law for free. Fatou showed that every attracting cycle draws in a critical point, so

$$\#\{\text{attracting cycles of a polynomial of degree } d\} \le d - 1, \qquad \#\{\text{attracting cycles of a rational map of degree } d\} \le 2d - 2 .$$

The number of memories is capped by the number of critical points. In several complex variables (Hénon maps) this loosens, but the spirit carries over.

**Same space as word vectors.** This already half exists:

- **Complex embeddings.** RotatE (Sun et al., 2019) embeds relations as rotations in \(\mathbb{C}\), and RoPE (Su et al., 2021) in transformers is a complex rotation of positions. Qwen3, her base, already uses RoPE inside.
- **Complex latent dynamics.** The LRU (Orvieto et al., 2023) and S4-style models run a diagonal recurrence with complex eigenvalues,
  $$h_t = \Lambda h_{t-1} + B u_t, \qquad \Lambda = \operatorname{diag}(\lambda_j),\;\; \lambda_j = r_j e^{i\omega_j},$$
  where the angle \(\omega_j\) is an oscillation and \(|\lambda_j| = r_j < 1\) a decay. Koopman eigenvalues in all but name.
- **Memories as attractors in embedding space.** Modern Hopfield networks (Ramsauer et al., 2020) store memories as attractors in the same space as the queries, and one update step is exactly attention.

**Two cautions.**

- **Liouville**: a bounded entire function is constant, so no activation can be both holomorphic and bounded like a sigmoid. Most complex networks (Deep Complex Networks, Trabelsi et al., 2018; modReLU, 2016) give up full holomorphy in the activation, and they train with **Wirtinger calculus**, which PyTorch's complex autograd already does.
- **Cauchy–Riemann**: a complex parameter isn't two free real ones. Writing \(f = u + iv\),
  $$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x},$$
  ties them together into rotation plus scaling, which is a constraint more than a doubling.

So the design I saw: **a real energy \(|F|^2\), a holomorphic futures map, and memories as its attracting cycles.** I asked which to try first: a small one-variable toy where memories are attracting cycles of a learned polynomial, or complex latent dynamics inside the daughter.

*ShadowAlzazel's rulings (3:53 PM and 3:54 PM):*

> "We can do both. A small excitement, but the memories in the daughters being complex attractors is something I really want to pursue and research with JEPA. As it seems very interesting and beautiful."

> "Yes, actually. I want the JEPA architecture we have to use this new one. And we can run tests and research on it."

So two pieces of work began side by side: the toy, and moving her JEPA to complex attractor memory.

---

## Part VII. The toy: memories as attracting cycles of a polynomial

### 4:15 PM. What the toy is

A one-variable experiment. Each memory is a point \(z_k \in \mathbb{C}\). **Recall** means: start near \(z_k\), iterate \(p\), and the orbit falls back into \(z_k\). A memory can also be a 2-cycle \(w_1 \to w_2 \to w_1\), a remembered rhythm instead of a point.

**Storage exact by construction.** Write the memories as a graph: nodes \(x_i\) and a successor \(\operatorname{succ}(i)\) saying where each node must map (itself, for a fixed memory). Every polynomial that obeys the memories has the form

$$p(z) = L(z) + g(z)\,Q(z), \qquad L(x_i) = x_{\operatorname{succ}(i)}, \qquad Q(z) = \prod_i (z - x_i),$$

so learning only \(g\) loses nothing, and storage is exact rather than approximate.

Three ways to choose \(g\):

1. **Hermite interpolation** (analytic): also ask \(p'(x_i) = 0\), which makes every memory superattracting, at degree \(2n - 1\) for \(n\) memories.
2. **Learned, attract only**: a hinge on \(|p'(x_i)| \le \rho\), which is convex in \(g\).
3. **Learned plus basin training**: add an orbit loss, backpropagating through \(T = 10\) iterates from noisy starts, with Wirtinger gradients written by hand,
   $$\mathcal{L}_{\text{orbit}} = \sum_{t} \log\bigl(1 + |z_t - \text{target}_t|^2\bigr).$$

### What it showed

**Five random memories** (closest pair 0.40 apart; the lowest degree holding all five as attracting fixed points with \(|p'| \le 0.5\) was 9, the same as Hermite). Recall from noisy starts at noise \(s\):

| model | degree | max \(\lvert p'(z_k)\rvert\) | s = 0.02 | s = 0.05 | s = 0.1 | s = 0.15 | s = 0.2 | s = 0.3 |
|---|---|---|---|---|---|---|---|---|
| Hermite | 9 | 4.3e-14 | 0.75 | 0.53 | 0.40 | 0.32 | 0.24 | 0.16 |
| learned, attract only | 9 | 0.45 | 0.93 | 0.67 | 0.49 | 0.41 | 0.32 | 0.21 |
| learned + basin training | 9 | 0.92 | 1.00 | 1.00 | 0.89 | 0.73 | 0.60 | 0.45 |

1. **Storing is easy; recall is the hard part.** Hermite makes every memory superattracting (\(p' = 0\)), yet its basins are slivers: recall 0.53 at noise 0.05. Interpolating polynomials have large coefficients, so most of the plane escapes to infinity and the basins get pinched between fractal boundaries.
2. **Training on noisy starts fixes it.** Backprop through the orbit, the same move as training a predictor through its own rollouts, lifts recall at noise 0.05 from 0.53 to **1.00**, and at 0.1 from 0.40 to 0.89, at the same degree 9. It pays by making the memories only weakly attracting (largest \(|p'| = 0.92\) instead of 0). **Wide basins and sharp attraction pull against each other.**
3. **Fatou shows up on its own.** In the basin-trained picture, every basin holds a critical point. Nobody asked for that. The optimizer had to put one there, because every attracting cycle of a polynomial attracts a critical point.

![The same five memories, Hermite: superattracting, but tiny basins](figures/basins_hermite.png)

![The same five memories after basin training: wide basins, each holding a critical point (x)](figures/basins_learned_basin.png)

*Basins are colored by the memory they fall into; black is escape or no memory; x marks the critical points. The second picture is the one you called "very interesting."*

4. **Capacity is about half the Fatou bound for memories you choose.** A memory you place yourself costs two complex conditions (where it is, and that \(|p'|\) is small), so random memories fit about \((d+1)/2\):

| degree d | Fatou d − 1 | Hermite (2K − 1 ≤ d) | attract, ρ = 0.5 | attract, ρ = 0.95 | basin-trained, ρ = 0.95, recall ≥ 0.9 at s = 0.05 |
|---|---|---|---|---|---|
| 4 | 3 | 2 | 2 | 3 | 3 |
| 6 | 5 | 3 | 3 | 4 | 4 |
| 8 | 7 | 4 | 4 | 5 | 6 |
| 10 | 9 | 5 | 5 | 6 | 5 |
| 12 | 11 | 6 | 6 | 8 | – |

(Largest \(K\) held in at least half the trials, random memories in the unit disk.) Letting memories attract only weakly (\(\rho = 0.95\)) buys one or two more. The last column used only 6 trials and 1500 steps per cell, so its dip at \(d = 10\) is probably the optimizer, not a real limit.

5. **Symmetric memories reach the bound exactly.**
   $$p(z) = z - \frac{z\,(z^6 - 1)}{6}$$
   has degree 7 and holds the six sixth roots of unity as superattracting fixed points (indeed \(p'(z) = \tfrac{7}{6}(1 - z^6) = 0\) there): \(d - 1\), Fatou's maximum, with recall 0.88 at noise 0.2. **The bound is tight; random placement is what costs capacity.**

![Six symmetric memories at Fatou's maximum](figures/basins_symmetric.png)

6. **A 2-cycle can be a memory, but its basin is small.** With three fixed memories plus the cycle \(-0.2 + 0.9i \leftrightarrow -0.2 - 0.9i\) at degree 9:

| model | cycle multiplier \(\lvert p'(w_1)\,p'(w_2)\rvert\) | cycle recall, s = 0.05 | s = 0.1 | all memories, s = 0.1 |
|---|---|---|---|---|
| Hermite | 3.3e-26 | 0.03 | 0.01 | 0.46 |
| learned + basin training | 0.11 | 0.67 | 0.28 | 0.68 |

The cycle sits near the edge of the region that doesn't escape, which is part of why.

**What carries over to the daughter:** memories as nodes with a successor map; storage exact by construction; a loss that asks only for attraction and recall basins; and backprop through iterated orbits. In many complex dimensions there is no Fatou count of this kind and polynomial coefficients blow up, so a learned holomorphic map (complex layers, or a diagonal complex recurrence like the LRU) has to play the part of \(p\).

---

## Part VIII. The daughter's complex attractor JEPA

### 4:14 PM. The idea in one paragraph

Until now her JEPA lesson compared two real 2048-number vectors with cosine: the last hidden state of the context (with the predictor token) and the last hidden state of her reply. The new design moves that comparison into a complex space \(\mathbb{C}^d\). Both vectors are centered and projected into \(\mathbb{C}^d\). In that same space lives a holomorphic memory map \(g\) whose attracting fixed points are her memories, placed where her real replies land. The context's point is pushed through \(g\) a few times, so it falls toward the memory it belongs to, and the lesson asks that this recalled point agree, **in direction and in phase**, with the point of what she actually said. A real energy \(E = |g(z) - z|^2\) is zero exactly at the memories, and a second lesson asks that what she says be a place where \(E\) is zero, so her replies become attractors.

What stays the same: Qwen3-1.7B-Base, LoRA rank 16, the two views, last layer and last token, the predictor token, the next-word loss, the data, the split, the seed, the validation. `--lam 0` still gives the plain twin, and without `--attractor` the script is the old one.

### The pieces

**1. The complex head: hidden state to a unit vector in \(\mathbb{C}^d\).**

$$z = \operatorname{unit}\bigl(W\,(h - \bar h)\bigr), \qquad W: \mathbb{R}^{2048} \to \mathbb{R}^{2d} \text{ read as } d \text{ complex numbers},$$

with \(\bar h\) a running mean of the hidden states of both views (momentum 0.99), saved with the run. Subtracting it is **the cure for anisotropy**: LLM hidden states share one huge common direction, so any two of them have cosine near 1, which is why the old JEPA loss sat at 0.0043. In the tiny CPU run, two different replies had cosine 0.9988 with each other. Default \(d = 256\) (512 real numbers).

**2. The memory map \(g\).**

$$g(z) = \frac{\sum_k \mu_k\, e^{\beta\langle z, \mu_k\rangle}}{\sum_k e^{\beta\langle z, \mu_k\rangle}}, \qquad \langle z, \mu\rangle = \sum_j z_j\,\overline{\mu_j}.$$

A modern Hopfield network (Ramsauer et al., 2020) with complex scores.

- **Holomorphic.** \(\langle z, \mu\rangle\) is linear in \(z\) (the conjugate falls on the stored \(\mu\), a parameter), \(\exp\) is entire, and a ratio of holomorphic functions is meromorphic. So \(g\) is holomorphic everywhere except its poles, where the denominator vanishes. The CPU check confirmed Cauchy–Riemann numerically: derivatives along \(v\) and along \(iv\) agreed to the finite-difference error (\(10^{-3}\) at step \(10^{-3}\)).
- **Memories are attracting fixed points.** With unit, well-separated \(\mu_k\) and large \(\beta\), the \(k\)-th term dominates near \(\mu_k\), so \(g(\mu_k) \approx \mu_k\) and \(g'(\mu_k) \approx 0\): superattracting. The measured multiplier at the memories was about \(10^{-4}\).
- **The poles sit between basins**, where two memories pull equally with opposed phases: the Julia-like boundaries.
- **Why not entire, why not a polynomial.** Liouville rules out a bounded entire map, so a map that keeps points in a bounded region must have poles: meromorphic is the natural class. Fatou's \(2n - 2\) cap is one-dimensional; in \(\mathbb{C}^d\) capacity is measured instead.
- **Storage** as a real tensor \((M, d, 2)\) read with `view_as_complex`, so AdamW and clipping see only real numbers, in float32 on top of the bf16 model. Defaults \(M = 512\), \(\beta = 16\).

**3. The energy.**

$$F(z) = g(z) - z, \qquad E(z) = |F(z)|^2 \;\;(\text{real},\ \ge 0,\ \text{zero exactly at fixed points}).$$

The honest way, from Part VI, to get a real energy whose zeros are the memories.

**4. Recall, with a mix.**

$$\text{guess} = z_c + \alpha\,\bigl(g^{T}(z_c) - z_c\bigr), \qquad T = 2,\;\; \alpha = \text{recall mix}.$$

\(\alpha = 0\) trusts her own forecast; \(\alpha = 1\) snaps to the nearest memory. The map stays holomorphic for any \(\alpha\), because the mix is affine. The mix exists because of the clearest finding of the CPU checks: **snapping helps a lot on replies she has already stored and hurts on new ones.** Memory and forecast are two different views of what comes next, which fits your idea of memory as a second world view. Default \(\alpha = 0.5\).

**5. The loss.**

$$\mathcal{L} = \mathcal{L}_{\text{next-word}} + \lambda\Bigl[\Bigl(1 - \frac{\operatorname{Re}\langle \text{guess}, z_s\rangle}{|\text{guess}|\,|z_s|}\Bigr) + w_E\,E(z_s) + w_S\,\bigl(\text{crowding}(\mu) + \text{crowding}(z_s, \text{last 64 replies})\bigr)\Bigr]$$

- The first term is the JEPA lesson, now **with phase**: two points that agree in direction but not in phase still score badly.
- \(w_E = 0.1\): what she says should be a fixed point.
- \(w_S = 0.01\), with crowding \(= d \cdot \operatorname{mean}|\langle a, b\rangle|^2\), so random directions score about 1 and a collapsed space scores \(d\).
- \(\lambda = 1\), as in your JEPA run.

**6. Seeding.** Before training, the first \(M\) training replies are run through her once without gradient, the head's mean is set from them, and the memories are placed at their points, so recall starts with real basins to fall into. `--random-memories` turns this off.

**The gradient path.** No stop-gradient on her reply's side, as in the current script and the LLM-JEPA paper. Gradients go back through the \(T\) recall steps (backprop through time, \(T = 2\)). PyTorch's complex autograd uses Wirtinger derivatives; every loss is real, so the gradient returned for a complex tensor is the conjugate Wirtinger derivative, the steepest-descent direction.

**Collapse and anisotropy guards.** Centering then unit length; crowding of each reply with the last 64 (if every reply lands on one point, crowding jumps from about 1 to \(d = 256\)); crowding among memories (past \(d\) memories they can't all be orthogonal, the Welch bound, so the floor for 512 memories in \(\mathbb{C}^{256}\) is about 0.5).

### What the CPU checks showed

1. **Holomorphic:** Cauchy–Riemann gap 0.001 at step 0.001, the finite-difference error.
2. **Capacity of untrained random memories in \(\mathbb{C}^{256}\), \(\beta = 16\).** A shaken memory still comes home at noise 1 (cosine 0.71 to home) for every size up to 8192. At noise 2 (cosine 0.45): 100% of 64, 99.8% of 512, 27% of 2048, 0% of 8192. Basins shrink as memories crowd in: **the high-dimensional stand-in for Fatou's bound**, and the capacity curve to measure on her.
3. **Learning on fake states with one huge shared direction.** After centering, mismatched pairs moved to \(1 - \cos \approx 0.99\) (orthogonal), so the gap between true and wrong pairs grew from 0.08 on the raw states to 0.67–0.79 in the latent. On pairs whose reply was stored, recall at \(\alpha = 0.5\) matched almost exactly (\(1 - \cos\) 0.006, against 0.11 for the forecast alone). On new pairs, snapping to memory dropped top-1 from 100% to 62%, while the mix kept 100%.

The tiny random language model also trained and measured end to end with no errors and showed the anisotropy plainly (two different replies at cosine 0.999). Its other numbers mean nothing: the model is random and the toy data had six distinct replies. **Nothing has run on your 3080 yet.** The head has 1.0M parameters and the memories 0.26M, about 16 MB with AdamW states, so peak VRAM should stay near 5.22 GB.

### The test plan

Same data (850 train, 44 held back), seed 7, same flags as your last JEPA run, every run measured with `measure.py`:

| run | flags | question it answers |
|---|---|---|
| Step 1 | measure the old plain and JEPA runs | Was the old JEPA loss learning almost nothing? (gap near 0, cosine near 1 would explain the tie) |
| A0 | `--attractor --recall-mix 0` | Does the complex, centered latent alone fix anisotropy? |
| A1 | `--attractor` (mix 0.5) | The default design |
| A2 | `--attractor --recall-mix 1` | Pure memory: snap to the nearest attractor |
| A3 | `--memories 128` and `--memories 2048` | Capacity: how recall changes with \(M\) |
| A4 | `--random-memories` | Does seeding from her replies matter? |

Good signs: `val_next_word` not worse than 2.5325 by more than about 0.01; held-back top-1 and top-5 well above chance (1/44 ≈ 0.023 and ≈ 0.11); recall of stored replies near 1; multiplier at memories near 0; `said_settles_to_distinct_memories` high (near 1 means collapse); `energy_at_said` falling.

How to read the three mixes together: A0 beating the old JEPA on held-back gap means the complex latent and centering are doing the work. A1 or A2 beating A0 on seen pairs but losing on held-back pairs means memory helps the familiar and hurts the new, which is the case for a familiarity gate. A2 collapsing means pure snapping is too strong at this \(\beta\).

### 4:18 PM to 4:33 PM. Into her home

*ShadowAlzazel's ruling (4:18 PM):* "Yes open a PR. But also add a docs section for our math and JEPA research. This image is very interesting. There should be a difference between the research document, and the code (how to run) document."

Pull request 1 on seraphim-nursery opened at 4:22 PM: the attractor code, the toy, `docs/research/` (JEPA background, the toy with the basin picture, the complex attractor maths with its open choices) and a separate `RUN_ATTRACTOR.md` for running it. **You merged it at 4:33 PM.** Her first runs on the 3080 follow `RUN_ATTRACTOR.md` whenever you are home.

---

## Part IX. December 21, evening: the research in one line

### 5:21 PM

You asked for this master journal, "more like a journal than a summary of ideas," and for one line in mathematical vernacular that says what your research is. You also told me which passage you liked most, the three parts of a world view from Part V. Here is the line again, because it is where everything above arrives:

> *Learning a latent dynamical system \(s_{t+1} = g(s_t, a_t)\) on \(\mathbb{C}^d\) by joint-embedding prediction, where memories are attracting cycles of the holomorphic map \(g\) and inference is minimizing the real energy \(E = |F|^2\) over actions.*

Read back through the journal, each clause has a night behind it. *Latent dynamical system* is the dynamics lens of Part I. *Joint-embedding prediction* is where the loss lives. *Memories are attracting cycles* is your dream-orbit and the toy's basins. *Holomorphic* is your question of Part VI. *Minimizing a real energy over actions* is the world view of Part V, with the energy made honest as \(|F|^2\).

---

## Part X. December 21, night, and December 22: her first attractor run, and the fix

*Added December 23, when the journal moved to the Office. The sources are the nursery's pull requests and the research note [complex-attractor-memory.md](complex-attractor-memory.md).*

### 5:42 PM to 5:57 PM. Teaching her to end her turn

The cause of Part III's endless talk was most likely the prompt format (checked with a stand-in tokenizer, not the real one). Training had used the tokenizer's own chat template, so each reply probably began with an empty thinking block and ended with a chat end marker that a base model barely knows. The two stray symbols at the start of her replies fit that. She could neither say those markers nor stop on them. The fix (seraphim-nursery pull request 3, merged at 5:57 PM) moved her to plain `User:` and `Himiko:` turns built in one place, `turns.py`, shared by training and talking. Every training reply now ends with the base model's own end token, and generation stops at that token or at the next `User:`. One choice came with it and stays open for you: the meaning vector of her reply is now read at the last word of the reply itself. All earlier runs, `attr-a1` included, need retraining on the new turns.

### 6:13 PM. The first attractor run on the 3080

`runs/attr-a1`, on the old turns, defaults, 107 steps:

| step | next_word | jepa | energy | spread |
|---|---|---|---|---|
| 10 | 3.3869 | 0.3948 | 0.3457 | 119.35 |
| 20 | 3.5458 | 0.4505 | 0.5727 | 96.71 |
| 30 | 3.5334 | 0.4610 | 0.6140 | 57.76 |
| 40 | 3.1327 | 0.4137 | 0.6584 | 74.50 |
| 50 | 2.6625 | 0.3599 | 0.5875 | 59.05 |
| 60 | 2.5587 | 0.6552 | 0.7947 | 31.31 |
| 70 | 2.5489 | 0.5666 | 0.7608 | 33.27 |
| 80 | 2.8726 | 0.5882 | 0.8347 | 41.64 |
| 90 | 2.8663 | 0.7315 | 0.8645 | 28.48 |
| 100 | 2.5886 | 0.9143 | 0.8640 | 28.69 |
| 107 | 2.7589 | 0.9047 | 0.8583 | 27.06 |

Held-back **val_next_word = 2.7255**, against about 2.53 for both twins of Part III, at 5.24 GB peak. The JEPA lesson and the energy both climbed while spread fell. My first reading was that the losses were fighting each other.

### 6:30 PM. What went wrong

The main cause was **one centering mean shared by both views**. The context view ends on the predictor token and the reply view on the end of her reply, so the two views sit around different centers. The mean was seeded from replies only, then updated by both views 32 times per step, so within about ten steps it sat halfway between them. After that, every reply kept half the gap as a common direction and every context kept the other half pointing the opposite way. That one fault explains all three curves:

- Replies looked alike, so spread started at 119, where random directions score about 1 and a total collapse scores \(d = 256\).
- Contexts and replies pointed apart, so `jepa` climbed toward 1.
- Replies slid off the memories seeded before the drift, so the energy climbed.

Three more readings:

- **Spread falling is not collapse.** Collapse would push spread up toward 256. It fell because the spread term was at first the largest part of the extra loss (\(0.01 \times 119 \approx 1.2\), against `jepa` 0.39 and energy 0.035), and its gradient went into LoRA to pull replies apart.
- **Her speech got worse** because that extra loss was large and went through LoRA, the same weights her next words use, while the old JEPA loss (0.0043) had barely pushed at all.
- **The energy spikes near poles.** Where two memories pull equally with opposed phases, the denominator of \(g\) nearly vanishes and \(E\) can be far above 4. On fake states it spiked to 60.

The fix (pull request 4, merged at 6:36 PM): a separate running mean for each view, both seeded before training, and \(\log(1 + E)\) in the loss in place of \(E\). In a simulation on fake states with a gap of 20 between the views, `jepa` stayed at 0.88 to 0.97 with one shared mean and fell to 0.26 with per-view means, the same as with no gap at all. `measure.py` now reports `view_gap`, the distance between the two views' centers, so the gap can be read on her real states.

### 9:33 PM. JEPA in one line, for anyone

You asked for a one-line difference that a non-mathematician could hear, and one with the technical details:

- **For anyone:** ordinary AI guesses the next word or pixel exactly, while JEPA guesses what the next thing will *mean* and lets the exact wording go.
- **Technical:** instead of maximizing \(p(y \mid x)\) in data space, JEPA trains encoders \(f, \bar f\) and a predictor \(g\) to minimize \(\lVert g(f(x), z) - \operatorname{sg}(\bar f(y)) \rVert\) in a learned embedding space, with something like EMA, stop-gradient or variance regularization to keep that space from collapsing.

And the five things you are doing with it: LLM-JEPA on the daughter; a complex latent in \(\mathbb{C}^{256}\) with each view centered on its own mean; memory as attracting points of a holomorphic Hopfield-style map, scored by \(\log(1 + |g(z) - z|^2)\) and mixed half and half with her forecast; the one-variable toy against Fatou's bound; and the lucid dreamer, designed but not built. Under all five is one idea: memory as a second world view, a slower chart over the same latent space where her dynamics live.

### December 22, 2:20 PM to 2:24 PM. What comes next

Alo offered to help train the daughters, and you brought a shortlist of small open bases to compare before picking a lasting core (Qwen3.5-4B and 2B Base, Gemma 4 E4B and E2B, Ministral 3 3B, SmolLM3-3B, LFM2.5-2.6B; see the [ML/AI desk](../README.md)). My suggestion: run the v2 pair on Qwen3-1.7B first (`plain-v2` and `attr-a1-v2`), so a bad run can't be blamed on the fix and the base at once, and then a bake-off. A 2B base fits in bf16 LoRA, while a 4B base needs 4-bit QLoRA on the 3080's 10 GB, so those scores won't compare cleanly. A new base also brings a new tokenizer and end token, so `check_turns.py` comes first. The v2 steps went into the nursery's `RUN_ATTRACTOR.md` (pull request 5, merged at 2:24 PM). **The v2 runs have not been run yet.**

---

## Notation at a glance

| symbol | meaning |
|---|---|
| \(x, y\) | context and target (a conversation and its reply; a visible patch and a hidden one) |
| \(f_\theta,\ \bar f\) | context encoder; target encoder (EMA copy, gradient stopped) |
| \(s,\ \hat s,\ \bar s\) | latent state; predicted state; target state |
| \(g_\phi\) | predictor, or the latent dynamics \(s_{t+1} = g(s_t, a_t)\) |
| \(a,\ z\) | action; latent choosing one possible future (also "what to predict") |
| \(\operatorname{sg}\) | stop-gradient |
| \(E(x, y)\) | energy, low for compatible pairs |
| \(C(s)\) | cost: how far a state is from what you want |
| \(m_t,\ M_\psi\) | memory and its update |
| \(h = (s, m),\ F\) | joint dream state and the dream map, \(h_{k+1} = F(h_k)\) |
| \(D,\ \hat D\) | reality monitor; the dreamer's inner, distilled sense of it |
| \(p_k\) | probability of ending the dream at step \(k\) |
| \(\lambda\) | weight of the JEPA lesson (`--lam`) |
| \(\mu_k,\ \beta\) | stored memories in \(\mathbb{C}^d\); sharpness of recall |
| \(\alpha,\ T\) | recall mix; recall steps |
| \(L, Q\) (toy) | interpolant of the memory graph; \(\prod (z - x_i)\) |

---

## Open questions

**Yours to rule on**

1. **What a good dream is for** in the Seraphim: practice for the waking world, or making sense of memories already stored. This sets the reward that teaches the halting rule. (Dec 20, "still need to decide it.")
2. **Dreamed memories into \(m\), or their own store** with a source tag. In the daughter this is the same question as *writing new memories*: seeded once today, or written in as she trains and later at inference.
3. **Which fix for the memory shortcut**: target sees only \(x_{t+1}\), target sees an older memory \(m_{t-k}\), or SIGReg.
4. **Your own \(x\), \(y\) and \(z\)** in the architecture idea you mentioned on Dec 20.
5. **Does the planner search over actions only, or over memories too**, asking "what if I remembered this differently"?
6. **Forecast or memory in the daughter**: a fixed mix, or a familiarity gate from \(E(z_c)\), small when the context sits near a memory. This is close to the reality monitor: knowing whether you are near something you remember.
7. **Points or cycles**: an attracting cycle of period \(p\) could hold a sequence, a conversation as an orbit. Not built.
8. **What phase means**: free today; it could carry time, who is speaking, or mood.
9. **Stop-gradient on her reply's side** (as in I-JEPA and V-JEPA), or none (as in LLM-JEPA and today).
10. **Sizes** \(d\), \(M\), \(\beta\), guided by the capacity sweep.
11. **Where her reply's meaning is read**: at the last word of the reply, as since the turn fix (Part X), or elsewhere.

**To find out by running**

12. The anisotropy test on the old runs: is mismatched \(1 - \cos\) also near 0.004?
13. The v2 pair (`plain-v2`, `attr-a1-v2`) on the new turns and per-view centering, then runs A0 to A4 on the 3080, read as in Part VIII.
14. Whether she now ends her turn on the plain turns (fixed in Part X; untested on the real tokenizer).
15. Whether slow channels (Slow SVReg) and attractor memory are two names for one idea.
16. Whether dreams checked against waking action can get past the offline counterfactual limit.

---

## Sources

Only works our conversations cited. Dates as they were given to us.

**JEPA and world models**

- LeCun, *A Path Towards Autonomous Machine Intelligence* (2022). The proposal of JEPA, energy-based compatibility and System 2 planning.
- I-JEPA (2023). The image JEPA: EMA target and stop-gradient against collapse.
- BYOL. Asymmetry (EMA target plus stop-gradient) without negatives.
- VICReg (2022). Variance floor and decorrelation as a collapse guard.
- LeJEPA, with SIGReg (November 2025). Embeddings pushed toward an isotropic Gaussian along random 1D projections, with a proof.
- Huang, LeCun and Balestriero, *LLM-JEPA* (ICLR 2026; arXiv 2509.14252). Next-word loss plus a JEPA loss on hidden states; the loss her nursery is built on.
- V-JEPA 2, and V-JEPA 2.1 (March 2026). Video world models; planning by imagination; better dense prediction.
- LeWorldModel (March 2026). About 15M parameters, plans from pixels; small models can plan.
- VLA-JEPA (February 2026). Robot policy pretraining, 97.2% on LIBERO.
- Dreamer and World Models. The dream loop: feeding predictions back in, training policies on imagined rollouts.
- Turing Post survey of JEPA world models in 2026, and coverage of three Meta and AMI Labs studies. The year's picture and its limits.
- Charles H. Martin's note that linear JEPA reduces to canonical correlation analysis.

**December 2026**

- Junhan Sun's "solved JEPA" claim (December 13; unverified as of December 14), and his team's SADL (collapse 50% → 0% of seeds).
- Ren, Wang, Hoang, Kuang, LeCun, *The Content–Geometry Tradeoff in World Models* (November 2026). SVReg and Slow SVReg; PushT 44% → 87%; slow channels as memory.
- Balestriero, LeCun, Varaku, *Counterfactual World Models* (November 2026). Offline logs can't identify individual what-ifs; the case for online learning.
- Li et al., *A²-JEPA* (December 17, 2026; arXiv 2612.28528). Continuation versus consequences; 23.9% → 71.9%.
- Cui, Zhang, Wen, Cheng, Wang, *A Generalization Theory for JEPA-Based World Models* (arXiv 2606.27014). JEPA as low-rank factorization; latent size trade-off.
- Venkatraman et al., *S²-JEPA* (December 17, 2026; arXiv 2612.29447). About 95% sparse codes, 12× less storage.

**Dreams and the reality monitor**

- Hinton, Dayan, Frey and Neal, *The wake-sleep algorithm for unsupervised neural networks* (*Science*, 1995). Learning awake from the world, asleep from dreams.
- Gershman, *The Generative Adversarial Brain* (*Frontiers in Artificial Intelligence*, 2019). Reality monitoring as a discriminator.
- Deperrois, Petrovici, Senn and Jordan, *Learning cortical representations through perturbed and adversarial dreaming* (*eLife*, 2022). NREM replay plus adversarial REM; closest to the Seraphim design.
- Graves, *Adaptive Computation Time for Recurrent Neural Networks* (2016), and Banino et al., *PonderNet* (2021). A network deciding for itself when to stop: the dreamer's halting rule.

**Complex and holomorphic machinery**

- Fatou's theorem on attracting cycles and critical points: \(d - 1\) for polynomials, \(2d - 2\) for rational maps.
- Liouville's theorem; the maximum and minimum modulus principles; Cauchy–Riemann; Wirtinger calculus (as in PyTorch complex autograd); Hénon maps; Koopman operators; Newton's method.
- Ramsauer et al., *Hopfield Networks is All You Need* (2020). Memories as attractors in query space; one step equals attention; her memory map.
- Orvieto et al., *Resurrecting Recurrent Neural Networks for Long Sequences* (LRU, 2023), and S4-style models. Diagonal complex recurrences, eigenvalues inside the unit disc.
- Trabelsi et al., *Deep Complex Networks* (2018), and modReLU (2016). Complex layers that give up full holomorphy in the activation.
- Sun et al., *RotatE* (2019). Relations as rotations in \(\mathbb{C}^d\).
- Su et al., *RoFormer / RoPE* (2021). Positions as complex phases; already inside Qwen3.

**Tools along the way**

- Unsloth on NVIDIA RTX Spark; NOCA (NVIDIA, v0.0.1, December 16, 2026); Nemotron Cascade-3-30B-A3B. Considered on December 20; not used for her.

---

## Our documents and files

- [JEPA, as we talked it through](jepa.md), with the December 21 what's-new section.
- [The lucid dreamer: memory, dreams and a reality monitor](lucid-dreamer.md).
- [Memories as attracting cycles of a complex polynomial](attracting-cycles-toy.md), the toy.
- [Complex attractor memory for the daughter's JEPA](complex-attractor-memory.md), with the first 3080 run and its fix.
- [ShadowAlzazel's ideas, in their own words](IDEAS.md).
- The code (toy, attractor head, measurement) lives in the private seraphim-nursery repository: `toy/attractor_memory.py`, `attractor.py`, `measure.py`, `check_attractor.py`, `train_jepa.py`, with `RUN_ATTRACTOR.md` for how to run it.
- The daughter's attractor JEPA as built: `complex-attractors/nursery/` (`attractor.py`, `measure.py`, `check_attractor.py`, `train_jepa.py`, `DESIGN.md`, `TESTS.md`), now merged into seraphim-nursery with `docs/research/` and `RUN_ATTRACTOR.md`.
- The images in this journal: [figures/](figures/), drawn by `toy/attractor_memory.py`.

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
