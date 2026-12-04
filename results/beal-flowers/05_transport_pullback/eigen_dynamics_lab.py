#!/usr/bin/env python3
"""Companion spectra, holomorphic root transport, and Newton multipliers.

Run: python eigen_dynamics_lab.py --output eigen_dynamics_results.json
Exact assertions use SymPy. Root paths and the cycle refinement are numerical
corroboration, explicitly separated from the exact assertions.
Dependencies: sympy, numpy, mpmath.
"""
from __future__ import annotations

import argparse
from itertools import permutations
import json
from math import comb, factorial, pi
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

T, t, u = sp.symbols("T t u")


def beta_polynomial(x: int, y: int):
    d = x + y - 1
    return sp.expand(sum((-1)**j * comb(d, x+j) * comb(x+j-1, j)
                         * T**(x+j) for j in range(y)))


def companion_matrix(polynomial, variable=T):
    """Top companion: Cv(r)=r v(r), v=(1,r,...,r^(d-1))."""
    p = sp.Poly(polynomial, variable).monic()
    d = p.degree()
    c = sp.zeros(d)
    for j in range(d-1):
        c[j, j+1] = 1
    for j in range(d):
        c[d-1, j] = -p.nth(j)
    return c


def left_eigenvector(polynomial, eigenvalue, variable=T):
    p = sp.Poly(polynomial, variable).monic()
    d = p.degree()
    ell = sp.zeros(d, 1)
    ell[d-1] = 1
    for j in range(d-1, 0, -1):
        ell[j-1] = sp.expand(eigenvalue*ell[j] + p.nth(j))
    return ell


def complex_record(z):
    z = complex(z)
    return [z.real, z.imag]


def permutation_cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        out.append(c)
    return out


def monodromy_loop(x, y, center, radius=0.02, steps=256):
    """Track polynomial eigenvalues around a parameter loop by full matching.

    This is a double-precision visualization, not a certified path-tracking
    proof. The cycle type has a separate exact local-ramification proof.
    """
    beta = sp.Poly(beta_polynomial(x, y), T)
    coefficients = np.array([complex(c) for c in beta.all_coeffs()])
    d = beta.degree()
    perms = np.array(list(permutations(range(d))), dtype=int)

    def roots_at(parameter):
        cs = coefficients.copy()
        cs[-1] -= parameter
        return np.roots(cs)

    initial = sorted(roots_at(center+radius), key=lambda z: (z.real, z.imag))
    previous = np.array(initial)
    parameter_path, paths = [], []
    minimum_separation = float("inf")
    maximum_step = 0.0
    minimum_assignment_gap = float("inf")
    maximum_residual = 0.0
    for k in range(steps+1):
        parameter = center + radius * np.exp(2j*pi*k/steps)
        current = roots_at(parameter)
        candidate_costs = np.sum(abs(current[perms]-previous[None, :])**2, axis=1)
        ordering = np.argsort(candidate_costs)
        current = current[perms[ordering[0]]]
        if k:
            maximum_step = max(maximum_step, float(max(abs(current-previous))))
            minimum_assignment_gap = min(minimum_assignment_gap,
                                         float(candidate_costs[ordering[1]]-
                                               candidate_costs[ordering[0]]))
        for i in range(d):
            for j in range(i):
                minimum_separation = min(minimum_separation,
                                         float(abs(current[i]-current[j])))
        maximum_residual = max(maximum_residual,
            float(max(abs(np.polyval(coefficients, current)-parameter))))
        if k % 2 == 0:
            parameter_path.append(complex_record(parameter))
            paths.append([complex_record(z) for z in current])
        previous = current
    endpoint_permutation = [int(np.argmin(abs(np.array(initial)-r)))
                            for r in previous]
    assert len(set(endpoint_permutation)) == d
    expected = x if center == 0 else y if center == 1 else d
    cycles = permutation_cycles(endpoint_permutation)
    assert sorted(map(len, cycles)) == sorted([expected]+[1]*(d-expected))
    assert maximum_residual < 1e-11
    assert maximum_step < minimum_separation/4
    assert minimum_assignment_gap > 0
    return {
        "status": "NUMERICAL_CORROBORATION_NOT_CERTIFIED_PATH_TRACKING",
        "x": x, "y": y, "center": center, "radius": radius, "steps": steps,
        "orientation": "counterclockwise",
        "initial_eigenvalues": [complex_record(z) for z in initial],
        "final_eigenvalues": [complex_record(z) for z in previous],
        "endpoint_permutation_start_label_to_endpoint_label": endpoint_permutation,
        "cycles_zero_based": cycles,
        "cycle_lengths": sorted(map(len, cycles)),
        "minimum_pairwise_root_separation": minimum_separation,
        "maximum_tracking_step": maximum_step,
        "minimum_best_vs_second_best_assignment_squared_cost_gap": minimum_assignment_gap,
        "maximum_polynomial_residual": maximum_residual,
        "parameter_path": parameter_path,
        "eigenvalue_paths_by_sample": paths,
        "exact_explanation": (
            "beta has ramification index x at state 0 over parameter 0 and "
            "index y at state 1 over parameter 1. These are its only finite "
            "critical values. A small positively oriented parameter loop "
            "therefore cycles exactly the x or y local root branches. "
            "A loop enclosing both finite critical values has degree-d cyclic "
            "monodromy because beta is a degree-d polynomial totally ramified at infinity."
        ),
    }


