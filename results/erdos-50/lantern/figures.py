"""Figures for the Erdos 50 note. Two panels each:
fig_gentle.png  - median octave-to-octave change |Delta log2 rho| vs scale, exact law and the a_p = 1/p control,
                  with the fit c / log(1/h); and median rho at Lebesgue-random vs mu-random points.
fig_profiles.png - rho_h(y) across scales at three kinds of points: a totient ratio (spike), a mu-random point,
                  a Lebesgue-random point, and the most balanced point found.
Palette: validated categorical slots (dataviz reference palette), text in ink, thin marks.
"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

S1, S2, S3, S4 = "#2563b8", "#cf5428", "#00b894", "#f2a600"
INK, MUTED, RULE = "#1b2230", "#586275", "#d8dde7"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": RULE, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": RULE, "grid.linewidth": 0.6, "lines.linewidth": 2})

def load(d):
    mu = np.load(f"{d}/mu.npy"); g = json.load(open(f"{d}/meta.json"))["g"]
    return mu, g, np.concatenate([[0.0], np.cumsum(mu)])

def rho_at(C, g, y, h):
    i = int(round(y / g)); k = int(round(h / g))
    return (C[i + k + 1] - C[i - k]) / ((2 * k + 1) * g)

fine = json.load(open("fine/steer.json")); ctrl = json.load(open("control/steer.json"))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for st, col, name in [(fine, S1, "exact law of log(n/φ(n))"), (ctrl, S2, "control: a_p = 1/p")]:
    h = np.array([r["h"] for r in st["rows"]]); m = np.array([r["median_absD_all"] for r in st["rows"]])
    c = np.median(m * np.log(1 / h))
    ax[0].plot(h, m, "o-", color=col, ms=4, label=f"{name} (fit {c:.2f}/log(1/h))")
    ax[0].plot(h, c / np.log(1 / h), "--", color=col, lw=1)
    print(name, "fit c =", round(float(c), 3))
ax[0].set_xscale("log"); ax[0].invert_xaxis()
ax[0].set_xlabel("scale h (smaller to the right)"); ax[0].set_ylabel("median |Δ log₂ ρ| per octave")
ax[0].set_title("Fluctuations per octave shrink: gentle, not rigid", color=INK, fontsize=10.5, loc="left")
ax[0].legend(frameon=False, fontsize=8.5)
mu, g, C = load("fine")
rng = np.random.default_rng(1)
hs = np.array(fine["scales"])
leb = rng.uniform(0.25, 1.25, 3000)
lo, hi = int(0.25 / g), int(1.25 / g)
p = mu[lo:hi] / mu[lo:hi].sum()
mus = (lo + rng.choice(hi - lo, 3000, p=p)) * g
for pts, col, name in [(leb, S1, "Lebesgue-random points"), (mus, S2, "points drawn from the measure")]:
    med = [np.median([rho_at(C, g, y, h) for y in pts]) for h in hs]
    ax[1].plot(hs, med, "o-", color=col, ms=4, label=name)
ax[1].set_xscale("log"); ax[1].set_yscale("log"); ax[1].invert_xaxis()
ax[1].set_xlabel("scale h"); ax[1].set_ylabel("median local density ρ_h(y)")
ax[1].set_title("Singular: density → 0 or ∞ at typical points", color=INK, fontsize=10.5, loc="left")
ax[1].legend(frameon=False, fontsize=8.5)
fig.tight_layout(); fig.savefig("fig_gentle.png", dpi=200)

fig, ax = plt.subplots(figsize=(6.6, 4))
y30 = np.log(30 / 8)  # totient ratio phi(30)/30 = 8/30, y = log(30/8)
best = fine["best"]["y"]
for y, col, name in [(y30 + 2e-5, S2, "just right of the totient ratio φ(30)/30 (a spike)"),
                     (float(mus[0]), S4, "a point drawn from the measure"),
                     (float(leb[0]), S3, "a Lebesgue-random point"),
                     (best, S1, f"most balanced point found, x = {np.exp(-best):.6f}")]:
    ax.plot(hs, [rho_at(C, g, y, h) for h in hs], "o-", color=col, ms=4, label=name)
ax.set_xscale("log"); ax.set_yscale("log"); ax.invert_xaxis()
ax.set_xlabel("scale h"); ax.set_ylabel("ρ_h(y) = μ([y−h, y+h]) / 2h")
ax.set_title("Local density across 3.3 decades of scale", color=INK, fontsize=10.5, loc="left")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig("fig_profiles.png", dpi=200)
print("saved")
