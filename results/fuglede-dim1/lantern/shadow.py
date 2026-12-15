"""Cyclotomic-shadow toolkit for Fuglede's conjecture in a cyclic group Z_N.

For A in Z_N with mask A(x) = sum_{a in A} x^a, the *shadow* of A is
    S_A = { d | N, d > 1 : Phi_d(x) divides A(x) }  (exact integer arithmetic),
the orders of the roots of unity where the mask vanishes.

  * A is spectral  <=>  the circulant graph on Z_N whose edges are the x with
    order(x) = N / gcd(x, N) in S_A has a clique of size |A| (a spectrum, up to translation).
  * A tiles Z_N     <=>  some B with A (+) B = Z_N (exact cover, checked by backtracking).
  * T1, T2 (Coven-Meyerowitz) are read off the prime-power part of the shadow.

All arithmetic is exact (integer polynomials). Sets are Python ints used as bitmasks.
"""
from functools import lru_cache
from math import gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(maxsize=None)
def cyclotomic(d):
    """Coefficients (low to high) of Phi_d, by dividing x^d - 1 by Phi_k for k | d, k < d."""
    num = [-1] + [0] * (d - 1) + [1]
    for k in divisors(d)[:-1]:
        num = pdiv_exact(num, cyclotomic(k))
    return tuple(num)


def pdiv_exact(num, den):
    num = list(num)
    out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        out[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert all(x == 0 for x in num[: len(den) - 1]), "not exact"
    return out


def divisible(counts, d):
    """Does Phi_d divide sum_j counts[j] x^j ?  (counts reduced mod d first.)"""
    r = [0] * d
    for j, c in enumerate(counts):
        r[j % d] += c
    phi = cyclotomic(d)
    k = len(phi) - 1
    rem = r[:]
    for i in range(len(rem) - 1, k - 1, -1):  # Phi_d is monic
        c = rem[i]
        if c:
            for j in range(k + 1):
                rem[i - k + j] -= c * phi[j]
    return all(x == 0 for x in rem[:k])


def elements(mask):
    out, i = [], 0
    while mask:
        if mask & 1:
            out.append(i)
        mask >>= 1
        i += 1
    return out


def shadow(A, N):
    counts = [0] * N
    for a in A:
        counts[a % N] += 1
    return frozenset(d for d in divisors(N)[1:] if divisible(counts, d))


def order(x, N):
    return N // gcd(x, N)


def clique_of_size(adj, k, N):
    """Is there a clique of size k containing 0 in the circulant graph with neighbour masks adj?"""
    full = (1 << N) - 1

    def grow(chosen, cand, need):
        if need == 0:
            return True
        while cand:
            if bin(cand).count("1") < need:
                return False
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            if grow(chosen | (1 << v), cand & adj[v], need - 1):
                return True
        return False

    return grow(1, adj[0] & full, k - 1)


def circulant_adj(S, N):
    conn = [x for x in range(1, N) if order(x, N) in S]
    adj = []
    for v in range(N):
        m = 0
        for x in conn:
            m |= 1 << ((v + x) % N)
        adj.append(m)
    return adj


def is_spectral(A, N, S=None):
    S = shadow(A, N) if S is None else S
    return clique_of_size(circulant_adj(S, N), len(A), N)


def tiles(A, N):
    m = len(A)
    if N % m:
        return False
    Aset = sorted(a % N for a in A)
    full = (1 << N) - 1

    def place(covered):
        if covered == full:
            return True
        u = (~covered & (covered + 1)).bit_length() - 1  # least uncovered element
        for a in Aset:
            b = (u - a) % N
            m2 = 0
            for a2 in Aset:
                m2 |= 1 << ((b + a2) % N)
            if not (m2 & covered) and place(covered | m2):
                return True
        return False

    return place(0)


def prime_powers_dividing(A):
    """Prime powers s with Phi_s | A(x) as an integer polynomial (A a set of nonnegative integers)."""
    top = max(A) + 1
    counts = [0] * top
    for a in A:
        counts[a] += 1
    out = []
    # phi(p^k) >= p^k / 2, so Phi_s | A(x) with deg A = top - 1 forces s <= 2 * (top - 1)
    for s in range(2, 2 * top + 1):
        p = next(q for q in range(2, s + 1) if s % q == 0)
        t = s
        while t % p == 0:
            t //= p
        if t == 1 and divisible(counts, s):
            out.append(s)
    return out


def t1(A):
    S = prime_powers_dividing(A)
    prod = 1
    for s in S:
        p = next(q for q in range(2, s + 1) if s % q == 0)
        prod *= p
    return prod == len(A)


def t2(A):
    from itertools import combinations
    S = prime_powers_dividing(A)
    top = max(A) + 1
    counts = [0] * top
    for a in A:
        counts[a] += 1

    def prime_of(s):
        return next(q for q in range(2, s + 1) if s % q == 0)

    for r in range(2, len(S) + 1):
        for combo in combinations(S, r):
            if len({prime_of(s) for s in combo}) < r:
                continue
            prod = 1
            for s in combo:
                prod *= s
            if not divisible(counts + [0] * max(0, prod - top), prod):
                return False
    return True


if __name__ == "__main__":
    # sanity: {0,...,15} = (1+x)(1+x^2)(1+x^4)(1+x^8) tiles Z_16 and Z_32, shadow = {2,4,8,16}
    A = list(range(16))
    print("shadow of {0..15} in Z_32:", sorted(shadow(A, 32)), "tiles:", tiles(A, 32), "spectral:", is_spectral(A, 32))
    print("T1, T2:", t1(A), t2(A))
    B = [0, 1, 4, 5]  # digits {0,1} + 4{0,1}: a Cantor-type tile of Z_16 with complement 2*B
    print("shadow of {0,1,4,5} in Z_16:", sorted(shadow(B, 16)), "tiles:", tiles(B, 16), "spectral:", is_spectral(B, 16))
