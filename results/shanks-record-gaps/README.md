---
title: Infinitely many record prime gaps (Shanks)
subject: Prime gaps
kind: known
rank: 1
lean: full
lean_files: Proof.lean
lean_note: Rebuilt by this repository's Lean CI.
credit: Already solved upstream; no credit.
lefttosolve: https://lefttosolve.com/p/MaximalPrimeGap.infinite_maximalPrimeGapIndex
summary: Prime gaps are unbounded, so record gaps recur infinitely often. A known result, formalized as a pipeline warmup.
proof: PROOF.md
story: index.html
added: 2026-11-26
---
# Infinitely many record prime gaps (Shanks)

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

There are infinitely many record indices: \(n\) with \(g_m < g_n\) for every \(m < n\), where \(g_n = p_{n+1}-p_n\). This is a known result; we formalized it to test the pipeline.

## Proof and sources

Read [the proof](PROOF.md). A longer write-up is in [`story.tex`](story.tex).

## Verification

Nothing to compute: the Lean file is the check.

## Formalization

Complete: [`Proof.lean`](Proof.lean), main theorem `ShanksWarmup.infinite_maximalPrimeGapIndex`.

## Credit

Already solved on Left to Solve by someone else; no credit.
