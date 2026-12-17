"""Exact check of the 10 known Fermat-Catalan solutions (stdlib, integers only)."""
from fractions import Fraction
from math import gcd

KNOWN = [  # (a, x, b, y, c, z)  a^x + b^y = c^z ; for 1^m we use m = 7 (any m >= 7 works)
    (1, 7, 2, 3, 3, 2),
    (2, 5, 7, 2, 3, 4),
    (7, 3, 13, 2, 2, 9),
    (2, 7, 17, 3, 71, 2),
    (3, 5, 11, 4, 122, 2),
    (17, 7, 76271, 3, 21063928, 2),
    (1414, 3, 2213459, 2, 65, 7),
    (9262, 3, 15312283, 2, 113, 7),
    (43, 8, 96222, 3, 30042907, 2),
    (33, 8, 1549034, 2, 15613, 3),
]

def main():
    ok = True
    for a, x, b, y, c, z in KNOWN:
        lhs, rhs = a**x + b**y, c**z
        eq = lhs == rhs
        cop = gcd(a, b) == 1 and gcd(a, c) == 1 and gcd(b, c) == 1
        hyp = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
        good = eq and cop and hyp < 1
        ok &= good
        print(f"{a}^{x} + {b}^{y} = {c}^{z}: equal={eq} pairwise_coprime={cop} "
              f"1/x+1/y+1/z={hyp} (<1: {hyp < 1}) max_term={rhs} ({rhs.bit_length()} bits)")
    print("ALL 10 VERIFIED" if ok else "FAILURE")

if __name__ == "__main__":
    main()
