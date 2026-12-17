"""Stage 06 follow-up (observational): along kQ, Q = (73, 595) on E_9: Y^2 = X^3 - 34992,
map to x^3 - y^3 = 9 via x = (Y+324)/(6X), y = (Y-324)/(6X); clear denominators to
m^3 - n^3 = 9 h^3 and ask whether 9h^3 is ever a perfect power (any exponent >= 2).
Exact rationals; perfect-power test: any exponent e must divide every nonzero prime order,
in particular v_3(9h^3) = 2 + 3 v_3(h); candidates e are confirmed by exact integer roots."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
import json, sys

B = -34992
Q = (F(73), F(595))

def add(P, R):
    if P is None: return R
    if R is None: return P
    (x1, y1), (x2, y2) = P, R
    if x1 == x2:
        if y1 == -y2: return None
        lam = 3 * x1 * x1 / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)

def iroot(n, k):
    if k == 2:
        return isqrt(n)
    lo, hi = 0, 1 << (n.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= n: lo = mid
        else: hi = mid - 1
    return lo

def v(n, p):
    c = 0
    while n % p == 0:
        n //= p; c += 1
    return c

SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73]

def main(K):
    rows, P = [], None
    for k in range(1, K + 1):
        P = add(P, Q)
        for sgn, (X, Y) in ((1, P), (-1, (P[0], -P[1]))):
            if X == 0: continue
            x, y = (Y + 324) / (6 * X), (Y - 324) / (6 * X)
            assert x**3 - y**3 == 9
            h = lcm(x.denominator, y.denominator)
            m, n = int(x * h), int(y * h)
            assert m**3 - n**3 == 9 * h**3
            T = 9 * h**3
            g = 0
            for p in SMALL:
                g = gcd(g, v(T, p))
            perfect = [e for e in range(2, g + 1) if g % e == 0 and iroot(T, e) ** e == T]
            rows.append({"k": sgn * k, "gcd_m_n_h": gcd(gcd(m, n), h), "h_bits": h.bit_length(),
                         "v2_h": v(h, 2), "v3_h": v(h, 3), "v73_h": v(h, 73),
                         "order_gcd_small_primes": g, "h_is_square": isqrt(h) ** 2 == h,
                         "9h3_perfect_power_exponents": perfect})
    return rows

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rows = main(K)
    print(json.dumps({"K": K, "any_perfect_power": any(r["9h3_perfect_power_exponents"] for r in rows),
                      "any_h_square": any(r["h_is_square"] for r in rows),
                      "v3_h_values": sorted({r["v3_h"] for r in rows}),
                      "order_gcds": sorted({r["order_gcd_small_primes"] for r in rows}),
                      "max_h_bits": max(r["h_bits"] for r in rows), "rows": rows}, indent=1))
