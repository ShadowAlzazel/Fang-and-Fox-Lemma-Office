"""Stage 2: is a suspicious (k, S) realized by some A in Z_N with |A| = k and shadow exactly S?

Exact integer model (CP-SAT): x_a in {0,1}, x_0 = 1 (translate so 0 is in A), sum x = k;
for d in S: A(X) mod Phi_d(X) = 0 (phi(d) integer equations);
for d not in S: A(X) mod Phi_d(X) != 0 (some coordinate nonzero).
First a relaxed model without the != constraints (shadow contains S); if that is infeasible the
case is closed. A realized suspicious shadow would be a spectral set that fails T1 or T2.
"""
import sys, time, json
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
from shadow import cyclotomic
from ortools.sat.python import cp_model
from shadows import Shadows

def rem_table(d):
    phi = cyclotomic(d); k = len(phi) - 1
    rows = []
    for r in range(d):
        v = [0] * (r + 1); v[r] = 1
        for i in range(len(v) - 1, k - 1, -1):  # reduce mod monic Phi_d
            c = v[i]
            if c:
                for j in range(k + 1):
                    v[i - k + j] -= c * phi[j]
        rows.append((v + [0] * k)[:k])
    return rows

def solve(N, k, S, D, tables, exact, limit):
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{a}") for a in range(N)]
    m.Add(x[0] == 1)
    m.Add(sum(x) == k)
    for d in D:
        T = tables[d]
        exprs = [sum(T[a % d][i] * x[a] for a in range(N) if T[a % d][i]) for i in range(len(T[0]))]
        if d in S:
            for e in exprs:
                m.Add(e == 0)
        elif exact:
            bs = []
            for i, e in enumerate(exprs):
                b = m.NewBoolVar(f"nz{d}_{i}"); m.Add(e != 0).OnlyEnforceIf(b); bs.append(b)
            m.AddBoolOr(bs)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = limit; s.parameters.num_workers = 8
    st = s.Solve(m)
    A = [a for a in range(N) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) and s.Value(x[a])]
    return s.StatusName(st), A

def run(N, limit=60, out=None):
    sh = Shadows(N); D = sh.D
    tables = {d: rem_table(d) for d in D}
    sus = sh.suspicious()
    res = {"N": N, "shadows": 1 << len(D), "suspicious": len(sus), "k0_divides": 0, "closed_relaxed": 0,
           "closed_exact": 0, "realized": [], "unknown": []}
    t0 = time.time()
    for mm in sus:
        S = set(sh.S_of(mm)); k = sh.om[mm]
        if k % sh.k0(mm):
            continue
        res["k0_divides"] += 1
        st, A = solve(N, k, S, D, tables, exact=False, limit=limit)
        if st == "INFEASIBLE":
            res["closed_relaxed"] += 1; continue
        st, A = solve(N, k, S, D, tables, exact=True, limit=limit)
        if st == "INFEASIBLE":
            res["closed_exact"] += 1
        elif A:
            res["realized"].append({"S": sorted(S), "k": k, "A": A})
            print("REALIZED", N, k, sorted(S), A, flush=True)
        else:
            res["unknown"].append({"S": sorted(S), "k": k, "status": st})
            print("UNKNOWN", N, k, sorted(S), st, flush=True)
    res["seconds"] = round(time.time() - t0)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()}), flush=True)
    if out:
        json.dump(res, open(out, "w"))
    return res

if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        run(N, out=f"realize_{N}.json")
