#!/usr/bin/env python3
"""Exact checks for the weighted-RH derivation and its scope controls.

These checks support the written proof; they do not formalize it or test Beal.
Only Python's standard library is used.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json


def chi_target(x: int, y: int, z: int) -> Q:
    return Q(1, x)+Q(1, y)+Q(1, z)-1


def chi_source(x: int, y: int, z: int) -> Q:
    d = x+y-1
    r = z//gcd(z, d)
    # Independently count all distinct marked points, retaining rational values.
    weights = [x]*(y-1)+[y]*(x-1)+[r]
    return 2-sum((1-Q(1, m) for m in weights), Q(0))


def trim(p: list[Q]) -> list[Q]:
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a: list[Q], b: list[Q], scale: Q = Q(1)) -> list[Q]:
    result = [Q(0)]*max(len(a), len(b))
    for i, value in enumerate(a):
        result[i] += value
    for i, value in enumerate(b):
        result[i] += scale*value
    return trim(result)


def mul(a: list[Q], b: list[Q]) -> list[Q]:
    result = [Q(0)]*(len(a)+len(b)-1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            result[i+j] += av*bv
    return trim(result)


def derivative(a: list[Q]) -> list[Q]:
    return trim([Q(i)*a[i] for i in range(1, len(a))] or [Q(0)])


def remainder(a: list[Q], b: list[Q]) -> list[Q]:
    a = a[:]
    while len(a) >= len(b) and a != [0]:
        shift, factor = len(a)-len(b), a[-1]/b[-1]
        for i, coefficient in enumerate(b):
            a[i+shift] -= factor*coefficient
        trim(a)
    return a


def poly_gcd(a: list[Q], b: list[Q]) -> list[Q]:
    while b != [0]:
        a, b = b, remainder(a, b)
    return [v/a[-1] for v in a]


def evaluate(a: list[Q], t: Q) -> Q:
    result = Q(0)
    for value in reversed(a):
        result = result*t+value
    return result


def build_report() -> dict:
    minimal_cases = 0
    for target in range(1, 81):
        for e in range(1, 81):
            minimum = target//gcd(target, e)
            assert (e*minimum) % target == 0
            # Check equivalence to divisibility by minimum, not only size.
            for candidate in range(1, 2*target+1):
                assert ((e*candidate) % target == 0) == (candidate % minimum == 0)
            minimal_cases += 1

    characteristic_cases = all_beal_cases = 0
    positive = zero = negative = 0
    for x in range(2, 16):
        for y in range(2, 16):
            for z in range(2, 41):
                d, g = x+y-1, gcd(z, x+y-1)
                source = chi_source(x, y, z)
                target = chi_target(x, y, z)
                assert d*target-source == Q(d-g, z)
                if x >= 3 and y >= 3:
                    assert source <= -Q(2, 3)
                if x >= 3 and y >= 3 and z >= 3:
                    all_beal_cases += 1
                    assert source < 0
                if source > 0:
                    positive += 1
                elif source == 0:
                    zero += 1
                else:
                    negative += 1
                characteristic_cases += 1
    assert zero == 0

    # Spherical source: two order-n points, power map of degree D.
    sphere_controls = []
    for n, degree in ((2, 3), (3, 5), (7, 4)):
        chi = Q(2, n)
        weighted_defect = 2*Q(degree-1, n)
        assert degree*chi-chi == weighted_defect
        sphere_controls.append({"n": n, "degree": degree, "chi": str(chi),
                                "weighted_defect": str(weighted_defect)})

    # Euclidean source: weights 2 at 0,+1,-1,infinity, degree-four Lattes map.
    quadratics = [[Q(1), Q(0), Q(1)],
                  [Q(-1), Q(-2), Q(1)],
                  [Q(-1), Q(2), Q(1)]]
    numerator = mul(quadratics[0], quadratics[0])
    denominator = [Q(0), Q(-4), Q(0), Q(4)]
    assert add(numerator, denominator, Q(-1)) == mul(quadratics[1], quadratics[1])
    assert add(numerator, denominator) == mul(quadratics[2], quadratics[2])
    assert poly_gcd(numerator, denominator) == [1]
    for i, p in enumerate(quadratics):
        assert poly_gcd(p, derivative(p)) == [1]
        assert all(evaluate(p, Q(q)) != 0 for q in (-1, 0, 1))
        for other in quadratics[:i]:
            assert poly_gcd(p, other) == [1]
    derivative_numerator = add(mul(derivative(numerator), denominator),
                               mul(numerator, derivative(denominator)), Q(-1))
    product = [Q(4)]
    for p in quadratics:
        product = mul(product, p)
    assert derivative_numerator == product
    assert Q(numerator[-1], denominator[-1]) == Q(1, 4)
    # Six unmarked critical points: e/m_target - 1/m_source = 2/2-1=0.
    # Four marked poles (including infinity): 1/2-1/2=0.
    lattes_defect = 6*(Q(2, 2)-1)+4*(Q(1, 2)-Q(1, 2))
    assert lattes_defect == 0 and 2-4*(1-Q(1, 2)) == 0

    examples = []
    for x, y, z in ((3, 3, 3), (3, 3, 5), (3, 3, 2), (3, 2, 7),
                    (3, 2, 5), (2, 2, 3), (2, 3, 4), (2, 3, 3)):
        d, g = x+y-1, gcd(z, x+y-1)
        examples.append({"signature": [x, y, z], "degree": d,
                         "infinity_weight": z//g,
                         "chi_target": str(chi_target(x, y, z)),
                         "chi_source": str(chi_source(x, y, z)),
                         "beta_weighted_defect": str(Q(d-g, z))})

    return {
        "scope": "Checks for classical marked-curve transport identities; no Beal decision.",
        "minimal_mark_cases": minimal_cases,
        "characteristic_grid": {"x_y_inclusive": [2, 15], "z_inclusive": [2, 40],
                                "count": characteristic_cases, "positive": positive,
                                "zero": zero, "negative": negative,
                                "all_exponents_gt_two_count": all_beal_cases,
                                "all_exponents_gt_two_negative": True},
        "spherical_controls": sphere_controls,
        "euclidean_lattes_control": {
            "rational_function": "(T^2+1)^2/(4*T*(T^2-1))", "degree": 4,
            "weight_two_points": ["0", "1", "-1", "infinity"],
            "distinct_unmarked_degree_two_preimages": 6,
            "marked_degree_one_preimages_of_infinity": 4,
            "chi": "0", "weighted_defect": str(lattes_defect),
            "all_polynomial_identities_and_disjointness_checks_passed": True},
        "examples": examples,
        "all_assertions_passed": True,
        "formal_verification": "No proof-assistant receipt; see written derivation."
    }


if __name__ == "__main__":
    output = Path(__file__).with_suffix(".json")
    report = build_report()
    output.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "minimal_cases": report["minimal_mark_cases"],
                      "characteristic_cases": report["characteristic_grid"]["count"],
                      "all_assertions_passed": True}))
