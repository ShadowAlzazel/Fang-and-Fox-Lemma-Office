"""Can a point be steered to stay balanced? (rigid vs gentle, conditioned)

For each dyadic scale j, D_j(y) = log2 rho_{h_{j+1}}(y) - log2 rho_{h_j}(y). For points that are 'balanced so far'
(|log2 rho_{h_i}(y) - log2 rho_{h_0}(y)| <= b for all i <= j), report the median |D_j| and the fraction of
them with |D_j| <= eps. A branching count says balanced points can survive to scale j+1 only while
2 * P(|D_j| small | balanced so far) stays >= 1, and convergence to a positive derivative needs the
typical |D_j| among survivors to be summable over j.
usage: python3 steer.py <dir with mu.npy, meta.json> [label]
"""
import json, sys
import numpy as np

d = sys.argv[1]; label = sys.argv[2] if len(sys.argv) > 2 else d
mu = np.load(f"{d}/mu.npy"); g = json.load(open(f"{d}/meta.json"))["g"]
C = np.concatenate([[0.0], np.cumsum(mu)])
H0 = 0.1
hs = [H0 * 2.0 ** -j for j in range(60) if H0 * 2.0 ** -j >= 40 * g]
lo, hi = int(0.25 / g), int(1.25 / g)
step = max(1, (hi - lo) // 400000)
ys = np.arange(lo, hi, step)
L = []
for h in hs:
    k = int(round(h / g))
    r = (C[ys + k + 1] - C[ys - k]) / ((2 * k + 1) * g)
    with np.errstate(divide="ignore"):
        L.append(np.log2(r))
L = np.array(L)
D = L[1:] - L[:-1]
print(f"== {label}: {len(hs)} scales from {hs[0]:.2e} to {hs[-1]:.2e}, {len(ys)} points")
print(" j   h          all points: median|D|   balanced-so-far (b=0.5): count  median|D|  frac|D|<=0.15")
alive = np.isfinite(L[0])
rows = []
for j in range(len(hs) - 1):
    dev = np.abs(L[: j + 1] - L[0])
    bal = alive & np.all(dev <= 0.5, axis=0) & np.isfinite(D[j])
    allD = np.abs(D[j][np.isfinite(D[j])])
    bD = np.abs(D[j][bal])
    row = {"j": j, "h": hs[j], "median_absD_all": float(np.median(allD)),
           "balanced_count": int(bal.sum()),
           "median_absD_balanced": float(np.median(bD)) if bal.sum() else None,
           "frac_small_balanced": float(np.mean(bD <= 0.15)) if bal.sum() else None}
    rows.append(row)
    print(f" {j:2d}  {hs[j]:.2e}   {row['median_absD_all']:.3f}                  {row['balanced_count']:8d}  "
          f"{row['median_absD_balanced'] if row['median_absD_balanced'] is not None else float('nan'):.3f}      "
          f"{row['frac_small_balanced'] if row['frac_small_balanced'] is not None else float('nan'):.3f}")
spread = np.nanmax(L, axis=0) - np.nanmin(L, axis=0)
i = int(np.nanargmin(spread))
print(f" most balanced point over all {len(hs)} scales: y={ys[i]*g:.6f} (x={np.exp(-ys[i]*g):.6f}), "
      f"log2-spread {spread[i]:.3f}, rho = " + " ".join(f"{2**v:.2f}" for v in L[:, i]))
json.dump({"label": label, "scales": hs, "rows": rows,
           "best": {"y": float(ys[i] * g), "spread": float(spread[i]), "log2rho": [float(v) for v in L[:, i]]}},
          open(f"{d}/steer.json", "w"), indent=1)
