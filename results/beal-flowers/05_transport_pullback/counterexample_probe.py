#!/usr/bin/env python3
"""Exact local tests for Newton self-morphisms of the minimal beta pullback.

This is a transport-obstruction test, not a test of Beal's conjecture.
Only Python's standard library is needed.  Run from any directory; the JSON
report is written alongside this file unless --output specifies another path.

For beta = I_T(x,y), d=x+y-1 and target weights (0:x, 1:y, infinity:z),
the minimal compatible pullback has weights 1 at 0 and 1, x at the other
zeros of beta, y at the other zeros of beta-1, and z/gcd(z,d) at infinity.
A proposed Newton self-morphism must obey m(N(q)) | e_N(q)*m(q) everywhere.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
import json


def trim(p: list[Q]) -> list[Q]:
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def beta_coefficients(x: int, y: int) -> list[Q]:
    """Coefficients in ascending order, obtained by exact integration."""
    assert x >= 2 and y >= 2
    d = x + y - 1
    kappa = x * comb(d, x)
    p = [Q(0)] * (d + 1)
    for j in range(y):
        p[x+j] = Q(kappa * (-1)**j * comb(y-1, j), x+j)
    assert evaluate(p, Q(0)) == 0 and evaluate(p, Q(1)) == 1
    return p


def derivative(p: list[Q]) -> list[Q]:
    return trim([Q(i) * p[i] for i in range(1, len(p))] or [Q(0)])


def evaluate(p: list[Q], q: Q) -> Q:
    answer = Q(0)
    for coefficient in reversed(p):
        answer = answer * q + coefficient
    return answer


def vanishing_order(p: list[Q], q: Q) -> int:
    """Exact multiplicity of a nonzero polynomial at a rational point."""
    assert any(p)
    order = 0
    while evaluate(p, q) == 0:
        p = derivative(p)
        order += 1
    return order


def newton_numerator(p: list[Q], t: Q) -> list[Q]:
    """Numerator T*beta'(T)-beta(T)+t before cancelling common factors."""
    return [t-p[0]] + [(i-1)*p[i] for i in range(1, len(p))]


def affine_weight(p: list[Q], q: Q, x: int, y: int) -> int:
    value = evaluate(p, q)
    if value == 0 and q != 0:
        return x
    if value == 1 and q != 1:
        return y
    return 1


def source_chi(x: int, y: int, z: int) -> Q:
    d = x+y-1
    r = z // gcd(z, d)
    return 2 - (d-x)*(1-Q(1, x)) - (d-y)*(1-Q(1, y)) - (1-Q(1, r))


def pole_case(x: int, y: int, z: int, t: Q) -> dict:
    assert t not in (0, 1)
    p = beta_coefficients(x, y)
    dp = derivative(p)
    numerator = newton_numerator(p, t)
    d = x+y-1
    r = z // gcd(z, d)
    anchors = []
    for q, expected_order in ((Q(0), x-1), (Q(1), y-1)):
        denominator_order = vanishing_order(dp, q)
        numerator_order = vanishing_order(numerator, q)
        local_degree = denominator_order - numerator_order
        assert numerator_order == 0 and local_degree == expected_order
        source_weight = affine_weight(p, q, x, y)
        assert source_weight == 1
        anchors.append({
            "q": str(q), "image": "infinity", "source_weight": source_weight,
            "image_weight": r, "local_degree": local_degree,
            "numerator_value": str(evaluate(numerator, q)),
            "condition_holds": (local_degree * source_weight) % r == 0,
        })
    # The leading terms show N(T) = ((d-1)/d)*T + O(1) at infinity.
    assert Q(numerator[-1], dp[-1]) == Q(d-1, d)
    return {
        "signature": [x, y, z], "degree": d, "t": str(t),
        "source_chi": str(source_chi(x, y, z)), "infinity_weight": r,
        "anchors": anchors, "infinity_local_degree": 1,
        "infinity_condition_holds": True,
        "pole_necessary_conditions_hold": all(a["condition_holds"] for a in anchors),
        "passing_pole_test_proves_full_self_morphism": False,
    }


