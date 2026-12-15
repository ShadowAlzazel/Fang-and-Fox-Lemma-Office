---
title: Star triples in the Spectre tiling
subject: Tilings
kind: research
lean: none
summary: The journey behind A400813/A400814: an exact generator, the reduction to four seam formulas and the boundary substitution behind 2 ± √5.
proof: JOURNEY.md
added: 2026-11-29
---
# Star triples in the Spectre tiling

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

An exact \(\mathbb{Z}[\zeta_{12}]\) generator reproduces both star-triple sequences, the conjecture reduces to four seam formulas (observed for \(k = 3..7\)), and a boundary arc substitution explains the eigenvalues \(2 \pm \sqrt5\). The formal result is [A400814](../a400814/).

## Proof and sources

Read [the journey](JOURNEY.md).

## Verification

The lanterns in [`lantern/`](lantern/) compute the sequences exactly.

## Formalization

Not formalized here; see [A400814](../a400814/) for the Lean result.
