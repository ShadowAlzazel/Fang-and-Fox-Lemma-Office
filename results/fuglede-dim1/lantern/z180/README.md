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
