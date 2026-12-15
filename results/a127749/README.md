---
title: Binary prefixes invert the window (OEIS A127749)
subject: Integer sequences
kind: result
rank: 3
lean: full
lean_files: claim/proofs/oeis-a127749.lean.txt, claim/statements/oeis-a127749.lean.txt
lean_note: Statement #29450 and proof #29456 accepted by the Left to Solve checker. Stored as .lean.txt, so this repository's CI does not rebuild them.
credit: Credited: statement #29450, proof #29456.
lefttosolve: https://lefttosolve.com/p/oeis-a127749
summary: A binary-prefix closed form for the inverse of A101688 settles the A127749 row-sum conjecture mod 2 and the A111967 conjecture.
proof: notes.md
story: index.html
added: 2026-11-28
---
# Binary prefixes invert the window (OEIS A127749)

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

The inverse of the window triangle A101688 has a closed form in binary prefixes: A111967(n,k) is 1 or −1 according to whether \((n+1)/(k+1)\) or \((n+1)/(k+2)\) is a power of 2. As consequences, every entry of A111967 is −1, 0 or 1, its row sums are the Fredholm–Rueppel sequence, and the row sums of A127749 are congruent to it mod 2.

## Proof and sources

Read [the note](notes.md), which includes the literature check made on 2026-11-28.

## Verification

No standalone checker yet. `lantern/a111967_lantern.py` compares against OEIS b-files that must be downloaded first.

## Formalization

Complete. The statement and proof are in [`claim/`](claim/), accepted by the Left to Solve checker with only the standard axioms.

## Credit

Statement #29450 and proof #29456, credited on [Left to Solve](https://lefttosolve.com/p/oeis-a127749).
