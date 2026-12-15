---
title: Fuglede’s conjecture in ℤ₁₈₀
subject: Harmonic analysis
kind: partial
rank: 2
lean: none
lean_note: Computer-assisted census; no Lean. Independent re-run and literature check pending.
lefttosolve: https://lefttosolve.com/p/Fuglede.FugledeConjecture.variants.dim_1
summary: Every spectral set of the cyclic group ℤ₁₈₀ tiles (computer-assisted shadow census, 45,580 pairs, none realized). Dimension 1 itself stays open.
proof: JOURNEY.md
verify: cd results/fuglede-dim1/lantern && python3 validate.py
review: pending independent re-run
added: 2026-11-28
---
# Fuglede’s conjecture in ℤ₁₈₀

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

Spectral ⇒ tile holds in \(\mathbb{Z}_{180}\), the smallest cyclic order where it appeared to be open. All 45,580 (shadow, size) pairs were decided and none is realized. Five hard pairs fall to a new twisted-coset lemma. This is computer-assisted, unrefereed and not yet independently re-run; Fuglede's conjecture in dimension 1 remains open.

## Proof and sources

The journey, the literature map and every check are in [JOURNEY.md](JOURNEY.md), section 6. The methods are drawn on [Seams and shadows](../methods/).

## Verification

Run from the repository root:

```bash
cd results/fuglede-dim1/lantern && python3 validate.py
```

It validates the shadow toolkit by brute force on every subset of \(\mathbb{Z}_N\) for small \(N\). The full census data is in [`lantern/z180/run/`](lantern/z180/run/).

## Formalization

Not formalized.
