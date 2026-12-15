#!/usr/bin/env python3
"""Independent bounded checks of the primitive bridge and copied program APIs."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json

from arithmetic_lift import analyze_equality, analyze_parameter


def small_power(n,k):
    """Independent exhaustive recognition for the small audit domain."""
    return any(v**k == n for v in range(1,n+1))


def run():
    equalities = primitive = 0
    for x,y,z in product(range(2,6),repeat=3):
        target = {C**z:C for C in range(1,13)}
        for A,B in product(range(1,13),repeat=2):
            C = target.get(A**x+B**y)
            if C is None:
                continue
            equalities += 1
            data = analyze_equality(A,x,B,y,C,z)
            t=Fraction(A**x,C**z)
            a,c=t.numerator,t.denominator
            independent = small_power(a,x) and small_power(c-a,y) and small_power(c,z)
            assert (data['primitive_lift']['primitive_bases'] is not None) == independent
            D=data['powered_terms_gcd']
            # Independent enumeration needs only test integer roots <=12 in this small domain.
            D_is_L = any(k**lcm(x,y,z)==D for k in range(1,13))
            assert D_is_L == independent
            if gcd(gcd(A,B),C)==1:
                primitive += 1
                assert data['primitive_lift']['primitive_bases'] == [A,B,C]
    assert (equalities,primitive)==(43,20)
    assert 11**3+37**3 == 228**2
    assert 2508**3+8436**3 == 228**5
    assert gcd(gcd(2508,8436),228)==228
    a=analyze_parameter('1331/51984',3,3,2)
    b=analyze_parameter('1331/51984',3,3,5)
    assert a['primitive_bases']==[11,37,228] and b['primitive_bases'] is None
    for M in range(2,101):
        assert gcd(M,M+1)==gcd(M,2*M+1)==gcd(M+1,2*M+1)==1
        residual=M**3+(M+1)**3-(2*M+1)**3
        assert residual==-3*M*(M+1)*(2*M+1) and residual!=0 and residual % M==0
    result={'status':'PASS','independent_base_bound_inclusive':12,
            'independent_exponents_inclusive':[2,5],'ordered_equalities':equalities,
            'primitive_equalities':primitive,'universal_cubic_modulus_controls_checked':99,
            'shared_flower_two_signatures':'PASS','scope':'Finite checks supporting the written elementary proofs; no unbounded exclusion.'}
    Path(__file__).with_name('audit_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
    return result


if __name__=='__main__':
    run()
