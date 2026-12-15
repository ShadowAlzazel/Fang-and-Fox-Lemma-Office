"""Twisted-coset lemma: a generalization of the fiber lemma (fiber_lemma.py), with a congruence refinement.

Setting. A in Z_N, |A| = k, f = 1_A, F(xi) = sum_x f(x) e(-x xi / N). The (exact) shadow S is the set of orders
d > 1, d | N, with F = 0 on the frequencies of order d. Every other order, and xi = 0 (F(0) = k), has F != 0:
the frequencies of one order are Galois conjugate, so F vanishes on all of them or on none.

Take a frequency xi0 whose order d is not in S, and a subgroup H = m Z_N (|H| = N/m, m cosets). The twisted
coset sums
    T(a) = sum_{x in a+H} f(x) e(-x xi0 / N) = (|H|/N) sum_{eta in Hperp} F(xi0 + eta) e(a eta / N),
with Hperp = (N/m) Z_N, involve only Sigma = {eta in Hperp : ord(xi0 + eta) not in S} (0 is in Sigma).
Let g = gcd(N, Sigma) (Sigma generates g Z_N) and K = (N/g) Z_N, its annihilator: |K| = g, H <= K, and
T(a + kappa) = T(a) for kappa in K. Summing, sum_a T(a) = F(xi0) != 0, so on some coset b + K the twisted
sum is a nonzero constant tau on all q = g m / N cosets of H inside it; each of them meets A.

(C) If every divisor e > 1 of N/g is in S, the counts over the cosets of K are all k g / N. Then
  (i)   (N/g) | k;
  (ii)  k g / N >= q, i.e. k >= m;
  (iii) if d = p^j: every sum of p-power roots of unity is congruent to its number of terms mod (1 - zeta),
        so the q counts c_a in b + K are all congruent mod p (to c, say) and each is >= 1. Then
        k g / N = sum c_a = q c (mod p): if p | q this needs p | k g / N; if p does not divide q,
        c = (k g / N) / q (mod p) and each c_a >= r, the least positive residue of c (r = p if c = 0),
        so k g / N >= q r.
A pair (S, k) breaking (i), (ii) or (iii) for some (d, m) has no set A.

With Sigma = {0}: g = N, K = Z_N, q = m; (ii) is the generalized fiber lemma |A| >= m.
"""
import json, sys
from math import gcd

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def prime_power(d):
    p = next((q for q in range(2, d + 1) if d % q == 0), None)
    if p is None: return None
    while d % p == 0: d //= p
    return p if d == 1 else None

class Twist:
    def __init__(self, N):
        self.N = N
        self.D = divisors(N)
        self.ord = [N // gcd(N, x) for x in range(N)]
        # for each order d (frequency xi0 = N/d) and each m | N: order e -> gcd of the eta in Hperp with
        # ord(xi0 + eta) = e (gcd(N, 0) = N, so eta = 0 contributes N)
        self.tab = {}
        for d in self.D[1:]:
            xi0 = N // d
            for m in self.D:
                G = {}
                for eta in range(0, N, N // m):
                    e = self.ord[(xi0 + eta) % N]
                    G[e] = gcd(G.get(e, 0), eta if eta else N)
                self.tab[d, m] = G

    def check(self, S, k):
        """Return the first violated condition as a dict, or None if the lemma allows (S, k)."""
        N, S = self.N, set(S)
        for d in self.D[1:]:
            if d in S: continue
            p = prime_power(d)
            for m in self.D:
                g = N
                for e, ge in self.tab[d, m].items():
                    if e == 1 or e not in S:
                        g = gcd(g, ge)
                M = N // g
                if any(e > 1 and M % e == 0 and e not in S for e in self.D):
                    continue  # (C) fails: counts over cosets of K are not forced equal
                q = g * m // N
                why = dict(d=d, m=m, g=g, q=q)
                if k % M:
                    return dict(why, rule="i", text=f"A is equidistributed mod {M}, but {M} does not divide k = {k}")
                cnt = k * g // N
                if cnt < q:
                    return dict(why, rule="ii", text=f"order {d} twist on cosets of {m}Z: some coset of {N // g}Z holds "
                                f"{cnt} points but needs one in each of its {q} cosets of {m}Z")
                if p:
                    if q % p == 0:
                        if cnt % p:
                            return dict(why, rule="iii", text=f"order {d} = {p}-power: {q} counts congruent mod {p} sum "
                                        f"to {cnt}, not divisible by {p}")
                    else:
                        c = cnt * pow(q, -1, p) % p
                        r = c if c else p
                        if cnt < q * r:
                            return dict(why, rule="iii", text=f"order {d} = {p}-power: {q} counts, each = {c} mod {p} "
                                        f"and >= {r}, cannot sum to {cnt}")
        return None

if __name__ == "__main__":
    N = int(sys.argv[1]); pairs = json.load(open(sys.argv[2]))["pairs"]
    tw = Twist(N); D = tw.D[1:]
    closed = {}
    for mk, k in pairs:
        w = tw.check([D[i] for i in range(len(D)) if mk >> i & 1], k)
        if w: closed.setdefault(w["rule"], []).append((mk, k, w))
    print(f"{sum(map(len, closed.values()))} of {len(pairs)} pairs closed by the twisted-coset lemma:",
          {r: len(v) for r, v in sorted(closed.items())})
