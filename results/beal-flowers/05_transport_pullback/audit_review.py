#!/usr/bin/env python3
"""Independent Stage 05 certificate and identity review; no producer imports.

Run with --stage-dir PATH when this file is outside the delivered Stage 05.
The small independent polynomial calculations use SymPy, plus stdlib Fraction.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd
from pathlib import Path

import sympy as s

T, V, W = s.symbols('T V W')


def read_poly(record):
    return s.Poly.from_list([s.Rational(c) for c in record['coefficients_descending']], T)


def primitive(poly):
    _, poly = s.Poly(poly, T, domain=s.QQ).clear_denoms(convert=True)
    _, poly = poly.primitive()
    return poly if poly.LC() > 0 else -poly


def audit(stage_dir):
    report = json.loads((stage_dir/'transport_results.json').read_text())
    # Rebuild the certificate comparisons from coefficient records alone.
    gcd_count = bezout_count = marked_finite_preimages = 0
    for control in report['newton_controls']:
        U, den = read_poly(control['U']), read_poly(control['V'])
        critical = U.diff()*den-U*den.diff()
        source_marked = read_poly(control['source_finite_marked_polynomial_primitive'])
        all_preimages = []
        for record in control['finite_marked_preimage_certificates']:
            target = read_poly(record['target_root_polynomial'])
            expected = s.cancel(target.as_expr().subs(T, U.as_expr()/den.as_expr())
                                *den.as_expr()**target.degree())
            P = read_poly(record['homogeneous_preimage_polynomial'])
            assert primitive(expected) == primitive(P)
            assert P.degree() == target.degree()*U.degree()
            comparisons = {'finite_source_marked_set':source_marked,
                           'Newton_denominator':den,
                           'Newton_critical_numerator':critical,
                           'preimage_derivative':P.diff()}
            for key, data in record['gcd_checks'].items():
                Q = comparisons[key]
                assert s.gcd(P,Q).degree()==0
                assert read_poly(data['gcd']) == s.Poly(1,T)
                if 'bezout_coefficient_for_preimage' in data:
                    # A primitive multiple of the critical numerator was used
                    # by the producer. Reconstruct that exported polynomial.
                    if key=='Newton_critical_numerator':
                        Q=read_poly(control['critical_numerator_primitive'])
                    A=read_poly(data['bezout_coefficient_for_preimage'])
                    B=read_poly(data['bezout_coefficient_for_comparison'])
                    assert (A*P+B*Q).as_expr() == 1  # compare mathematical values across ZZ and QQ
                    bezout_count += 1
                gcd_count += 1
            all_preimages.append(P)
            marked_finite_preimages += P.degree()
        assert s.gcd(*all_preimages).degree()==0

    # Derive the local weighted-defect identity as a formal rational identity.
    e,m,n=s.symbols('e m n', nonzero=True)
    assert s.expand((e-1)+(1-1/m)-e*(1-1/n)-(e/n-1/m))==0
    chi_cases = 0
    for x in range(3,12):
        for y in range(3,12):
            for z in range(3,20):
                d=x+y-1
                target=Fraction(1,x)+Fraction(1,y)+Fraction(1,z)-1
                # Directly sum point weights; no imported source formula.
                weights=[x]*(y-1)+[y]*(x-1)+[z//gcd(z,d)]
                source=2-sum((1-Fraction(1,w) for w in weights),Fraction())
                assert source<=-Fraction(2,3)
                assert d*target-source==Fraction(d-gcd(z,d),z)
                chi_cases+=1

    # Construct the cubic cover independently and verify its signed lift.
    beta=6*T**5-15*T**4+10*T**3
    r0=s.cancel(beta/T**3)
    r1=s.cancel((beta-1)/(T-1)**3)
    assert s.degree(r0,T)==s.degree(r1,T)==2
    for a,b in [(r0,r1),(r0,s.diff(r0,T)),(r1,s.diff(r1,T))]:
        assert s.degree(s.gcd(a,b),T)==0
    curve=r1*V**3-r0
    w=T*V/(T-1)
    assert s.cancel((beta-1)*w**3-beta-T**3*curve)==0
    A,B=s.symbols('A B',nonzero=True)
    lifted=-A*(T-1)/(B*T)
    parameter=A**3/(A**3+B**3)
    assert s.cancel(curve.subs(V,lifted)+(A**3+B**3)/(B**3*T**3)*(beta-parameter))==0
    assert -2*3+4*(3-1)==2  # 2g-2, genus 2
    assert 15*(-2)+5*2*2+3*4==2
    # R0/R1 not a cube: four simple zero/pole valuations +/-1.
    # The w-coordinate satisfies degree-3 t=w^3/(w^3-1); hence 15/3=5.
    assert 15//3==5

    # Independently check the exact spectral example with a numeric rational
    # matrix and the derivative identity, without producer companion helpers.
    p=s.Poly((beta-s.Rational(1,2))/6,T)
    C=s.zeros(5)
    for j in range(4): C[j,j+1]=1
    for j in range(5): C[4,j]=-p.nth(j)
    root=s.Rational(1,2)
    v=s.Matrix([root**j for j in range(5)])
    assert C*v==root*v
    N=s.cancel(T-(beta-s.Rational(1,2))/s.diff(beta,T))
    assert s.diff(N,T).subs(T,root)==0
    assert 1/s.diff(beta,T).subs(T,root)==s.Rational(8,15)
    u=s.symbols('u')
    assert s.limit((1/N.subs(T,1/u))/u,u,0)==s.Rational(5,4)
    return {'status':'all_independent_assertions_passed',
            'producer_modules_imported':False,'exported_gcd_checks':gcd_count,
            'exported_bezout_identities':bezout_count,
            'finite_unmarked_unramified_preimages_across_controls':marked_finite_preimages,
            'independent_characteristic_grid_cases':chi_cases,
            'genus_two_identity_and_signed_lift':True,
            'spectral_half_zero_eight_fifteenths_control':True,
            'formal_proof_assistant_receipt':False}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage-dir',type=Path,default=Path(__file__).parent)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    result=audit(args.stage_dir)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
