"""Step 2c: the core's Fourier energy, band by band.

A_P^(xi) = prod_{p<P} (1 - 1/p + e^{i xi a_p}/p). The atoms s_d (d | P(P)) are pairwise distinct (Lemma 8), so by
Wiener's theorem the mean of |A_P^|^2 over long ranges tends to the diagonal sum
    W_P^2 = sum_d w_d^2 = L_P^2 * prod_{p<P} (1 + 1/(p-1)^2).
The mean over one octave [T, 2T] equals W_P^2 plus the off-diagonal pair correlation of the atoms at distances about 1/T.
So the ratio (mean over the band) / W_P^2 - 1 measures how the atoms cluster at scale 1/T.
We sample xi uniformly in each octave band [2^k P, 2^{k+1} P], k = 0..13, and in the low bands below P.
usage: python3 step2_bands.py [P1,P2,...] [samples per band]
"""
import json, math, sys
import numpy as np

Ps = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [1000, 10000]
S = int(sys.argv[2]) if len(sys.argv) > 2 else 20000

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

rng = np.random.default_rng(5)
out = {}
for P in Ps:
    ps = primes_upto(P - 1).astype(float); a = np.log(ps / (ps - 1)); w = 1.0 / ps
    LP = float(np.prod(1 - w)); W2 = LP ** 2 * float(np.prod(1 + 1 / (ps - 1) ** 2))
    rows = []
    for k in range(-6, 14):
        T = P * 2.0 ** k
        xi = rng.uniform(T, 2 * T, S)
        la = np.zeros(S)
        for ai, wi in zip(a, w):
            la += np.log(np.abs(1 - wi + wi * np.exp(1j * xi * ai)))
        e = np.exp(2 * la)
        m = float(e.mean()); se = float(e.std() / math.sqrt(S))
        rows.append({"band_lo": T, "mean_sq": m, "ratio": m / W2, "ratio_se": se / W2})
    out[str(P)] = {"L_P": LP, "W2": W2, "bands": rows}
    print(f"P = {P}: W_P^2 = {W2:.4e} (L_P = {LP:.4f}); mean |A^|^2 / W_P^2 by octave band [2^k P, 2^(k+1) P]:")
    print("   " + "  ".join(f"k={r['band_lo'] / P:g}: {r['ratio']:.3f}±{r['ratio_se']:.3f}" for r in rows))
json.dump(out, open("step2_bands.json", "w"), indent=1)
