"""The law of Y(n) = log(n/phi(n)) = sum_{p | n} a_p, a_p = log(p/(p-1)), in natural density.

Exact model: Y = sum_p eps_p a_p with independent eps_p ~ Bernoulli(1/p) (divisibility by distinct primes
is independent in natural density). We convolve the two-point laws (1-1/p) delta_0 + (1/p) delta_{a_p} on a
grid of spacing g over [0, YMAX]: every prime p <= P1 exactly (shift rounded to the grid), primes in
(P1, P2] grouped by their rounded shift (each group applied as one two-point law with the group's total
weight, a first-order approximation that only moves mass by a few grid cells). Mass beyond YMAX is dropped
(it is below 1e-12).

Output: mu.npy (grid masses), meta.json. No integers are enumerated.
usage: python3 exact_law.py g P1 P2
"""
import json, math, sys, time
import numpy as np

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def main():
    g, P1, P2 = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    YMAX = 4.0
    M = int(round(YMAX / g)) + 1
    mu = np.zeros(M); mu[0] = 1.0
    t0 = time.time()
    ps = primes_upto(P2)
    exact = ps[ps <= P1]
    for p in exact:
        a = math.log(p / (p - 1)); k = int(round(a / g)); w = 1.0 / p
        if k == 0:
            continue
        shifted = mu[:M - k].copy()
        mu *= (1 - w)
        mu[k:] += w * shifted
    grouped = {}
    for p in ps[ps > P1]:
        k = int(round(math.log(p / (p - 1)) / g))
        grouped[k] = grouped.get(k, 0.0) + 1.0 / p
    for k, lam in sorted(grouped.items()):
        if k == 0:
            continue
        lam = min(lam, 0.5)
        shifted = mu[:M - k].copy()
        mu *= (1 - lam)
        mu[k:] += lam * shifted
    np.save("mu.npy", mu)
    meta = {"g": g, "P1": P1, "P2": P2, "YMAX": YMAX, "M": M, "total_mass": float(mu.sum()),
            "mean": float((mu * np.arange(M) * g).sum()), "seconds": round(time.time() - t0, 1),
            "groups": len(grouped)}
    json.dump(meta, open("meta.json", "w"), indent=1)
    print(meta)

if __name__ == "__main__":
    main()
