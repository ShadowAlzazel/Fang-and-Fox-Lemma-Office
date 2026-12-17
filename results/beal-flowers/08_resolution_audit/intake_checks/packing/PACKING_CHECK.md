# Packing check: seven-cycle boundary packing (independent recomputation)

Independent check of `results/seven-cycle-packing/README.md` claims. The package's own
`*.py` files were **not run or imported**; only `README.md` and `packing_results.json` were read (the JSON was
used only as data, to compare numbers and to re-check its 33-point witness). All code below was written from
scratch: C++ (g++ -O2, 64-bit bitmasks) and Python 3 standard library. Every computation is exact
(exhaustive enumeration / exhaustive backtracking; no sampling, no floating point).

Conventions: vertex `(x,y)` of C7⊠C7 is bit `7x+y`. Two distinct words are confusable iff every coordinate
differs by 0 or ±1 mod q. N[v] = closed neighbourhood (v and its 8 confusable neighbours in 2D).

## Results

| # | Claim (README) | My result | Match |
|---|---|---|---|
| 1a | α(C5^⊠2)=5 | α=5 (exhaustive enumeration of all independent sets; 10 maximum sets) | ✅ |
| 1b | α(C7^⊠2)=10 | α=10 (exhaustive; size distribution 1,49,980,10388,63553,229908,486668,576856,346381,81095,980) | ✅ |
| 2a | 229,908 five-tile layers | 229,908 independent 5-sets | ✅ |
| 2b | 176,302 distinct permitted sets | 176,302 | ✅ |
| 2c | 60,760 layers admit a five-tile neighbour | 60,760 | ✅ |
| 2d | (JSON) permitted-set sizes with both outcomes = 8–16, 18 | same: 8,9,…,16,18 (17 and 7 only "yes") | ✅ |
| 3a | A and B each leave 18 permitted anchors | A: 18, B: 18 | ✅ |
| 3b | A admits no independent 5-set in its permitted set | max independent set in permitted(A) = 4 | ✅ |
| 3c | B admits one; {(3,4),(4,1),(4,6),(5,3),(6,5)} is a valid neighbour | max = 5; given set is independent and ⊂ permitted(B) | ✅ |
| 3d | permitted(A) = strip {4,5}×Z/7 ∪ square {2,3}×{4,5} | exactly those 18 cells | ✅ |
| 4a | 980 maximum independent 10-sets | 980 | ✅ |
| 4b | orbits 392, 392, 196 | group of order 392 = translations × (x→±x per coordinate) × coordinate swap = Aut(C7)≀S2 gives [392,392,196] | ✅ |
| 4c | (which group) | translations only: 20×49; transl.+reflections (196): [196×4, 98×2]; transl.+swap (98): 10×98. Only the full order-392 group reproduces the claim. Brute-force backtracking confirms \|Aut(C7⊠C7)\|=392, so this is the full automorphism group. | ✅ |
| 5a | a 33-set in C7^⊠3 exists | found my own 33-set (profile 3,7,3,7,3,6,4); pairwise nonconfusable; 264 distinct torus cells, max multiplicity 1 | ✅ |
| 5b | α(C7^⊠3)=33 (no 34, 35) | exhaustive layer search: no packing for any of the 4 (N=34) / 1 (N=35) profiles up to rotation/reversal, all 3 orbit reps, all partitions; total run ≈6 s | ✅ |
| 5c | (JSON) 33-witness is valid | re-checked as data: 33 points, pairwise nonconfusable, 264 cells disjoint | ✅ |

### Interpretation of "permitted set" (claim 2)

Permitted(L) = { y ∈ (Z/7)² : y ∉ L and y nonconfusable with every anchor of L } = complement of ⋃_{x∈L} N[x]
(anchors x+{−1,0,1}²). In the layered 3D picture this is exactly the set of positions allowed for the next layer,
since anchors in adjacent layers clash iff their projections are equal or confusable. "Admits a five-tile neighbour"
= permitted(L) contains an independent 5-set of C7⊠C7. This interpretation reproduces 229,908 / 176,302 / 60,760
exactly, and also A/B = 18/18 with the README's strip-plus-square description. (Because the condition "nonconfusable"
already excludes y∈L, the alternative "anchors that can be added to L in the same plane" is the same set.)

