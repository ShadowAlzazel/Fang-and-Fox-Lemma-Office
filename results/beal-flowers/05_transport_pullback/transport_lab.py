#!/usr/bin/env python3
"""Exact beta-pullback and Newton self-transport experiments.

Dependency: Python >= 3.10 and SymPy >= 1.12 (run with SymPy 1.14).
Run:: python transport_lab.py --output transport_results.json

This audits one proposed marked-curve transport property.  A failed transport
test is not a counterexample to Beal, and does not rule out other uses of
holomorphic dynamics.  T always denotes a dynamical state; t is a parameter.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from functools import lru_cache
from math import gcd
from pathlib import Path

import sympy as sp

T = sp.Symbol("T")


def rational_text(value: sp.Expr | int) -> str:
    """JSON-safe, lossless integer/rational encoding."""
    return str(sp.Rational(value))


def poly_record(value: sp.Expr | sp.Poly) -> dict:
    """Coefficients are in descending order, including any trailing zeros."""
    poly = sp.Poly(value, T, domain=sp.QQ)
    return {
        "degree": int(poly.degree()) if not poly.is_zero else -1,
        "coefficients_descending": [rational_text(v) for v in poly.all_coeffs()],
        "expression": str(poly.as_expr()),
    }


def record_poly(record: dict) -> sp.Poly:
    coeffs = [sp.Rational(v) for v in record["coefficients_descending"]]
    return sp.Poly.from_list(coeffs, gens=T, domain=sp.QQ)


def primitive_poly(value: sp.Expr | sp.Poly) -> sp.Poly:
    """Primitive integer polynomial with positive leading coefficient."""
    poly = sp.Poly(value, T, domain=sp.QQ)
    _, integer_poly = poly.clear_denoms(convert=True)
    _, primitive = integer_poly.primitive()
    return primitive if primitive.LC() > 0 else -primitive


@lru_cache(maxsize=None)
def beta_polynomial(x: int, y: int) -> sp.Poly:
    """Normalized incomplete-beta polynomial, beta(0)=0 and beta(1)=1."""
    if x < 2 or y < 2:
        raise ValueError("This experiment requires integers x,y >= 2.")
    d = x + y - 1
    normalizer = sp.factorial(d) / (sp.factorial(x - 1) * sp.factorial(y - 1))
    expression = normalizer * sum(
        (-1) ** j * sp.binomial(y - 1, j) * T ** (x + j) / (x + j)
        for j in range(y)
    )
    beta = sp.Poly(expression, T, domain=sp.QQ)
    assert beta.eval(0) == 0 and beta.eval(1) == 1 and beta.degree() == d
    expected_derivative = normalizer * T ** (x - 1) * (1 - T) ** (y - 1)
    assert sp.Poly(beta.diff().as_expr() - expected_derivative, T).is_zero
    assert all(c.q == 1 for c in beta.all_coeffs())
    return beta


@lru_cache(maxsize=None)
def beta_residuals(x: int, y: int) -> tuple[sp.Poly, sp.Poly]:
    beta = beta_polynomial(x, y)
    r0 = beta.exquo(sp.Poly(T**x, T))
    r1 = (beta - 1).exquo(sp.Poly((T - 1) ** y, T))
    assert r0.degree() == y - 1 and r1.degree() == x - 1
    for residual in (r0, r1):
        assert residual.eval(0) != 0 and residual.eval(1) != 0
        assert sp.gcd(residual, residual.diff()).degree() == 0
    assert sp.gcd(r0, r1).degree() == 0
    return r0, r1


def pullback_profile(x: int, y: int, z: int) -> dict:
    """Exact minimal compatible marks and weighted Riemann--Hurwitz data."""
    if z < 2:
        raise ValueError("This experiment requires an integer z >= 2.")
    d = x + y - 1
    g = gcd(z, d)
    infinity_mark = z // g
    chi_target = sp.Rational(1, x) + sp.Rational(1, y) + sp.Rational(1, z) - 1
    chi_source = (
        2
        - (y - 1) * (1 - sp.Rational(1, x))
        - (x - 1) * (1 - sp.Rational(1, y))
        - (1 - sp.Rational(1, infinity_mark))
    )
    weighted_defect = sp.Rational(d - g, z)
    assert d * chi_target - chi_source == weighted_defect
    # These are exactly m_target | e_beta * m_source, including infinity.
    assert (x * 1) % x == 0 and (y * 1) % y == 0
    assert (d * infinity_mark) % z == 0
    return {
        "x": x,
        "y": y,
        "z": z,
        "degree": d,
        "gcd_z_degree": g,
        "anchor_marks_at_0_and_1": [1, 1],
        "R0_root_count": y - 1,
        "R0_root_mark": x,
        "R1_root_count": x - 1,
        "R1_root_mark": y,
        "infinity_mark": infinity_mark,
        "chi_target": rational_text(chi_target),
        "chi_source": rational_text(chi_source),
        "degree_times_chi_target": rational_text(d * chi_target),
        "weighted_defect": rational_text(weighted_defect),
        "weighted_RH_identity_verified": True,
        "source_geometry": "hyperbolic" if chi_source < 0 else (
            "euclidean" if chi_source == 0 else "spherical"
        ),
        "degree_gt_1_self_morphism_excluded_by_chi": bool(chi_source < 0),
        "interpretation": "Compatibility of beta does not establish compatibility of Newton.",
    }


def normalized_newton_lift(x: int, y: int, t: sp.Rational) -> tuple[sp.Poly, sp.Poly]:
    """Return coprime integral U,V for N_t(T)=U(T)/V(T)."""
    t = sp.Rational(t)
    if t in (0, 1):
        raise ValueError("The nondegenerate transport tests use t != 0,1.")
    beta = beta_polynomial(x, y)
    numerator, denominator = sp.fraction(
        sp.cancel(T - (beta.as_expr() - t) / beta.diff().as_expr())
    )
    p = sp.Poly(numerator, T, domain=sp.QQ)
    q = sp.Poly(denominator, T, domain=sp.QQ)
    scale = sp.ilcm(*[v.q for v in p.all_coeffs() + q.all_coeffs()])
    p = sp.Poly(scale * p.as_expr(), T, domain=sp.ZZ)
    q = sp.Poly(scale * q.as_expr(), T, domain=sp.ZZ)
    content = sp.igcd(p.content(), q.content())
    p = p.exquo_ground(content)
    q = q.exquo_ground(content)
    if q.LC() < 0:
        p, q = -p, -q
    assert sp.gcd(p, q).degree() == 0
    assert p.degree() == x + y - 1 and q.degree() == x + y - 2
    return p, q


def homogeneous_composition(residual: sp.Poly, u: sp.Poly, v: sp.Poly) -> sp.Poly:
    k = residual.degree()
    return primitive_poly(sum(
        coefficient * u.as_expr() ** i * v.as_expr() ** (k - i)
        for (i,), coefficient in residual.terms()
    ))


def exact_gcd_certificate(a: sp.Poly, b: sp.Poly, include_bezout: bool) -> dict:
    a, b = sp.Poly(a, T, domain=sp.QQ), sp.Poly(b, T, domain=sp.QQ)
    common = sp.gcd(a, b).monic()
    certificate = {"gcd": poly_record(common), "coprime": common.degree() == 0}
    if include_bezout:
        s, r, h = sp.gcdex(a, b)
        assert s * a + r * b == h
        assert h == common
        certificate.update({
            "bezout_coefficient_for_preimage": poly_record(s),
            "bezout_coefficient_for_comparison": poly_record(r),
        })
    return certificate


def newton_counterexample(
    x: int, y: int, z: int, t: sp.Rational, *, include_bezout: bool = True
) -> dict:
    """Prove failure of the marked-source Newton self-map, using exact gcds."""
    t = sp.Rational(t)
    beta = beta_polynomial(x, y)
    r0, r1 = beta_residuals(x, y)
    u, v = normalized_newton_lift(x, y, t)
    critical = primitive_poly(u.diff() * v - u * v.diff())
    finite_marked = primitive_poly(r0 * r1)
    certificates = []
    for name, residual, target_mark in (("R0", r0, x), ("R1", r1, y)):
        preimage = homogeneous_composition(residual, u, v)
        comparisons = {
            "finite_source_marked_set": finite_marked,
            "Newton_denominator": v,
            "Newton_critical_numerator": critical,
            "preimage_derivative": preimage.diff(),
        }
        gcds = {
            key: exact_gcd_certificate(preimage, value, include_bezout)
            for key, value in comparisons.items()
        }
        assert all(record["coprime"] for record in gcds.values())
        expected_degree = u.degree() * residual.degree()
        assert preimage.degree() == expected_degree
        certificates.append({
            "target_marked_roots": name,
            "target_mark": target_mark,
            "target_root_polynomial": poly_record(residual),
            "homogeneous_preimage_polynomial": poly_record(preimage),
            "distinct_finite_preimage_count": expected_degree,
            "source_mark_at_each_preimage": 1,
            "local_degree_at_each_preimage": 1,
            "divisibility_required": f"{target_mark} divides 1 * 1",
            "divisibility_holds": False,
            "gcd_checks": gcds,
        })
    profile = pullback_profile(x, y, z)
    # In the target set R0 and R1 are disjoint; so are their complete preimages.
    f0 = record_poly(certificates[0]["homogeneous_preimage_polynomial"])
    f1 = record_poly(certificates[1]["homogeneous_preimage_polynomial"])
    assert sp.gcd(f0, f1).degree() == 0
    anchor_witnesses = []
    for anchor, pole_order in ((0, x - 1), (1, y - 1)):
        assert u.eval(anchor) != 0 and v.eval(anchor) == 0
        compatible = pole_order % profile["infinity_mark"] == 0
        anchor_witnesses.append({
            "source_state": anchor,
            "target_state": "infinity",
            "source_mark": 1,
            "target_mark": profile["infinity_mark"],
            "local_degree": pole_order,
            "compatible": compatible,
        })
    return {
        "signature": [x, y, z],
        "t_parameter": rational_text(t),
        "beta": poly_record(beta),
        "U": poly_record(u),
        "V": poly_record(v),
        "critical_numerator_primitive": poly_record(critical),
        "source_finite_marked_polynomial_primitive": poly_record(finite_marked),
        "source_profile": profile,
        "finite_marked_preimage_certificates": certificates,
        "total_distinct_unmarked_unramified_preimages": sum(
            c["distinct_finite_preimage_count"] for c in certificates
        ),
        "anchor_tests": anchor_witnesses,
        "strong_marked_self_transport_holds": False,
    }


def verify_exported_certificates(results: dict) -> int:
    """Verify coefficient-only exported gcd/Bezout certificates exactly."""
    checked = 0
    for control in results["newton_controls"]:
        common_comparisons = {
            "finite_source_marked_set": record_poly(control["source_finite_marked_polynomial_primitive"]),
            "Newton_denominator": record_poly(control["V"]),
            "Newton_critical_numerator": record_poly(control["critical_numerator_primitive"]),
        }
        u, v = record_poly(control["U"]), record_poly(control["V"])
        for certificate in control["finite_marked_preimage_certificates"]:
            residual = record_poly(certificate["target_root_polynomial"])
            preimage = record_poly(certificate["homogeneous_preimage_polynomial"])
            assert homogeneous_composition(residual, u, v).as_expr() == preimage.as_expr()
            comparisons = {**common_comparisons, "preimage_derivative": preimage.diff()}
            for key, gcd_certificate in certificate["gcd_checks"].items():
                comparison = comparisons[key]
                common = record_poly(gcd_certificate["gcd"])
                assert sp.gcd(preimage, comparison).monic() == common
                if "bezout_coefficient_for_preimage" in gcd_certificate:
                    s = record_poly(gcd_certificate["bezout_coefficient_for_preimage"])
                    r = record_poly(gcd_certificate["bezout_coefficient_for_comparison"])
                    assert s * preimage + r * comparison == common
                checked += 1
    return checked


def run_audit() -> dict:
    profiles = [pullback_profile(x, y, z)
                for x in range(2, 8) for y in range(2, 8) for z in range(2, 10)]
    polynomial_profiles = []
    for x in range(2, 8):
        for y in range(2, 8):
            r0, r1 = beta_residuals(x, y)
            polynomial_profiles.append({
                "x": x, "y": y,
                "beta": poly_record(beta_polynomial(x, y)),
                "R0": poly_record(r0), "R1": poly_record(r1),
                "residuals_squarefree_disjoint_and_away_from_anchors": True,
            })
    # All>2 controls include both the collision parameter used in Stage04 and
    # an exterior real parameter.  No attracting-cycle claim is inferred here.
    control_specs = [
        (2, 2, 5, sp.Rational(1, 2), True),
        (3, 3, 5, sp.Rational(1, 2), True),
        (3, 3, 3, sp.Rational(1, 2), False),
        (3, 3, 5, sp.Rational(1331, 51984), False),
        (3, 3, 5, sp.Rational(-37, 20), False),
    ]
    controls = [newton_counterexample(x, y, z, t, include_bezout=bezout)
                for x, y, z, t, bezout in control_specs]
    beal_profiles = [p for p in profiles if min(p["x"], p["y"], p["z"]) > 2]
    assert len(profiles) == 288 and len(beal_profiles) == 175
    assert all(p["source_geometry"] == "hyperbolic" for p in beal_profiles)
    results = {
        "schema": "fang-and-fox-beal-stage05-transport-v1",
        "sympy_version": sp.__version__,
        "exact_arithmetic_only": True,
        "conventions": {
            "state_variable": "T",
            "arithmetic_parameter": "t",
            "marked_morphism_condition": "target_mark divides local_degree * source_mark",
            "minimal_compatible_source_mark": "m / gcd(m, local_degree)",
            "euler_characteristic": "2 - sum_over_marked_points(1 - 1/m)",
            "weighted_RH": "degree * chi_target - chi_source = sum(e/m_target - 1/m_source)",
            "beta_weighted_defect": "(degree - gcd(z,degree)) / z",
            "scope": "Strong marked-source self-transport by canonical beta-Newton maps; not Beal itself.",
        },
        "sweep": {
            "x_range_inclusive": [2, 7], "y_range_inclusive": [2, 7],
            "z_range_inclusive": [2, 9],
            "signature_count": len(profiles),
            "unique_beta_polynomial_count": len(polynomial_profiles),
            "source_geometry_counts": dict(Counter(p["source_geometry"] for p in profiles)),
            "weighted_RH_identity_pass_count": sum(p["weighted_RH_identity_verified"] for p in profiles),
            "all_exponents_gt_2_count": len(beal_profiles),
            "all_exponents_gt_2_hyperbolic_count": sum(p["source_geometry"] == "hyperbolic" for p in beal_profiles),
            "all_exponents_gt_2_self_morphism_excluded_count": sum(
                p["degree_gt_1_self_morphism_excluded_by_chi"] for p in beal_profiles
            ),
            "profiles": profiles,
            "polynomial_profiles": polynomial_profiles,
        },
        "newton_controls": controls,
        "limitations": [
            "The finite sweep is a consistency check, not a proof for unbounded exponents.",
            "The accompanying weighted-RH argument is needed for a general self-morphism no-go.",
            "No Beal counterexample or Beal proof is claimed.",
            "No numerical orbit, cycle, eigenvalue, or Mandelbrot conclusion is certified by this module.",
            "Changing or forgetting the marks changes the transport question.",
        ],
    }
    results["exported_gcd_checks_verified"] = verify_exported_certificates(results)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("transport_results.json"))
    parser.add_argument("--verify", type=Path, help="Verify a previously exported JSON instead of regenerating it.")
    args = parser.parse_args()
    if args.verify:
        results = json.loads(args.verify.read_text())
        checked = verify_exported_certificates(results)
        print(f"Verified {checked} exact exported gcd/Bezout checks.")
        return
    results = run_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    sweep = results["sweep"]
    print(f"Wrote {args.output}")
    print(f"Weighted RH: {sweep['weighted_RH_identity_pass_count']}/{sweep['signature_count']} exact identities.")
    print(f"Source geometries: {sweep['source_geometry_counts']}.")
    print(f"All-exponents->2 hyperbolic: {sweep['all_exponents_gt_2_hyperbolic_count']}/{sweep['all_exponents_gt_2_count']}.")
    print(f"Newton controls: {len(results['newton_controls'])}; exported gcd checks: {results['exported_gcd_checks_verified']}.")


if __name__ == "__main__":
    main()
