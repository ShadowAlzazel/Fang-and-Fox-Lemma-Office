"""Second solver: re-check relaxed infeasibility (|A| = k, 0 in A, Phi_d | A for d in S) with HiGHS
(scipy.optimize.milp) on a random sample of shadows that CP-SAT closed. Integer data, small coefficients."""
import json, random, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
from realize import rem_table, solve
from shadows import Shadows

def highs_relaxed(N, k, S, tables):
    rows, lo, hi = [], [], []
    rows.append([1] * N); lo.append(k); hi.append(k)
    e0 = [0] * N; e0[0] = 1; rows.append(e0); lo.append(1); hi.append(1)
    for d in S:
        T = tables[d]
        for i in range(len(T[0])):
            rows.append([T[a % d][i] for a in range(N)]); lo.append(0); hi.append(0)
    res = milp(c=np.zeros(N), constraints=LinearConstraint(np.array(rows, dtype=float), lo, hi),
               integrality=np.ones(N), bounds=Bounds(0, 1), options={"time_limit": 300})
    return res.status  # 0 optimal (feasible), 2 infeasible, 1 time limit

N = int(sys.argv[1]); n = int(sys.argv[2])
sh = Shadows(N); tables = {d: rem_table(d) for d in sh.D}
sus = [m for m in sh.suspicious() if sh.om[m] % sh.k0(m) == 0]
random.seed(5); sample = random.sample(sus, min(n, len(sus)))
agree = disagree = 0
for m in sample:
    S = set(sh.S_of(m)); k = sh.om[m]
    st, _ = solve(N, k, S, sh.D, tables, exact=False, limit=120)
    h = highs_relaxed(N, k, S, tables)
    ok = (st == "INFEASIBLE") == (h == 2)
    agree += ok; disagree += (not ok)
    if not ok: print("DISAGREE", N, k, sorted(S), st, h, flush=True)
print(f"N={N}: relaxed model on {len(sample)} suspicious shadows: CP-SAT and HiGHS agree on {agree}, disagree on {disagree}")
