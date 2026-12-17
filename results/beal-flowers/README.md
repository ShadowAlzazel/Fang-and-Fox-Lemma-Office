---
title: Beal flower journey
subject: Arithmetic dynamics
kind: research
lean: none
summary: Stages 00–08: Belyi–Newton dynamics, height controls, an elliptic family that keeps prime orders, and its Lattès entry census. Stage 08 audits OpenAI's December 2026 Lean proof of Beal and writes it as a paper proof; the proof is theirs, not the Office's.
lean_note: OpenAI's Lean proof (openai/math, 2026-12-14) is audited in Stage 08, not rebuilt here.
proof: PROOF.md
story: index.html
review: OFFICE_REVIEW.md
added: 2026-11-29
---
# Fang & Fox Lemma Office — Beal Flower Journey

**Complete new Beal collection, Stages 00–03 · 2026-11-29**

This is the collected Beal work for [Fang & Fox Lemma Office](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office). It preserves the original ideas, both interactive explorers, every supplied program, the later corrections, exact certificates, result data, formulas, and figures. Its mathematical lineage comes from Fleurdelys and Black Swan; its destination is the Office.

**Status:** exploratory arithmetic dynamics, with written lemmas and exact Python certificates. No Lean receipt is included, and this collection is not a proof of Beal. On December 14, 2026 OpenAI released a Lean proof of Beal, reported as kernel-checked, and [Stage 08](08_resolution_audit/README.md) audits it. Numerical observations, exact calculations, established results, and proposed bridges are distinguished in the catalogs.

## Start here

| Read or run | What it contains |
|---|---|
| [The picture and proof story](PROOF.md) | The certified four-cycle, critical-seed capture, complex conjugacy, and the same-orbit p-adic control |
| [Complete idea atlas](docs/IDEA_ATLAS.md) | The original 15-point blueprint and every developed or proposed route, including corrections and remaining gaps |
| [Formula catalog](docs/FORMULA_CATALOG.md) | Mathematical functions, transformations, discriminants, local models, heights, and their assumptions |
| [Function index](docs/FUNCTION_INDEX.md) | Named Python and JavaScript declarations, file locations, and line numbers; source bodies are included in full |
| [Journey notes](notes.md) | What worked, what was interesting, what failed, and what remains open |
| [Offline visual contents](index.html) | Both original explorers and the three Stage 03 figures |
| [Stage 03 report](03_arithmetic_audit/README.md) | The complete audited experiment and reproduction instructions |
| [Office integration](docs/INTEGRATION.md) | How to add this folder, with optional tracker snippets and a Lean handoff map |
| [Source filename crosswalk](docs/SOURCE_MAP.md) | The original companion names and the actual files supplied |

## Later stages

| Stage | What it adds |
|---|---|
| [04 Arithmetic lift](04_arithmetic_lift/README.md) | Prime orders on the three rays of a reduced parameter |
| [05 Transport and pullback](05_transport_pullback/README.md) | Arithmetic transport through covers and an exact two-cube descent |
| [06 Prime orders](06_prime_orders/README.md) | An elliptic doubling family in which primes of order three persist |
| [07 Lattès entry](07_lattes_transport/README.md) | Which primes enter that family, through 10⁶ |
| [08 Resolution audit](08_resolution_audit/README.md) | OpenAI's Lean proof of Beal, audited, and a [paper proof](08_resolution_audit/PROOF.md) that follows it |

## What is included

- All **seven original Beal files**: three journey documents, two Python programs, and two standalone HTML explorers.
- All **22 files from the final Stage 03 addition**, preserved byte-for-byte: audits, height code, exact cycle and capture certificate, ordinary-resultant ledger, input records, JSON results, and three figures.
- New collection guides, a complete idea and formula catalog, a code function index, an Office proof story and formalization handoff, an offline landing page, and one command to verify and rerun the audited calculations.

The original Stage 03 report and its nested manifest describe the earlier **Stage 03-only** delivery. This **complete collection includes the originals too**. The collection-level [manifest](COLLECTION_MANIFEST.json) describes this archive and takes precedence for archive membership; the nested Stage 03 files remain historical provenance.

Originals are preserved so no idea disappears. Some original `[PROVEN]` labels, companion filenames, and explorer status messages were subsequently corrected. Read the Stage 03 audits before treating those historical labels as conclusions. The original HTML includes finite-iteration classifiers that can overstate attracting cycles or chaos.

## Main findings to carry forward

1. The beta/Belyi coefficient identities, Newton derivative, distinguished critical seed, polynomial discriminant, real monotonicity, and outer-sphere argument supply a coherent laboratory.
2. At `(x,y,t)=(2,3,-37/20)`, exact rational intervals certify an attracting non-root cycle of least period four. The distinguished seed enters its basin after **28 steps**, with multiplier magnitude **less than 0.091199880374**.
3. A genuine Möbius state conjugacy carries that cycle to the unit circle while preserving its multiplier. Replacing the parameter is a different operation and needs a new arithmetic bridge.
4. The same rational critical orbit remains on a `5`-adic sphere. Complex attraction and that local trapping coexist; neither fact alone creates a contradiction.
5. Nine height controls include eight exact positive-height checks and one fixed-seed zero-height control. Positivity on the original rational interval is generic, so a Beal-specific quantitative inequality is still needed.
6. The alleged p-adic smooth/fractal obstruction needs revision; field irreducibility cannot be assumed; near misses need their equality defect; and the product formula must account for every embedding.
7. The golden-ratio unit `phi^-2` and its conjugate `phi^2` provide a precise control on the proposed multiplier contradiction. Weighted scaling shows that the normalized flower alone is not a bijection from integer sextuples.

No RH or GRH assumption is used in these certificates. The proposed zeta/L-function flower discriminators and global Beal obstruction remain research targets. No claim of first discovery is made for the established Belyi family or for the general arithmetic-dynamics approach.

## Run the collection

Python 3.11+ is enough for the exact checks. From the Office repository root:

```bash
python3 results/beal-flowers/run_collection.py --verify-only
python3 results/beal-flowers/run_collection.py
```

The runner checks the collection hashes, then runs the audited programs in a temporary copy. It leaves the archived results unchanged. `mpmath`, when installed, adds the optional 100-digit numerical check; the exact cycle certificate itself has no external dependency.

Optional commands:

```bash
python3 results/beal-flowers/run_collection.py --include-originals
python3 -m pip install -r results/beal-flowers/03_arithmetic_audit/requirements-visuals.txt
python3 results/beal-flowers/run_collection.py --plots --keep-results beal-reproduced
```

`--include-originals` runs the two historical source programs as well. Passing their finite assertions does not validate every theorem or label in their documents. `--keep-results` requires a new destination directory.

## Add to the Office

Extract the ZIP **at the Fang and Fox repository root**. Every payload path is under `results/beal-flowers/`; the archive contains no replacement root README, status tracker, site index, or earlier result folder. Then review and commit that new folder. See [INTEGRATION.md](docs/INTEGRATION.md) for commands.

This collection does not include unrelated Black Swan experiments, prior ZIP containers, cache files, or worldbuilding attachments. Nothing has been pushed or published by creating this archive.
