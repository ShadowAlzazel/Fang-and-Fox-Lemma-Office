#!/usr/bin/env python3
"""Stage 08 recheck of the Stage 06 elliptic family against Theorem 1.2 of
"Beal's conjecture and primes of order three" (OpenAI, Dec 14 2026).

Standard library only. Exact integers and Fractions; no floats in any claim.
Run:  python3 -I recheck_family.py > recheck_family.out
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
import sys, time

B = 34992            # curve E9: Y^2 = X^3 - 34992
PAIR_E = Fr(37500, 5027)
TOT_E = Fr(17550000, 4362877)

def out(*a):
    print(*a); sys.stdout.flush()

# ---------- 0. constants of Theorem 1.2 re-derived from Section 7 ----------
def constants():
    out("== 0. Exponents in Theorem 1.2 from the decimals in Section 7")
    G3, G4 = Fr("0.10009"), Fr("0.10729")
    g0, g1 = Fr("0.12199"), Fr("0.05112")
    F = g0 + g1
    D0 = Fr("0.02210") + Fr("0.00910")
    z, d = Fr(1, 24), G4 - G3
    Delta = G4 - Fr(1, 12)
    alpha = (2*F - Fr(1, 3)) / D0
    beta = (G3 - Fr(1, 12)) / z
    gamma = (2*Delta + (z - d)*alpha) / (2*z)
    out("  F =", F, " D0 =", D0, " d =", d)
    out("  alpha =", alpha, "(paper: 1933/4680)", alpha == Fr(1933, 4680))
    out("  beta  =", beta, "(paper: .40216)", beta == Fr("0.40216"))
    out("  3/beta =", 3/beta, "== 37500/5027:", 3/beta == PAIR_E)
    out("  gamma =", gamma, "(paper: 4362877/5850000)", gamma == Fr(4362877, 5850000))
    out("  3/gamma =", 3/gamma, "== 17550000/4362877:", 3/gamma == TOT_E)
    out("  37500/5027 < 7.46:", PAIR_E < Fr("7.46"), "; 17550000/4362877 < 4.023:", TOT_E < Fr("4.023"))
    out("  gcd(37500,5027) =", gcd(37500, 5027), "; gcd(17550000,4362877) =", gcd(17550000, 4362877))

# ---------- 1. elliptic curve arithmetic ----------
def on_curve(P):
    X, Y = P
    return Y*Y == X**3 - B

def dbl(P):
    X, Y = P
    s = 3*X*X / (2*Y)
    X2 = s*s - 2*X
    Y2 = s*(X - X2) - Y
    return (X2, Y2)

def to_mnh(P):
    X, Y = P
    x = (Y + 324) / (6*X)
    y = (Y - 324) / (6*X)
    assert x**3 - y**3 == 9
    # inverse formulas from the proof of Proposition 7.4
    assert X == 108 / (x - y) and Y == 324*(x + y)/(x - y)
    h = x.denominator * y.denominator // gcd(x.denominator, y.denominator)
    m, n = x*h, y*h
    assert m.denominator == 1 and n.denominator == 1
    m, n = int(m), int(n)
    assert m**3 - n**3 == 9*h**3
    assert gcd(gcd(m, n), h) == 1 and gcd(m, n) == 1 and gcd(m, h) == 1 and gcd(n, h) == 1
    return m, n, h

# ---------- 2. factoring ----------
def primes_upto(N):
    s = bytearray([1])*(N+1); s[0] = s[1] = 0
    for i in range(2, isqrt(N)+1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, N+1, i)))
    return [i for i in range(N+1) if s[i]]

def trial(n, plist):
    """Return (dict of prime->exp found, cofactor)."""
    n = abs(n); f = {}
    for p in plist:
        if p*p > n: break
        if n % p == 0:
            e = 0
            while n % p == 0: n //= p; e += 1
            f[p] = e
    return f, n

def is_prime_det(n, plist):
    """Deterministic: trial division by all primes <= sqrt(n) (plist must reach it)."""
    if n < 2: return False
    r = isqrt(n)
    assert plist[-1] >= r or n < plist[-1]**2
    for p in plist:
        if p > r: return True
        if n % p == 0: return n == p
    return True

def mr(n):
    """Miller-Rabin with first 20 prime bases (probabilistic for large n)."""
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]
    for p in small:
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

def brent(n, c, tmax):
    y, m, g, r, q = 2, 128, 1, 1, 1
    t0 = time.time()
    f = lambda v: (v*v + c) % n
    while g == 1:
        x = y
        for _ in range(r): y = f(y)
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r-k)):
                y = f(y); q = q*abs(x-y) % n
            g = gcd(q, n); k += m
        r *= 2
        if time.time() - t0 > tmax: return None
    if g == n:
        g = 1
        while g == 1:
            ys = f(ys); g = gcd(abs(x-ys), n)
    return g if g != n else None

def full_factor(n, tmax=60):
    """Pollard-Brent + Miller-Rabin; returns (factors, unfactored list)."""
    fac, left, stack = {}, [], [n]
    while stack:
        a = stack.pop()
        if a == 1: continue
        if mr(a): fac[a] = fac.get(a, 0) + 1; continue
        g = None
        for c in range(1, 6):
            g = brent(a, c, tmax/5)
            if g: break
        if not g: left.append(a); continue
        stack += [g, a//g]
    return fac, left

# ---------- 3. Theorem 1.2 checks ----------
def P3(orders):
    r = 1
    for p, e in orders.items():
        if p >= 5 and e == 3: r *= p
    return r

def log2_interval(N, k=4096):
    """Certified: (bitlen(N^k)-1)/k <= log2 N < bitlen(N^k)/k."""
    b = (N**k).bit_length()
    return Fr(b-1, k), Fr(b, k)

def check_point(label, P, plist, scan_only_limit=None):
    out(f"\n== {label}: X has {P[0].numerator.bit_length()}-bit numerator")
    assert on_curve(P)
    m, n, h = to_mnh(P)
    out(f"  m = {m}\n  n = {n}\n  h = {h}")
    out(f"  v2(h) = {(h & -h).bit_length()-1}")
    # Orders per base
    info = []
    for name, base in (("m", m), ("n", n), ("h", h)):
        if scan_only_limit:
            f, cof = trial(base, plist)
            complete = cof == 1 or (cof <= plist[-1]**2 and is_prime_det(cof, plist))
            if cof > 1 and complete: f[cof] = f.get(cof, 0) + 1
            if not complete:
                g, left = full_factor(cof, tmax=40)
                ff = dict(f)
                for p, e in g.items(): ff[p] = ff.get(p, 0) + e
                info.append((name, base, f, cof, ff, left))
                continue
            info.append((name, base, f, 1, f, []))
        else:
            f, cof = trial(base, plist)
            if cof > 1:
                assert is_prime_det(cof, plist), "cofactor not certified prime"
                f[cof] = f.get(cof, 0) + 1
            info.append((name, base, f, 1, f, []))
    terms = {}
    for name, base, fscan, cof, ffull, left in info:
        mult = 9 if name == "h" else 1
        T = mult * base**3
        o_scan = {p: 3*e for p, e in fscan.items()}
        o_full = {p: 3*e for p, e in ffull.items()}
        if name == "h":
            o_scan[3] = o_scan.get(3, 0) + 2; o_full[3] = o_full.get(3, 0) + 2
        # sanity: product of known prime powers divides T
        prod = 1
        for p, e in o_scan.items(): prod *= p**e
        assert T % prod == 0
        terms[name] = dict(T=abs(T), scan=o_scan, full=o_full, scanned_complete=(cof == 1),
                           unfactored=left)
    for name in "mnh":
        t = terms[name]
        tag = "complete, deterministic" if t["scanned_complete"] else (
              "scan<=10^6 exact; rest by Pollard-Brent + Miller-Rabin (probabilistic)" +
              (f"; unfactored cofactors: {len(t['unfactored'])}" if t['unfactored'] else ""))
        o3 = sorted(p for p, e in t["scan"].items() if p >= 5 and e == 3)
        o3f = sorted(p for p, e in t["full"].items() if p >= 5 and e == 3)
        lbl = "m^3" if name == "m" else ("n^3" if name == "n" else "9h^3")
        out(f"  term {lbl}: {t['T'].bit_length()} bits; factorization {tag}")
        out(f"     orders at 2,3: v2={t['scan'].get(2,0)} v3={t['scan'].get(3,0)}; "
            f"exact-order-3 primes >=5 (proven part): {o3}")
        if o3f != o3: out(f"     with probabilistic factors: {o3f}")
    # Theorem 1.2: use P from the proven (scan) part -> lower bound on true P
    M = max(t["T"] for t in terms.values())
    names = ["m", "n", "h"]
    Ps = {k: P3(terms[k]["scan"]) for k in names}
    out(f"  M has {M.bit_length()} bits; M > 2^65: {M > 2**65}")
    res = []
    for i in range(3):
        for j in range(i+1, 3):
            a, b = names[i], names[j]
            R = Ps[a]*Ps[b]
            if M.bit_length() * 5027 < 4_000_000 and R.bit_length()*37500 < 40_000_000:
                ok = M**5027 < 2**(65*5027) * R**37500
                how = "exact integer comparison M^5027 < 2^(65*5027) * R^37500"
            else:
                ok = None; how = "skipped exact"
            lo_R, hi_R = log2_interval(R)
            lo_M, hi_M = log2_interval(M)
            margin_lo = 65 + PAIR_E*lo_R - hi_M
            margin_hi = 65 + PAIR_E*hi_R - lo_M
            res.append(ok if ok is not None else margin_lo > 0)
            out(f"  pair ({a},{b}): P(TiTj) >= {R}; {how}: {ok}; "
                f"margin log2 in [{float(margin_lo):.3f}, {float(margin_hi):.3f}] bits "
                f"(exact lower = {margin_lo.limit_denominator(10**9)})")
    R = Ps["m"]*Ps["n"]*Ps["h"]
    lo_R, hi_R = log2_interval(R); lo_M, hi_M = log2_interval(M)
    ml = 42 + TOT_E*lo_R - hi_M; mh = 42 + TOT_E*hi_R - lo_M
    out(f"  total: P(T1T2T3) >= {R}; certified log2 margin in "
        f"[{float(ml):.3f}, {float(mh):.3f}] bits -> holds: {ml > 0}")
    res.append(ml > 0)
    return (m, n, h), terms, res

def transport(prev, cur):
    """Check Stage 06's transport rule on the proven primes of order 3."""
    (tp, tc) = prev[1], cur[1]
    def o3(t): return {p for p, e in t["scan"].items() if p >= 5 and e == 3}
    a = (o3(tp["m"]) <= o3(tc["n"]), o3(tp["n"]) <= o3(tc["m"]), o3(tp["h"]) <= o3(tc["h"]))
    out(f"  transport rule (m->n, n->m, h->h with same order 3): {a}")
    return all(a)

