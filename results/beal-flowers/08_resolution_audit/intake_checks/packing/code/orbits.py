# Orbits of the maximum independent 10-sets of C7^{strong 2} under several groups.
import sys, itertools
q=7
sets=[frozenset((v//q, v%q) for v in map(int,l.split())) for l in open(sys.argv[1])]
def conf(a,b): return all(((x-y)%q) in (0,1,q-1) for x,y in zip(a,b))
assert all(not conf(a,b) for S in sets for a,b in itertools.combinations(S,2)) and all(len(S)==10 for S in sets)
def maps(swap, refl, trans):
    out=[]
    for s in ([0,1] if swap else [0]):
        for e1 in ([1,-1] if refl else [1]):
            for e2 in ([1,-1] if refl else [1]):
                for t1 in (range(q) if trans else [0]):
                    for t2 in (range(q) if trans else [0]):
                        def f(p,s=s,e1=e1,e2=e2,t1=t1,t2=t2):
                            x,y=(p[1],p[0]) if s else p
                            return ((e1*x+t1)%q,(e2*y+t2)%q)
                        out.append(f)
    return out
# also check each map is an automorphism of the graph
def orbits(G):
    S=set(sets); res=[]
    while S:
        s=S.pop(); orb={frozenset(map(g,s)) for g in G}
        assert orb<=set(sets)
        S-=orb; res.append(len(orb))
    return sorted(res,reverse=True)
for name,args in [("translations only (order 49)",(0,0,1)),("translations + coordinate reflections (order 196)",(0,1,1)),
                  ("translations + swap (order 98)",(1,0,1)),("translations + reflections + swap = Aut(C7)wrS2 (order 392)",(1,1,1))]:
    G=maps(*args); print(f"{name}: |G|={len(G)} orbit sizes={orbits(G)}")
# Optional: also multiplication by units (NOT graph automorphisms) for contrast
print("total maximum sets:",len(sets))
