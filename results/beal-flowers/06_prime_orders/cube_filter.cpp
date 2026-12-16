// Independent primitive-input check for the bounded two-cube reduction.
// C++17, GCC/Clang with __int128. No floating point or external libraries.
// Build: g++ -std=c++17 -O3 cube_filter.cpp -o /tmp/beal_cube_filter
// Run: /tmp/beal_cube_filter --self-test ; /tmp/beal_cube_filter 112
// This finite computation assumes no global height theorem.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using I=std::int64_t; using W=__int128_t; using U=__uint128_t;

static void require(bool test,const char* msg){if(!test)throw std::runtime_error(msg);}
static I narrow(W n){require(n>=INT64_MIN&&n<=INT64_MAX,"signed overflow");return I(n);}
static U mod_power(U n,int k,U m){U r=1;for(int i=0;i<k;++i)r=r*n%m;return r;}
static U signed_mod(I n,I m){I r=n%m;return U(r<0?r+m:r);}

// (t+d*sqrt(-3))/2, with t=d modulo 2.
struct Quad {
 I t,d;
 Quad operator*(Quad b) const {
  W x=W(t)*b.t-3*W(d)*b.d, y=W(t)*b.d+W(d)*b.t;
  require(x%2==0&&y%2==0,"quadratic parity");
  return {narrow(x/2),narrow(y/2)};
 }
};
static Quad power(Quad x,int k){Quad r{2,0};for(int i=0;i<k;++i)r=r*x;return r;}
static U norm(Quad x){W n=W(x.t)*x.t+3*W(x.d)*x.d;require(n%4==0,"norm parity");return U(n/4);}
static bool below_power(U n,int k,U lim){U p=1;for(int i=0;i<k;++i){if(p>lim/n)return false;p*=n;}return true;}
static I norm_bound(int k,int bits){
 U lim=(U(1)<<bits)-1;I lo=1,hi=I(1)<<28;
 // At the largest supported bound 2^28 is already excluded for k=4.
 while(lo+1<hi){I mid=lo+(hi-lo)/2;if(below_power(U(mid),k,lim))lo=mid;else hi=mid;}
 require(below_power(U(lo),k,lim)&&!below_power(U(lo+1),k,lim),"norm endpoint");return lo;
}
struct Targets {
 static constexpr I modulus=65520; // 16*9*5*7*13; only an exact rejection filter.
 std::array<bool,modulus> residues{}; std::vector<I> values;
 explicit Targets(int k){
  U limit=U(1)<<60;
  for(U a=1;;++a){U p=1;for(int i=0;i<k&&p<limit;++i)p*=a;
   if(p>=limit)break;
   I n=I(p);values.push_back(n);residues[n%modulus]=true;}
 }
 bool contains(I n)const{return n>0&&residues[n%modulus]&&std::binary_search(values.begin(),values.end(),n);}
};
struct Count {I roots=0,eligible=0,positive=0,hits=0,nonzero=0,primitive=0,unit_checks=0;};
static constexpr std::array<Quad,6> units={Quad{2,0},{-2,0},{1,1},{1,-1},{-1,1},{-1,-1}};

