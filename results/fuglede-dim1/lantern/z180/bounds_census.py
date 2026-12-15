"""Candidate pairs for the dense levels without exact clique numbers.
Levels <= L0 have exact omega (checkpoint). Above, lb(S) = max over one-smaller subsets (exact or lower
bounds, valid by monotonicity) and ub(S) = min(#vertices + 1, floor(N / lb(S^c))) by the clique-coclique
bound (vertex-transitive graph; alpha(G_S) = omega(G_{S^c}) >= lb(S^c)).
A spectral set with shadow S has size omega_S in [lb, ub], divisible by k0(S). Candidate sizes: those
multiples of k0 in [lb, ub]; a candidate is suspicious if k != k0 or T2 fails."""
import json, math, sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from shadows import Shadows
N = 180
L0 = int(open("om_180.level").read())          # last exact level in the checkpoint
sh = Shadows(N, "om_180.ckpt")
D = sh.D; M = 1 << len(D); full = M - 1
lb = list(sh.om)                      # exact for popcount <= L0
exact = [bin(m).count("1") <= L0 for m in range(M)]
order = {t: N // math.gcd(t, N) for t in range(1, N)}
cnt_by_d = {d: sum(1 for t in range(1, N) if order[t] == d) for d in D}
pairs, per_level = [], {}
for pc in range(0, len(D) + 1):
    for m in range(M):
        if bin(m).count("1") != pc: continue
        S = sh.S_of(m)
        if not exact[m]:
            lb[m] = max([lb[m ^ (1 << b)] for b in range(len(D)) if m >> b & 1] + [1])
        nv = sum(cnt_by_d[d] for d in S)
        ub = nv + 1
        c = full ^ m
        if bin(c).count("1") < pc or exact[c]:
            ub = min(ub, N // lb[c])
        if exact[m]:
            ub = lb[m]
        k0 = sh.k0(m); t2 = sh.t2(m)
        K = [k for k in range(lb[m], ub + 1) if k % k0 == 0]
        sus = [k for k in K if k != k0 or not t2]
        if pc > L0:
            lv = per_level.setdefault(pc, {"shadows": 0, "pairs": 0, "shadows_with_pairs": 0})
            lv["shadows"] += 1; lv["pairs"] += len(sus); lv["shadows_with_pairs"] += bool(sus)
            pairs += [(m, k) for k in sus]
print(json.dumps(per_level, indent=0))
print("total suspicious (shadow, size) pairs on levels", L0 + 1, "to", len(D), ":", len(pairs))
json.dump({"pairs": pairs, "lb": lb}, open("bounds_pairs_180.json", "w"))
