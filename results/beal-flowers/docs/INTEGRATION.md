# Add the Beal collection to Fang & Fox Lemma Office

The destination is [ShadowAlzazel/Fang-and-Fox-Lemma-Office](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office). Its current `results/<slug>/` layout is used here. This is a research addition with an exact certificate and a written story; a Lean receipt remains pending.

## Extract and review

Open the repository on a working branch and extract the ZIP at its root. Every archive member starts with `results/beal-flowers/`.

The package adds this new folder. It does not overwrite root `README.md`, `STATUS.md`, `IDEAS.md`, `TARGETS.md`, `METHOD.md`, the public site's root index, or any earlier result. No remote write is performed by this package.

From the repository root:

```bash
python3 results/beal-flowers/run_collection.py --verify-only
python3 results/beal-flowers/run_collection.py
git add results/beal-flowers
git diff --cached --stat
git commit -m "Collect Beal flower journey and exact dynamical certificates"
```

Review [PROOF.md](../PROOF.md), the catalogs, and both audits before treating a source label as an Office claim. The two original explorers can be opened through [index.html](../index.html), which identifies them as historical explorations with later corrections.

## Optional entries for the existing trackers

These are copyable additions for review. The package deliberately supplies no replacement root tracker files, since they may change independently.

README research/pending row:

```markdown
| [Beal flower journey](results/beal-flowers/) | Lean pending | Research, no upstream claim | Stages 00–03, Belyi–Newton dynamics, exact period-four and seed-capture certificate, height controls, and audited proof gaps; not a Beal proof. |
```

IDEAS entry:

```markdown
### Beal flowers: complex cycles with an arithmetic ledger

The [Beal collection](results/beal-flowers/) connects beta/Belyi maps, complex
Newton flowers, Möbius conjugacy, p-adic valuations, and canonical heights.
An exact interval certificate gives a non-root period-four attractor and
28-step capture of the distinguished critical seed. The same rational orbit
is trapped on a 5-adic sphere. The remaining target is a quantitative
arithmetic obstruction for hypothetical primitive Beal solutions; neither
flower appearance nor positive height alone supplies it. Lean receipt pending.
```

STATUS research note:

```markdown
Beal flowers — collected research and exact Python certificates available in
results/beal-flowers/. Written story and corrections included. No Lean receipt,
no Left to Solve submission, and no proof of the Beal conjecture claimed.
```

## Formalization handoff

The [proof story's lemma map](../PROOF.md#other-lemmas-and-the-lean-handoff) names the written steps and their certificate functions. A useful first receipt would cover rational interval arithmetic, outward rounding, four image inclusions, contraction, disjointness/least period, and the finite critical-seed capture.

The beta identities, state-conjugacy multiplier identity, local valuation invariant, and Bézout height bound can be separate lemmas. No external Lean target has been translated here, and no claim of kernel acceptance is made. Tracker and submission procedures remain the Office's existing workflow.

## Historical source and archive records

The Stage 03 files retain their original Black Swan provenance and nested manifest. The collection-level `COLLECTION_MANIFEST.json` is the current file inventory. Stages 00–02 are included in full for continuity; corrections are placed beside them rather than silently rewriting the historical work.

The archive is suitable for a new Office research folder. Including it in the root site navigation or listing it as a result is a separate repository edit for review after extraction.
