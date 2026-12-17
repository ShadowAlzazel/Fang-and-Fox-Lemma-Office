// Independent replay of the full-number search in Corollary 7.x ("cor:witness", paper Section 7).
//
// Modes (N = 2^bits):
//   I : X = Y = F4*(N), T = F3(N), pairs x <= y (diagonal included)          [paper: N=2^57]
//   II: X = 8*F4*_odd(N/8), Y = F4*_odd(N), T = F3_odd(N), all pairs          [paper: N=2^65]
//   C : control, X = Y = T = F3(N), pairs x <= y (primitive 3-full sums EXIST, e.g. 271^3+2^3 3^5 73^3=919^3)
// where F_r(L) = positive r-full integers < L (1 included), F4*(L) = F4(L) u 27*F4(L/27).
// A hit: x+y in T, or |x-y| in T. Primitive: gcd(x,y)=1.
//
// Differences from the source program (which builds products of powers in nested loops and
// removes repetitions): here r-full numbers are generated from the UNIQUE representations
//   3-full: a^3 b^4 c^5,        b,c squarefree, gcd(b,c)=1
//   4-full: a^4 b^5 c^6 d^7,    b,c,d squarefree, pairwise coprime
// with no deduplication (we assert the sorted output has no repeats), different filter moduli,
// and an exact final test by binary search in the sorted target list.
// Also prints the mod-2^64 checksums of x and y over sum hits and over difference hits.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <numeric>
#include <string>
#include <chrono>
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static std::vector<char> sqf;
static void sieve_sqf(u64 M) {
  sqf.assign(M + 1, 1);
  for (u64 p = 2; p * p <= M; p++)
    for (u64 q = p * p; q <= M; q += p * p) sqf[q] = 0;
}
static u128 pw(u128 b, int e) { u128 r = 1; while (e--) r *= b; return r; }
static bool ok_base(u64 b, bool odd) { return sqf[b] && (!odd || (b & 1)); }

// all 3-full n < L (as a^3 b^4 c^5), mult*n < L variant via L passed already divided
static void full3(u128 L, bool odd, std::vector<u128>& out) {
  for (u64 c = 1; pw(c, 5) < L; c++) {
    if (!ok_base(c, odd)) continue;
    u128 c5 = pw(c, 5);
    for (u64 b = 1; pw(b, 4) * c5 < L; b++) {
      if (!ok_base(b, odd) || std::gcd(b, c) != 1) continue;
      u128 base = pw(b, 4) * c5;
      for (u64 a = 1; pw(a, 3) * base < L; a++) {
        if (odd && !(a & 1)) continue;
        out.push_back(pw(a, 3) * base);
      }
    }
  }
}
static void full4(u128 L, bool odd, std::vector<u128>& out) {
  for (u64 d = 1; pw(d, 7) < L; d++) {
    if (!ok_base(d, odd)) continue;
    u128 d7 = pw(d, 7);
    for (u64 c = 1; pw(c, 6) * d7 < L; c++) {
      if (!ok_base(c, odd) || std::gcd(c, d) != 1) continue;
      u128 cd = pw(c, 6) * d7;
      for (u64 b = 1; pw(b, 5) * cd < L; b++) {
        if (!ok_base(b, odd) || std::gcd(b, c) != 1 || std::gcd(b, d) != 1) continue;
        u128 base = pw(b, 5) * cd;
        for (u64 a = 1; pw(a, 4) * base < L; a++) {
          if (odd && !(a & 1)) continue;
          out.push_back(pw(a, 4) * base);
        }
      }
    }
  }
}
static void sort_check_unique(std::vector<u128>& v, const char* name) {
  std::sort(v.begin(), v.end());
  for (size_t i = 1; i < v.size(); i++)
    if (v[i] == v[i - 1]) { fprintf(stderr, "duplicate in %s\n", name); exit(2); }
}
// F4*(L) = F4(L) u {27 m : m in F4, 27 m < L}
static std::vector<u128> f4star(u128 L, bool odd) {
  std::vector<u128> a, b;
  full4(L, odd, a); sort_check_unique(a, "F4");
  // 27*m < L  <=>  m < ceil(L/27)  <=>  m <= (L-1)/27
  full4((L - 1) / 27 + 1, odd, b); sort_check_unique(b, "F4/27");
  for (auto& m : b) a.push_back(27 * m);
  std::sort(a.begin(), a.end());
  a.erase(std::unique(a.begin(), a.end()), a.end());
  return a;
}
static std::string s128(u128 v) {
  if (!v) return "0"; std::string s; while (v) { s += char('0' + (int)(v % 10)); v /= 10; }
  return std::string(s.rbegin(), s.rend());
}
static u128 g128(u128 a, u128 b) { while (b) { u128 t = a % b; a = b; b = t; } return a; }

