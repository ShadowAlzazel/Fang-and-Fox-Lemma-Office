#!/usr/bin/env python3
"""Exact, dependency-free checks for the independent Stage 01 audit.

Run from any directory. Results are written beside this script. These finite
checks support the accompanying derivations; they are not universal proofs.
"""

from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json


def beta_coeffs(x, y):
    d = x + y - 1
    k = factorial(d) // (factorial(x - 1) * factorial(y - 1))
    result = [Q(0)] * (d + 1)
    for j in range(y):
        result[x + j] = Q(k * (-1) ** j * comb(y - 1, j), x + j)
        assert result[x + j].denominator == 1
        assert result[x + j] == (-1) ** j * comb(d, x + j) * comb(x + j - 1, j)
    return result


def evaluate(c, t):
    value = Q(0)
    for a in reversed(c):
        value = value * t + a
    return value


def derivative(c):
    return [i * c[i] for i in range(1, len(c))]


def vp(q, p):
    q = Q(q)
    if q == 0:
        return float("inf")
    n, d, result = abs(q.numerator), q.denominator, 0
    while n % p == 0:
        n //= p
        result += 1
    while d % p == 0:
        d //= p
        result -= 1
    return result


def homogeneous(c, degree, u, v):
    return sum((a * u ** i * v ** (degree - i) for i, a in enumerate(c)), Q(0))


def multiply(a, b):
    c = [Q(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    return c


def check_collision():
    c = beta_coeffs(3, 3)
    w = Q(1, 2)
    b1, b2, b3 = (evaluate(derivative(c), w),
                  evaluate(derivative(derivative(c)), w),
                  evaluate(derivative(derivative(derivative(c))), w))
    assert evaluate(c, w) == Q(1, 2)
    assert b2 == 0 and b1 != 0 and b3 != 0
    p = c[:]
    p[0] -= Q(1, 2)
    assert multiply([-w, 1], [1, 2, 4, -12, 6]) == p
    assert 8 ** 3 + 8 ** 3 == 4 ** 5
    return {"signature": [3, 3], "parameter": "1/2", "seed": "1/2",
            "newton_second_derivative_at_seed": "0",
            "newton_third_derivative_at_seed": str(2 * b3 / b1),
            "root_local_degree": 3,
            "reducible_factor_degrees": [1, 4]}


def check_green(x, y, p, t, steps=4):
    c = beta_coeffs(x, y)
    d = len(c) - 1
    cp = derivative(c)
    # H(T)=T*beta'(T)-beta(T), with degree d.
    h = [(i - 1) * a for i, a in enumerate(c)]
    f = h[:]
    f[0] += t
    # G(X,Y)=D(X,Y)*Y; its T polynomial is beta'(T).
    g = cp[:]
    hval = -vp(t, p)
    assert p > d and hval > 0
    u, v = Q(x - 1, d - 1), Q(1)
    orbit_valuations, lift_log_norms = [], []
    for n in range(1, steps + 1):
        u, v = homogeneous(f, d, u, v), homogeneous(g, d, u, v)
        orbit_valuations.append(vp(u / v, p))
        norm_exponent = -min(vp(u, p), vp(v, p))
        lift_log_norms.append(norm_exponent)
        assert orbit_valuations[-1] == -hval
        assert norm_exponent == hval * d ** (n - 1)
    # Directly repeat with integral lift b*F, not a post-hoc shift.
    b = t.denominator
    u, v = Q(x - 1, d - 1), Q(1)
    integral_log_norms = []
    for n in range(1, steps + 1):
        u, v = b * homogeneous(f, d, u, v), b * homogeneous(g, d, u, v)
        exponent = -min(vp(u, p), vp(v, p))
        integral_log_norms.append(exponent)
        assert exponent == -hval * (d ** (n - 1) - 1) // (d - 1)
    return {"x": x, "y": y, "d": d, "p": p, "t": str(t),
            "affine_orbit_valuations": orbit_valuations,
            "rational_lift_log_norm_base_p": lift_log_norms,
            "integral_lift_log_norm_base_p": integral_log_norms,
            "derived_rational_lift_green_over_log_p": str(Q(hval, d)),
            "derived_integral_lift_green_over_log_p": str(-Q(hval, d * (d - 1)))}


def main():
    pairs = [(x, y) for x in range(2, 9) for y in range(2, 9)]
    for x, y in pairs:
        c = beta_coeffs(x, y)
        assert evaluate(c, 0) == 0 and evaluate(c, 1) == 1
        w = Q(x - 1, x + y - 2)
        assert evaluate(derivative(derivative(c)), w) == 0
        assert evaluate(derivative(derivative(derivative(c))), w) != 0
    result = {"finite_check_scope": "49 exponent pairs, one exact collision, three local-lift controls",
              "collision": check_collision(),
              "green_checks": [check_green(2, 3, 7, Q(-169, 7 ** 3)),
                               check_green(3, 3, 11, Q(5, 11 ** 3)),
                               check_green(3, 4, 13, Q(7, 13 ** 2))],
              "proof_location": "STAGE01_AUDIT.md",
              "beal_proof_claimed": False}
    target = Path(__file__).with_name("audit_exact_results.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
