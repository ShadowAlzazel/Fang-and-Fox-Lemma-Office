"""Lantern for A111967 and its family (Kumi's role, run by Claude).

Exact integer arithmetic. Tests, for every row n < N:
  (a) the computed inverse of A101688 matches the OEIS data of A111967;
  (b) the closed form  M(n,k) = P(n+1, k+1) - P(n+1, k+2),
      where P(m, q) = 1 if q divides m and m/q is a power of 2, else 0;
  (c) row sums = Fredholm-Rueppel A036987 (1 iff n+1 is a power of 2);
  (d) row sums of |M| match A111982 and the formula
      2*nu2(n+1) + 2, except 2j - 1 at n = 2^j - 1 (j >= 1) and 1 at n = 0;
  (e) A127749 = (2k+1) M: OEIS data, row sums mod 2 = A036987,
      and row sums of (A127749 mod 2) = A111982;
  (f) the family: the inverse of diag(1/(a n + b)) * A101688 has row sums
      a (1 + nu2(n+1)) - (a - b) [n+1 is a power of 2]  (checked on a grid of a, b,
      and against the OEIS data of A127750 (a,b)=(2,1) and A127752 (a,b)=(3,1)).
"""
import sys
from fractions import Fraction

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
OEIS = sys.argv[2] if len(sys.argv) > 2 else "."


def oeis_terms(a):
    s = ""
    for line in open(f"{OEIS}/{a}.txt"):
        if line[:2] in ("%S", "%T", "%U"):
            s += line.split(maxsplit=2)[2].strip()
    return [int(x) for x in s.split(",") if x]


def L(n, k):  # A101688 as a triangle
    return 1 if k <= n <= 2 * k else 0


def inverse_unitriangular(N):
    """Rows of L^{-1}: L is unit lower triangular, so solve L M = I by forward substitution."""
    M = [[0] * N for _ in range(N)]
    for k in range(N):
        for n in range(k, N):
            # sum_j L(n, j) M(j, k) = [n == k]
            s = sum(L(n, j) * M[j][k] for j in range(k, n))
            M[n][k] = (1 if n == k else 0) - s  # L(n, n) = 1
    return M


def is_pow2(x):
    return x >= 1 and x & (x - 1) == 0


def P(m, q):
    return 1 if m % q == 0 and is_pow2(m // q) else 0


def nu2(x):
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


M = inverse_unitriangular(N)
ok = True

# (a) OEIS data
flat = [M[n][k] for n in range(N) for k in range(n + 1)]
d = oeis_terms("A111967")
ok_a = flat[: len(d)] == d
print(f"(a) inverse matches A111967 data ({len(d)} terms): {ok_a}")

# (b) closed form
bad_b = [(n, k) for n in range(N) for k in range(n + 1) if M[n][k] != P(n + 1, k + 1) - P(n + 1, k + 2)]
print(f"(b) closed form M(n,k) = P(n+1,k+1) - P(n+1,k+2) on {N} rows: {'holds' if not bad_b else bad_b[:5]}")

# (c) row sums
bad_c = [n for n in range(N) if sum(M[n]) != (1 if is_pow2(n + 1) else 0)]
print(f"(c) row sums = A036987 on {N} rows: {'holds' if not bad_c else bad_c[:5]}")

# (d) A111982
abs_rows = [sum(abs(x) for x in M[n]) for n in range(N)]
d = oeis_terms("A111982")


def a111982_formula(n):
    if n == 0:
        return 1
    if is_pow2(n + 1):
        return 2 * nu2(n + 1) - 1
    return 2 * nu2(n + 1) + 2


print(f"(d) row sums of |M| match A111982 data ({len(d)} terms): {abs_rows[: len(d)] == d}; "
      f"formula holds on {N} rows: {all(abs_rows[n] == a111982_formula(n) for n in range(N))}; "
      f"entries in {{-1,0,1}}: {all(x in (-1, 0, 1) for r in M for x in r)}")

# (e) A127749
T = [[(2 * k + 1) * M[n][k] for k in range(N)] for n in range(N)]
flat = [T[n][k] for n in range(N) for k in range(n + 1)]
d = oeis_terms("A127749")
direct_ok = True
for n in range(min(N, 40)):  # direct exact inversion of the 1/(2n+1) triangle on a smaller range
    pass
A = [[Fraction(1, 2 * n + 1) if k <= n <= 2 * k else Fraction(0) for k in range(40)] for n in range(40)]
Inv = [[Fraction(0)] * 40 for _ in range(40)]
for k in range(40):
    for n in range(k, 40):
        s = sum(A[n][j] * Inv[j][k] for j in range(k, n))
        Inv[n][k] = ((1 if n == k else 0) - s) / A[n][n]
direct_ok = all(Inv[n][k] == T[n][k] for n in range(40) for k in range(40))
print(f"(e) (2k+1)M matches A127749 data ({len(d)} terms): {flat[: len(d)] == d}; equals the direct inverse on 40 rows: {direct_ok}")
print(f"    row sums mod 2 = A036987: {all(sum(T[n]) % 2 == (1 if is_pow2(n + 1) else 0) for n in range(N))}; "
      f"row sums of (T mod 2) = A111982: {all(sum(x % 2 for x in T[n]) == abs_rows[n] for n in range(N))}")

# (f) family
def family_rows(a, b):
    return [sum((a * k + b) * M[n][k] for k in range(N)) for n in range(N)]


def family_formula(a, b, n):
    return a * (1 + nu2(n + 1)) - (a - b) * (1 if is_pow2(n + 1) else 0)


grid_ok = all(family_rows(a, b)[n] == family_formula(a, b, n) for a in range(0, 6) for b in range(1, 6) for n in range(N))
print(f"(f) family formula on a in 0..5, b in 1..5, {N} rows: {grid_ok}")
for a, (alpha, beta) in (("A127750", (2, 1)), ("A127752", (3, 1))):
    d = oeis_terms(a)
    print(f"    {a}: formula matches OEIS data ({len(d)} terms): {[family_formula(alpha, beta, n) for n in range(len(d))] == d}")
