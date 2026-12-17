#!/usr/bin/env python3
"""Exact replay of the small finite claims inside the paper's Lemmas 2.3 (three cubes)
and 2.4 ('lem:large', primes p >= 7).  Python integers only; Eisenstein numbers are pairs
(u, v) meaning u + v*zeta with zeta^2 = -1 - zeta.  Every claim prints PASS or FAIL.
"""
import random

def mul(x, y):
    a, b = x; c, d = y
    # (a + b z)(c + d z) = ac + (ad + bc) z + bd z^2 = (ac - bd) + (ad + bc - bd) z
    return (a * c - b * d, a * d + b * c - b * d)
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def conj(x): return (x[0] - x[1], -x[1])           # zeta -> zeta^2 = -1 - zeta
def tr(x): return 2 * x[0] - x[1]
def norm(x): return x[0] * x[0] - x[0] * x[1] + x[1] * x[1]
def neg(x): return (-x[0], -x[1])
def pw(x, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, x)
    return r
RHO = (1, 2)
results = []
def claim(name, ok): results.append((name, ok)); print(("PASS " if ok else "FAIL ") + name)

# Lemma 2.3: every cube of E reduces mod 3E to 0 or +-1
cubes = {tuple(c % 3 for c in pw((u, v), 3)) for u in range(3) for v in range(3)}
claim("cubes mod 3E lie in {0, 1, -1}: " + str(sorted(cubes)), cubes <= {(0, 0), (1, 0), (2, 0)})
claim("coefficient of zeta in (u+v z)^3 is 3uv(u-v) (|u|,|v|<=30)",
      all(pw((u, v), 3)[1] == 3 * u * v * (u - v) for u in range(-30, 31) for v in range(-30, 31)))

