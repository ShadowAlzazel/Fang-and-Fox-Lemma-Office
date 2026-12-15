"""Independent check of the C clique numbers: networkx max_weight_clique (unit weights) on the
shadow graph restricted to N(0), for a random sample of shadows plus all single-divisor shadows."""
import random, sys, time
from math import gcd
import networkx as nx
from shadows import Shadows
N = int(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
sh = Shadows(N); M = 1 << len(sh.D)
random.seed(3)
sample = sorted(set(random.sample(range(M), min(n, M)) + [1 << i for i in range(len(sh.D))] + [M - 1]))
order = {t: N // gcd(t, N) for t in range(1, N)}
bad = 0; t0 = time.time()
for m in sample:
    S = set(sh.S_of(m))
    V = [t for t in range(1, N) if order[t] in S]
    G = nx.Graph(); G.add_nodes_from(V)
    G.add_edges_from((u, v) for i, u in enumerate(V) for v in V[i + 1:] if order[(u - v) % N] in S)
    w = 1 + (nx.max_weight_clique(G, weight=None)[1] if V else 0)
    if w != sh.om[m]:
        bad += 1; print("MISMATCH", m, sorted(S), w, sh.om[m], flush=True)
print(f"N={N}: {len(sample)} shadows checked independently, mismatches {bad} ({time.time()-t0:.0f}s)")
