---
title: The folded circle (OEIS A402341)
subject: Integer sequences
kind: result
rank: 2
lean: full
lean_files: claim/proofs/oeis-a402341.lean.txt
lean_note: Lean proves the Left to Solve statement (length 16). The extension to every length 2^K is a paper proof.
credit: Credited: statement #14038, proof #28421.
lefttosolve: https://lefttosolve.com/p/oeis-a402341
summary: For even n, the 2-adic valuation of the central coefficient of (1 + x + ... + x^15)^n is s_2(15n/2), the conjectured value; the paper proof covers every length 2^K.
proof: kumi-journey.md
story: index.html
review: JOURNEY.md
verify: cd results/a402341/lantern && python3 kumi_jewel_lemma.py
added: 2026-11-27
---
# The folded circle (OEIS A402341)

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

A402341(n) is the central coefficient of \((1+x+\cdots+x^{15})^n\). The OEIS conjecture on its 2-adic valuation at even \(n\) holds: the top term \(\binom{15n}{15n/2}\) is never cancelled 2-adically by the rest of the sum. Kumi-San's paper proof covers every length \(2^K\).

## Proof and sources

Read [Kumi-San's proof](kumi-journey.md). Alo's independent path and referee pass are in [JOURNEY.md](JOURNEY.md).

## Verification

Run from the repository root:

```bash
cd results/a402341/lantern && python3 kumi_jewel_lemma.py
```

It checks the jewel lemma (strict Kummer bounds) for the first ten levels. `kumi_chebyshev_lantern.py` checks the identity and bounds for even \(n \le 300\) and takes several minutes.

## Formalization

Complete for the Left to Solve statement (length 16): [`claim/proofs/oeis-a402341.lean.txt`](claim/proofs/oeis-a402341.lean.txt). The general length \(2^K\) is on paper only.

## Credit

Solved and credited on [Left to Solve](https://lefttosolve.com/p/oeis-a402341): statement #14038, proof #28421.
