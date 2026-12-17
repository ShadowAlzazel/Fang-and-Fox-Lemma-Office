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
