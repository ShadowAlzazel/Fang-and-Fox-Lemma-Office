"""Step 2 measurements.

(1) The steering variable. Scale recursion (Proposition 7): rho_h ~ theta_h * kappa_h + (1 - theta_h) * R_h, where
    kappa_h(y) = A_{P0}(B(y,h)) / 2h  (core density, P0 = h^-theta) and
    R_h(y) = (1 / ((1 - theta_h) ln Q)) * integral_{a_Q}^{a_P0} mu(y - d delta) / delta   (log-average of coarser densities),
    theta_h = L_Q / L_P0, Q = 1/h. A balanced point needs kappa_h / R_h -> 1. We report its distribution at Lebesgue-random
    and mu-random points, and the octave-to-octave change of log2(kappa_h / R_h).
(2) Fourier landscape of the core: |A_P^(xi)| = prod_{p<P} |1 - 1/p + e^{i xi a_p}/p| on xi in [P, 10^4 P], against the
    Wiener level sqrt(sum_d w_d^2) = L_P * sqrt(prod_{p<P} (1 + 1/(p-1)^2)).
(3) Persistence at Lebesgue points: of the points with |log2(kappa/R)| <= eps at one octave, the share that stays
    within eps at the next octave, and how many stay within eps at every octave so far (eps = 0.3, 0.5, 1).
usage: python3 step2_core.py THETA
"""
import json, math, sys
import numpy as np

theta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.75
mu = np.load("fine/mu.npy"); g = json.load(open("fine/meta.json"))["g"]
M = len(mu)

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
hs = [1e-2 * 2.0 ** -j for j in range(8)]            # 1e-2 ... 7.8e-5, octaves
need = {}
for h in hs:
    need.setdefault(int(round(h ** -theta)), []).append(("P0", h))
    need.setdefault(int(round(1 / h)), []).append(("Q", h))

A = np.zeros(M); A[0] = 1.0; Lval = 1.0
snap, L = {}, {}
ck = sorted(need); ci = 0
for p in list(primes_upto(max(ck))) + [10 ** 9]:
    while ci < len(ck) and ck[ci] <= p:
        c = ck[ci]; C = np.concatenate([[0.0], np.cumsum(A)])
        for kind, h in need[c]:
            k = int(round(h / g))
            snap[(kind, h)] = {nm: C[iy + k + 1] - C[iy - k] for nm, iy in pts.items()}
            L[(kind, h)] = Lval
        ci += 1
    if p >= 10 ** 9:
        break
    k = int(round(math.log(p / (p - 1)) / g)); w = 1.0 / p
    sh = A[:M - k].copy(); A *= (1 - w); A[k:] += w * sh; Lval *= (1 - w)

res = {"theta": theta, "scales": hs, "ratio": {}, "octave_change": {}}
logratio = {nm: [] for nm in pts}
print(f"theta = {theta}: distribution of log2(kappa_h / R_h)  [balanced point needs -> 0]")
print("   h       | Lebesgue: q25   median  q75     | mu-random: q25   median  q75")
for h in hs:
    th = L[("Q", h)] / L[("P0", h)]
    Q, P0 = 1 / h, h ** -theta
    kl = max(1, int(round(math.log(Q / (Q - 1)) / g))); kh = int(round(math.log(P0 / (P0 - 1)) / g))
    dl = np.arange(kl, kh + 1); wts = 1.0 / (dl * g)
    row = []
    for nm, iy in pts.items():
        kappa = snap[("P0", h)][nm] / (2 * h)
        R = np.array([np.dot(mu[i - dl], wts) for i in iy]) / ((1 - th) * math.log(Q))
        with np.errstate(divide="ignore"):
            lr = np.log2(kappa / R)
        logratio[nm].append(lr)
        f = lr[np.isfinite(lr)]
        row.append((np.percentile(f, 25), np.median(f), np.percentile(f, 75), np.mean(~np.isfinite(lr))))
    res["ratio"][f"{h:.3e}"] = {nm: list(map(float, r)) for nm, r in zip(pts, row)}
    a, b = row
    print(f" {h:.2e}  |   {a[0]:6.2f}  {a[1]:6.2f}  {a[2]:6.2f}  (empty {a[3]:.2f}) |   {b[0]:6.2f}  {b[1]:6.2f}  {b[2]:6.2f}")
print("octave-to-octave change of log2(kappa/R): median |change|")
for nm in pts:
    X = np.array(logratio[nm]); d = np.abs(np.diff(X, axis=0))
    med = [float(np.median(r[np.isfinite(r)])) for r in d]
    res["octave_change"][nm] = med
    print(f"  {nm:9s}: " + " ".join(f"{v:.2f}" for v in med))

# (2) Fourier landscape of the core
fl = {}
for P in [1000, 10000]:
    ps = primes_upto(P - 1).astype(float); a = np.log(ps / (ps - 1)); w = 1.0 / ps
    xis = np.exp(np.linspace(math.log(P), math.log(P * 1e4), 60000))
    logabs = np.zeros_like(xis)
    for ai, wi in zip(a, w):
        z = 1 - wi + wi * np.exp(1j * xis * ai)
        logabs += np.log(np.abs(z))
    absA = np.exp(logabs)
    LP = float(np.prod(1 - w)); wiener = LP * math.sqrt(float(np.prod(1 + 1 / (ps - 1) ** 2)))
    ms = float(np.mean(absA ** 2))
    fl[P] = {"L_P": LP, "wiener_level": wiener, "mean_square_over_range": ms, "wiener_square": wiener ** 2,
             "max_abs": float(absA.max()), "xi_at_max": float(xis[absA.argmax()]),
             "q50_abs_over_wiener": float(np.median(absA) / wiener), "q99_abs_over_wiener": float(np.percentile(absA, 99) / wiener)}
    print(f"P = {P}: Wiener level {wiener:.4f} (L_P = {LP:.4f}); mean |A^|^2 over [P, 1e4 P] = {ms:.3e} vs Wiener^2 {wiener**2:.3e}; "
          f"median |A^|/Wiener {fl[P]['q50_abs_over_wiener']:.2f}, 99% {fl[P]['q99_abs_over_wiener']:.2f}, max {absA.max():.3f} at xi = {xis[absA.argmax()]:.0f}")
    np.save(f"core_fourier_P{P}.npy", np.vstack([xis[::20], absA[::20]]))
res["fourier"] = {str(k): v for k, v in fl.items()}
# persistence: P(|lr_{j+1}| <= eps given |lr_j| <= eps), and survivors over all scales (Lebesgue points)
X = np.array(logratio["Lebesgue"])
res["persistence"] = {}
for eps in (0.3, 0.5, 1.0):
    good = np.abs(X) <= eps
    frac = [float(r.mean()) for r in good]
    pers = [float((good[j] & good[j + 1]).sum() / max(1, good[j].sum())) for j in range(len(hs) - 1)]
    surv = good.cumprod(axis=0).sum(axis=1).tolist()
    res["persistence"][str(eps)] = {"fraction_good": frac, "persistence": pers, "survivors": surv}
    print(f"eps {eps}: fraction good per scale " + " ".join(f"{v:.2f}" for v in frac))
    print(f"         persistence (next octave)  " + " ".join(f"{v:.2f}" for v in pers))
    print(f"         survivors of all scales so far (of {X.shape[1]}): " + " ".join(str(int(v)) for v in surv))
json.dump(res, open(f"step2_theta{theta}.json", "w"), indent=1)
