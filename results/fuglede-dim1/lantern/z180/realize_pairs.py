"""Stage 2 over explicit (shadow, size) pairs; resumable, every decision journaled (fsync).

A pair (S, k) is suspicious: some spectral set with shadow S could have size k, and (k, S) fails T1 or T2.
For each k (by increasing |S|): relaxed model R(k,S) (|A| = k, 0 in A, shadow(A) contains S).
  R infeasible -> every pair (S', k) with S' >= S is closed too.
  R feasible   -> exact model E(k,S) (shadow exactly S): infeasible closes the pair; feasible = CANDIDATE
                  (a set with shadow S and size k; then omega_S decides whether it is a counterexample).
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from realize import solve, rem_table
from shadows import Shadows

N = int(sys.argv[1]); limit = float(sys.argv[2]) if len(sys.argv) > 2 else 120
shard = int(sys.argv[3]) if len(sys.argv) > 3 else 0; nshards = int(sys.argv[4]) if len(sys.argv) > 4 else 1
pairs_file = f"pairs_{N}.json"; journal = f"pairs_{N}.s{shard}of{nshards}.jsonl"
sh = Shadows(N, os.devnull) if False else None
from shadows import divisors
D = divisors(N)[1:]; tables = {d: rem_table(d) for d in D}
pairs = [tuple(p) for p in json.load(open(pairs_file))["pairs"]]
done = {}
if os.path.exists(journal):
    for line in open(journal):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if r.get("result") != "unknown":
            for m in r.get("masks", [r["m"]]):
                done[(m, r["k"])] = r["result"]
jf = open(journal, "a")
def record(**r):
    jf.write(json.dumps(r) + "\n"); jf.flush(); os.fsync(jf.fileno())
def S_of(m): return {d for i, d in enumerate(D) if m >> i & 1}
byk = {}
for m, k in pairs:
    byk.setdefault(k, []).append(m)
# balanced, deterministic assignment of whole k-groups to shards (propagation stays inside a group)
load = [0] * nshards; owner = {}
for k in sorted(byk, key=lambda k: (-len(byk[k]), k)):
    i = min(range(nshards), key=lambda j: (load[j], j)); owner[k] = i; load[i] += len(byk[k])
byk = {k: v for k, v in byk.items() if owner[k] == shard}
pairs = [(m, k) for k, ms in byk.items() for m in ms]
print(json.dumps({"N": N, "pairs": len(pairs), "already_decided": sum(1 for p in pairs if p in done)}), flush=True)
t0 = time.time(); calls = 0
for k in sorted(byk):
    ms = sorted(set(byk[k]), key=lambda m: (bin(m).count("1"), m))
    for m in ms:
        if (m, k) in done: continue
        S = S_of(m)
        st, A = solve(N, k, S, D, tables, exact=False, limit=limit); calls += 1
        if st == "INFEASIBLE":
            sup = [m2 for m2 in ms if (m2, k) not in done and (m2 & m) == m]
            for m2 in sup: done[(m2, k)] = "relaxed_infeasible"
            record(k=k, m=m, masks=sup, result="relaxed_infeasible"); continue
        st2, A2 = solve(N, k, S, D, tables, exact=True, limit=limit); calls += 1
        if st2 == "INFEASIBLE":
            done[(m, k)] = "exact_infeasible"; record(k=k, m=m, result="exact_infeasible")
        elif A2:
            done[(m, k)] = "candidate"; record(k=k, m=m, result="candidate", S=sorted(S), A=A2)
            print("CANDIDATE", k, sorted(S), A2, flush=True)
        else:
            record(k=k, m=m, result="unknown", relaxed=st, exact=st2, limit=limit)
            print("UNKNOWN", k, sorted(S), st, st2, flush=True)
    print(f"k={k}: {len(ms)} shadows; decided {sum(1 for x in ms if (x, k) in done)}; solver calls {calls}; {time.time()-t0:.0f}s", flush=True)
res = {}
for v in done.values(): res[v] = res.get(v, 0) + 1
undecided = [p for p in pairs if p not in done]
summary = {"N": N, "shard": f"{shard}/{nshards}", "pairs": len(pairs), "decided": res, "undecided": len(undecided), "seconds_this_run": round(time.time() - t0)}
json.dump(summary, open(f"pairs_{N}.s{shard}of{nshards}.summary.json", "w"))
print("DONE" if not undecided else "INCOMPLETE", json.dumps(summary), flush=True)
