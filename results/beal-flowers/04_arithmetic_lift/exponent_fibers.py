#!/usr/bin/env python3
"""Finite divisor lattices of allowable exponents at a supplied rational point.

Factorization here is deliberately bounded. Fixed-signature recognition in
arithmetic_lift.py uses integer roots and does not require factoring.
"""
from fractions import Fraction
from functools import reduce
import itertools
import json
import math
from pathlib import Path

from arithmetic_lift import analyze_parameter, exact_fraction, prime_factorization


def maximal_power_exponent(n):
    """Return gcd of prime valuations; zero denotes the unit 1."""
    if type(n) is not int or not 1 <= n <= 10**8:
        raise ValueError('Use integer 1 <= n <= 10^8 for this explanatory factorization')
    factors = prime_factorization(n)
    return reduce(math.gcd, factors.values(), 0)


def exponent_options(n):
    """All allowed exponents >=2, with an explicit infinite-unit convention."""
    e = maximal_power_exponent(n)
    return {'maximal_exponent': e,
            'unit_all_exponents_at_least_two': n == 1,
            'finite_allowed_exponents': None if n == 1 else [k for k in range(2,e+1) if e % k == 0],
            'unit_preview_2_through_12': list(range(2,13)) if n == 1 else None,
            'has_an_exponent_greater_than_two': n == 1 or e >= 3}


def signature_fiber(t):
    """Describe the full exponent fiber for bounded reduced powered terms."""
    t = exact_fraction(t)
    if not 0 < t < 1:
        raise ValueError('Require 0 < t < 1')
    a,c = t.numerator,t.denominator
    b = c-a
    if max(a,b,c) > 10**8:
        return {'t':str(t),'status':'EXPLANATORY_FACTORIZATION_BOUND',
                'note':'Use analyze_parameter for exact fixed-signature gates without factoring.'}
    options = [exponent_options(n) for n in (a,b,c)]
    no_units = all(n > 1 for n in (a,b,c))
    finite_signatures = list(itertools.product(*(o['finite_allowed_exponents'] for o in options))) if no_units else None
    has_beal = all(o['has_an_exponent_greater_than_two'] for o in options)
    beal_lift = None
    if has_beal:
        signature = [3 if n == 1 else next(k for k in o['finite_allowed_exponents'] if k > 2)
                     for n,o in zip((a,b,c),options)]
        beal_lift = analyze_parameter(t,*signature)
        assert beal_lift['primitive_bases'] is not None
    return {'t':str(t),'reduced_powered_terms':[a,b,c],'status':'EXACT_DIVISOR_FIBER',
            'terms':dict(zip(('a','b','c'),options)),
            'finite_signature_list_if_no_units':finite_signatures,
            'admits_any_all_exponents_greater_than_two_signature':has_beal,
            'all_large_exponent_lift_if_any':beal_lift,
            'scope':'All signatures at this supplied bounded rational point; not all rational points.'}


def run():
    controls = [signature_fiber(t) for t in ['1331/51984','169/512','4913/5041','1/9','1/8','1/2','125/343','125/341']]
    assert maximal_power_exponent(648) == 1  # 2^3*3^4: large valuations alone are insufficient.
    assert controls[0]['finite_signature_list_if_no_units'] == [(3,3,2)]
    assert controls[1]['finite_signature_list_if_no_units'] == [(2,3,3),(2,3,9)]
    for row in controls:
        if row['finite_signature_list_if_no_units'] is not None:
            for signature in row['finite_signature_list_if_no_units']:
                assert analyze_parameter(row['t'],*signature)['primitive_bases'] is not None
    result = {'controls':controls,
              'valuation_size_negative_control':{'n':648,'factorization':{'2':3,'3':4},'maximal_power_exponent':1,
                  'conclusion':'All prime exponents being at least three does not make an integer a perfect power.'},
              'no_global_beal_exclusion_claimed':True}
    output = Path(__file__).with_name('exponent_fiber_results.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS: {len(controls)} exact exponent fibers; unit terms handled explicitly.')
    return result


if __name__ == '__main__':
    run()
