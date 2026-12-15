"""Step 2b: who carries the core's mass near a point? Heavy versus light atoms.

At scale h the core is A_P0 with P0 = h^-theta. Its atoms sit at s_d (d | P(P0)) with weight w_d = L_P0 / phi(d).
An atom is heavy at scale h if w_d > tau * h, so that alone it adds more than tau/2 to kappa_h = A_P0(B(y,h)) / 2h.
Lemma 9 (@mucoucah's R2, re-derived from the spike lemma): at a point with a positive derivative, for every tau > 0,
eventually no atom in B(y,h) is heavy. So there the whole core mass 2Dh + o(h) of Theorem 5 comes from light atoms.

Per scale this script reports:
  - the global heavy share  sum over heavy d of w_d  (exact enumeration),
  - at Lebesgue-random and mu-random points: the share of kappa_h carried by heavy atoms, and how often a window holds one,
  - kappa_light / R_h overall and at windows with no heavy atom (the windows Lemma 9 allows),
  - how often kappa_light / R_h >= 1, that is, light atoms alone reach the coarse average.
Then: points with no heavy atom at any of the 8 scales, and the median local density at Lebesgue and mu points
over 12 octaves (how fast rho_h goes to 0 or to infinity).
Same sample points (seed 11) as step2_core.py.
usage: python3 step2_light.py THETA [TAU1,TAU2,...]
"""
import json, math, sys
import numpy as np

theta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.75
taus = sorted((float(t) for t in sys.argv[2].split(",")), reverse=True) if len(sys.argv) > 2 else [1.0, 0.125]
mu = np.load("fine/mu.npy"); g = json.load(open("fine/meta.json"))["g"]
M = len(mu); Cmu = np.concatenate([[0.0], np.cumsum(mu)])

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

rng = np.random.default_rng(11)
lo, hi = int(0.25 / g), int(1.25 / g)
leb = rng.integers(lo, hi, 1200)
p_mu = mu[lo:hi] / mu[lo:hi].sum()
mus = lo + rng.choice(hi - lo, 1200, p=p_mu)
pts = {"Lebesgue": leb, "mu": mus}
hs = [1e-2 * 2.0 ** -j for j in range(8)]
P0s = {h: int(round(h ** -theta)) for h in hs}
allp = primes_upto(int(round(1 / hs[-1])) + 10)

# core snapshots: A_P0 window masses at the sample points
A = np.zeros(M); A[0] = 1.0
snap = {}
ck = sorted(set(P0s.values())); ci = 0
for p in list(allp[allp < max(ck)]) + [10 ** 9]:
    while ci < len(ck) and ck[ci] <= p:
        C = np.concatenate([[0.0], np.cumsum(A)])
        for h in hs:
            if P0s[h] == ck[ci]:
                k = int(round(h / g))
                snap[h] = {nm: C[iy + k + 1] - C[iy - k] for nm, iy in pts.items()}
        ci += 1
    if p >= 10 ** 9:
        break
    k = int(round(math.log(p / (p - 1)) / g)); w = 1.0 / p
    sh = A[:M - k].copy(); A *= (1 - w); A[k:] += w * sh
del A

def heavy_atoms(ps, ks, L, wmin):
    """All squarefree d | P(P0) with L/phi(d) > wmin, as (grid position, weight). ps increasing."""
    phimax = L / wmin
    pos, wt = [], []
    stack = [(0, 1, 0)]
    while stack:
        i, phi, s = stack.pop()
        pos.append(s); wt.append(L / phi)
        for j in range(i, len(ps)):
            nphi = phi * (ps[j] - 1)
            if nphi >= phimax:
                break
            stack.append((j + 1, nphi, s + ks[j]))
    o = np.argsort(pos)
    return np.array(pos)[o], np.array(wt)[o]

def window_sum(pos, wt, iy, k):
    cw = np.concatenate([[0.0], np.cumsum(wt)])
    a = np.searchsorted(pos, iy - k, "left"); b = np.searchsorted(pos, iy + k, "right")
    return cw[b] - cw[a], b - a

