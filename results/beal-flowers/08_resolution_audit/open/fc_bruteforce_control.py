"""Independent brute-force control: all perfect powers (exponent >= 2, plus 1) up to B,
every pair u <= v, test u + v in the set.  Compare with fc_census.py at the same B."""
import sys, json
from math import gcd
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from fc_census import max_exp, main as census

def brute(B):
    P = {1}
    k = 2
    while 2 ** k <= B:
        a = 2
        while a ** k <= B:
            P.add(a ** k); a += 1
        k += 1
    L = sorted(P); out = set()
    for i, u in enumerate(L):
        for v in L[i:]:
            w = u + v
            if w > B: break
            if w in P and gcd(u, v) == 1:
                ex = [max_exp(t) for t in (u, v, w)]
                if sum((Fraction(1, e) for e in ex if e), Fraction(0)) < 1:
                    out.add((u, v, w))
    return out, len(L)

if __name__ == "__main__":
    B = int(sys.argv[1])
    b, n = brute(B)
    c = {tuple(r["values"]) for r in census(B)["hyperbolic_coprime_solutions"]}
    print(json.dumps({"B": B, "powers": n, "brute": sorted(b), "census": sorted(c), "agree": b == c}))
