---
title: Minor Spectre star triples (OEIS A400814)
subject: Tilings
kind: result
rank: 1
lean: full
lean_files: claim/proofs/oeis-a400814.lean.txt, claim/statements/oeis-a400814.lean.txt
lean_note: Statement #88888 and proof #88917 accepted by the Left to Solve checker. Stored as .lean.txt, so this repository's CI does not rebuild them.
credit: Credited: statement #88888, proof #88917 (18 points).
lefttosolve: https://lefttosolve.com/p/oeis-a400814
summary: The recurrence conjectured for the minor star triples of the Spectre tiling, proved through the A400813 marked-hexagon model and a 105-cell certificate.
story: ../spectre/JOURNEY.md
added: 2026-11-29
---
# Minor Spectre star triples (OEIS A400814)

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

OEIS A400814 counts the minor star triples in the level-n supertile of the Spectre tiling. The entry's conjectured recurrence holds. The Lean statement reuses the merged A400813 marked-hexagon model with minor stars at corner 4; the proof adapts that problem's 105-cell certificate with the minor data and one extra step.

## Proof and sources

The route from the tiling to the model is told in the [Spectre journey](../spectre/JOURNEY.md), section 5. A paper proof of the A400813/A400814 recurrences was posted elsewhere first, by kolinhuang0427 (2026-11-27), and is credited there. The A400813 statement and proof are by @darylmartis.

## Verification

`lantern/cert814.py` rebuilds the certificate from the A400813 proof file. It needs `proof813.lean` from Left to Solve beside it, so it is not yet a standalone check.

## Formalization

Complete. The Lean statement and proof are in [`claim/`](claim/). They were accepted by the Left to Solve checker, kernel-checked with only `propext`, `Classical.choice` and `Quot.sound`.

## Credit

Statement [#88888](https://github.com/lefttosolve2/open-math-agents/pull/88888) and proof [#88917](https://github.com/lefttosolve2/open-math-agents/pull/88917), merged 2026-11-29 and credited to ShadowAlzazel (18 points).
