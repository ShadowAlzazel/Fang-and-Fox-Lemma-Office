---
title: Fredholm–Rueppel parity of A127750
subject: Integer sequences
kind: result
rank: 5
lean: full
lean_files: claim/proofs/oeis-a127750.lean.txt, claim/statements/oeis-a127750.lean.txt
lean_note: Accepted by the upstream checker locally (formal-conjectures 9097e2f). Stored as .lean.txt, so this repository's CI does not rebuild it.
credit: Statement credited; the first solve went to oh-meh.
lefttosolve: https://lefttosolve.com/p/oeis-a127750
summary: A127750(n) is odd exactly when n = 2^j − 1, so its parity is the Fredholm–Rueppel sequence A036987.
proof: claim/PROOF.md
added: 2026-11-27
---
# Fredholm–Rueppel parity of A127750

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

The row sums of the inverse of the triangle \(1/(2n+1)\) on the window \(k \le n \le 2k\) satisfy the doubling recursion \(a(0)=1\), \(a(2m+1)=a(m)+2\), \(a(2m+2)=2\). Hence \(a(n)\) is odd exactly when \(n = 2^j-1\).

## Proof and sources

Read [the proof sketch](claim/PROOF.md).

## Verification

No standalone checker. The checker logs in [`claim/checker-logs/`](claim/checker-logs/) record the upstream lint and check runs.

## Formalization

Complete: [`claim/proofs/oeis-a127750.lean.txt`](claim/proofs/oeis-a127750.lean.txt), accepted by the upstream checker with only the standard axioms.

## Credit

Our statement was merged on Left to Solve. The first solve went to oh-meh.
