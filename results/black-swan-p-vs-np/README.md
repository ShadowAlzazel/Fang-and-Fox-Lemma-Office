---
title: Black Swan: P vs NP through SAT landscapes
subject: Satisfiability
kind: research
rank: 1
lean: none
summary: Twelve experiments asking whether a 3SAT landscape can be reshaped so its solutions stay put while they become easier to find. Every method so far scales exponentially on unplanted threshold formulas. P vs NP stays open; nothing claimed.
blackswan: https://github.com/ShadowAlzazel/black-swan-jeweled-math
added: 2026-12-16
---
# Black Swan: P vs NP through SAT landscapes

[Collection](../../README.md) · [Catalogue](../../CONTENTS.md) · [Verification](../../docs/verification.md) · [Lean status](../../docs/lean-status.md)

## Result

**Open campaign. Nothing here is a claim about P vs NP.** Black Swan Jeweled Math asks one visual question: can we reshape the energy landscape of a 3SAT formula so that its satisfying assignments stay fixed while the paths to them become easier to find? Over twelve experiments the answer has been the same each time. Structure helps only when the formula itself has it (geometry, a planted hint, a parity island, a small boundary). Every method measured on unplanted random 3SAT at the threshold (α ≈ 4.26) still grows exponentially in n.

The campaign keeps a standing **P = NP tripwire**: anything that looks polynomial on unplanted threshold formulas is reported at once and called "possible P = NP evidence" until it passes five checks (controls, the XOR-SAT look-alike, scaling on unplanted formulas, independent certificates, literature). It has never fired. Each earlier "black swan" turned out to be a known effect.

Read the whole journey, with a lab picture for every step: [shadowalzazel.github.io/black-swan-jeweled-math](https://shadowalzazel.github.io/black-swan-jeweled-math/).

## The experiments

Tags follow Black Swan: **proven**, **observed**, **open**.

| # | Experiment | What it established |
| --- | --- | --- |
| 01 | [Initial jewel](https://github.com/ShadowAlzazel/black-swan-jeweled-math/tree/main/experiments/01_initial_jewel) | Golden and zeta-zero clause weights do not beat their own shuffled controls; WalkSAT dominates (**observed**). |
| 02 | [Tiling jewels](https://github.com/ShadowAlzazel/black-swan-jeweled-math/tree/main/experiments/02_tiling_jewels) | Positive boosts never move the solutions (**proven**); adaptive weights escape traps that fixed weights cannot (**observed**). |
| 03 | [Golden sweep](https://github.com/ShadowAlzazel/black-swan-jeweled-math/tree/main/experiments/03_golden_sweep) | 58,176 searches show no constant or tiling advantage (**observed**). Any fixed clause-position weights can be trapped by seven clauses (**proven**). |
| 04 | [Complex Spectre](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/04_complex_spectre/README.md) | A plane slice sees only polynomially many assignments, so covering all 2^n needs exponentially large frequencies (**proven**). The solver's geometry adds nothing measurable (**observed**). |
| 05 | [Counting jewels](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/05_counting_jewels/README.md) | Exact counting by contraction costs about 2^width, and width ≈ 0.69 n at the threshold (**observed**). Every landscape method fails the XOR look-alike (**observed**). |
| 06 | [Black swan hybrid](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/06_black_swan_hybrid/README.md) | Exact XOR recognition inside CNF removes nearly all DPLL work on parity formulas; every constant and tiling schedule matches a random order (**observed**). |
| 07 | [Fourier levels](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/07_fourier_levels/README.md) | The look-alike's dip lies wholly on Fourier level 3, where no positive reweighting can move it (**proven**). The golden ratio is the weighting that hides a planted solution from level 1 (**proven**). |
| 08 | [Harmonic arclength](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/08_harmonic_arclength/README.md) | A short or folded path can stand for exponentially many flips, so arclength in a picture is not work (**proven**). |
| 09 | [Spectral crystals](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/09_spectral_crystals/README.md) | Equal roughness is not equal structure (**proven** identities); the XOR look-alike is the roughest 3-CNF landscape possible (**proven**). |
| 10 | [Boundaries and shadows](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/10_boundaries_shadows/README.md) | Counting with an exact boundary table is correct for any order (**proven**) and costs about 2^frontier (**observed**); summaries that forget labels cannot support gluing (**proven**). |
| 11 | [3SAT boundaries](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/11_3sat_boundaries/README.md) | A straight grid cut of height h must keep exactly F(h + 2) types (**proven**). Every polynomial bound is for a named class (binary residual, small backdoor, planar, low parity rank); on unplanted threshold formulas the methods grow exponentially (**observed**). |
| 12 | [Winding and repair](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/experiments/12_topological_repair/README.md) | Torus face checks can all pass while the winding fails (**proven** for the fixture). Parity repair costs 2^d for live dimension d (**proven**); on threshold formulas d ≈ 1.1 n and the genus ≈ n (**observed**). Audit stage incomplete. |

## Where it lives in the Office

The four Experiment 11 packages were reviewed here first and are catalogued as partial results with exact scopes:

- [How much must a 3SAT tile remember?](../3sat-boundary-tilings/README.md)
- [Refactor the jewel, then transport its loop constraints](../3sat-boundary-branching/README.md)
- [Which part of a 3SAT boundary survives a spectral projection?](../3sat-affine-boundary/README.md)
- [Planar tilings, signed costs and holomorphic dynamics](../3sat-planar-holomorphic/README.md)

## What stays open

P vs NP itself, and everything the [Black Swan roadmap](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/ROADMAP.md) lists next: a certified hard suite with a one-command tripwire harness, Lee–Yang zeros of the energy polynomial as n grows, a derandomization ladder, frozen variables, and continuous-time SAT dynamics. Any new method is published here only as a precise theorem about a named class, never as progress on P vs NP.

## Proof and sources

The [Black Swan repository](https://github.com/ShadowAlzazel/black-swan-jeweled-math) keeps every experiment's code, data, audits and provenance. Its [tripwire rules](https://github.com/ShadowAlzazel/black-swan-jeweled-math/blob/main/CLAUDE.md) say what counts as evidence.

## Verification

Each experiment has its own replay; the [Black Swan README](https://github.com/ShadowAlzazel/black-swan-jeweled-math#reproduce-the-experiments) lists the commands. `experiments/11_3sat_boundaries/integration_checks.py` and `experiments/12_topological_repair/integration_checks.py` run the tripwire controls on unplanted threshold formulas.

## Formalization

Not formalized. Nothing here is a candidate for Lean until it is a precise theorem about a named class.
