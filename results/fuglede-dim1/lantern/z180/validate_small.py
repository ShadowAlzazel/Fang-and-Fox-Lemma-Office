"""Brute force on Z_N, small N: spectral <=> omega_{S_A} = |A| and omega_{S_A} <= |A| always;
tiles <=> T1 and T2. Uses the Office toolkit (shadow, is_spectral, tiles) as the reference."""
import sys, time
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
from shadow import shadow, is_spectral, tiles
from shadows import Shadows
for N in map(int, sys.argv[1:]):
    t0 = time.time(); sh = Shadows(N); bad = 0; nsp = ntile = 0
    cache_t = {}
    for rest in range(1 << (N - 1)):
        A = [0] + [i + 1 for i in range(N - 1) if rest >> i & 1]
        S = shadow(A, N); m = sh.mask_of(S); w = sh.om[m]
        assert w <= len(A), (N, A, w)
        sp = is_spectral(A, N, S)
        if sp != (w == len(A)): bad += 1; print("spectral mismatch", N, A)
        good = (len(A) == sh.k0(m) and sh.t2(m))
        if sp:
            nsp += 1
            if not good: print("SPECTRAL BUT NOT T1/T2", N, A, sorted(S))
        key = (len(A), m)
        if key not in cache_t or len(A) <= 8:
            ti = tiles(A, N)
            if ti != good: bad += 1; print("tile mismatch", N, A, ti, good)
            ntile += ti
    print(f"N={N}: {1 << (N-1)} sets with 0; spectral {nsp}; mismatches {bad}; suspicious shadows {len(sh.suspicious())} of {1 << len(sh.D)} ({time.time()-t0:.0f}s)", flush=True)
