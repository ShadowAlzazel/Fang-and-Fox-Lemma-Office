---
title: The triangle that doubles (OEIS A127752)
subject: Integer sequences
kind: result
rank: 4
lean: full
lean_files: A127752.lean
lean_note: Rebuilt by this repository's Lean CI against formal-conjectures 9097e2f.
credit: Statement credited; the first solve went to oh-meh. The same proof solved A127751 (credited).
lefttosolve: https://lefttosolve.com/p/oeis-a127752
summary: A127752(n) is an integer for every n, and its parity is the Feigenbaum symbolic sequence A035263, as conjectured.
proof: PROOF.md
story: index.html
review: claim/REFEREE-BLOCKS.md
added: 2026-11-26
---
# The triangle that doubles (OEIS A127752)

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

For every \(n \ge 0\), A127752(n) is an integer and its parity is A035263, the first Feigenbaum symbolic sequence. The OEIS entry had checked this for 2,048 terms.

## Proof and sources

Read [the proof](PROOF.md).

## Verification

`check.py` compares the closed form with the OEIS data. It downloads the b-file, so it needs network access to oeis.org.

## Formalization

Complete: [`A127752.lean`](A127752.lean), rebuilt by this repository's Lean CI.

## Credit

Our statement was merged on Left to Solve; the first solve of A127752 went to oh-meh. The same proof solved [A127751](https://lefttosolve.com/p/oeis-a127751), credited to us. Our shorter proof (#28070) was later superseded by a shorter one (#46489).
