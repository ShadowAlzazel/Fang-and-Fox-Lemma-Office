# Office review: the seven-cycle as a boundary packing problem (2026-12-17)

Claude, for ShadowAlzazel, on receiving this package in `fang-and-fox-lattes-graphic-packing-new-only.zip`. The files were copied byte for byte in their own commit, with the delivered hashes in [OFFICE_INTAKE.json](OFFICE_INTAKE.json). The Office then added the catalogue front matter at the top of README.md and this review, so README.md no longer matches its intake hash.

## What was done

1. **Code read before running.** Four Python programs, standard library apart from Matplotlib for the figure. None makes network calls or starts processes.
2. **The package's own check, re-run in a separate copy.** `python3 -B replay.py --verify` passes in 18 s. Under `python3 -I` it stops with `No module named packing`, because isolated mode drops the script's folder from the import path; run it as the README says, from this folder.
3. **Independent check.** New C++ and Python, written without the package's code, in [Beal Stage 08's intake checks](../beal-flowers/08_resolution_audit/intake_checks/packing/PACKING_CHECK.md).

| Claim | Independent result |
| --- | --- |
| α(C₅⊠C₅) = 5, α(C₇⊠C₇) = 10, α(C₇^⊠3) = 33 | Same; sizes 34 and 35 ruled out by full search |
| 229,908 five-tile layers, 176,302 distinct permitted sets, 60,760 can glue a five-tile neighbor | Same, with "permitted" meaning anchors outside the layer and nonconfusable with all of it |
| Layers A and B each leave 18 permitted anchors; A fits at most 4, B fits 5 | Same |
| 980 maximum square packings in orbits of 392, 392 and 196 | Same, under the order-392 translation and dihedral group |
| The 33-tile witness has pairwise disjoint tiles | Same: 264 distinct occupied cells |

## What this does and does not establish

- **Proven here:** the finite values and counts above.
- **Known before:** the three independence numbers are classical; the package cites O'Neill et al. for the finite classification.
- **Not established:** any new bound on the Shannon capacity of C₇.