static Count search(int bits,bool filter,bool check_every_unit,bool verbose){
 Count all;
 for(int k=4;k<=40;++k){
  const I bound=norm_bound(k,bits);Targets targets(k);Count row;
  for(I d=0;W(3)*d*d<=bound;++d){
   I first=std::max<I>(2,3*d);if((first-d)%2)++first;
   for(I t=first;W(t)*t+W(3)*d*d<=W(4)*bound;t+=2){
    ++row.roots;I a=(t+d)/2;
    bool eligible=std::gcd(a,d)==1&&t%3!=0;
    if(eligible)++row.eligible;
    if(filter&&!eligible&&!check_every_unit)continue;
    Quad base{t,d},p=power(base,k);
    require(norm(p)<(U(1)<<bits),"norm-power range");
    for(int j=0;j<=1;++j){Quad corrected=j?p*Quad{0,2}:p;
     for(Quad unit:units){Quad b=corrected*unit;
      require((b.d-b.t)%2==0&&(-b.t-b.d)%2==0,"base parity");
      I x=(b.d-b.t)/2,y=(-b.t-b.d)/2;
      bool primitive=std::gcd(x,y)==1;
      if(check_every_unit){require(primitive==eligible,"primitive-root equivalence");++row.unit_checks;}
      if(filter&&!eligible)continue;
      I S=narrow(W(x)+y);if(S<=0)continue;++row.positive;
      I trace=narrow(W(j?3:1)*S);require(trace<(I(1)<<60),"target-list bound");
      if(!targets.contains(trace))continue;
      ++row.hits;
      if(x==0||y==0)continue;
      ++row.nonzero;
      // Independent direct cubing via an exact CRT identity certificate.
      // |x|,|y|<2^58, N(alpha)^k<2^112, z^k<2^60 imply
      // |x^3+y^3-(N(alpha)*z)^k|<2^176. The three odd moduli
      // below are pairwise coprime (differences 2,4), product >2^180.
      require(x>-(I(1)<<58)&&x<(I(1)<<58)&&y>-(I(1)<<58)&&y<(I(1)<<58),"cube size bound");
      auto it=std::lower_bound(targets.values.begin(),targets.values.end(),trace);
      I z=I(it-targets.values.begin())+1;
      I root_norm=I(norm(base));
      for(I delta:{I(1),I(3),I(5)}){I mod=(I(1)<<61)-delta;
       U lhs=(mod_power(signed_mod(x,mod),3,U(mod))+mod_power(signed_mod(y,mod),3,U(mod)))%U(mod);
       require(lhs==mod_power(U(root_norm)*U(z),k,U(mod)),"CRT signed cube identity");}
      if(primitive){++row.primitive;std::cerr<<"PRIMITIVE k="<<k<<" j="<<j<<" x="<<x<<" y="<<y<<"\n";}
     }
    }
   }
  }
  if(verbose)std::cout<<"k="<<k<<" max_norm="<<bound<<" roots="<<row.roots<<" eligible="<<row.eligible<<" positive="<<row.positive<<" exact="<<row.hits<<" nonzero="<<row.nonzero<<" primitive="<<row.primitive<<"\n";
  all.roots+=row.roots;all.eligible+=row.eligible;all.positive+=row.positive;
  all.hits+=row.hits;all.nonzero+=row.nonzero;all.primitive+=row.primitive;all.unit_checks+=row.unit_checks;
 }
 return all;
}
int main(int argc,char** argv){
 try {
  if(argc==2&&std::string(argv[1])=="--self-test"){
   for(int bits:{1,8,16,24,40,56}){
    Count raw=search(bits,false,true,false),filtered=search(bits,true,false,false);
    require(raw.roots==filtered.roots&&raw.eligible==filtered.eligible,"root census mismatch");
    require(raw.primitive==filtered.primitive,"filtered primitive count mismatch");
    require(filtered.nonzero==filtered.primitive,"filter retained imprimitive bases");
    std::cout<<"bits="<<bits<<" all_roots="<<raw.roots<<" eligible="<<raw.eligible<<" all_six_unit_equivalences="<<raw.unit_checks<<" unfiltered_nonzero="<<raw.nonzero<<" filtered_nonzero="<<filtered.nonzero<<" primitive="<<filtered.primitive<<"\n";
   }
   std::cout<<"SELF_TEST_PASS\n";return 0;
  }
  require(argc<=2,"usage: cube_filter [1..112|--self-test]");int bits=argc==2?std::stoi(argv[1]):112;
  require(bits>=1&&bits<=112,"bits range 1..112");
  std::cout<<"norm_power_exclusive=2^"<<bits<<" primitive_input_filter=enabled\n";
  Count c=search(bits,true,false,true);
  std::cout<<"TOTAL roots="<<c.roots<<" eligible="<<c.eligible<<" positive="<<c.positive<<" exact="<<c.hits<<" nonzero="<<c.nonzero<<" primitive="<<c.primitive<<"\n";
  std::cout<<(c.primitive?"FAIL":"FINITE_CHECK_PASS")<<"\n";return c.primitive?1:0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
