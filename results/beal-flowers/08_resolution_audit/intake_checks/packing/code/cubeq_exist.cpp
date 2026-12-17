// C7^{strong 3} via 7 layers (third coordinate). Layer i = set of 2D anchors at height i.
// Constraints: each layer independent in C7^{strong 2}; layers i,i+1 (cyclic mod 7) have no
// equal-or-confusable projections. Non-adjacent layers unconstrained.
// For a profile (s_0..s_6) with a zero deficit at pair (0,1), L0 u L1 is a maximum 10-set of
// C7^{strong 2}; up to Aut(C7^{strong 2}) (applied to every layer) it is one of 3 reps.
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int q,n,A2; u64 N[64]; u64 ALL;
u64 perm(u64 L){u64 u=0;for(u64 t=L;t;t&=t-1)u|=N[__builtin_ctzll(t)];return ALL&~u;}
int prof[16]; u64 Lay[16]; long long visited[17]; bool found; bool stopAtFirst;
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
  if(i==q){found=true;return;}
  u64 P=perm(Lay[i-1]); if(i==q-1) P&=perm(Lay[0]);
  // forward check: next layer must be fillable
  if(!hasInd(P,prof[i])) return;
  pick(i,P,0,prof[i]);
}
int main(int argc,char**argv){
  stopAtFirst=true; q=atoi(argv[3]); A2=atoi(argv[4]); n=q*q; ALL=(1ULL<<n)-1;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){int dx=((a/q-b/q)%q+q)%q,dy=((a%q-b%q)%q+q)%q;
    if((dx<=1||dx==q-1)&&(dy<=1||dy==q-1)) N[a]|=1ULL<<b;}
  // read reps (3 lines of 10 vertex ids) and target N
  int target=atoi(argv[2]); vector<u64> reps; {ifstream f(argv[1]); string l; while(getline(f,l)){istringstream s(l);u64 m=0;int v;while(s>>v)m|=1ULL<<v; if(m) reps.push_back(m);}}
  // enumerate profiles with s_i+s_{i+1}<=10 cyclic, s_i<=10, sum==target
  vector<vector<int>> profs; vector<int> s(q);
  function<void(int,int)> gen=[&](int i,int sum){ if(i==q){ if(sum==target && s[q-1]+s[0]<=A2) profs.push_back(s); return;}
    for(int v=0;v<=A2;v++){ if(i>0&&s[i-1]+v>A2) break; s[i]=v; gen(i+1,sum+v);} };
  gen(0,0);
  // reduce by rotation/reversal; then rotate so that (0,1) is a zero-deficit pair
  set<vector<int>> canon; vector<vector<int>> todo;
  for(auto p:profs){ vector<int> best=p; bool ok=false; vector<int> rot;
    for(int r=0;r<q;r++)for(int rev=0;rev<2;rev++){ vector<int> t(q); for(int j=0;j<q;j++) t[j]= rev? p[(r-j+2*q)%q] : p[(r+j)%q];
      best=min(best,t); if(!ok && t[0]+t[1]==A2){ok=true;rot=t;} }
    if(!ok){printf("  (profile without zero deficit skipped: only valid for an existence search)\n"); continue;}
    if(canon.insert(best).second) todo.push_back(rot); }
  printf("N=%d: %zu profiles, %zu up to rotation/reversal\n",target,profs.size(),todo.size());
  bool any=false;
  for(auto p:todo){ for(int j=0;j<q;j++) prof[j]=p[j]; found=false; memset(visited,0,sizeof visited);
    for(u64 R:reps){ vector<int> el; for(u64 t=R;t;t&=t-1) el.push_back(__builtin_ctzll(t));
      for(int m=0;m<(1<<A2) && !(found&&stopAtFirst);m++){ if(__builtin_popcount(m)!=prof[0]) continue;
        u64 a=0; for(int k=0;k<A2;k++) if(m>>k&1) a|=1ULL<<el[k]; Lay[0]=a; Lay[1]=R&~a; layer(2);} 
      if(found) break; }
    printf("profile"); for(int j=0;j<q;j++) printf(" %d",prof[j]); printf(" : %s  visited:",found?"FOUND":"none");
    for(int j=2;j<=q;j++) printf(" %lld",visited[j]); printf("\n");
    if(found){ any=true; printf("packing:"); for(int z=0;z<q;z++) for(u64 t=Lay[z];t;t&=t-1){int v=__builtin_ctzll(t); printf(" (%d,%d,%d)",v/q,v%q,z);} printf("\n");
      if(atoi(argv[5])) break; }
  }
  printf("RESULT N=%d: %s\n",target, any?"exists":"no packing in any profile");
}
