# Independent checks of 3D witnesses: pairwise nonconfusability AND tile-occupancy disjointness.
import itertools, json, re, sys
def check(pts,q,k=3):
    pts=[tuple(p) for p in pts]
    assert len(set(pts))==len(pts)
    conf=lambda a,b: all(((x-y)%q) in (0,1,q-1) for x,y in zip(a,b))
    pair_ok=all(not conf(a,b) for a,b in itertools.combinations(pts,2))
    occ={}
    for p in pts:
        for e in itertools.product((0,1),repeat=k):
            c=tuple((x+d)%q for x,d in zip(p,e)); occ[c]=occ.get(c,0)+1
    return len(pts), pair_ok, len(occ), max(occ.values())
mine=[tuple(map(int,t)) for t in re.findall(r'\((\d+),(\d+),(\d+)\)',open(sys.argv[1]).read())]
print("my 33-witness: size, pairwise-nonconfusable, distinct occupied cells, max multiplicity =",check(mine,7))
d=json.load(open(sys.argv[2]))
print("README/JSON 33-witness (data only):",check(d['cube_optimal_packing'],7))
c5=[(0,0,1),(1,2,1),(2,4,1),(3,1,1),(4,3,1),(0,0,3),(1,2,3),(2,4,3),(3,1,3),(4,3,3)]
print("C5^3 10-witness:",check(c5,5))
# Brute-force |Aut(C7 x C7 strong)|: count graph automorphisms fixing nothing a priori (backtracking).
q=7; V=[(x,y) for x in range(q) for y in range(q)]
adj={v:{w for w in V if w!=v and all(((a-b)%q) in (0,1,q-1) for a,b in zip(v,w))} for v in V}
order=[]; seen=set(); 
from collections import deque
dq=deque([V[0]]); seen.add(V[0])
while dq:
    v=dq.popleft(); order.append(v)
    for w in sorted(adj[v]):
        if w not in seen: seen.add(w); dq.append(w)
cnt=0
def bt(i,mp,used):
    global cnt
    if i==len(order): cnt+=1; return
    v=order[i]
    for w in V:
        if w in used: continue
        if all(((mp[u] in adj[w]) == (u in adj[v])) for u in order[:i]):
            mp[v]=w; used.add(w); bt(i+1,mp,used); used.discard(w); del mp[v]
bt(0,{},set())
print("|Aut(C7 strong C7)| by brute force =",cnt)