### Cube (claim 5) — method and soundness notes

* Layers L_z (z = third coordinate). Constraints: each L_z independent in C7⊠C7; L_z, L_{z+1 mod 7} have no
  equal-or-confusable projections. Hence |L_z|+|L_{z+1}| ≤ 10 and N ≤ 35. With deficits d_z = 10−s_z−s_{z+1},
  Σd = 70−2N, so N≥34 forces ≥5 zero deficits. A zero-deficit pair makes L_z ∪ L_{z+1} a maximum 10-set, which up to
  Aut(C7⊠C7) (applied to all layers at once — this preserves all constraints) is one of the 3 orbit representatives.
  Profiles are reduced by rotation/reversal of z (also automorphisms). Then layers 2..6 are enumerated exhaustively
  inside the permitted sets, with layer 6 also inside permitted(L_0).
* My profile classes at N=34 are (4,6,4,6,4,6,4), (4,6,4,6,4,5,5), (4,6,4,5,5,5,5), (5,5,5,5,5,5,4) — the same four
  classes as the JSON (its (5,5,5,5,4,6,4) is a rotation of my third). N=35: only (5,…,5).
* Self-test of the same code on q=5: it reports no 11- or 12-packing in C5^⊠3 and finds a 10-packing, matching the
  classical α(C5^⊠3)=10. (For the q=5 existence run, profiles with no zero deficit were skipped, which is fine for
  existence only; the N=11,12 runs had every profile with a zero deficit, so they are exhaustive.)
* My level-2/3 visited counts coincide with the JSON's (756/5340 and 630/2871); deeper counts differ, as expected
  from different pruning (I forward-check that the next layer is fillable).

My 33-witness:
`(0,0,0) (0,2,0) (2,0,0) (1,4,1) (2,2,1) (3,4,1) (4,1,1) (4,6,1) (5,3,1) (6,5,1) (0,2,2) (1,6,2) (6,0,2) (0,4,3) (2,1,3) (2,3,3) (3,5,3) (4,0,3) (4,2,3) (5,4,3) (1,6,4) (6,1,4) (6,6,4) (0,3,5) (1,1,5) (2,3,5) (3,1,5) (3,6,5) (4,4,5) (1,5,6) (5,0,6) (5,2,6) (6,5,6)`

## Code

Files are in `intake_checks/packing/code/`. Build: `g++ -O2 -std=c++17 -o X X.cpp`.
`cubeq.cpp` is `cube.cpp` with q and α(C_q^⊠2) as runtime parameters (mechanical edits; used for the q=5 self-test
and re-run at q=7 giving the same 33/34/35 results); `cubeq_exist.cpp` additionally skips profiles without a
zero deficit (existence searches only).

### `sq.cpp`

```cpp
// Independent sets in C_q^{strong 2}; exact enumeration with 64-bit masks.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int q, n; vector<u64> closedN; // closed neighbourhood masks
long long cnt[64];
vector<vector<int>> maxsets; int target=-1;
vector<int> cur;
void rec(u64 cand){ // cand: vertices > last chosen, compatible
  cnt[cur.size()]++;
  if((int)cur.size()==target) maxsets.push_back(cur);
  while(cand){ int v=__builtin_ctzll(cand); cand&=cand-1;
    cur.push_back(v); rec(cand & ~closedN[v]); cur.pop_back(); }
}
int main(int argc,char**argv){
  q=atoi(argv[1]); target=argc>2?atoi(argv[2]):-1; n=q*q; closedN.assign(n,0);
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){int dx=((a/q-b/q)%q+q)%q, dy=((a%q-b%q)%q+q)%q;
    if((dx<=1||dx==q-1)&&(dy<=1||dy==q-1)) closedN[a]|=1ULL<<b;}
  u64 all=(n==64)?~0ULL:((1ULL<<n)-1);
  rec(all);
  int alpha=0; for(int k=0;k<64;k++) if(cnt[k]) alpha=k;
  printf("q=%d alpha=%d\n",q,alpha);
  for(int k=0;k<=alpha;k++) printf("  #independent sets of size %d: %lld\n",k,cnt[k]);
  if(target>0){ FILE*f=fopen(("max_q"+to_string(q)+".txt").c_str(),"w");
    for(auto&s:maxsets){for(int v:s)fprintf(f,"%d ",v);fprintf(f,"\n");} fclose(f);}
}
```