res = {"theta": theta, "taus": taus, "scales": hs, "rows": []}
per_point = {}
print(f"theta = {theta}; heavy at scale h means weight > tau*h; Lemma 9 forbids heavy atoms near a balanced point")
for h in hs:
    P0 = P0s[h]; Q = int(round(1 / h)); k = int(round(h / g))
    ps = allp[allp < P0]; ks = np.rint(np.log(ps / (ps - 1)) / g).astype(np.int64)
    L0 = float(np.prod(1 - 1 / ps)); LQ = float(np.prod(1 - 1 / allp[allp < Q].astype(float)))
    th = LQ / L0
    kl = max(1, int(round(math.log(Q / (Q - 1)) / g))); kh = int(round(math.log(P0 / (P0 - 1)) / g))
    dl = np.arange(kl, kh + 1); wts = 1.0 / (dl * g)
    pos_all, wt_all = heavy_atoms([int(p) for p in ps], [int(x) for x in ks], L0, min(taus) * h)
    row = {"h": h, "P0": P0, "theta_h": th, "tau": {}}
    for nm, iy in pts.items():
        kap = snap[h][nm] / (2 * h)
        R = np.array([np.dot(mu[i - dl], wts) for i in iy]) / ((1 - th) * math.log(Q))
        per_point[(h, nm, "kappa")] = kap; per_point[(h, nm, "R")] = R
        for tau in taus:
            sel = wt_all > tau * h
            hv, cnt = window_sum(pos_all[sel], wt_all[sel], iy, k)
            per_point[(h, nm, tau)] = (hv / (2 * h), cnt)
    for tau in taus:
        sel = wt_all > tau * h
        t = {"n_heavy_atoms": int(sel.sum()), "global_heavy_share": float(wt_all[sel].sum())}
        for nm in pts:
            kap = per_point[(h, nm, "kappa")]; R = per_point[(h, nm, "R")]
            hv, cnt = per_point[(h, nm, tau)]
            light = kap - hv
            free = cnt == 0
            r = light / R; rf = r[free]
            t[nm] = {"heavy_share_weighted": float(hv.sum() / kap.sum()),
                     "frac_windows_with_heavy": float(np.mean(cnt > 0)),
                     "median_light_over_R": float(np.median(r)),
                     "free_median_light_over_R": float(np.median(rf)) if free.any() else None,
                     "free_q90_light_over_R": float(np.percentile(rf, 90)) if free.any() else None,
                     "free_frac_ge_1": float(np.mean(rf >= 1)) if free.any() else None,
                     "free_frac_within_20pct": float(np.mean(np.abs(rf - 1) <= 0.2)) if free.any() else None}
        row["tau"][str(tau)] = t
    res["rows"].append(row)

for tau in taus:
    print(f"\n tau = {tau}:  h  P0 | heavy atoms, global heavy share | Lebesgue: heavy share of kappa, windows with heavy, "
          "median light/R (all | heavy-free), heavy-free: >=1, within 20% | mu: same")
    for row in res["rows"]:
        t = row["tau"][str(tau)]; a = t["Lebesgue"]; b = t["mu"]
        print(f"  {row['h']:.2e} {row['P0']:5d} | {t['n_heavy_atoms']:6d} {t['global_heavy_share']:.3f} | "
              f"{a['heavy_share_weighted']:.3f} {a['frac_windows_with_heavy']:.3f} {a['median_light_over_R']:.3f} | "
              f"{a['free_median_light_over_R']:.3f} {a['free_frac_ge_1']:.3f} {a['free_frac_within_20pct']:.3f} | "
              f"{b['heavy_share_weighted']:.3f} {b['frac_windows_with_heavy']:.3f} {b['median_light_over_R']:.3f} | "
              f"{(b['free_median_light_over_R'] or float('nan')):.3f} {(b['free_frac_ge_1'] or float('nan')):.3f}")

# points that stay heavy-free at every scale, and their light/R across scales
res["heavy_free_all_scales"] = {}
for tau in taus:
    for nm in pts:
        free_all = np.all([per_point[(h, nm, tau)][1] == 0 for h in hs], axis=0)
        r = np.array([(per_point[(h, nm, "kappa")] - per_point[(h, nm, tau)][0]) / per_point[(h, nm, "R")] for h in hs])
        med = [float(np.median(x[free_all])) if free_all.any() else None for x in r]
        best = None
        if free_all.any():
            dev = np.max(np.abs(np.log2(np.maximum(r[:, free_all], 1e-300))), axis=0)
            j = int(np.argmin(dev)); best = {"max_abs_log2_light_over_R": float(dev[j]),
                                              "y": float(pts[nm][free_all][j] * g)}
        res["heavy_free_all_scales"][f"{tau}/{nm}"] = {"count": int(free_all.sum()), "median_light_over_R_by_scale": med,
                                                      "most_balanced": best}
        print(f" tau {tau} {nm}: {int(free_all.sum())} of 1200 points heavy-free at all 8 scales; median light/R by scale "
              + " ".join(f"{v:.2f}" for v in med if v is not None)
              + (f"; most balanced: max |log2(light/R)| = {best['max_abs_log2_light_over_R']:.2f}" if best else ""))

# how fast does the density go to 0 or infinity? median log2 rho_h over 12 octaves
hh = [0.1 * 2.0 ** -j for j in range(12)]
res["density_rate"] = {}
for nm, iy in pts.items():
    med = []
    for h in hh:
        k = int(round(h / g))
        med.append(float(np.median(np.log2((Cmu[iy + k + 1] - Cmu[iy - k]) / ((2 * k + 1) * g)))))
    x1 = np.log2(1 / np.array(hh)); x2 = np.log(np.log(1 / np.array(hh)))
    s1 = float(np.polyfit(x1, med, 1)[0]); s2 = float(np.polyfit(x2, med, 1)[0])
    res["density_rate"][nm] = {"h": hh, "median_log2_rho": med, "slope_per_octave": s1, "slope_vs_lnln": s2}
    print(f" {nm}: median log2 rho_h, h = 0.1 ... {hh[-1]:.1e}: " + " ".join(f"{v:.2f}" for v in med)
          + f"; slope {s1:.3f} per octave, {s2:.2f} per unit of ln ln(1/h)")

json.dump(res, open(f"step2_light_theta{theta}.json", "w"), indent=1)
np.savez_compressed(f"step2_light_theta{theta}.npz", hs=np.array(hs), taus=np.array(taus),
                    **{f"{nm}_{key}_{j}": (per_point[(h, nm, key)] if key in ("kappa", "R") else per_point[(h, nm, key)][0])
                       for j, h in enumerate(hs) for nm in pts for key in ["kappa", "R"] + taus})
