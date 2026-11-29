"""Shadow-level Fuglede check for Z_N.

For A in Z_N: spectral <=> omega(G_{S_A}) = |A|   (orthogonal exponentials on A are linearly
independent in C^A, so every clique in G_{S_A} has at most |A| vertices);
tiles <=> T1 and T2 for (|A|, S_A)  (Coven-Meyerowitz for <=; T1 by counting and the T2 claim for =>).
So a spectral set that does not tile has a shadow S with omega_S != k0(S) or not T2(S): 'suspicious'.
"""
import sys
from math import gcd, prod

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def prime_power(d):
    f = factor(d)
    return next(iter(f)) if len(f) == 1 else None

class Shadows:
    def __init__(self, N, omfile=None):
        self.N = N
        self.D = divisors(N)[1:]
        self.idx = {d: i for i, d in enumerate(self.D)}
        self.primes = sorted(factor(N))
        self.om = open(omfile or f"om_{N}.bin", "rb").read() if (omfile or True) else None

    def S_of(self, m):
        return [d for i, d in enumerate(self.D) if m >> i & 1]

    def mask_of(self, S):
        return sum(1 << self.idx[d] for d in S)

    def k0(self, m):
        return prod(prime_power(d) for d in self.S_of(m) if prime_power(d))

    def t2(self, m):
        S = set(self.S_of(m))
        E = {p: [d for d in S if prime_power(d) == p] for p in self.primes}
        # every product of prime powers from distinct primes must lie in S
        choices = [[1]]
        for p in self.primes:
            choices = [c + [q] for c in choices for q in ([1] + E[p])]
        for c in choices:
            t = [q for q in c if q != 1]
            if len(t) >= 2 and prod(t) not in S:
                return False
        return True

    def suspicious(self):
        out = []
        for m in range(1 << len(self.D)):
            w = self.om[m]
            if w != self.k0(m) or not self.t2(m):
                out.append(m)
        return out