### `layers.cpp`

```cpp
// Five-tile layers in C7^{strong 2}: permitted sets and five-tile neighbours.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
const int q=7,n=49; u64 N[49];
int idx(int x,int y){return ((x%q+q)%q)*q+((y%q+q)%q);}
// max independent set size inside mask, capped at 'need' (returns true if >=need)
bool hasInd(u64 cand,int need){ if(need==0) return true; if(__builtin_popcountll(cand)<need) return false;
  while(cand){int v=__builtin_ctzll(cand); cand&=cand-1; if(hasInd(cand&~N[v],need-1)) return true;
    if(__builtin_popcountll(cand)<need) return false;} return false;}
vector<u64> layers; vector<int> cur;
void rec(u64 cand,u64 chosen){ if(cur.size()==5){layers.push_back(chosen);return;}
  while(cand){int v=__builtin_ctzll(cand);cand&=cand-1;cur.push_back(v);rec(cand&~N[v],chosen|1ULL<<v);cur.pop_back();}}
u64 permitted(u64 L){u64 u=0; for(u64 t=L;t;t&=t-1) u|=N[__builtin_ctzll(t)]; return ((1ULL<<n)-1)&~u;}
int main(){
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){int dx=((a/q-b/q)%q+q)%q,dy=((a%q-b%q)%q+q)%q;
    if((dx<=1||dx==q-1)&&(dy<=1||dy==q-1)) N[a]|=1ULL<<b;}
  rec((1ULL<<n)-1,0);
  printf("five-tile layers: %zu\n",layers.size());
  unordered_map<u64,int> res; // permitted mask -> has neighbour
  long long withNb=0; map<int,array<long long,2>> bycount;
  for(u64 L:layers){u64 P=permitted(L); auto it=res.find(P); int h;
    if(it==res.end()){h=hasInd(P,5);res[P]=h;} else h=it->second;
    withNb+=h; bycount[__builtin_popcountll(P)][h]++;}
  printf("distinct permitted sets: %zu\nlayers admitting a five-tile neighbour: %lld\n",res.size(),withNb);
  printf("permitted-count : [#layers without nb, #with nb]\n");
  for(auto&[c,a]:bycount) printf("  %2d : %lld %lld%s\n",c,a[0],a[1],(a[0]&&a[1])?"  <- both outcomes":"");
  // Claim 3
  auto mk=[&](vector<pair<int,int>> v){u64 m=0;for(auto[p,r]:v)m|=1ULL<<idx(p,r);return m;};
  u64 A=mk({{0,0},{0,2},{0,4},{2,0},{2,2}}), B=mk({{0,0},{0,2},{1,4},{2,0},{2,2}}), Nb=mk({{3,4},{4,1},{4,6},{5,3},{6,5}});
  auto isInd=[&](u64 S){for(u64 t=S;t;t&=t-1){int v=__builtin_ctzll(t); if(N[v]&S&~(1ULL<<v)) return false;} return true;};
  for(auto [name,L]: vector<pair<const char*,u64>>{{"A",A},{"B",B}}){u64 P=permitted(L);
    int mx=0; for(int k=1;k<=10;k++) if(hasInd(P,k)) mx=k;
    printf("%s: independent=%d permitted=%d maxIndInPermitted=%d admits5=%d  permitted cells:",name,isInd(L),__builtin_popcountll(P),mx,(int)hasInd(P,5));
    for(int v=0;v<n;v++) if(P>>v&1) printf(" (%d,%d)",v/q,v%q); printf("\n");}
  u64 PB=permitted(B); printf("neighbour for B: independent=%d subset_of_permitted(B)=%d size=%d\n",isInd(Nb),(Nb&~PB)==0,__builtin_popcountll(Nb));
}
```

