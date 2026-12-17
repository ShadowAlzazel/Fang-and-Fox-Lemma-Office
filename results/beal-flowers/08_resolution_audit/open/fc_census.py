"""Exact census of coprime a^x + b^y = c^z with x,y,z >= 2, 1/x+1/y+1/z < 1,
all three VALUES <= B (default 10^15).  Standard library only, integers only.

Each value v > 1 is given its MAXIMAL exponent e(v) (largest k with v a k-th power);
the value 1 gets exponent infinity.  Since 1/x+1/y+1/z decreases in each exponent,
a value triple admits a hyperbolic signature iff it does with maximal exponents.
Classes: Q = e == 2, C = e == 3, H = e >= 4 (and 1).  A hyperbolic triple of classes
has at most one Q and is one of
  {Q,C,H(e>=7)}, {Q,H,H}, {C,C,H}, {C,H,H}, {H,H,H}.
Search:
  L1  every pair h1 <= h2 in H (1 included): test h1+h2 and h2-h1 for being a power.
      -> all triples with >= 2 H-values.
  L2  every h in H7 = {1} u {e >= 7} and every cube t: test t+h, |t-h| for squares.
      -> {Q,C,H7}.
  L3  every h in H and the factorisations of a^3+b^3 = h and c^3-a^3 = h
      through d = a+b or d = c-a dividing h.  -> {C,C,H}.
Every candidate is then re-checked: exact equation, gcd = 1, hyperbolic with
maximal exponents, all values <= B.  Triples are recorded once as sorted values.
"""
import sys, time, json
from math import gcd, isqrt
from fractions import Fraction

def iroot(n, k):
    """floor(n^(1/k)) exactly."""
    if n < 2:
        return n
    r = int(round(n ** (1.0 / k)))
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1
    return r

def max_exp(v):
    if v == 1:
        return None  # infinity
    best = 1
    for k in range(2, v.bit_length() + 1):
        r = iroot(v, k)
        if r ** k == v:
            best = k
    return best

def factor_small(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors_of_power(base, e):
    f = factor_small(base)
    divs = [1]
    for p, a in f.items():
        divs = [d * p ** i for d in divs for i in range(a * e + 1)]
    return divs

def main(B):
    t0 = time.time()
    # H: maximal exponent >= 4, plus 1.  Keep a base/exponent for divisor work.
    Hrep = {1: (1, 1)}
    for k in range(4, B.bit_length() + 1):
        a = 2
        while a ** k <= B:
            v = a ** k
            Hrep.setdefault(v, (a, k))  # any representation is fine for divisors
            a += 1
    H = sorted(Hrep)
    Hset = set(H)
    H7 = [1] + [v for v in H if v > 1 and max_exp(v) >= 7]
    ncubes = iroot(B, 3)
    cand = set()

    def is_power(v):
        if v < 1:
            return False
        if v == 1 or v in Hset:
            return True
        s = isqrt(v)
        if s * s == v:
            return True
        c = iroot(v, 3)
        return c ** 3 == v

    # L1
    for i, h1 in enumerate(H):
        for h2 in H[i:]:
            s = h1 + h2
            if s > B:
                break
            if is_power(s):
                cand.add((h1, h2, s))
        for h2 in H[i + 1:]:
            d = h2 - h1
            if is_power(d):
                cand.add((min(h1, d), max(h1, d), h2))
    t1 = time.time()
    # L2
    for h in H7:
        for t in range(1, ncubes + 1):
            c3 = t ** 3
            s = c3 + h
            if s <= B:
                r = isqrt(s)
                if r * r == s:
                    cand.add((min(c3, h), max(c3, h), s))
            d = c3 - h
            if d > 0:
                r = isqrt(d)
                if r * r == d:
                    cand.add((min(d, h), max(d, h), c3))
            elif d < 0:
                r = isqrt(-d)
                if r * r == -d:
                    cand.add((min(c3, -d), max(c3, -d), h))
    t2 = time.time()
    # L3
    for h in H:
        if h == 1:
            continue
        base, e = Hrep[h]
        for d in divisors_of_power(base, e):
            q = h // d
            # a^3 + b^3 = h, a + b = d, a^2 - ab + b^2 = q  =>  ab = (d^2 - q)/3
            num = d * d - q
            if num > 0 and num % 3 == 0:
                p = num // 3
                disc = d * d - 4 * p
                if disc >= 0:
                    r = isqrt(disc)
                    if r * r == disc and (d + r) % 2 == 0:
                        a, b = (d - r) // 2, (d + r) // 2
                        if a >= 1:
                            cand.add((min(a**3, b**3), max(a**3, b**3), h))
            # c^3 - a^3 = h, c - a = d, 3a^2 + 3ad + d^2 = q
            num = q - d * d
            if num > 0 and num % 3 == 0:
                m = num // 3            # a^2 + a d = m
                disc = d * d + 4 * m
                r = isqrt(disc)
                if r * r == disc and (r - d) % 2 == 0:
                    a = (r - d) // 2
                    if a >= 1:
                        c = a + d
                        if c ** 3 <= B:
                            cand.add((min(a**3, h), max(a**3, h), c ** 3))
    t3 = time.time()

    sols, boundary, noncop = [], [], 0
    for u, v, w in sorted(cand):
        assert u + v == w and w <= B
        if gcd(u, v) != 1:
            noncop += 1
            continue
        exps = [max_exp(t) for t in (u, v, w)]
        rec = sum((Fraction(1, e) for e in exps if e is not None), Fraction(0))
        row = {"values": [u, v, w], "max_exponents": [e if e else "inf" for e in exps],
               "reciprocal_sum": str(rec)}
        (sols if rec < 1 else boundary).append(row)
    out = {"bound_B": B, "num_H_values_incl_1": len(H), "num_H7_values_incl_1": len(H7),
           "num_cubes": ncubes, "candidates": len(cand), "noncoprime_candidates": noncop,
           "hyperbolic_coprime_solutions": sols,
           "coprime_nonhyperbolic_hits": boundary,
           "seconds": {"L1": round(t1 - t0, 1), "L2": round(t2 - t1, 1), "L3": round(t3 - t2, 1)}}
    return out

if __name__ == "__main__":
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 15
    res = main(B)
    print(json.dumps(res, indent=1))
