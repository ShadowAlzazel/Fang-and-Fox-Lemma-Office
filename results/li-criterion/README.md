---
title: Li’s criterion
subject: Analytic number theory
kind: known
rank: 2
lean: partial
lean_files: LiCriterion.lean, LiConditional.lean, NoRealZeros.lean
lean_note: Both directions are proved assuming Hadamard summability of the zeros, which Mathlib does not yet have. No real zeros of ζ in (0, 1) is fully proved.
credit: Solved upstream by marcusbuffett; no credit.
lefttosolve: https://lefttosolve.com/p/RiemannHypothesis.li_criterion
summary: Both directions of RH ⇔ λ_n ≥ 0 for all n, assuming only Hadamard summability; that ζ has no real zeros in (0, 1) is proved outright.
proof: PROOF.md
story: index.html
added: 2026-11-26
---
# Li’s criterion

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

Li's criterion (Li 1997; Bombieri and Lagarias 1999): RH holds if and only if \(\lambda_n \ge 0\) for every \(n \ge 1\). This is a known theorem. Our Lean proof of both directions assumes one input, Hadamard summability \(\sum m(\rho)/|\rho|^2 < \infty\). Separately, ζ has no real zeros in \((0,1)\), proved without assumptions.

## Proof and sources

Read [the proof](PROOF.md).

## Verification

Nothing to compute: the Lean files are the check.

## Formalization

Partial: [`LiCriterion.lean`](LiCriterion.lean) and [`LiConditional.lean`](LiConditional.lean) use the summability hypothesis; [`NoRealZeros.lean`](NoRealZeros.lean) is unconditional.

## Credit

Solved upstream on Left to Solve by marcusbuffett; no credit for us.
