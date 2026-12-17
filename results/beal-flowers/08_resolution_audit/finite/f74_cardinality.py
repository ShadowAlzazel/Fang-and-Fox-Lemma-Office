#!/usr/bin/env python3
"""|F| and |R| for the supplementary 2^74 search (finite/README section 1), counted from the
unique representation n = b^m, b >= 2 not a perfect power, m >= 4 (R: 4 does not divide m)."""
from math import isqrt
def iroot(n, k):
    lo, hi = 0, 1 << (n.bit_length() // k + 1)
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m ** k <= n: lo = m
        else: hi = m - 1
    return lo
def is_pp(b):
    return any(iroot(b, k) ** k == b for k in range(2, b.bit_length() + 1))
L = 1 << 74
F = 1; R = 0; b = 2
while b ** 4 < L:
    if not is_pp(b):
        m, p = 4, b ** 4
        while p < L:
            F += 1; R += (m % 4 != 0); p *= b; m += 1
    b += 1
print(f"L=2^74 |F|={F} |R|={R}")
