# Original Beal materials, Stages 00–02

These seven source files are preserved exactly as supplied. This folder records the ideas and implementations before the Stage 03 audit.

Read the [collection guide](../README.md), [Stage 01 audit](../03_arithmetic_audit/STAGE01_AUDIT.md), and [Stage 02 audit](../03_arithmetic_audit/STAGE02_AUDIT.md) before adopting the original theorem or explorer labels. Several strong claims were subsequently corrected. Passing a finite assertion suite does not verify every theorem in the accompanying text.

The [filename crosswalk](../docs/SOURCE_MAP.md) maps the proposed companion names inside the originals to their actual included filenames. The [offline contents](../index.html) links both visual explorers and the later figures.

To run the historical programs together with the audited certificates from the Office root:

```bash
python3 results/beal-flowers/run_collection.py --include-originals
```

The runner uses a temporary copy, so the archived originals and JSON results remain unchanged.
