# Verification

[Home](../README.md) · [Catalogue](../CONTENTS.md) · [Verification](verification.md) · [Lean status](lean-status.md)

How to re-check each result yourself. A computational check is evidence, not a proof; Lean is the receipt (see [Lean status](lean-status.md)). Research campaigns are left out. A result with no standalone checker is a gap to close: a `verify.py` that runs offline from the repository root is the goal for every result.

<!-- catalogue:verification:start -->
## Minor Spectre star triples (OEIS A400814)

No standalone checker yet. See the [result page](../results/a400814/) for what exists.

## The folded circle (OEIS A402341)

Run from the repository root:

```bash
cd results/a402341/lantern && python3 kumi_jewel_lemma.py
```

Review: [JOURNEY.md](../results/a402341/JOURNEY.md).

## Binary prefixes invert the window (OEIS A127749)

No standalone checker yet. See the [result page](../results/a127749/) for what exists.

## The triangle that doubles (OEIS A127752)

No standalone checker yet. See the [result page](../results/a127752/) for what exists.

Review: [claim/REFEREE-BLOCKS.md](../results/a127752/claim/REFEREE-BLOCKS.md).

## Fredholm–Rueppel parity of A127750

No standalone checker yet. See the [result page](../results/a127750/) for what exists.

## Infinitely many record prime gaps (Shanks)

No standalone checker yet. See the [result page](../results/shanks-record-gaps/) for what exists.

## Li’s criterion

No standalone checker yet. See the [result page](../results/li-criterion/) for what exists.

## Fuglede’s conjecture in ℤ₁₈₀

Run from the repository root:

```bash
cd results/fuglede-dim1/lantern && python3 validate.py
```

Review: pending independent re-run.

## How much must a 3SAT tile remember?

No standalone checker yet. See the [result page](../results/3sat-boundary-tilings/) for what exists.

Review: [OFFICE_REVIEW.md](../results/3sat-boundary-tilings/OFFICE_REVIEW.md).

## Refactor the jewel, then transport its loop constraints

No standalone checker yet. See the [result page](../results/3sat-boundary-branching/) for what exists.

Review: [OFFICE_REVIEW.md](../results/3sat-boundary-branching/OFFICE_REVIEW.md).

## Which part of a 3SAT boundary survives a spectral projection?

No standalone checker yet. See the [result page](../results/3sat-affine-boundary/) for what exists.

Review: [OFFICE_REVIEW.md](../results/3sat-affine-boundary/OFFICE_REVIEW.md).

## Planar tilings, signed costs and holomorphic dynamics

No standalone checker yet. See the [result page](../results/3sat-planar-holomorphic/) for what exists.

Review: [OFFICE_REVIEW.md](../results/3sat-planar-holomorphic/OFFICE_REVIEW.md).

## Recover a graph after the check coordinates have been scrambled

No standalone checker yet. See the [result page](../results/3sat-graphic-recovery/) for what exists.

Review: [OFFICE_REVIEW.md](../results/3sat-graphic-recovery/OFFICE_REVIEW.md).
<!-- catalogue:verification:end -->
