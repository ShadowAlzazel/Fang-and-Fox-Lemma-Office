#!/usr/bin/env python3
"""An exact genus-two cover for the beta_(3,3), target-(3,3,5) control.

Dependency: SymPy >= 1.12; developed and tested with SymPy 1.14.
Run: python genus_two_cover.py [--output genus_two_results.json]

T,V are curve coordinates.  t is a parameter and w=TV/(T-1).
All arithmetic checks are exact.  This construction does not solve Beal.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path

import sympy as sp

T, V, W, u = sp.symbols("T V w u")
A, B = sp.symbols("A B", nonzero=True)


def zero(expression: sp.Expr) -> bool:
    return sp.cancel(expression) == 0


def poly_record(expression: sp.Expr, variable: sp.Symbol = T) -> dict:
    poly = sp.Poly(expression, variable, domain=sp.QQ)
    return {
        "variable": str(variable),
        "degree": int(poly.degree()),
        "coefficients_descending": [str(c) for c in poly.all_coeffs()],
        "expression": str(poly.as_expr()),
    }


def run_audit() -> dict:
    beta = 6*T**5 - 15*T**4 + 10*T**3
    r0 = 6*T**2 - 15*T + 10
    r1 = 6*T**2 + 3*T + 1
    curve = r1*V**3 - r0
    w_expression = T*V/(T - 1)
    assert zero(beta - T**3*r0)
    assert zero(beta - 1 - (T - 1)**3*r1)
    assert zero(sp.diff(beta, T) - 30*T**2*(T - 1)**2)

    gcds = {
        "gcd_R0_R1": sp.gcd(r0, r1),
        "gcd_R0_R0prime": sp.gcd(r0, sp.diff(r0, T)),
        "gcd_R1_R1prime": sp.gcd(r1, sp.diff(r1, T)),
        "gcd_R0_T_times_Tminus1": sp.gcd(r0, T*(T - 1)),
        "gcd_R1_T_times_Tminus1": sp.gcd(r1, T*(T - 1)),
    }
    assert all(sp.degree(value, T) == 0 for value in gcds.values())
    assert sp.degree(r0, T) == 2 and sp.degree(r1, T) == 2
    assert sp.discriminant(r0, T) == -15
    assert sp.discriminant(r1, T) == -15

    # Infinity of the normalized covering, not the plane projective closure.
    numerator_at_infinity = sp.expand(u**2*r0.subs(T, 1/u))
    denominator_at_infinity = sp.expand(u**2*r1.subs(T, 1/u))
    assert numerator_at_infinity.subs(u, 0) == denominator_at_infinity.subs(u, 0) == 6
    assert sp.gcd(V**3 - 1, 3*V**2) == 1

    # Kummer extension: simple valuations +1 and -1 forbid a cube, over Qbar(T)
    # as well as Q(T).  Since the polynomial in V has degree three, this also
    # certifies irreducibility (a reducible cubic would have a rational root).
    kummer_degree = 3
    valuations = [1, 1, -1, -1]
    local_indices = [kummer_degree // gcd(kummer_degree, abs(v)) for v in valuations]
    assert local_indices == [3, 3, 3, 3]
    ramification_projection = sum(e - 1 for e in local_indices)
    twice_genus_minus_two = -2*kummer_degree + ramification_projection
    genus = (twice_genus_minus_two + 2)//2
    assert twice_genus_minus_two == 2 and genus == 2

    # Fibers of beta o projection: algebraically closed geometric points.
    composite_fibers = [
        {"target": "0", "points_over_anchor": 3, "points_over_residual_roots": 2,
         "point_count": 5, "local_degree_each": 3, "target_mark": 3},
        {"target": "1", "points_over_anchor": 3, "points_over_residual_roots": 2,
         "point_count": 5, "local_degree_each": 3, "target_mark": 3},
        {"target": "infinity", "point_count": 3, "local_degree_each": 5, "target_mark": 5},
    ]
    composite_degree = 15
    for fiber in composite_fibers:
        assert fiber["point_count"]*fiber["local_degree_each"] == composite_degree
        assert fiber["local_degree_each"] == fiber["target_mark"]
    composite_ramification = sum(f["point_count"]*(f["local_degree_each"] - 1)
                                  for f in composite_fibers)
    chi_target = sp.Rational(1, 3) + sp.Rational(1, 3) + sp.Rational(1, 5) - 1
    chi_curve = 2 - 2*genus
    assert composite_ramification == 32
    assert -2*composite_degree + composite_ramification == twice_genus_minus_two
    assert composite_degree*chi_target == chi_curve == -2

    # Exact rational identities; the coordinate substitution excludes T=0,1,
    # with the resulting finite cover extending on smooth projective models.
    ratio_identity = zero(beta/(beta - 1) - (T/(T - 1))**3*r0/r1)
    fiber_product_identity = zero((beta - 1)*w_expression**3 - beta - T**3*curve)
    assert ratio_identity and fiber_product_identity

    # Correct sign for a positive-integer Beal point A^3+B^3=C^5.
    t_from_ratio = A**3/(A**3 + B**3)
    v_from_ratio = -A*(T - 1)/(B*T)
    substituted_curve = sp.cancel(curve.subs(V, v_from_ratio))
    lift_identity = zero(substituted_curve + (A**3 + B**3)/(B**3*T**3)*(beta - t_from_ratio))
    assert lift_identity
    assert zero(t_from_ratio/(t_from_ratio - 1) + (A/B)**3)
    assert zero(w_expression.subs(V, v_from_ratio) + A/B)

    # Rational point that passes the geometry and fails the (3,3,5) arithmetic gate.
    control_t, control_T, control_V = sp.Rational(1, 2), sp.Rational(1, 2), sp.Integer(1)
    control_w = w_expression.subs({T: control_T, V: control_V})
    assert beta.subs(T, control_T) == control_t
    assert curve.subs({T: control_T, V: control_V}) == 0
    assert control_w == -1 and control_w**3 == control_t/(control_t - 1)
    fifth_root_floor, denominator_is_fifth_power = sp.integer_nthroot(2, 5)
    assert denominator_is_fifth_power is False

    # Optional exact flower symmetry: target t <-> 1-t, w <-> 1/w.
    assert zero(r0.subs(T, 1 - T) - r1)
    assert zero(r1.subs(T, 1 - T) - r0)
    assert zero(beta.subs(T, 1 - T) - (1 - beta))
    assert zero(curve.subs({T: 1 - T, V: 1/V}, simultaneous=True) + curve/V**3)
    assert zero(w_expression.subs({T: 1 - T, V: 1/V}, simultaneous=True) - 1/w_expression)

    return {
        "schema": "fang-and-fox-beal-stage05-genus-two-v1",
        "sympy_version": sp.__version__,
        "exact_arithmetic_only": True,
        "model": {
            "description": "Smooth projective normalization of R1(T)*V^3 - R0(T) = 0.",
            "affine_equation": str(curve),
            "beta": poly_record(beta), "R0": poly_record(r0), "R1": poly_record(r1),
            "beta_derivative": str(sp.factor(sp.diff(beta, T))),
            "base_signature": [3, 3, 5],
            "minimal_source_marks": {"four_residual_roots": 3, "0": 1, "1": 1, "infinity": 1},
            "gcd_checks": {key: str(value) for key, value in gcds.items()},
            "R0_discriminant": "-15", "R1_discriminant": "-15",
            "affine_smoothness_argument": [
                "F_V=3*R1*V^2. At R1=0, F=-R0 is nonzero by gcd(R0,R1)=1.",
                "At V=0, F=0 requires R0=0, where F_T=-R0prime is nonzero.",
                "Thus the affine model is smooth; missing pole/infinity points are supplied by normalization.",
            ],
        },
        "projection_to_T_line": {
            "degree": kummer_degree,
            "geometrically_irreducible": True,
            "irreducibility_argument": "R0/R1 has valuations +1 and -1 at simple disjoint roots; it is not a cube even in Qbar(T). A reducible cubic in V would have a root.",
            "branch_point_count": 4,
            "branch_valuations": valuations,
            "ramification_index_at_each_branch_point": local_indices,
            "ramification_sum": ramification_projection,
            "infinity_fiber_geometric_point_count": 3,
            "infinity_local_degrees": [1, 1, 1],
            "infinity_unit_numerator": poly_record(numerator_at_infinity, u),
            "infinity_unit_denominator": poly_record(denominator_at_infinity, u),
            "infinity_residue_equation": "V^3=1",
            "infinity_residue_roots_simple": True,
            "RH_equation": "2g-2 = 3*(-2) + 4*(3-1) = 2",
            "genus": genus,
        },
        "composite_to_target": {
            "map": "t=beta(T)", "degree": composite_degree,
            "fibers": composite_fibers,
            "other_branch_points": 0,
            "ramification_sum": composite_ramification,
            "RH_equation": "2g-2 = 15*(-2) + 32 = 2",
            "target_orbifold_chi": str(chi_target),
            "source_curve_chi": chi_curve,
            "orbifold_cover_identity": "chi(C)=15*chi(3,3,5)=-2",
            "unramified_as_orbifold_cover": True,
            "interpretation": "An ordinary branched map of compact curves; exact covering after the target marks are included.",
        },
        "transport_identities": {
            "ratio": "beta/(beta-1) = (T/(T-1))^3 * R0/R1",
            "ratio_verified": ratio_identity,
            "w_coordinate": "w=T*V/(T-1)",
            "w_relation": "w^3=t/(t-1)",
            "target_parameter_from_w": "t=w^3/(w^3-1)",
            "fiber_product_identity": "(beta-1)*w^3-beta = T^3*(R1*V^3-R0), after w=T*V/(T-1)",
            "fiber_product_identity_verified": fiber_product_identity,
            "coordinate_domain_note": "These rational coordinate formulas apply away from their displayed poles; the covering uses smooth projective models.",
        },
        "arithmetic_lift": {
            "hypothesis": "Positive A,B,C with A^3+B^3=C^5; primitivity is a separate arithmetic condition.",
            "t": "A^3/C^5=A^3/(A^3+B^3)",
            "signed_cubic_ratio": "t/(t-1)=-(A/B)^3",
            "w": "-A/B", "V": "-(A/B)*(T-1)/T",
            "exact_substitution_identity": "F(T,-A*(T-1)/(B*T)) = -(A^3+B^3)/(B^3*T^3)*(beta(T)-A^3/(A^3+B^3))",
            "exact_substitution_identity_verified": lift_identity,
            "choose_T": "A root of beta(T)-t; t in (0,1) ensures T is neither 0 nor 1.",
            "field": "K=Q(T); V lies in K without a further cubic extension.",
            "maximum_field_degree_over_Q": 5,
            "rational_T_guaranteed": False,
            "rational_lift_over_given_t_guaranteed": False,
            "degree_tower": "[Q(C):Q(t)]=3*5=15; [Q(w):Q(t)]=3; hence [Q(C):Q(w)]=5.",
            "degree_of_w_map": 5,
            "bounded_degree_caveat": "Every rational w has a nonempty fiber containing a point of degree at most 5. Such points alone cannot impose the missing fifth-power denominator or primitivity conditions.",
        },
        "rational_control": {
            "t": str(control_t), "T": str(control_T), "V": str(control_V), "w": str(control_w),
            "point_on_C_verified": True, "beta_parameter_verified": True,
            "reduced_parameter_numerators_denominator": [1, 1, 2],
            "primitive_335_parameter_gate": False,
            "gate_failure": "Reduced denominator 2 is not a fifth power.",
            "fifth_root_floor_of_denominator": int(fifth_root_floor),
            "factor_2beta_minus_1": str(sp.factor(2*beta - 1)),
        },
        "symmetry": {
            "curve_involution": "(T,V) -> (1-T,1/V)",
            "target_action": "t -> 1-t", "w_action": "w -> 1/w",
            "all_rational_identities_verified": True,
        },
        "limits_and_next_steps": [
            "This is a constructive geometric cover, not an arithmetic obstruction or a Beal proof.",
            "Genus two constrains rational points; a lift over a degree-at-most-five extension is a different problem.",
            "Track the field K, its ramification, integrality, fifth-power denominator, and primitive valuations.",
            "Newton does not automatically lift to a self-map of this curve; any proposed lift or correspondence needs its own compatibility proof.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("genus_two_results.json"))
    args = parser.parse_args()
    results = run_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    print(f"Wrote {args.output}")
    print("Exact control: genus 2; projection degree 3; (3,3,5) orbifold-cover degree 15.")
    print("Signed transport identities, rational non-Beal control, and arithmetic field caveats verified.")


if __name__ == "__main__":
    main()
