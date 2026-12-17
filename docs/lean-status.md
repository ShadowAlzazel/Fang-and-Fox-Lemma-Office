# Lean status

[Home](../README.md) · [Catalogue](../CONTENTS.md) · [Verification](verification.md) · [Lean status](lean-status.md)

What Lean checks for each result. **Formalized stated result** means the exact statement on the page (for Left to Solve problems, the pinned upstream statement) is proved with no `sorry`, `admit` or `native_decide`, using only `propext`, `Classical.choice` and `Quot.sound`.

Files ending in `.lean` are rebuilt by this repository's [Lean workflow](../.github/workflows/lean.yml) against formal-conjectures 9097e2f (Lean and Mathlib v4.33.1). Left to Solve claim files end in `.lean.txt`, so our CI skips them; they were accepted by the upstream checker. See [CLAIMING.md](../CLAIMING.md).

<!-- catalogue:lean:start -->
## Minor Spectre star triples (OEIS A400814)

✅ **Lean: formalized stated result.** Statement #88888 and proof #88917 accepted by the Left to Solve checker. Stored as .lean.txt, so this repository's CI does not rebuild them.

Files: [`claim/proofs/oeis-a400814.lean.txt`](../results/a400814/claim/proofs/oeis-a400814.lean.txt), [`claim/statements/oeis-a400814.lean.txt`](../results/a400814/claim/statements/oeis-a400814.lean.txt)

## The folded circle (OEIS A402341)

✅ **Lean: formalized stated result.** Lean proves the Left to Solve statement (length 16). The extension to every length 2^K is a paper proof.

Files: [`claim/proofs/oeis-a402341.lean.txt`](../results/a402341/claim/proofs/oeis-a402341.lean.txt)

## Binary prefixes invert the window (OEIS A127749)

✅ **Lean: formalized stated result.** Statement #29450 and proof #29456 accepted by the Left to Solve checker. Stored as .lean.txt, so this repository's CI does not rebuild them.

Files: [`claim/proofs/oeis-a127749.lean.txt`](../results/a127749/claim/proofs/oeis-a127749.lean.txt), [`claim/statements/oeis-a127749.lean.txt`](../results/a127749/claim/statements/oeis-a127749.lean.txt)

## The triangle that doubles (OEIS A127752)

✅ **Lean: formalized stated result.** Rebuilt by this repository's Lean CI against formal-conjectures 9097e2f.

Files: [`A127752.lean`](../results/a127752/A127752.lean)

## Fredholm–Rueppel parity of A127750

✅ **Lean: formalized stated result.** Accepted by the upstream checker locally (formal-conjectures 9097e2f). Stored as .lean.txt, so this repository's CI does not rebuild it.

Files: [`claim/proofs/oeis-a127750.lean.txt`](../results/a127750/claim/proofs/oeis-a127750.lean.txt), [`claim/statements/oeis-a127750.lean.txt`](../results/a127750/claim/statements/oeis-a127750.lean.txt)

## Infinitely many record prime gaps (Shanks)

✅ **Lean: formalized stated result.** Rebuilt by this repository's Lean CI.

Files: [`Proof.lean`](../results/shanks-record-gaps/Proof.lean)

## Li’s criterion

🟡 **Lean: partial formalization.** Both directions are proved assuming Hadamard summability of the zeros, which Mathlib does not yet have. No real zeros of ζ in (0, 1) is fully proved.

Files: [`LiCriterion.lean`](../results/li-criterion/LiCriterion.lean), [`LiConditional.lean`](../results/li-criterion/LiConditional.lean), [`NoRealZeros.lean`](../results/li-criterion/NoRealZeros.lean)

## Fuglede’s conjecture in ℤ₁₈₀

⬜ **Lean: not formalized.** Computer-assisted census; no Lean. Independent re-run and literature check pending.

## How much must a 3SAT tile remember?

⬜ **Lean: not formalized.**

## Refactor the jewel, then transport its loop constraints

⬜ **Lean: not formalized.**

## Which part of a 3SAT boundary survives a spectral projection?

⬜ **Lean: not formalized.**

## Planar tilings, signed costs and holomorphic dynamics

⬜ **Lean: not formalized.**

## Recover a graph after the check coordinates have been scrambled

⬜ **Lean: not formalized.**
<!-- catalogue:lean:end -->
