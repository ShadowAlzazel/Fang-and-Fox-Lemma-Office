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