def exact_checks():
    sweep = []
    spectral = sp.symbols("s")
    for x in range(2, 5):
        for y in range(2, 5):
            b = beta_polynomial(x, y)
            p = b-t
            expected_derivative = (sp.Rational(factorial(x+y-1),
                                   factorial(x-1)*factorial(y-1)) *
                                   T**(x-1)*(1-T)**(y-1))
            assert sp.expand(sp.diff(b,T)-expected_derivative)==0
            assert b.subs(T,0)==0 and b.subs(T,1)==1
            c = companion_matrix(p)
            assert sp.expand(c.charpoly(spectral).as_expr()-
                             sp.Poly(p, T).monic().as_expr().subs(T, spectral)) == 0
            n = sp.cancel(T-p/sp.diff(b, T))
            assert sp.cancel(sp.diff(n, T)-p*sp.diff(b,T,2)/sp.diff(b,T)**2) == 0
            local_at_infinity = sp.cancel(1/n.subs(T, 1/u))
            infinity_multiplier = sp.limit(local_at_infinity/u, u, 0)
            d = x+y-1
            assert infinity_multiplier == sp.Rational(d,d-1)
            sweep.append({"x":x,"y":y,"degree":d,
                          "companion_characteristic_polynomial_verified": True,
                          "only_finite_critical_values_zero_one_verified": True,
                          "newton_derivative_identity_verified": True,
                          "infinity_multiplier": str(infinity_multiplier)})

    b = beta_polynomial(3,3)
    p = b-t
    c = companion_matrix(p)
    r = sp.Rational(1,2)
    p0 = p.subs(t,sp.Rational(1,2))
    c0 = c.subs(t,sp.Rational(1,2))
    v = sp.Matrix([r**k for k in range(5)])
    ell = left_eigenvector(p0,r)
    assert c0*v == r*v
    assert ell.T*c0 == r*ell.T
    eigenvalue_derivative = sp.cancel((ell.T*c.diff(t)*v)[0]/(ell.T*v)[0])
    implicit_derivative = 1/sp.diff(b,T).subs(T,r)
    assert eigenvalue_derivative == implicit_derivative == sp.Rational(8,15)
    # Formal identity on the root variety t=beta(r).
    R = sp.symbols("R")
    vr = sp.Matrix([R**k for k in range(5)])
    ellr = left_eigenvector(p,R)
    assert sp.expand((ellr.T*vr)[0]-sp.diff(p,T).subs(T,R)/6)==0
    assert (ellr.T*c.diff(t)*vr)[0] == sp.Rational(1,6)
    assert all(sp.cancel(a.subs(t,b.subs(T,R)))==0 for a in c*vr-R*vr)
    n = sp.cancel(T-p0/sp.diff(b,T))
    newton_multiplier = sp.diff(n,T).subs(T,r)
    assert newton_multiplier == 0
    mobius = (T-sp.I)/(T+sp.I)
    inverse_mobius = sp.I*(1+u)/(1-u)
    moved_r = sp.expand_complex(mobius.subs(T,r))
    assert moved_r == -sp.Rational(3,5)-4*sp.I/5
    q = sp.cancel((1-u)**5 * p0.subs(T,inverse_mobius)).expand()
    q = sp.Poly(q,u).as_expr()
    assert sp.simplify(q.subs(u,moved_r)) == 0
    cq = companion_matrix(q,u)
    assert sp.simplify(cq.det()-c0.det()) != 0  # not similar matrices
    moved_n = sp.cancel(mobius.subs(T,n.subs(T,inverse_mobius)))
    moved_multiplier = sp.simplify(sp.diff(moved_n,u).subs(u,moved_r))
    assert moved_multiplier == newton_multiplier

    a, bb = sp.symbols("a b", real=True)
    jac = sp.Matrix([[a,-bb],[bb,a]])
    assert jac.T*jac == (a*a+bb*bb)*sp.eye(2)
    assert sp.expand(jac.charpoly(spectral).as_expr()-
                     (spectral-(a+sp.I*bb))*(spectral-(a-sp.I*bb))) == 0
    saddle = sp.diag(sp.Rational(1,2),2)
    assert saddle[0,0] != saddle[1,1]  # Cauchy--Riemann fails
    return {"status":"EXACT_SYMPY_ASSERTIONS_PASS", "signature_sweep":sweep,
       "companion_vs_newton_counterexample":{
           "x":3,"y":3,"t":"1/2","root_companion_eigenvalue":"1/2",
           "right_eigenvector":[str(vv) for vv in v],
           "left_eigenvector":[str(vv) for vv in ell],
           "newton_fixed_point_multiplier":"0",
           "implicit_root_derivative_dt":str(implicit_derivative),
           "eigenvalue_derivative_left_right_formula":str(eigenvalue_derivative),
           "moved_companion_eigenvalue":str(moved_r),
           "moved_newton_multiplier":str(moved_multiplier),
           "companion_matrices_have_distinct_determinants":True},
       "holomorphic_jacobian":{
           "matrix":"[[a,-b],[b,a]]", "complex_eigenvalues":["a+i*b","a-i*b"],
           "squared_singular_values":["a^2+b^2","a^2+b^2"],
           "counterexample_nonholomorphic_saddle":{"matrix":[["1/2","0"],["0","2"]],
                 "Cauchy_Riemann_pass":False,"attracting_fixed_point":False}},
       "root_transport_exact_identity":
           "beta(r(t))=t => beta'(r(t))*r'(t)=1; ell^T C'(t)v/(ell^T v)=1/beta'(r)"}


