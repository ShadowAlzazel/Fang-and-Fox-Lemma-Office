# ℤ₁₈₀ shadow census: spectral ⇒ tile

Work in progress (2026-11-29): the ℤ₁₈₀ run has not finished, and the journey section that will explain the method and the result is not written yet.

Idea: A ⊂ ℤ_N is spectral iff the clique number of its shadow graph equals |A|, and in ℤ₁₈₀ it tiles iff T1 and T2 hold. Both depend only on (|A|, shadow), so spectral ⇒ tile in ℤ₁₈₀ reduces to checking 2¹⁷ shadows. Run from this folder (needs gcc with OpenMP, `pip install ortools`; the cross-checks also need `networkx`, `scipy`):

```bash
gcc -O3 -march=native -fopenmp -o omega_par omega_par.c && ./omega_par 180 > om_180.bin   # clique numbers of all 2^17 shadow graphs
python3 realize_prop.py 180 120        # suspicious shadows and the exact realizability models
```

Validation, in the order we ran it:

```bash
gcc -O3 -o omega omega.c && for n in 12 16 18 20 36 60 72 90; do ./omega $n > om_$n.bin; done
python3 validate_small.py 12 16 18 20  # brute force over all subsets: spectral <=> omega = |A|, tile <=> T1 and T2
python3 realize.py 36 60 72 90         # pipeline on orders where Fuglede is proven: nothing may be realized
python3 control2.py                     # positive control: the solver rebuilds sets with given rich shadows
python3 check_omega.py 60 400           # clique numbers again, by networkx
python3 crosscheck_highs.py 60 60       # CP-SAT against HiGHS on relaxed models
```

`omega.c` is the serial clique program; `omega_par.c` the same search run level by level on several cores (identical output on 60, 72, 90).

## Running it so nothing is lost (added 2026-11-29)

The long run is `supervisor180.sh`, from a work folder holding these scripts and `../shadow.py`:

- **Stage 1.** If no clique program is alive and `om_180.bin` is missing, it starts `omega_ckpt 180`. This saves `om_180.ckpt` and `om_180.level` after every shadow-size level and resumes from them (tested: killed after level 5 on ℤ₉₀, resumed, output byte-identical).
- **Stage 2.** It runs `realize_prop.py 180`, which appends every decision to `prop_180.jsonl` (fsynced) and skips decided shadows on restart. Tested: killed after 12 s on ℤ₉₀, resumed, same totals as an uninterrupted run. Time-limited (UNKNOWN) shadows are retried with longer limits (120 s, 120 s, 600 s, 1800 s).
- **Persister.** `persister180.sh` copies `om_180.bin`, the checkpoints, `prop_180.jsonl` and the logs to branch **`z180-run`** of this repository and pushes every 5 minutes.

**Resume on a fresh machine** (from the root of a checkout of this repository, on `main`):

```bash
git fetch origin z180-run && git worktree add ../office-z180-run z180-run
cd results/fuglede-dim1/lantern/z180
cp ../../../../../office-z180-run/results/fuglede-dim1/lantern/z180/run/* .   # om_180.bin, checkpoints, journal, logs
gcc -O3 -march=native -fopenmp -o omega_ckpt omega_ckpt.c && pip install ortools
nohup ./supervisor180.sh > /dev/null 2>&1 &
OFFICE_RUN_WORKTREE=$(realpath ../../../../../office-z180-run) nohup ./persister180.sh > /dev/null 2>&1 &
```

The supervisor skips stage 1 when `om_180.bin` is present, and stage 2 skips every shadow already in `prop_180.jsonl`.

## Current run: bounds instead of exact clique numbers on the dense levels (added 2026-11-29)

Exact clique numbers above level 11 (shadows with 12 or more divisors) were taking hours. They are not needed. A spectral set with shadow S has size ω(G_S), and that size is a multiple of k₀(S) = ∏_{p^j ∈ S} p. So it is enough to check every multiple of k₀ between a lower bound and an upper bound for ω.