### `orbits.py`

```python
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
```

### `reps.py`

```python
# One representative (lexicographically smallest) per orbit of the 980 maximum 10-sets under
# Aut(C7 strong C7) = translations x coordinate reflections x swap (order 392). Writes reps.txt.
import itertools, sys
q=7; sets=[frozenset(map(int,l.split())) for l in open(sys.argv[1])]
G=[]
for s,e1,e2,t1,t2 in itertools.product([0,1],[1,-1],[1,-1],range(q),range(q)):
    def f(v,s=s,e1=e1,e2=e2,t1=t1,t2=t2):
        x,y=divmod(v,q)
        if s:x,y=y,x
        return ((e1*x+t1)%q)*q+(e2*y+t2)%q
    G.append(f)
rem=set(sets);reps=[]
while rem:
    S=min(rem,key=sorted); orb={frozenset(map(g,S)) for g in G}; rem-=orb; reps.append(sorted(S))
open('reps.txt','w').write('\n'.join(' '.join(map(str,r)) for r in reps)+'\n'); print(reps)
```

### `cube.cpp`

```cpp
// C7^{strong 3} via 7 layers (third coordinate). Layer i = set of 2D anchors at height i.
// Constraints: each layer independent in C7^{strong 2}; layers i,i+1 (cyclic mod 7) have no
// equal-or-confusable projections. Non-adjacent layers unconstrained.
// For a profile (s_0..s_6) with a zero deficit at pair (0,1), L0 u L1 is a maximum 10-set of
// C7^{strong 2}; up to Aut(C7^{strong 2}) (applied to every layer) it is one of 3 reps.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
const int q=7,n=49; u64 N[49]; const u64 ALL=(1ULL<<49)-1;
u64 perm(u64 L){u64 u=0;for(u64 t=L;t;t&=t-1)u|=N[__builtin_ctzll(t)];return ALL&~u;}
int prof[7]; u64 Lay[7]; long long visited[8]; bool found; bool stopAtFirst;
bool hasInd(u64 cand,int need){ if(need==0) return true; if(__builtin_popcountll(cand)<need) return false;
  while(cand){int v=__builtin_ctzll(cand); cand&=cand-1; if(hasInd(cand&~N[v],need-1)) return true;
    if(__builtin_popcountll(cand)<need) return false;} return false;}
void layer(int i);
void pick(int i,u64 cand,u64 chosen,int need){
  if(found&&stopAtFirst) return;
  if(need==0){Lay[i]=chosen; layer(i+1); return;}
  if(__builtin_popcountll(cand)<need) return;
  while(cand){int v=__builtin_ctzll(cand);cand&=cand-1;
    pick(i,cand&~N[v],chosen|1ULL<<v,need-1); if(found&&stopAtFirst) return;
    if(__builtin_popcountll(cand)<need-1) return;}
}
void layer(int i){
  visited[i]++;
  if(i==7){found=true;return;}
  u64 P=perm(Lay[i-1]); if(i==6) P&=perm(Lay[0]);
  // forward check: next layer must be fillable
  if(!hasInd(P,prof[i])) return;
  pick(i,P,0,prof[i]);
}
int main(int argc,char**argv){
  stopAtFirst=true;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){int dx=((a/q-b/q)%q+q)%q,dy=((a%q-b%q)%q+q)%q;
    if((dx<=1||dx==q-1)&&(dy<=1||dy==q-1)) N[a]|=1ULL<<b;}
  // read reps (3 lines of 10 vertex ids) and target N
  int target=atoi(argv[2]); vector<u64> reps; {ifstream f(argv[1]); string l; while(getline(f,l)){istringstream s(l);u64 m=0;int v;while(s>>v)m|=1ULL<<v; if(m) reps.push_back(m);}}
  // enumerate profiles with s_i+s_{i+1}<=10 cyclic, s_i<=10, sum==target
  vector<array<int,7>> profs; array<int,7> s;
  function<void(int,int)> gen=[&](int i,int sum){ if(i==7){ if(sum==target && s[6]+s[0]<=10) profs.push_back(s); return;}
    for(int v=0;v<=10;v++){ if(i>0&&s[i-1]+v>10) break; s[i]=v; gen(i+1,sum+v);} };
  gen(0,0);
  // reduce by rotation/reversal; then rotate so that (0,1) is a zero-deficit pair
  set<array<int,7>> canon; vector<array<int,7>> todo;
  for(auto p:profs){ array<int,7> best=p; bool ok=false; array<int,7> rot;
    for(int r=0;r<7;r++)for(int rev=0;rev<2;rev++){ array<int,7> t; for(int j=0;j<7;j++) t[j]= rev? p[(r-j+14)%7] : p[(r+j)%7];
      best=min(best,t); if(!ok && t[0]+t[1]==10){ok=true;rot=t;} }
    if(!ok){printf("profile without zero deficit: skipping is NOT allowed\n"); return 1;}
    if(canon.insert(best).second) todo.push_back(rot); }
  printf("N=%d: %zu profiles, %zu up to rotation/reversal\n",target,profs.size(),todo.size());
  bool any=false;
  for(auto p:todo){ for(int j=0;j<7;j++) prof[j]=p[j]; found=false; memset(visited,0,sizeof visited);
    for(u64 R:reps){ vector<int> el; for(u64 t=R;t;t&=t-1) el.push_back(__builtin_ctzll(t));
      for(int m=0;m<1024 && !(found&&stopAtFirst);m++){ if(__builtin_popcount(m)!=prof[0]) continue;
        u64 a=0; for(int k=0;k<10;k++) if(m>>k&1) a|=1ULL<<el[k]; Lay[0]=a; Lay[1]=R&~a; layer(2);} 
      if(found) break; }
    printf("profile"); for(int j=0;j<7;j++) printf(" %d",prof[j]); printf(" : %s  visited:",found?"FOUND":"none");
    for(int j=2;j<=7;j++) printf(" %lld",visited[j]); printf("\n");
    if(found){ any=true; printf("packing:"); for(int z=0;z<7;z++) for(u64 t=Lay[z];t;t&=t-1){int v=__builtin_ctzll(t); printf(" (%d,%d,%d)",v/q,v%q,z);} printf("\n");
      if(target<=33) break; }
  }
  printf("RESULT N=%d: %s\n",target, any?"exists":"no packing in any profile");
}
```

