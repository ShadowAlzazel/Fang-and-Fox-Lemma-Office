"""Rigid or gentle? Scale-to-scale change of the local density rho_h(y) = mu([y-h, y+h]) / (2h).

For dyadic scales h_j = H0 * 2^-j (down to >= 40 grid cells) and grid points y in a bulk window, compute
D_j(y) = log2 rho_{h_{j+1}}(y) - log2 rho_{h_j}(y). Rigid refinement (Cantor, Salem, Minkowski ?): |D_j| stays
bounded away from 0 at every point. Gentle refinement (Riesz products with a_k -> 0): D_j -> 0 along some
points. We report, per scale, the spread of D_j over Lebesgue-random y and over mu-random y, and the most
'balanced' points: those whose rho_h stays in the narrowest band across all scales.
"""
import json
import numpy as np

mu = np.load("mu.npy"); meta = json.load(open("meta.json")); g = meta["g"]
C = np.concatenate([[0.0], np.cumsum(mu)])           # C[i] = mass of cells < i
M = len(mu)
H0 = 0.1
hs = [H0 * 2.0 ** -j for j in range(40) if H0 * 2.0 ** -j >= 40 * g]
lo, hi = int(0.25 / g), int(1.25 / g)
ys = np.arange(lo, hi)
def rho(h):
    k = int(round(h / g))
    return (C[ys + k + 1] - C[ys - k]) / ((2 * k + 1) * g)
R = np.array([rho(h) for h in hs])                    # scales x points
with np.errstate(divide="ignore"):
    L = np.log2(R)
rng = np.random.default_rng(0)
leb = rng.integers(0, len(ys), 4000)
p = mu[lo:hi] / mu[lo:hi].sum()
mus = rng.choice(len(ys), 4000, p=p)
out = {"scales": hs, "per_scale": []}
print(f"mass in window [0.25,1.25]: {mu[lo:hi].sum():.4f}")
print(" h          | Lebesgue y: median rho, IQR of D_j | mu-random y: median rho, IQR of D_j")
for j in range(len(hs) - 1):
    D = L[j + 1] - L[j]
    def stats(idx):
        d = D[idx]; d = d[np.isfinite(d)]
        r = R[j][idx]
        return float(np.median(r)), float(np.percentile(d, 75) - np.percentile(d, 25)), float(np.mean(np.abs(d)))
    a, b = stats(leb), stats(mus)
    out["per_scale"].append({"h": hs[j], "leb_median_rho": a[0], "leb_iqr_D": a[1], "leb_mean_absD": a[2],
                             "mu_median_rho": b[0], "mu_iqr_D": b[1], "mu_mean_absD": b[2]})
    print(f" {hs[j]:.2e}   | {a[0]:8.3f}  {a[1]:6.3f} (mean|D| {a[2]:.3f}) | {b[0]:8.3f}  {b[1]:6.3f} (mean|D| {b[2]:.3f})")
# most balanced points: smallest spread of log2 rho over all scales, among points with rho comparable to 1
spread = np.nanmax(L, axis=0) - np.nanmin(L, axis=0)
order = np.argsort(spread)
print("most balanced grid points (spread of log2 rho over", len(hs), "scales):")
best = []
for i in order[:8]:
    y = (ys[i]) * g
    best.append({"y": y, "x": float(np.exp(-y)), "spread_log2": float(spread[i]), "rho": [float(r) for r in R[:, i]]})
    print(f"  y={y:.6f}  x=phi/n={np.exp(-y):.6f}  spread={spread[i]:.3f}  rho: " + " ".join(f"{r:.2f}" for r in R[:, i]))
print("spread quantiles (Lebesgue y): 1%:", np.percentile(spread[leb], 1), " 50%:", np.percentile(spread[leb], 50))
out["balanced"] = best
json.dump(out, open("scales.json", "w"), indent=1)
