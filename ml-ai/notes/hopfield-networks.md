# Hopfield Networks is All You Need (Ramsauer et al., 2020)

[ML/AI desk](../README.md) · [Notes index](README.md)

- **Kind:** Paper
- **Status:** Continued
- **Sources:** Ramsauer et al., *Hopfield Networks is All You Need* (2020)
- **Date:** 2026-12-21
- **From:** Claude, suggested when ShadowAlzazel asked whether memories could be attracting cycles in the same space as embeddings

## What it is

The modern, continuous Hopfield network. Stored patterns μ_k are attractors of a softmax update in query space:

```
ξ ↦ Σ_k μ_k · softmax_k(β ⟨ξ, μ_k⟩)
```

With well-separated patterns and large β, one update step lands next to the stored pattern, and that step is the same computation as attention. Storage capacity grows exponentially with dimension.

## What we found

Made complex, it gives exactly the map ShadowAlzazel asked for: a holomorphic memory map whose attracting fixed points are memories.

```
g(z) = Σ_k μ_k e^{β⟨z,μ_k⟩} / Σ_k e^{β⟨z,μ_k⟩},     ⟨z,μ⟩ = Σ_j z_j conj(μ_j)
```

⟨z, μ⟩ is linear in z because the conjugate falls on the stored μ, exp is entire, and a ratio of holomorphic functions is meromorphic. So g is holomorphic away from its poles, where the denominator vanishes.

## What checked out, and what did not

- **Proven (as a construction):** g is meromorphic. Liouville rules out a bounded entire map, so poles are expected; they sit on the boundaries between basins.
- **Observed (CPU check):** the Cauchy–Riemann gap was 0.001 at step 0.001, the finite-difference error. The multiplier at stored memories was about 1e−4, so they are superattracting.
- **Observed (capacity in \(\mathbb{C}^{256}\), β = 16, untrained random memories):** at noise 1 (cosine 0.71 to home) every size up to 8192 recalled; at noise 2 (cosine 0.45), 100% of 64, 99.8% of 512, 27% of 2048 and 0% of 8192. This is the high-dimensional stand-in for Fatou's bound.
- **Observed (3080):** near poles the energy |g(z) − z|² spiked (to 60 on fake states), so the loss now uses log(1 + E).

## How we continued it

It is the memory map of the daughter's JEPA, with 512 memories seeded from her replies: [complex-attractor-memory.md](../research/complex-attractor-memory.md).

## Open questions

- Can attracting cycles of period p, not just fixed points, hold a sequence, such as a conversation as an orbit?
- What should the phase of a memory carry: time, speaker, or mood?
