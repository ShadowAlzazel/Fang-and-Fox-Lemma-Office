"""Figure for step 2 of the Erdos 50 note (fig_light.png), two panels.

Left: at the finest scale h = 7.8e-5, the share of heavy-free windows (no core atom heavier than h) in which the light
atoms alone reach a given fraction of the coarse average R_h. A point with a positive derivative needs light/R -> 1
(Corollary 10), so the curves at x = 1 show how often a window that Lemma 9 allows is also full. One curve per theta,
ordinal blue ramp (validated: dataviz validate_palette.js --ordinal), darker = larger theta.
Right: the share of the core's mass carried by heavy atoms, measured against the Dickman prediction
F(1/theta) = e^-gamma * integral_0^{1/theta} rho(t) dt, with the Huxley, RH and Cramer limits marked.
Reads step2_light_theta*.npz and .json from step2_light.py.
"""
import json, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, MUTED, RULE = "#191919", "#666666", "#d8dde7"
RAMP = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]       # blue steps 250, 400, 550, 700
S1, S2 = "#257de0", "#f47230"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": RULE, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": RULE, "grid.linewidth": 0.6, "lines.linewidth": 2})

thetas = ["0.5", "0.6", "0.667", "0.75"]
names = {"0.5": "θ = 1/2 (Cramér limit)", "0.6": "θ = 0.6", "0.667": "θ = 2/3 (RH limit)", "0.75": "θ = 3/4 (above Huxley)"}
fig, ax = plt.subplots(1, 2, figsize=(10.8, 4.0), gridspec_kw={"width_ratios": [1.15, 1]})
x = np.logspace(-2, 1, 400)
for t, col in zip(thetas, RAMP):
    z = np.load(f"step2_light_theta{t}.npz")
    j = len(z["hs"]) - 1
    kap, R, hv = z[f"Lebesgue_kappa_{j}"], z[f"Lebesgue_R_{j}"], z[f"Lebesgue_1.0_{j}"]
    free = hv == 0
    r = np.maximum((kap - hv)[free] / R[free], 1e-2)
    surv = [(r >= v).mean() for v in x]
    ax[0].plot(x, surv, color=col, label=f"{names[t]}: {np.mean(r >= 1):.0%} reach 1")
ax[0].axvline(1, color=INK, lw=1, ls=(0, (4, 3)))
ax[0].text(1.08, 0.93, "needed at a point\nwith a derivative", color=INK, fontsize=8.5, va="top")
ax[0].set_xscale("log")
ax[0].set_xlabel("light-atom density / coarse average R_h  (h = 7.8·10⁻⁵)")
ax[0].set_ylabel("share of heavy-free windows ≥ x")
ax[0].set_title("Light atoms rarely fill an allowed window", color=INK, fontsize=10.5, loc="left")
ax[0].legend(frameon=False, fontsize=8, loc="lower left")

tt = np.linspace(0.5, 1.0, 200); u = 1 / tt
F = math.exp(-0.5772156649) * (2 * u - u * np.log(u) - 1)
ax[1].plot(tt, F, color=INK, lw=1.5, label=r"Dickman: $F(1/\theta) = e^{-\gamma}\int_0^{1/\theta}\rho(t)\,dt$")
for tau, col, lab in [("1.0", S1, "measured, heavy = weight > h"), ("0.125", S2, "measured, heavy = weight > h/8")]:
    th, sh = [], []
    for t in ["0.5", "0.6", "0.667", "0.75", "0.85"]:
        d = json.load(open(f"step2_light_theta{t}.json"))
        th.append(d["theta"]); sh.append(d["rows"][-1]["tau"][tau]["global_heavy_share"])
    ax[1].plot(th, sh, "o", color=col, ms=7, mec="white", mew=1.5, label=lab)
for v, lab in [(0.5, "Cramér"), (2 / 3, "RH"), (12 / 17, "Huxley")]:
    ax[1].axvline(v, color=MUTED, lw=0.8, ls=(0, (2, 3)))
    ax[1].text(v + 0.006, 0.505, lab, color=MUTED, fontsize=8, rotation=90, va="bottom")
ax[1].set_xlim(0.48, 1.0); ax[1].set_ylim(0.5, 1.0)
ax[1].set_xlabel("θ (core = primes below h^(−θ))")
ax[1].set_ylabel("share of the core's mass in heavy atoms")
ax[1].set_title("Heavy atoms carry most of the core", color=INK, fontsize=10.5, loc="left")
ax[1].legend(frameon=False, fontsize=8, loc="upper right")
fig.tight_layout(); fig.savefig("fig_light.png", dpi=200)
print("saved fig_light.png")
