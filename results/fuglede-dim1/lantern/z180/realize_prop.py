"""Stage 2 for a single N (used for Z_180): resumable, every decision saved as it is made.

Suspicious shadows S (omega_S != k0(S) or not T2(S)) with k0(S) | omega_S are grouped by k = omega_S
and processed by increasing |S|. Relaxed model R(k,S): |A| = k, 0 in A, shadow(A) contains S.
  * R infeasible  -> every suspicious S' >= S with the same k is closed too (more constraints).
  * R feasible with solution A -> A is spectral (omega_{S_A} >= omega_S = k = |A| >= omega_{S_A});
    if S_A is suspicious, A is a spectral set failing T1/T2: CANDIDATE. Then the exact model
    E(k,S) (shadow exactly S): infeasible -> closed; feasible -> CANDIDATE.
Each decision is appended (and fsynced) to prop_<N>.jsonl; on restart those shadows are skipped.
UNKNOWN (time limit) cases are saved too and retried on a later run with a longer limit.
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from shadow import shadow
from realize import solve, rem_table
from shadows import Shadows

N = int(sys.argv[1]); limit = float(sys.argv[2]) if len(sys.argv) > 2 else 120
sh = Shadows(N); D = sh.D; tables = {d: rem_table(d) for d in D}
journal = f"prop_{N}.jsonl"
done = {}
if os.path.exists(journal):
    for line in open(journal):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue  # a line cut by a crash
        if r.get("result") != "unknown":
            for m in r.get("masks", [r.get("m")]):
                done[m] = r["result"]
jf = open(journal, "a")

def record(**r):
    jf.write(json.dumps(r) + "\n"); jf.flush(); os.fsync(jf.fileno())

sus = set(sh.suspicious())
todo = {}
for m in sus:
    k = sh.om[m]
    if k % sh.k0(m) == 0:
        todo.setdefault(k, []).append(m)
total = sum(map(len, todo.values()))
print(json.dumps({"N": N, "shadows": 1 << len(D), "suspicious": len(sus), "to_check": total,
                  "already_decided": sum(1 for ms in todo.values() for m in ms if m in done)}), flush=True)
t0 = time.time(); calls = 0
for k in sorted(todo):
    ms = sorted(todo[k], key=lambda m: (bin(m).count("1"), m))
    for m in ms:
        if m in done:
            continue
        S = set(sh.S_of(m))
        st, A = solve(N, k, S, D, tables, exact=False, limit=limit); calls += 1
        if st == "INFEASIBLE":
            sup = [m2 for m2 in ms if m2 not in done and (m2 & m) == m]
            for m2 in sup:
                done[m2] = "relaxed_infeasible"
            record(k=k, m=m, masks=sup, result="relaxed_infeasible")
            continue
        if A:
            SA = shadow(A, N); mA = sh.mask_of(SA)
            if mA in sus:
                record(k=k, m=m, result="candidate", how="relaxed", S=sorted(SA), A=A)
                print("CANDIDATE (relaxed)", k, sorted(SA), A, flush=True)
        st2, A2 = solve(N, k, S, D, tables, exact=True, limit=limit); calls += 1
        if st2 == "INFEASIBLE":
            done[m] = "exact_infeasible"; record(k=k, m=m, result="exact_infeasible")
        elif A2:
            done[m] = "candidate"; record(k=k, m=m, result="candidate", how="exact", S=sorted(S), A=A2)
            print("CANDIDATE (exact)", k, sorted(S), A2, flush=True)
        else:
            record(k=k, m=m, result="unknown", relaxed=st, exact=st2, limit=limit)
            print("UNKNOWN", k, sorted(S), st, st2, flush=True)
    print(f"k={k}: {len(ms)} shadows; decided {sum(1 for x in ms if x in done)}; solver calls this run {calls}; {time.time()-t0:.0f}s", flush=True)
res = {}
for v in done.values():
    res[v] = res.get(v, 0) + 1
undecided = [m for ms in todo.values() for m in ms if m not in done]
summary = {"N": N, "suspicious": len(sus), "to_check": total, "decided": res, "undecided": len(undecided), "seconds_this_run": round(time.time() - t0)}
json.dump(summary, open(f"prop_{N}.json", "w"))
print("DONE" if not undecided else "INCOMPLETE", json.dumps(summary), flush=True)