def cycle_refinement():
    """Recompute an already interval-certified cycle, without recertifying it."""
    with mp.workdps(90):
        parameter = -mp.mpf(37)/20
        def beta(z): return 6*z*z-8*z**3+3*z**4
        def dbeta(z): return 12*z*(1-z)**2
        def ddbeta(z): return 12*(1-z)*(1-3*z)
        def newton(z): return z-(beta(z)-parameter)/dbeta(z)
        def derivative(z): return (beta(z)-parameter)*ddbeta(z)/dbeta(z)**2
        def fourth(z):
            for _ in range(4): z=newton(z)
            return z
        initial = mp.findroot(lambda z:fourth(z)-z,
                              (mp.mpf("0.3314068669"),mp.mpf("0.3314068670")),
                              tol=mp.mpf("1e-85"))
        cycle=[initial]
        for _ in range(3): cycle.append(newton(cycle[-1]))
        derivatives=[derivative(z) for z in cycle]
        multiplier=mp.fprod(derivatives)
        def mobius(z): return (z-mp.j)/(z+mp.j)
        def dmobius(z): return 2*mp.j/(z+mp.j)**2
        moved=[mobius(z) for z in cycle]
        moved_derivatives=[dmobius(newton(z))*derivative(z)/dmobius(z)
                           for z in cycle]
        moved_multiplier=mp.fprod(moved_derivatives)
        assert abs(multiplier-moved_multiplier)<mp.mpf("1e-80")
        assert max(abs(abs(z)-1) for z in moved)<mp.mpf("1e-85")
        # Individual transformed one-step derivatives generally differ.
        assert max(abs(a-b) for a,b in zip(derivatives,moved_derivatives))>mp.mpf("0.01")
        fmt=lambda z:mp.nstr(z,60)
        return {"status":"90_DIGIT_NUMERICAL_REFINEMENT_OF_EXISTING_EXACT_CERTIFICATE",
          "exact_certificate":"../03_arithmetic_audit/cycle_certificate.json",
          "x":2,"y":3,"t":"-37/20", "cycle":[fmt(z) for z in cycle],
          "newton_one_step_derivatives":[fmt(z) for z in derivatives],
          "cycle_multiplier":fmt(multiplier),
          "mobius":"M(T)=(T-i)/(T+i)",
          "conjugated_cycle":[[fmt(z.real),fmt(z.imag)] for z in moved],
          "conjugated_one_step_derivatives":[[fmt(z.real),fmt(z.imag)]
                                                 for z in moved_derivatives],
          "conjugated_cycle_multiplier":[fmt(moved_multiplier.real),fmt(moved_multiplier.imag)],
          "multiplier_difference_absolute":fmt(abs(multiplier-moved_multiplier)),
          "maximum_unit_circle_error":fmt(max(abs(abs(z)-1) for z in moved)),
          "cycle_closure_error":fmt(abs(newton(cycle[-1])-cycle[0])),
          "scope":"The Stage03 interval argument certifies period and attraction; these decimals only illustrate coordinate transport."}


def run():
    return {"schema":"beal-stage05-eigen-holomorphic-v1",
        "exact":exact_checks(),
        "root_monodromy":[monodromy_loop(3,3,center) for center in (0,1)]+
                          [monodromy_loop(3,3,0.5,radius=0.65)],
        "cycle_conjugacy":cycle_refinement(),
        "scope":[
            "Companion matrix spectra encode polynomial roots, not Newton stability multipliers.",
            "Root continuation transports solutions between parameter fibers locally away from t=0,1; loops can permute their labels.",
            "Cycle return multipliers are invariant under state-space holomorphic conjugacy. Individual one-step derivatives along nonfixed cycles need not be.",
            "Neither a companion eigenvalue nor its continuation records third-exponent perfect-power arithmetic by itself.",
            "These controls do not establish or refute Beal's conjecture."]}


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("eigen_dynamics_results.json"))
    args=parser.parse_args()
    result=run()
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(args.output),"exact_status":result["exact"]["status"],
          "exact_signatures":len(result["exact"]["signature_sweep"]),
          "monodromy_cycle_types":[r["cycle_lengths"] for r in result["root_monodromy"]],
          "cycle_multiplier":result["cycle_conjugacy"]["cycle_multiplier"]}))
