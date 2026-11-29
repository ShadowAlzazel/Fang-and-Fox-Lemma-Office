"""Validate the shadow toolkit.

1. Brute force (N <= 10): A is spectral iff some Lambda, |Lambda| = |A|, makes the exponentials
   e(a*l/N) pairwise orthogonal on A. Compared with the clique-in-shadow test.
2. Exhaustive Fuglede check for every subset A of Z_N containing 0 (N <= NMAX):
   spectral <=> tiles, and tiles => T1 and T2 (as integer sets in [0, N)).
Fuglede is a theorem for all these N (orders p^n, p^n q, pqr), so any mismatch is a bug.
"""
import cmath
import sys
from itertools import combinations
from shadow import shadow, is_spectral, tiles, t1, t2, elements

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16


def brute_spectral(A, N):
    m = len(A)

    def orth(l1, l2):
        s = sum(cmath.exp(2j * cmath.pi * a * (l1 - l2) / N) for a in A)
        return abs(s) < 1e-9

    for rest in combinations(range(1, N), m - 1):
        L = (0,) + rest
        if all(orth(x, y) for x, y in combinations(L, 2)):
            return True
    return False


bad = 0
for N in range(2, 11):
    for mask in range(1, 1 << N):
        if not mask & 1:
            continue
        A = elements(mask)
        if brute_spectral(A, N) != is_spectral(A, N):
            bad += 1
print("clique test vs brute force, N <= 10:", "agree" if bad == 0 else f"{bad} mismatches")

for N in range(2, NMAX + 1):
    n_sub = n_spec = n_tile = 0
    mism = []
    t2fail = []
    for mask in range(1, 1 << N):
        if not mask & 1:
            continue
        A = elements(mask)
        sp = is_spectral(A, N)
        ti = tiles(A, N)
        n_sub += 1
        n_spec += sp
        n_tile += ti
        if sp != ti:
            mism.append(A)
        if ti and not (t1(A) and t2(A)):
            t2fail.append(A)
    print(f"N={N:2d}: {n_sub:6d} sets with 0, {n_spec:5d} spectral, {n_tile:5d} tiles, "
          f"Fuglede mismatches {len(mism)}, tiles failing T1/T2 {len(t2fail)}")