# Lemma 2.4, setup: alpha = (a + rho d)/2, v = N(alpha), gamma = (-1)^(j+1) conj(alpha),
# S = -Tr(rho^j alpha^p) = T * B with T = -Tr(rho^j alpha), B = sum alpha^(p-1-i) gamma^i
def alpha_of(a, d): return ((a + d) // 2, d)       # (a + d + 2 d zeta)/2
random.seed(1)
okT = okS = okB7 = True
for _ in range(4000):
    a = random.randint(-500, 500); d = random.randint(-500, 500)
    if (a - d) % 2: d += 1
    al = alpha_of(a, d)
    assert 4 * norm(al) == a * a + 3 * d * d
    v = norm(al)
    for j in (0, 1):
        rj = pw(RHO, j)
        T = -tr(mul(rj, al))
        okT &= (T == (-a if j == 0 else 3 * d))
        for p in (7, 11, 13):
            g = conj(al) if j == 1 else neg(conj(al))
            B = (0, 0)
            for i in range(p):
                B = add(B, mul(pw(al, p - 1 - i), pw(g, i)))
            S = -tr(mul(rj, pw(al, p)))
            okS &= (B[1] == 0 and S == T * B[0])
            if p == 7:
                f = a**6 - 7 * v * (a * a - v) ** 2 if j == 0 else a**6 - 5 * a**4 * v + 6 * a * a * v * v - v**3
                okB7 &= (B[0] == f)
claim("T = -a (j=0), 3d (j=1)", okT)
claim("B rational and S = T*B for p = 7, 11, 13", okS)
claim("closed forms of B for p = 7 (both j)", okB7)

# Table of |T|: j=0 needs |T| a p-th power, j=1 needs 3|T| a p-th power with 3^(p-1) | T;
# bound |T| < 2 * 3^(j/2) * 2^(55/p)  <=>  |T|^(2p) < 2^(2p+110) * 3^(j p)
def primes(n): return [q for q in range(2, n + 1) if all(q % r for r in range(2, int(q**0.5) + 1))]
table = []
for p in [q for q in primes(400) if q >= 7]:
    for j in (0, 1):
        for Tabs in range(1, 804):
            if Tabs ** (2 * p) >= 2 ** (2 * p + 110) * 3 ** (j * p): continue
            target = Tabs * 3 ** j
            m = round(target ** (1 / p))
            if not any(k ** p == target for k in (m - 1, m, m + 1) if k > 0): continue
            if j == 1 and Tabs % 3 ** (p - 1): continue
            table.append((p, j, Tabs))
summary = sorted({("7" if p == 7 else ">=11", j, t) for p, j, t in table})
claim("table of |T| (primes 7..400): " + str(summary),
      set(summary) == {(">=11", 0, 1), ("7", 0, 1), ("7", 0, 128), ("7", 1, 729)})
claim("2*sqrt3*2^(55/7) < 804 (exact: 804^14 > 2^124*3^7)", 804**14 > 2**124 * 3**7)

# j=0 endgames
claim("|T|=1, p=7: t = 1 mod 252 and |t| < 232 leaves t = 1 (2^55 < 232^7)",
      2**55 < 232**7 and [t for t in range(-231, 232) if t % 252 == 1] == [1])
claim("|T|=128, p=7: t = 1 mod 126, |t|^7 < 2^48 leaves t = 1",
      [t for t in range(-200, 201) if t % 126 == 1 and abs(t)**7 < 2**48] == [1])
claim("p>=11, |T|=1: t = 1 mod 6p, |t|^p < 2^55 leaves t = 1 (p up to 400)",
      all([t for t in range(-40, 41) if t % (6 * p) == 1 and abs(t)**p < 2**55] == [1] for p in primes(400) if p >= 11))
okB8 = True
for d2 in range(-401, 402, 2):           # d/2 odd
    for a in (128, -128):
        d = 2 * d2; v = (a * a + 3 * d * d) // 4
        okB8 &= (v % 8 == 3 and (a**6 - 7 * v * (a * a - v) ** 2) % 8 == 3)
claim("|T|=128: v = 3 mod 8 and B = 3 mod 8 when d/2 odd", okB8)

# j=1, |T| = 729 i.e. |d| = 243
ok79 = True; n = 0
for d in (243, -243):
    for a in range(-3001, 3002, 2):      # a odd, same parity as d
        v = (a * a + 3 * d * d) // 4
        if v % 2 == 0 or v % 3 == 0: continue
        B = a**6 - 5 * a**4 * v + 6 * a * a * v * v - v**3
        ok79 &= (B % 7 == 1 and B % 9 == 7); n += 1
claim(f"|d|=243: B = 1 mod 7 and B = 7 mod 9 ({n} admissible a)", ok79)
claim("t^7 = t mod 7, 8, 9 for gcd(t,6)=1",
      all(pow(t, 7, m) == t % m for t in range(1, 2000) if t % 2 and t % 3 for m in (7, 8, 9)))
cands = [t for t in range(-200, 201) if t % 126 == 43 and t**14 * 729**2 < 3 * 2**110]
claim("t = 43 mod 126 and |t|^7 < sqrt3*2^55/729 leaves " + str(cands), cands == [-83, 43])
claim("sqrt3*2^55/729 < 108^7", 3 * 2**110 < 108**14 * 729**2)
inv4 = pow(4, -1, 13)
row = {}
for r in (0, 1, 3, 4, 9, 10, 12):
    vv = (r + 3 * 243 * 243) * inv4 % 13
    row[r] = (r**3 - 5 * r * r * vv + 6 * r * vv * vv - vv**3) % 13
claim("mod-13 row for B: " + str([row[r] for r in sorted(row)]), [row[r] for r in sorted(row)] == [1, 12, 1, 12, 8, 3, 9])
claim("squares mod 13 are {0,1,3,4,9,10,12}", sorted({x * x % 13 for x in range(13)}) == [0, 1, 3, 4, 9, 10, 12])
claim("(-83)^7 = 5 and 43^7 = 4 mod 13, neither in the B row",
      pow(-83, 7, 13) == 5 and pow(43, 7, 13) == 4 and not {5, 4} & set(row.values()))
print("ALL PASS" if all(ok for _, ok in results) else "SOME FAIL")