- The lower bound comes from exact smaller shadows (ω is monotone).
- The upper bound is the clique-coclique bound with the exact complementary shadow.
- Validated on ℤ₁₂₀ (pretending only levels ≤ 8 are exact): the bounds never miss the true value, and all 2,464 genuinely suspicious pairs are among the candidates.

```bash
python3 bounds_census.py    # needs om_180.ckpt / om_180.level (levels <= 11 exact); writes bounds_pairs_180.json
python3 build_pairs.py      # pairs_180.json: 42,481 exact pairs + 3,099 dense candidates = 45,580
nohup ./supervisor180b.sh > /dev/null 2>&1 &   # 4 shards x 1 worker, then retries with 4 workers and longer limits
```

The shards journal to `pairs_180.s<i>of4.jsonl` and resume from it. Validated on ℤ₉₀ (632 pairs, all closed): the 2 cases that needed a retry were the near-miss family.

**Forced divisors first, then pooling (added 2026-11-29).**

- **Forced divisors.** When sets of size k with shadow ⊇ S exist, `realize_pairs.py` now asks, for each missing divisor d, whether every such set also vanishes at d. If so, the pair is closed, and so is every larger shadow that still leaves d out. Only shadows with no single forced divisor reach the full exact model. On ℤ₉₀ this closed 593 of 632 pairs and cut most shards from up to 39 s to 1–2 s.
- **Pooling.** `supervisor180c.sh` pools whatever is still undecided across all journals into one list (`remaining.py`, which is also the final audit), re-splits it and escalates: 4×1 workers at 120 s, 2×2 at 900 s, then 1×4 at 3,600 s and 7,200 s.

## Result and the twisted-coset lemma (added 2026-11-29)

**The census is complete: all 45,580 (shadow, size) pairs are decided, and none is realized.** The run data is in [`run/`](run/) (journals, logs, pair lists; the same files as on branch `z180-run`). To re-audit:

```bash
cd run && python3 ../remaining.py
```

It prints `"undecided": 0, "candidates": 0`, with 20,405 relaxed-infeasible, 17,930 forced-divisor, 7,221 exact-infeasible, 19 fiber-lemma and 5 twisted-coset-lemma verdicts.

- **`twist_lemma.py`.** The twisted-coset lemma, which generalizes `fiber_lemma.py` and adds a congruence mod p (statement and proof in its docstring and in journey §6). It closed the last 5 pairs, which CP-SAT had not decided in 900 s each (`run/pairs_180_twist.jsonl`). Run alone on every pair, it closes 42,231 of 45,580 in about 3 s: `python3 twist_lemma.py 180 run/pairs_180.json`.
- **`realized.c`.** Every realized (shadow, size) pair of ℤ_N, by exhaustive Gray-code enumeration with exact integer remainders mod Φ_d. Usage `realized N L prefix`: it enumerates the low L elements on top of a fixed prefix of the high ones, so prefixes run in parallel. It matches an independent Python brute force on ℤ₁₂. `run36.sh` does ℤ₃₆ with one element fixed (shadows are translation-invariant), 8 × 2³² subsets in about 10 minutes on 4 cores. Outputs are in [`realized_out/`](realized_out/).
- **`validate_twist.py`.** Soundness test: the lemma must allow every realized pair. On ℤ₁₂, ℤ₁₈, ℤ₂₀, ℤ₂₄, ℤ₂₈, ℤ₃₀ and ℤ₃₆ (1,889 realized pairs) there are 0 violations. On 16,000 structured sets of ℤ₆₀, ℤ₇₂, ℤ₉₀ and ℤ₁₈₀ with exact shadows there are also 0 violations. The lemma forbids sizes on 140 of the 152 realized shadows of ℤ₃₆, so the test has teeth. Run `python3 validate_twist.py 12 18 20 24 28 30 36 -- 60 72 90 180` (about a minute).
