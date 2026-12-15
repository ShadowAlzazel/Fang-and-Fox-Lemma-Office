"""Step 1 numerical check: the last-prime identity and the Huxley (smooth-regime) approximation, pointwise.

For scales h with Q = 1/h and P0 = h^-theta:
  exact smooth part   E(y,h) = A_Q(B(y,h)) - (L_Q / L_P0) * A_P0(B(y,h))      (exact, from the identity)
  Huxley prediction   H(y,h) = (2h / ln Q) * integral_{a_Q}^{a_P0} mu(y - d delta) / delta
                       (the prime-number-theorem smoothing of the sum over the largest prime p in [P0, Q))
  discretization      A_Q(B(y,h)) vs mu(B(y,h))                                 (Lemma 3 with K = 1)
A_Q, A_P0: exact convolutions over primes < Q, < P0 on a grid of spacing g; mu: the fine exact law.
We report, over random points y in [0.25, 1.25], the median relative error of H against E, the mean share of
the smooth part in A_Q(B), and the median relative error of A_Q(B) against mu(B).
usage: python3 step1_check.py THETA
"""
import json, math, sys
import numpy as np

theta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.75
mu = np.load("fine/mu.npy"); g = json.load(open("fine/meta.json"))["g"]
M = len(mu); Cmu = np.concatenate([[0.0], np.cumsum(mu)])
hs = [1e-2, 3e-3, 1e-3, 3e-4, 1e-4]
need = {}
for h in hs:
    need.setdefault(int(round(h ** -theta)), []).append(("P0", h))
    need.setdefault(int(round(1 / h)), []).append(("Q", h))
rng = np.random.default_rng(7)
ys = rng.uniform(0.25, 1.25, 1500)
iy = np.round(ys / g).astype(int)

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def window(C, h):
    k = int(round(h / g))
    return C[iy + k + 1] - C[iy - k]

snap = {}          # (kind, h) -> window masses
L = {}             # cutoff -> L_cutoff = prod_{p < cutoff} (1 - 1/p)
A = np.zeros(M); A[0] = 1.0
Lval = 1.0
checkpoints = sorted(need)
ci = 0
for p in list(primes_upto(max(checkpoints))) + [10 ** 9]:
    while ci < len(checkpoints) and checkpoints[ci] <= p:
        c = checkpoints[ci]
        C = np.concatenate([[0.0], np.cumsum(A)])
        for kind, h in need[c]:
            snap[(kind, h)] = window(C, h); L[(kind, h)] = Lval
        ci += 1
    if p >= 10 ** 9:
        break
    k = int(round(math.log(p / (p - 1)) / g)); w = 1.0 / p
    shifted = A[:M - k].copy(); A *= (1 - w); A[k:] += w * shifted
    Lval *= (1 - w)

out = []
print(f"theta = {theta}")
print("   h        P0     Q    L_Q/L_P0 | median |H-E|/E | smooth share of A_Q(B) (vs 1-theta) | median |A_Q(B)-mu(B)|/mu(B)")
for h in hs:
    AQ, AP = snap[("Q", h)], snap[("P0", h)]
    ratio = L[("Q", h)] / L[("P0", h)]
    E = AQ - ratio * AP
    Q, P0 = 1 / h, h ** -theta
    lo, hi = math.log(Q / (Q - 1)), math.log(P0 / (P0 - 1))
    kl, kh = max(1, int(round(lo / g))), int(round(hi / g))
    dl = np.arange(kl, kh + 1)
    wts = 1.0 / (dl * g)                       # 1/delta for each cell
    Hs = np.array([(2 * h / math.log(Q)) * np.dot(mu[i - dl], wts) for i in iy])
    muB = window(Cmu, h)
    ok = E > 0
    relH = np.abs(Hs[ok] - E[ok]) / E[ok]
    share = np.mean(E / np.maximum(AQ, 1e-300))
    wshare = float(E.sum() / AQ.sum())
    relD = np.abs(AQ - muB) / np.maximum(muB, 1e-300)
    row = {"h": h, "P0": P0, "Q": Q, "LQ_over_LP0": ratio, "median_rel_err_H": float(np.median(relH)),
           "smooth_share": float(share), "mass_weighted_share": wshare, "one_minus_theta_eff": float(1 - ratio), "median_rel_err_disc": float(np.median(relD))}
    out.append(row)
    print(f" {h:.0e} {P0:7.1f} {Q:6.0f}   {ratio:.3f}   |   {row['median_rel_err_H']:.3f}        |   {share:.3f}, mass-weighted {wshare:.3f} (1 - L_Q/L_P0 = {1 - ratio:.3f}) |   {row['median_rel_err_disc']:.3f}")
json.dump({"theta": theta, "rows": out}, open(f"step1_theta{theta}.json", "w"), indent=1)
