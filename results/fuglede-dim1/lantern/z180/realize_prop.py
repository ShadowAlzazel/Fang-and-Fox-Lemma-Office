"""Stage 2 for a single N with propagation (used for Z_180).

Suspicious shadows S (omega_S != k0(S) or not T2(S)) with k0(S) | omega_S are grouped by k = omega_S
and processed by increasing |S|. Relaxed model R(k,S): |A| = k, 0 in A, shadow(A) contains S.
  * R infeasible  -> every suspicious S' >= S with the same k is closed too (more constraints).
  * R feasible with solution A -> A is spectral (omega_{S_A} >= omega_S = k = |A| >= omega_{S_A});
    record S_A; if S_A is suspicious, A is a spectral set that fails T1/T2: COUNTEREXAMPLE CANDIDATE.
    Otherwise solve the exact model E(k,S) (shadow exactly S): infeasible -> closed; feasible ->
    COUNTEREXAMPLE CANDIDATE.
Everything is logged; UNKNOWN (time limit) cases are listed for a second pass.
"""
import sys, time, json
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
from shadow import shadow
from realize import solve, rem_table
from shadows import Shadows

N = int(sys.argv[1]); limit = float(sys.argv[2]) if len(sys.argv) > 2 else 120
sh = Shadows(N); D = sh.D; tables = {d: rem_table(d) for d in D}
sus = set(sh.suspicious())
todo = {}
for m in sus:
    k = sh.om[m]
    if k % sh.k0(m) == 0:
        todo.setdefault(k, []).append(m)
stats = {"N": N, "shadows": 1 << len(D), "suspicious": len(sus), "to_check": sum(map(len, todo.values())),
         "relaxed_calls": 0, "exact_calls": 0, "closed_by_propagation": 0, "candidates": [], "unknown": []}
print(json.dumps({k: v for k, v in stats.items() if not isinstance(v, list)}), "sizes:", sorted((k, len(v)) for k, v in todo.items()), flush=True)
t0 = time.time()
for k in sorted(todo):
    ms = sorted(todo[k], key=lambda m: (bin(m).count("1"), m))
    closed = set()
    for m in ms:
        if m in closed:
            continue
        S = set(sh.S_of(m))
        stats["relaxed_calls"] += 1
        st, A = solve(N, k, S, D, tables, exact=False, limit=limit)
        if st == "INFEASIBLE":
            sup = [m2 for m2 in ms if m2 not in closed and (m2 & m) == m]
            stats["closed_by_propagation"] += len(sup) - 1
            closed.update(sup)
            continue
        if A:
            SA = shadow(A, N); mA = sh.mask_of(SA)
            if mA in sus:
                stats["candidates"].append({"k": k, "S": sorted(SA), "A": A, "how": "relaxed"})
                print("CANDIDATE (relaxed)", k, sorted(SA), A, flush=True)
        stats["exact_calls"] += 1
        st2, A2 = solve(N, k, S, D, tables, exact=True, limit=limit)
        if st2 == "INFEASIBLE":
            closed.add(m)
        elif A2:
            stats["candidates"].append({"k": k, "S": sorted(S), "A": A2, "how": "exact"})
            print("CANDIDATE (exact)", k, sorted(S), A2, flush=True)
            closed.add(m)
        else:
            stats["unknown"].append({"k": k, "S": sorted(S), "relaxed": st, "exact": st2})
            print("UNKNOWN", k, sorted(S), st, st2, flush=True)
    print(f"k={k}: {len(ms)} shadows done; calls so far relaxed {stats['relaxed_calls']}, exact {stats['exact_calls']}; {time.time()-t0:.0f}s", flush=True)
stats["seconds"] = round(time.time() - t0)
json.dump(stats, open(f"prop_{N}.json", "w"))
print("DONE", json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in stats.items()}), flush=True)
