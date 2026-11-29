"""Soundness test of twist_lemma.py.
(1) Exhaustive: for N in the list, realized_out/rN.txt holds every (shadow mask, size) realized by some subset of
    Z_N (realized.c, exact). The lemma must allow every one of them.
(2) Teeth: on how many realized shadows does the lemma forbid some size, and how many of those forbidden sizes
    would the old fiber bound (fiber_lemma.fiber_bound) also forbid.
(3) Random structured sets in larger Z_N (unions of boxes in the CRT coordinates, coset unions, sums of subsets
    of complementary subgroups), exact shadows by integer remainders mod Phi_d: the lemma must allow each.
usage: python3 validate_twist.py 12 18 20 24 28 30 36 -- 60 72 90 180"""
import json, random, sys
from math import gcd
from twist_lemma import Twist, divisors
from fiber_lemma import fiber_bound

def cyclotomic(n, cache={}):
    if n in cache: return cache[n]
    num = [-1] + [0] * (n - 1) + [1]                      # X^n - 1, low degree first
    for e in divisors(n)[:-1]:
        den = cyclotomic(e); q = [0] * (len(num) - len(den) + 1)
        for i in range(len(q) - 1, -1, -1):
            c = num[i + len(den) - 1]; q[i] = c
            for j, dj in enumerate(den): num[i + j] -= c * dj
        assert not any(num[:len(den) - 1]); num = q
    cache[n] = num; return num

def rem_table(N):
    T = {}
    for d in divisors(N)[1:]:
        P = cyclotomic(d); f = len(P) - 1; r = [1] + [0] * (f - 1); rows = []
        for x in range(N):
            rows.append(r[:]); r = [0] + r                   # times X
            lead = r[f]; r = [r[c] - lead * P[c] for c in range(f)]
        T[d] = rows
    return T

def shadow(A, N, T):
    S = []
    for d, rows in T.items():
        v = [0] * len(rows[0])
        for x in A:
            for c, a in enumerate(rows[x]): v[c] += a
        if not any(v): S.append(d)
    return S

def exhaustive(Ns):
    for N in Ns:
        tw = Twist(N); D = divisors(N)[1:]
        real = {}
        for line in open(f"realized_out/r{N}.txt"):
            m, k = map(int, line.split()); real.setdefault(m, set()).add(k)
        bad, teeth, forb, forb_fiber = [], 0, 0, 0
        for m, ks in real.items():
            S = [D[i] for i in range(len(D)) if m >> i & 1]
            for k in ks:
                if k and tw.check(S, k): bad.append((S, k, tw.check(S, k)))
            fk = [k for k in range(1, N + 1) if tw.check(S, k)]
            if fk:
                teeth += 1; forb += len(fk); forb_fiber += sum(1 for k in fk if fiber_bound(N, S, k))
        npairs = sum(len(v) for v in real.values())
        print(f"Z_{N}: {npairs} realized pairs, {len(real)} shadows; violations {len(bad)}; lemma forbids sizes on "
              f"{teeth} shadows ({forb} (shadow, size) pairs, {forb_fiber} of them also by the fiber bound)")
        for b in bad[:5]: print("   VIOLATION", b)

def random_sets(Ns, per=4000, seed=1):
    rng = random.Random(seed)
    for N in Ns:
        tw, T = Twist(N), rem_table(N)
        divs = divisors(N); bad = checked = nontriv = 0; shadows = set()
        for trial in range(per):
            kind = trial % 4
            if kind == 0:      # union of a few cosets of random subgroups
                A = set()
                for _ in range(rng.randint(1, 4)):
                    s = rng.choice(divs); a = rng.randrange(N); A |= {(a + s * t) % N for t in range(N // s)}
            elif kind == 1:    # direct sum B + C of subsets of subgroups of coprime orders (a product set in CRT)
                n1 = rng.choice([d for d in divs if gcd(d, N // d) == 1])
                n2 = N // n1
                B = rng.sample(range(n1), rng.randint(1, n1)); C = rng.sample(range(n2), rng.randint(1, n2))
                A = {(b * n2 + c * n1) % N for b in B for c in C}
            elif kind == 2:    # set whose mask polynomial is a product of 'tile' factors (1 + X^s + ... ) when 0/1
                A = {0}
                for _ in range(rng.randint(1, 3)):
                    s, t = rng.choice(divs), rng.randint(2, 4)
                    A2 = {(a + s * j) % N for a in A for j in range(t)}
                    if len(A2) == len(A) * t: A = A2
                if rng.random() < 0.5:
                    A ^= {rng.randrange(N)}
            else:              # union of disjoint translates of a product set, plus a random perturbation
                n1 = rng.choice([d for d in divs if gcd(d, N // d) == 1]); n2 = N // n1
                B = rng.sample(range(n1), rng.randint(1, n1)); C = rng.sample(range(n2), rng.randint(1, n2))
                A = {(b * n2 + c * n1) % N for b in B for c in C}
                A |= {(x + rng.choice(divs)) % N for x in list(A)[: rng.randint(0, 3)]}
            A = sorted(A)
            if not A: continue
            S = shadow(A, N, T); k = len(A); checked += 1; shadows.add(tuple(S))
            if tw.check(S, k): bad += 1; print("   VIOLATION", N, k, S, tw.check(S, k))
            if any(tw.check(S, kk) for kk in range(1, k)): nontriv += 1
        print(f"Z_{N}: {checked} structured sets, {len(shadows)} distinct shadows; violations {bad}; "
              f"on {nontriv} the lemma forbids some smaller size")

if __name__ == "__main__":
    args = sys.argv[1:]
    cut = args.index("--") if "--" in args else len(args)
    exhaustive([int(a) for a in args[:cut]])
    random_sets([int(a) for a in args[cut + 1:]])
