#!/usr/bin/env python3
"""Exact hyperelliptic model and branch flower for the Stage05 genus-two cover."""
import json
from pathlib import Path
import sympy as s


def run():
    T,V,Y=s.symbols('T V Y')
    r0=6*T**2-15*T+10
    r1=6*T**2+3*T+1
    F=s.Poly(s.expand(r1*V**3-r0),T)
    a,b,c=F.all_coeffs()
    D=s.expand(b*b-4*a*c)
    assert D == -15*V**6+354*V**3-15
    # Completing the square: Y=2aT+b. The inverse holds on a nonempty open set.
    assert s.expand((2*a*T+b)**2-D-4*a*F.as_expr())==0
    assert s.simplify(F.as_expr().subs(T,(Y-b)/(2*a))-(Y**2-D)/(4*a))==0
    assert s.gcd(s.Poly(D,V),s.Poly(s.diff(D,V),V)).degree()==0
    assert s.expand(V**6*D.subs(V,1/V)-D)==0
    q=s.symbols('q')
    qpoly=5*q**2-118*q+5
    eta_plus=(s.Integer(59)+24*s.sqrt(6))/5
    eta_minus=(s.Integer(59)-24*s.sqrt(6))/5
    assert s.simplify(eta_plus*eta_minus)==1
    assert s.simplify(qpoly.subs(q,eta_plus))==0
    assert s.simplify(qpoly.subs(q,eta_minus))==0
    assert s.expand(D.subs(V,-1))==-384
    assert D.subs(V,1)==324
    branch=[]
    for sign,eta in (('inner',eta_minus),('outer',eta_plus)):
        radius=float(s.real_root(eta,3).evalf(30))
        for k in range(3):
            point=radius*s.exp(2*s.pi*s.I*k/3)
            branch.append({'ring':sign,'angle_index':k,'radius':radius,
                           'point':[float(s.re(point).evalf()),float(s.im(point).evalf())]})
    # eta is norm one, but not an algebraic integer: its primitive minimal
    # polynomial is not monic. Avoid calling it an algebraic-integer unit.
    result={
        'status':'EXACT_SYMBOLIC_IDENTITIES_PASS_NUMERICAL_BRANCH_COORDINATES',
        'affine_curve':str(F.as_expr()),
        'hyperelliptic_curve':'Y**2 = -15*V**6 + 354*V**3 - 15',
        'Y_definition':str(2*a*T+b),
        'inverse_T':str((Y-b)/(2*a)),
        'birational_inverse_domain':'V**3 != 1; extend using smooth projective normalization',
        'sextic_squarefree':True,'branch_count':6,'genus':2,
        'exact_symmetries':['(V,Y) -> (omega*V,Y), omega**3=1',
                            '(V,Y) -> (1/V,Y/V**3) on the common affine domain'],
        'eta_polynomial':str(qpoly),
        'eta_plus':str(eta_plus),'eta_minus':str(eta_minus),
        'eta_product':'1',
        'eta_algebraic_integer':False,
        'radii_cubed_are_eta':True,'branch_coordinates_numerical':branch,
        'rational_positive_control':{'V':'1','Y':'18','T':'1/2'},
        'negative_real_V_control':{'V':'-1','Y_squared':'-384','real_point_exists':False},
        'scope':'Exact branch geometry, not an exclusion of primitive Beal parameters.'}
    return result


if __name__=='__main__':
    result=run()
    output=Path(__file__).with_name('hyperelliptic_flower_results.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(output)
