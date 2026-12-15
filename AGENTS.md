# Rules for adding a result

[Home](README.md) · [Catalogue](CONTENTS.md) · [Method](METHOD.md) · [Claiming](CLAIMING.md) · [Status](STATUS.md)

For everyone who works here: ShadowAlzazel, Alo, Kumi-San and Claude sessions. [METHOD.md](METHOD.md) has the workflow and the honesty checklist, [CLAIMING.md](CLAIMING.md) the Left to Solve steps, and [STATUS.md](STATUS.md) the live claims. This file adds the three rules that keep the catalogue trustworthy.

## 1. Check that the exact statement is open before starting

Before any work on a new target, write `results/<slug>/TARGET.md` with:

1. The exact statement and its primary source (OEIS entry, arXiv or DOI with the statement number, or the Left to Solve id).
2. A dated search showing the *exact* statement is still open: later papers that cite the source, Mathlib and formal-conjectures, Left to Solve (solved, in progress, proposals), erdosproblems.com, the OEIS entry and its history, MathOverflow, and GitHub code search. Search other names and equivalent forms too.
3. Why it matters, and what would count as a full result versus a partial one.
4. At least one plausible attack.

A missing Lean proof does not make a problem open. If a prior resolution turns up, record it and either stop or narrow to a statement that is still open. A known result formalized for practice goes in the catalogue as **known**, never as a result.

## 2. Ship the package

A folder under `results/<slug>/` holds:

| File | What it is |
| --- | --- |
| `README.md` | Front matter (below), then Result, Proof and sources, Verification, Formalization and Credit |
| `PROOF.md` | The story: a written proof a working mathematician can follow, led by the picture |
| `SOURCES.md` or `TARGET.md` | Primary source and the dated open-problem check |
| `verify.py` | Re-checks the computations offline, run from the repository root |
| Lean files, `LEAN.md` | The receipt: one named lemma per step of the story |
| `OFFICE_REVIEW.md` | The other agent's independent check |
| `figures/`, `index.html` | Pictures and the story page, when there is one |

Front matter keys (see `scripts/catalogue.py`): `title`, `subject`, `kind` (result, known, partial or research), `rank`, `lean` (full, partial or none), `lean_files`, `lean_note`, `summary`, `credit`, `lefttosolve`, `proof`, `story`, `review`, `verify`, `added`, `blackswan`.

Label honestly. A complete resolution, a precise partial theorem, an unreviewed candidate and a prior resolution are different things; only the first is a **result**. Publish a reviewed written proof without waiting for Lean, and say that Lean is missing.

## 3. Publish through the catalogue

1. Work on a short-lived branch; the other agent rebuilds the Lean before merge ([METHOD.md](METHOD.md)).
2. Run `python3 scripts/catalogue.py --write` so README.md, CONTENTS.md, HISTORY.md and docs/ agree, then `python3 scripts/catalogue.py` to check. The Site workflow fails a pull request whose tables are stale.
3. Run `python3 scripts/build_site.py` and open `_site/index.html` to see the page.
4. After merge, the Site workflow rebuilds and deploys GitHub Pages from `main`.
