// Independent replay of Lemma 2.1 (paper Section 2) -- method B (C++, exact uint64).
//
// Same domain as lemma21_pairs.py, different method:
//  * S \ {1} generated WITHOUT deduplication from the unique representation
//    n = b^m with b not a perfect power (b >= 2) and m >= MINEXP; then we assert that
//    the sorted list has no repeats (checks the uniqueness claim).
//  * Target-driven enumeration: for each w in T, a two-pointer sweep over sorted S
//    counts pairs u <= v with u + v = w, and pairs u <= v with v - u = w.
//  Every hit is re-checked by exact arithmetic; primitive hits printed.
// Usage: ./lemma21_twoptr [bits=57] [minexp=4] [squares=0]
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <numeric>
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static bool is_perfect_power(u64 b) {  // b >= 2
  for (int k = 2; (1ULL << k) <= b; k++) {
    // integer k-th root by binary search
    u64 lo = 1, hi = 1ULL << (64 / k + 1);
    while (lo < hi) {
      u64 mid = lo + (hi - lo + 1) / 2;
      u128 p = 1; bool over = false;
      for (int i = 0; i < k; i++) { p *= mid; if (p > b) { over = true; break; } }
      if (over) hi = mid - 1; else lo = mid;
    }
    u128 p = 1; for (int i = 0; i < k; i++) p *= lo;
    if (p == b) return true;
  }
  return false;
}

int main(int argc, char** argv) {
  int bits = argc > 1 ? atoi(argv[1]) : 57;
  int minexp = argc > 2 ? atoi(argv[2]) : 4;
  int squares = argc > 3 ? atoi(argv[3]) : 0;
  u64 N = 1ULL << bits;
  std::vector<u64> S{1};
  for (u64 b = 2;; b++) {
    u128 p = 1; for (int i = 0; i < minexp; i++) p *= b;
    if (p >= N) break;
    if (is_perfect_power(b)) continue;
    while (p < N) { S.push_back((u64)p); p *= b; }
  }
  std::sort(S.begin(), S.end());
  for (size_t i = 1; i < S.size(); i++)
    if (S[i] == S[i - 1]) { printf("DUPLICATE %llu\n", S[i]); return 2; }
  std::vector<u64> T(S);
  for (u64 c = 1; (u128)c * c * c < N; c++) T.push_back(c * c * c);
  if (squares) for (u64 c = 1; (u128)c * c < N; c++) T.push_back(c * c);
  std::sort(T.begin(), T.end());
  T.erase(std::unique(T.begin(), T.end()), T.end());
  const long n = S.size();
  u64 pairs = (u64)n * (n + 1) / 2;
  u64 sh = 0, dh = 0, sp = 0, dp = 0;
  std::vector<std::pair<u64,u64>> prim;
  #pragma omp parallel for schedule(dynamic, 256) reduction(+:sh,dh,sp,dp)
  for (long t = 0; t < (long)T.size(); t++) {
    u64 w = T[t];
    // sum: u + v = w, u <= v
    long i = 0, j = std::upper_bound(S.begin(), S.end(), w) - S.begin() - 1;
    while (i <= j) {
      u64 s = S[i] + S[j];
      if (s == w) {
        sh++; if (std::gcd(S[i], S[j]) == 1) { sp++;
          #pragma omp critical
          prim.push_back({S[i], S[j]}); }
        i++; j--;
      } else if (s < w) i++; else j--;
    }
    // difference: v - u = w, u <= v (w >= 1 so u < v)
    i = 0; j = 0;
    while (j < n && i < n) {
      if (S[j] < S[i] + w) j++;  // S[i]+w < 2^58, no overflow
      else if (S[j] > S[i] + w) i++;
      else {
        dh++; if (std::gcd(S[i], S[j]) == 1) { dp++;
          #pragma omp critical
          prim.push_back({S[i], S[j]}); }
        i++; j++;
      }
    }
  }
  printf("method=B bits=%d minexp=%d squares=%d |S|=%ld |T|=%zu pairs=%llu\n", bits, minexp, squares, n, T.size(), pairs);
  printf("u+v hits=%llu primitive=%llu\n", sh, sp);
  printf("v-u hits=%llu primitive=%llu\n", dh, dp);
  std::sort(prim.begin(), prim.end());
  for (auto& p : prim) printf("primitive pair u=%llu v=%llu\n", p.first, p.second);
  return 0;
}
