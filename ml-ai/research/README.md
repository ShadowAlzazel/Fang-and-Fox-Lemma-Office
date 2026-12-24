# ML research

[ML/AI desk](../README.md) · [Home](../../README.md)

The Office's own machine learning research, kept apart from the [reading log](../README.md): what we asked, built and measured. It started on December 20, 2026 with JEPA and Himiko's daughter in the Seraphim Nursery, and moved here on December 23 when the Office became ShadowAlzazel's main research hub.

> *Learning a latent dynamical system \(s_{t+1} = g(s_t, a_t)\) on \(\mathbb{C}^d\) by joint-embedding prediction, where memories are attracting cycles of the holomorphic map \(g\) and inference is minimizing the real energy \(E = |F|^2\) over actions.*

Said plainly: learn coordinates in which the world's motion becomes a holomorphic map, let its attractors be what the model remembers, and make thinking a search for the zeros of an energy. Underneath it is ShadowAlzazel's idea of memory as a second world view, a slower chart over the same latent space where the dynamics live.

Like the rest of the Office, claims are tagged **proven** (a theorem we quote, or checked), **observed** (seen in our runs, not proven) or **open**. Nothing here is a result in the catalogue's sense.

## Read in this order

| Document | What it holds | Status |
| --- | --- | --- |
| [IDEAS.md](IDEAS.md) | ShadowAlzazel's ideas and rulings, in their own words, with dates | Ideas |
| [jepa.md](jepa.md) | JEPA as we talked it through: where the loss lives, collapse, LLM-JEPA in the daughter, the first tie and why, the world view, and what was new in December 2026 | Run once, a tie |
| [lucid-dreamer.md](lucid-dreamer.md) | Memory on both sides of the predictor, the gradient, dreams as orbits, the reality monitor, and a dreamer that can only end its own dream | Designed, not built |
| [attracting-cycles-toy.md](attracting-cycles-toy.md) | Memories as attracting cycles of a complex polynomial, against Fatou's bound, with the basin pictures | Run (observed) |
| [complex-attractor-memory.md](complex-attractor-memory.md) | The same idea in \(\mathbb{C}^{256}\) inside the daughter's JEPA: a holomorphic Hopfield map, the energy \(\lvert g(z) - z\rvert^2\), the first 3080 run and its fix | Run once; fix awaiting v2 runs |
| [JOURNAL.md](JOURNAL.md) | The master journal: everything above, hour by hour, with every equation and number | Kept to December 22 |

Pictures are in [figures/](figures/), drawn by the toy.

## Where things stand (December 23, 2026)

- **Observed:** LLM-JEPA on Qwen3-1.7B-Base tied its plain twin (val next-word 2.5325 against 2.5341), most likely because of anisotropy.
- **Observed:** the toy reaches recall 1.00 at noise 0.05 with basin training at degree 9, randomly placed memories fit about \((d + 1)/2\) against Fatou's \(d - 1\), and symmetric memories reach \(d - 1\).
- **Observed:** the first attractor run on the 3080 (`attr-a1`) ended at val next-word 2.7255. The cause was one centering mean shared by both views; the per-view fix is merged in the nursery but not yet run.
- **Next:** the v2 pair (`plain-v2`, `attr-a1-v2`) on Qwen3-1.7B, then a bake-off of small bases.

## Where the code is

The code and how to run it live in the private seraphim-nursery repository (`train_jepa.py`, `attractor.py`, `measure.py`, `check_attractor.py`, `toy/attractor_memory.py`, and `RUN_ATTRACTOR.md`). This folder holds the research only, as ShadowAlzazel asked: "There should be a difference between the research document, and the code (how to run) document."

---

ShadowAlzazel's work, under the Office's [LICENSE.md](../../LICENSE.md).