def finite_case(x: int, y: int, z: int, t: Q, q: Q, image: Q) -> dict:
    p = beta_coefficients(x, y)
    dp, ddp = derivative(p), derivative(derivative(p))
    pvalue = evaluate(p, q)
    dpvalue = evaluate(dp, q)
    assert dpvalue != 0
    actual_image = q-(pvalue-t)/dpvalue
    actual_derivative = (pvalue-t)*evaluate(ddp, q)/(dpvalue*dpvalue)
    assert actual_image == image and actual_derivative != 0
    source_weight = affine_weight(p, q, x, y)
    image_weight = affine_weight(p, image, x, y)
    assert source_weight == 1 and image_weight > 1
    return {
        "signature": [x, y, z], "degree": x+y-1, "t": str(t),
        "q": str(q), "image": str(image), "beta_at_q": str(pvalue),
        "beta_prime_at_q": str(dpvalue),
        "newton_derivative_at_q": str(actual_derivative), "local_degree": 1,
        "source_weight": source_weight, "image_weight": image_weight,
        "source_chi": str(source_chi(x, y, z)),
        "condition_holds": source_weight % image_weight == 0,
    }


def build_report() -> dict:
    # No floating point arithmetic is used in these checks.
    poles = [pole_case(3, 3, 3, Q(1, 9)),
             pole_case(3, 3, 7, Q(1, 9)),
             pole_case(3, 3, 5, Q(1, 9)),
             pole_case(3, 4, 6, Q(1, 9)),
             pole_case(3, 5, 14, Q(1, 9))]
    finite = [finite_case(2, 2, 7, Q(4, 27), Q(4, 3), Q(3, 2)),
              finite_case(3, 2, 7, Q(25, 256), Q(5, 4), Q(4, 3))]
    assert not poles[0]["pole_necessary_conditions_hold"]
    assert not poles[1]["pole_necessary_conditions_hold"]
    assert poles[2]["pole_necessary_conditions_hold"]  # r=1 control only
    assert poles[3]["pole_necessary_conditions_hold"]  # r=1 control only
    assert poles[4]["pole_necessary_conditions_hold"]  # r=2 divides 2 and 4
    assert all(not c["condition_holds"] for c in finite)

    signatures = []
    for x in range(3, 13):
        for y in range(3, 13):
            for z in range(3, 13):
                case = pole_case(x, y, z, Q(1, 9))
                signatures.append({"signature": case["signature"],
                                   "infinity_weight": case["infinity_weight"],
                                   "pole_necessary_conditions_hold": case["pole_necessary_conditions_hold"]})
    failed = sum(not c["pole_necessary_conditions_hold"] for c in signatures)
    return {
        "title": "Exact beta-pullback Newton transport obstructions",
        "scope": "Failures of an orbifold/marked-curve self-morphism requirement; not counterexamples to Beal and not a Beal proof.",
        "arithmetic": "Python fractions.Fraction and integer arithmetic only",
        "minimal_pullback_weight": "m(q)=m_target(beta(q))/gcd(m_target(beta(q)), e_beta(q))",
        "self_morphism_test": "m(N(q)) divides e_N(q)*m(q)",
        "general_pole_obstruction": {
            "hypotheses": "integers x,y>=2, z>=1, d=x+y-1, t!=0,1",
            "infinity_weight": "r=z/gcd(z,d)",
            "at_zero": "N_t(0)=infinity; e_N(0)=x-1; m(0)=1",
            "at_one": "N_t(1)=infinity; e_N(1)=y-1; m(1)=1",
            "necessary_conditions": ["r divides x-1", "r divides y-1"],
            "equivalent_necessary_condition": "r divides gcd(x-1,y-1)",
            "not_sufficient": True,
            "proof": "beta'(T)=kappa*T^(x-1)*(1-T)^(y-1). The numerator T*beta'-beta+t takes the nonzero values t and t-1 at 0 and 1, so there is no cancellation at either pole.",
        },
        "all_Beal_exponents_transport_failures": poles[:2],
        "necessary_test_controls_only": poles[2:],
        "finite_rational_transport_failures": finite,
        "grid": {"x_y_z_ranges_inclusive": [3, 12], "signature_count": len(signatures),
                 "exact_pole_obstructions": failed,
                 "pass_necessary_pole_tests_only": len(signatures)-failed,
                 "all_passes_are_unresolved_by_this_test": True,
                 "signatures": signatures},
        "checks": {"all_assertions_passed": True},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    report = build_report()
    args.output.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output),
                      "signatures": report["grid"]["signature_count"],
                      "pole_obstructions": report["grid"]["exact_pole_obstructions"],
                      "finite_transport_failures": len(report["finite_rational_transport_failures"]),
                      "all_assertions_passed": True}))


if __name__ == "__main__":
    main()