### `verify.py`

```python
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
```

## Raw output

```
$ ./sq 5 5
q=5 alpha=5
  #independent sets of size 0: 1
  #independent sets of size 1: 25
  #independent sets of size 2: 200
  #independent sets of size 3: 600
  #independent sets of size 4: 575
  #independent sets of size 5: 10
$ ./sq 7 10
q=7 alpha=10
  #independent sets of size 0: 1
  #independent sets of size 1: 49
  #independent sets of size 2: 980
  #independent sets of size 3: 10388
  #independent sets of size 4: 63553
  #independent sets of size 5: 229908
  #independent sets of size 6: 486668
  #independent sets of size 7: 576856
  #independent sets of size 8: 346381
  #independent sets of size 9: 81095
  #independent sets of size 10: 980
$ ./layers
five-tile layers: 229908
distinct permitted sets: 176302
layers admitting a five-tile neighbour: 60760
permitted-count : [#layers without nb, #with nb]
   7 : 0 392
   8 : 4361 490  <- both outcomes
   9 : 10192 1176  <- both outcomes
  10 : 20090 784  <- both outcomes
  11 : 22344 6272  <- both outcomes
  12 : 29302 7154  <- both outcomes
  13 : 31360 12152  <- both outcomes
  14 : 24696 11760  <- both outcomes
  15 : 15876 10192  <- both outcomes
  16 : 9555 6468  <- both outcomes
  17 : 0 3528
  18 : 1372 392  <- both outcomes
A: independent=1 permitted=18 maxIndInPermitted=4 admits5=0  permitted cells: (2,4) (2,5) (3,4) (3,5) (4,0) (4,1) (4,2) (4,3) (4,4) (4,5) (4,6) (5,0) (5,1) (5,2) (5,3) (5,4) (5,5) (5,6)
B: independent=1 permitted=18 maxIndInPermitted=5 admits5=1  permitted cells: (3,4) (3,5) (4,0) (4,1) (4,2) (4,3) (4,4) (4,5) (4,6) (5,0) (5,1) (5,2) (5,3) (5,4) (5,5) (5,6) (6,4) (6,5)
neighbour for B: independent=1 subset_of_permitted(B)=1 size=5
$ python3 -I orbits.py max_q7.txt
translations only (order 49): |G|=49 orbit sizes=[49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49]
translations + coordinate reflections (order 196): |G|=196 orbit sizes=[196, 196, 196, 196, 98, 98]
translations + swap (order 98): |G|=98 orbit sizes=[98, 98, 98, 98, 98, 98, 98, 98, 98, 98]
translations + reflections + swap = Aut(C7)wrS2 (order 392): |G|=392 orbit sizes=[392, 392, 196]
total maximum sets: 980
$ ./cube reps.txt 33
N=33: 210 profiles, 20 up to rotation/reversal
profile 3 7 3 7 3 7 3 : none  visited: 360 1095 21536 62569 1335376 0
profile 3 7 3 7 3 6 4 : FOUND  visited: 2 12 225 773 678674 1
packing: (0,0,0) (0,2,0) (2,0,0) (1,4,1) (2,2,1) (3,4,1) (4,1,1) (4,6,1) (5,3,1) (6,5,1) (0,2,2) (1,6,2) (6,0,2) (0,4,3) (2,1,3) (2,3,3) (3,5,3) (4,0,3) (4,2,3) (5,4,3) (1,6,4) (6,1,4) (6,6,4) (0,3,5) (1,1,5) (2,3,5) (3,1,5) (3,6,5) (4,4,5) (1,5,6) (5,0,6) (5,2,6) (6,5,6)
RESULT N=33: exists
$ ./cube reps.txt 34
N=34: 28 profiles, 4 up to rotation/reversal
profile 4 6 4 6 4 6 4 : none  visited: 630 2871 27401 115604 1213445 0
profile 4 6 4 6 4 5 5 : none  visited: 630 2871 27401 115604 27013368 0
profile 4 6 4 5 5 5 5 : none  visited: 630 2871 628980 1391875 9681077 0
profile 5 5 5 5 5 5 4 : none  visited: 756 5340 30017 196263 1198690 0
RESULT N=34: no packing in any profile
$ ./cube reps.txt 35
N=35: 1 profiles, 1 up to rotation/reversal
profile 5 5 5 5 5 5 5 : none  visited: 756 5340 30017 196263 1198690 0
RESULT N=35: no packing in any profile
$ ./cubeq reps5.txt 11 5 5 1  /  12  (method self-test on C5^3)
RESULT N=11: no packing in any profile
RESULT N=12: no packing in any profile
$ ./cubeq_exist reps5.txt 10 5 5 1 | grep -v skipped
N=10: 126 profiles, 15 up to rotation/reversal
profile 0 5 0 5 0 : FOUND  visited: 1 1 1 1
packing: (0,0,1) (1,2,1) (2,4,1) (3,1,1) (4,3,1) (0,0,3) (1,2,3) (2,4,3) (3,1,3) (4,3,3)
RESULT N=10: exists
$ python3 -I verify.py witness33.txt packing_results.json
my 33-witness: size, pairwise-nonconfusable, distinct occupied cells, max multiplicity = (33, True, 264, 1)
README/JSON 33-witness (data only): (33, True, 264, 1)
C5^3 10-witness: (10, True, 80, 1)
|Aut(C7 strong C7)| by brute force = 392
$ cat reps.txt
0 2 11 14 16 25 29 34 38 47
0 2 11 14 23 25 34 36 38 47
0 2 11 15 20 24 28 33 37 46
```