def census(L=10**10):
    out(f"\n== Census of 3-full integers <= {L}")
    pl = primes_upto(int(round(L ** (1/3))) + 2)
    nums = []
    def rec(i, cur):
        nums.append(cur)
        for k in range(i, len(pl)):
            p = pl[k]
            q = cur * p**3
            if q > L: break
            while q <= L:
                rec(k+1, q); q *= p
    rec(0, 1)
    nums.sort(); S = set(nums)
    out(f"  count including 1: {len(nums)}")
    hits = []
    for i, a in enumerate(nums):
        if 2*a > L: break
        for b in nums[i:]:
            c = a + b
            if c > L: break
            if c in S and gcd(a, b) == 1:
                hits.append((a, b, c))
    out(f"  primitive sums a+b=c (a<=b, all 3-full, c<=L): {hits}")
    out(f"  271^3 + 9*438^3 == 919^3: {271**3 + 9*438**3 == 919**3}; "
        f"9*438^3 == 2^3*3^5*73^3: {9*438**3 == 2**3*3**5*73**3}")

def main():
    t0 = time.time()
    constants()
    plist = primes_upto(1_000_000)
    Q = (Fr(73), Fr(595))
    out("\n== Point Q =", Q, "on curve:", on_curve(Q))
    out("  map at Q: x =", (Q[1]+324)/(6*Q[0]), " y =", (Q[1]-324)/(6*Q[0]))
    pts = [Q]
    for _ in range(3): pts.append(dbl(pts[-1]))
    # 2-adic recurrence v2(X(2^j Q)) = -2j  (paper, proof of Prop 7.4)
    def v2(fr):
        a, b = fr.numerator, fr.denominator
        return (a & -a).bit_length()-1 - ((b & -b).bit_length()-1)
    out("  v2(X(2^jQ)) for j=0..3:", [v2(P[0]) for P in pts])
    rQ = check_point("Q", pts[0], plist)
    r2 = check_point("2Q", pts[1], plist)
    transport(rQ, r2)
    r4 = check_point("4Q", pts[2], plist, scan_only_limit=10**6)
    transport(r2, r4)
    P = pts[2]
    for lab in ("8Q", "16Q"):
        P = dbl(P); mm, nn, hh = to_mnh(P)
        Mx = max(abs(mm)**3, abs(nn)**3, 9*hh**3)
        out(f"  {lab}: largest term {Mx.bit_length()} bits; v2(h) = {(hh & -hh).bit_length()-1}; "
            f"v3(9h^3) = {2 + 3*next(k for k in range(99) if (hh // 3**k) % 3)}; "
            f"73 || h: {hh % 73 == 0 and hh % 73**2 != 0}")
    out("\n== summary: Theorem 1.2 holds (3 pairs + total):",
        {"Q": rQ[2], "2Q": r2[2], "4Q": r4[2]})
    census()
    out(f"\n(elapsed {time.time()-t0:.0f} s)")

if __name__ == "__main__":
    main()