int main(int argc, char** argv) {
  std::string mode = argc > 1 ? argv[1] : "I";
  int bits = argc > 2 ? atoi(argv[2]) : (mode == "II" ? 65 : 57);
  auto t0 = std::chrono::steady_clock::now();
  u128 N = (u128)1 << bits;
  sieve_sqf(1u << 18);
  std::vector<u128> X, Y, T;
  bool triangle = true;
  if (mode == "I") { X = f4star(N, false); Y = X; full3(N, false, T); }
  else if (mode == "II") {
    std::vector<u128> h = f4star((N - 1) / 8 + 1, true);  // odd n with 8n < N
    for (auto& n : h) X.push_back(8 * n);
    Y = f4star(N, true); full3(N, true, T); triangle = false;
  } else if (mode == "C") { full3(N, false, X); sort_check_unique(X, "F3"); Y = X; T = X; }
  else { fprintf(stderr, "mode?\n"); return 1; }
  sort_check_unique(T, "T");
  const u64 P1 = 134217689ULL;   // prime < 2^27
  const u64 P2 = 100000007ULL;   // prime
  std::vector<u64> b1((P1 >> 6) + 1, 0), b2((P2 >> 6) + 1, 0);
  for (auto& t : T) { u64 r = (u64)(t % P1); b1[r >> 6] |= 1ULL << (r & 63); r = (u64)(t % P2); b2[r >> 6] |= 1ULL << (r & 63); }
  const long nx = X.size(), ny = Y.size();
  std::vector<uint32_t> ry1(ny), ry2(ny);
  for (long j = 0; j < ny; j++) { ry1[j] = (uint32_t)(Y[j] % P1); ry2[j] = (uint32_t)(Y[j] % P2); }
  u64 pairs = triangle ? (u64)nx * (nx + 1) / 2 : (u64)nx * ny;
  u64 sh = 0, dh = 0, sp = 0, dp = 0, sx = 0, sy = 0, dx = 0, dy = 0, exact_tests = 0;
  std::vector<std::string> prim;
  auto inT = [&](u128 w) { return std::binary_search(T.begin(), T.end(), w); };
  #pragma omp parallel for schedule(dynamic, 64) reduction(+:sh,dh,sp,dp,sx,sy,dx,dy,exact_tests)
  for (long i = 0; i < nx; i++) {
    const u128 x = X[i];
    const int64_t rx1 = (int64_t)(x % P1), rx2 = (int64_t)(x % P2);
    long j0 = triangle ? i : 0;
    long split = std::lower_bound(Y.begin(), Y.end(), x) - Y.begin();  // Y[j] >= x for j >= split
    for (long j = j0; j < ny; j++) {
      int64_t a1 = ry1[j];
      int64_t s1 = rx1 + a1; if (s1 >= (int64_t)P1) s1 -= P1;
      int64_t d1 = (j >= split) ? a1 - rx1 : rx1 - a1; if (d1 < 0) d1 += P1;
      bool fs = (b1[s1 >> 6] >> (s1 & 63)) & 1, fd = (b1[d1 >> 6] >> (d1 & 63)) & 1;
      if (!(fs | fd)) continue;
      int64_t a2 = ry2[j];
      const u128 y = Y[j];
      if (fs) {
        int64_t s2 = rx2 + a2; if (s2 >= (int64_t)P2) s2 -= P2;
        if ((b2[s2 >> 6] >> (s2 & 63)) & 1) {
          exact_tests++;
          u128 w = x + y;
          if (w < N && inT(w)) {
            sh++; sx += (u64)x; sy += (u64)y;
            if (g128(x, y) == 1) { sp++;
              #pragma omp critical
              prim.push_back("sum " + s128(x) + " + " + s128(y) + " = " + s128(w)); }
          }
        }
      }
      if (fd) {
        int64_t d2 = (j >= split) ? a2 - rx2 : rx2 - a2; if (d2 < 0) d2 += P2;
        if ((b2[d2 >> 6] >> (d2 & 63)) & 1) {
          exact_tests++;
          u128 w = (y >= x) ? y - x : x - y;
          if (w > 0 && inT(w)) {
            dh++; dx += (u64)x; dy += (u64)y;
            if (g128(x, y) == 1) { dp++;
              #pragma omp critical
              prim.push_back("diff |" + s128(x) + " - " + s128(y) + "| = " + s128(w)); }
          }
        }
      }
    }
  }
  double secs = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  printf("mode=%s N=2^%d |X|=%ld |Y|=%ld |T|=%zu pairs=%llu exact_tests=%llu\n", mode.c_str(), bits, nx, ny, T.size(), pairs, exact_tests);
  printf("x+y hits=%llu coprime=%llu\n", sh, sp);
  printf("|y-x| hits=%llu coprime=%llu\n", dh, dp);
  printf("mod 2^64: sx=%llu sy=%llu dx=%llu dy=%llu\n", sx, sy, dx, dy);
  std::sort(prim.begin(), prim.end());
  size_t shown = 0;
  for (auto& s : prim) { if (shown++ < 40) printf("PRIMITIVE %s\n", s.c_str()); }
  if (prim.size() > 40) printf("... %zu primitive hits in total\n", prim.size());
  printf("seconds=%.1f\n", secs);
  return 0;
}
