#!/usr/bin/env python3
"""Exact primitive-parameter tests for the Beal beta--Newton laboratory.

For fixed exponents x,y,z >= 2 and reduced 0<t=a/c<1, put b=c-a.
There is a primitive positive-integer equality A^x+B^y=C^z with this
parameter exactly when a,b,c are the prescribed exact powers. In that case
the primitive lift is unique. This is an equivalence, not a proof of Beal.

The census bounds the reduced denominator c, not the base C. It enumerates
ordered pairs (A,B) whose powered terms pass the first two gates and are
coprime, then tests the third gate. Absence in a finite box is only finite
absence. All arithmetic and residuals are integers or fractions.Fraction.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path


def plain_integer(value, name: str, minimum: int = 0) -> int:
    """Reject floats and bools rather than silently treating them as integers."""
    if type(value) is not int:
        raise TypeError(f'{name} must be a plain integer, not {type(value).__name__}')
    if value < minimum:
        raise ValueError(f'{name} must be at least {minimum}')
    return value


def exact_fraction(value) -> Fraction:
    """Accept rational strings, integers and Fraction; reject floating inputs."""
    if isinstance(value, Fraction):
        return value
    if type(value) in (int, str):
        return Fraction(value)
    raise TypeError('Parameter must be a Fraction, integer, or exact rational string')


def capped_power(base: int, exponent: int, cap: int) -> int:
    """Return base**exponent if <=cap, otherwise cap+1, without huge powers."""
    plain_integer(base, 'base')
    plain_integer(exponent, 'exponent')
    plain_integer(cap, 'cap')
    product, factor = 1, base
    while exponent:
        if exponent & 1:
            product *= factor
            if product > cap:
                return cap+1
        exponent >>= 1
        if exponent:
            factor *= factor
            if factor > cap:
                factor = cap+1
    return product


def integer_nth_root(n: int, exponent: int) -> tuple[int, bool]:
    """Return (floor(n**(1/exponent)), exact), with no floating arithmetic."""
    plain_integer(n, 'n')
    plain_integer(exponent, 'exponent', 1)
    if exponent == 1 or n < 2:
        return n, True
    bits = n.bit_length()
    if exponent >= bits:
        return 1, False
    lo = 1 << ((bits-1)//exponent)
    hi = 1 << ((bits+exponent-1)//exponent)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if capped_power(mid, exponent, n) <= n:
            lo = mid
        else:
            hi = mid
    return lo, capped_power(lo, exponent, n) == n


def prime_factorization(n: int) -> dict[int, int]:
    """Complete trial factorization for deliberately bounded positive inputs."""
    plain_integer(n, 'n', 1)
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        result[n] = result.get(n, 0)+1
    return result


def nearest_power(n: int, exponent: int) -> dict:
    """Find a nearest nonnegative exponent-th power; ties choose lower root."""
    root, exact = integer_nth_root(n, exponent)
    lower = root**exponent
    if exact:
        return {'root': root, 'power': n, 'signed_residual': 0}
    # If the upper power exceeds 2n-lower, it is farther away. This capped
    # comparison also handles an enormous exponent without materializing 2^k.
    threshold = 2*n-lower
    upper = capped_power(root+1, exponent, threshold)
    if upper <= threshold and upper-n < n-lower:
        return {'root': root+1, 'power': upper, 'signed_residual': n-upper}
    return {'root': root, 'power': lower, 'signed_residual': n-lower}


def power_gate(n: int, exponent: int, *, factor_limit: int = 10**8) -> dict:
    """Test an exact power and, for bounded inputs, expose prime defects."""
    plain_integer(n, 'n', 1)
    plain_integer(exponent, 'exponent', 2)
    plain_integer(factor_limit, 'factor_limit', 1)
    root, exact = integer_nth_root(n, exponent)
    factors = prime_factorization(n) if n <= factor_limit else None
    defects = None if factors is None else [
        {'prime': p, 'valuation': v, 'required_modulus': exponent,
         'valuation_remainder': v % exponent}
        for p, v in factors.items() if v % exponent]
    if defects is not None:
        assert exact == (not defects)
    return {'integer': n, 'exponent': exponent, 'floor_root': root,
            'is_exact_power': exact, 'exact_root': root if exact else None,
            'prime_factorization': factors,
            'factorization_status': 'COMPLETE' if factors is not None else 'SKIPPED_ABOVE_BOUND',
            'valuation_defects': defects,
            'nearest_power': nearest_power(n, exponent)}


def analyze_parameter(t, x: int, y: int, z: int, *, factor_limit=10**8) -> dict:
    """Return the three exact power gates and the unique primitive lift if any."""
    for value, name in [(x, 'x'), (y, 'y'), (z, 'z')]:
        plain_integer(value, name, 2)
    plain_integer(factor_limit, 'factor_limit', 1)
    t = exact_fraction(t)
    result = {'signature': [x,y,z], 't': str(t),
              'scope': 'Exact test for this rational parameter and fixed signature; not a global Beal decision procedure.'}
    if not 0 < t < 1:
        return {**result, 'status': 'OUTSIDE_POSITIVE_EQUALITY_INTERVAL',
                'primitive_bases': None, 'gates': None}
    a, c = t.numerator, t.denominator
    b = c-a
    assert math.gcd(a,b) == math.gcd(a,c) == math.gcd(b,c) == 1
    gates = {'numerator': power_gate(a,x,factor_limit=factor_limit),
             'complement': power_gate(b,y,factor_limit=factor_limit),
             'denominator': power_gate(c,z,factor_limit=factor_limit)}
    rays=[]
    if all(g['prime_factorization'] is not None for g in gates.values()):
        for name in ('numerator','complement','denominator'):
            gate=gates[name]
            for p,v in gate['prime_factorization'].items():
                pair=(v,0) if name=='numerator' else ((0,v) if name=='complement' else (-v,-v))
                rays.append({'prime':p,'ray':name,'multiplicity':v,
                             'valuation_t':pair[0],'valuation_one_minus_t':pair[1],
                             'required_divisor':gate['exponent'],
                             'signature_divisibility_passes':v%gate['exponent']==0})
        rays.sort(key=lambda row:row['prime'])
    else:
        rays=None
    admissible = all(g['is_exact_power'] for g in gates.values())
    bases = [gates[key]['exact_root'] for key in ('numerator','complement','denominator')] if admissible else None
    if bases:
        A,B,C = bases
        assert A**x+B**y == C**z
        assert math.gcd(A,B) == math.gcd(A,C) == math.gcd(B,C) == 1
        assert Fraction(A**x,C**z) == t
    return {**result, 'status': 'UNIQUE_PRIMITIVE_LIFT' if admissible else 'NO_PRIMITIVE_LIFT_FOR_THIS_SIGNATURE',
            'reduced_powered_terms': {'a':a,'b':b,'c':c},
            'pairwise_coprime_powered_terms': True, 'gates':gates,
            'prime_valuation_rays':rays,
            'valuation_ray_factorization_scope':'COMPLETE' if rays is not None else 'SKIPPED_ABOVE_FACTOR_BOUND',
            'failed_gates': [name for name,g in gates.items() if not g['is_exact_power']],
            'primitive_bases': bases}


def analyze_equality(A: int, x: int, B: int, y: int, C: int, z: int) -> dict:
    """Record a given representation separately from a primitive lift's existence."""
    for value,name in [(A,'A'),(B,'B'),(C,'C')]:
        plain_integer(value,name,1)
    for value,name in [(x,'x'),(y,'y'),(z,'z')]:
        plain_integer(value,name,2)
    a0,b0,c0 = A**x,B**y,C**z
    residual = a0+b0-c0
    result = {'bases':[A,B,C], 'signature':[x,y,z],
              'equation_residual':residual, 'base_gcd':math.gcd(math.gcd(A,B),C),
              't':str(Fraction(a0,c0))}
    if residual:
        return {**result, 'is_equality':False,
                'normalization_defect':str(Fraction(residual,c0)),
                'ratio_only_lift':analyze_parameter(Fraction(a0,c0),x,y,z)}
    D = math.gcd(math.gcd(a0,b0),c0)
    L = math.lcm(x,y,z)
    droot,dexact = integer_nth_root(D,L)
    lift = analyze_parameter(Fraction(a0,c0),x,y,z)
    assert dexact == (lift['primitive_bases'] is not None)
    return {**result, 'is_equality':True, 'powered_terms_gcd':D,
            'common_exponent_lcm':L, 'powered_gcd_is_exact_lcm_power':dexact,
            'powered_gcd_lcm_root':droot if dexact else None,
            'primitive_lift':lift}


def finite_census(x: int, y: int, z: int, denominator_bound: int = 2**20,
                  *, include_candidates: bool = False) -> dict:
    """Enumerate every reduced parameter passing the first two power gates."""
    for value,name in [(x,'x'),(y,'y'),(z,'z')]:
        plain_integer(value,name,2)
    plain_integer(denominator_bound,'denominator_bound',2)
    max_A = integer_nth_root(denominator_bound-1,x)[0]
    max_B = integer_nth_root(denominator_bound-1,y)[0]
    Aterms = [(A,A**x) for A in range(1,max_A+1)]
    Bterms = [(B,B**y) for B in range(1,max_B+1)]
    total, pair_count, candidates, closest, full = 0, 0, [], [], []
    for A,a in Aterms:
        for B,b in Bterms:
            c = a+b
            if c > denominator_bound:
                break
            total += 1
            if math.gcd(A,B) != 1:
                continue
            pair_count += 1
            C, exact = integer_nth_root(c,z)
            near = nearest_power(c,z)
            row = {'A':A,'B':B,'a':a,'b':b,'c':c,'t':str(Fraction(a,c)),
                   'C_floor':C,'denominator_is_exact_z_power':exact,
                   'nearest_C':near['root'],'nearest_C_power':near['power'],
                   'equation_residual_to_nearest_C':near['signed_residual']}
            if include_candidates:
                candidates.append(row)
            if not exact:
                closest=sorted(closest+[row],key=lambda r:(abs(r['equation_residual_to_nearest_C']),r['c'],r['a']))[:12]
            if exact:
                assert math.gcd(A,C)==math.gcd(B,C)==1
                full.append({'A':A,'B':B,'C':C,'a':a,'b':b,'c':c,'t':row['t']})
    candidates.sort(key=lambda r:(r['c'],r['a'],r['b']))
    full.sort(key=lambda r:(r['c'],r['a'],r['b']))
    result = {'signature':[x,y,z],'denominator_bound_inclusive':denominator_bound,
            'ordered_summands':True,'base_one_allowed':True,
            'powered_pair_count_before_coprimality':total,
            'primitive_pair_gate_count':pair_count,
            'full_primitive_lift_count':len(full),'full_primitive_lifts':full,
            'nearest_nonzero_residual_examples':closest,
            'scope':'Complete only for reduced denominator c<=H. Zero hits gives no conclusion above H or at other signatures.'}
    if include_candidates:
        result['pair_gate_candidates']=candidates
    return result


def modular_controls() -> list[dict]:
    """Positive pairwise-coprime representatives survive any fixed modulus."""
    rows = []
    for M in (2,6,30,210,2310,30030):
        A,B,C = M,M+1,2*M+1
        assert math.gcd(A,B)==math.gcd(A,C)==math.gcd(B,C)==1
        for x,y,z in ((3,3,3),(3,5,7),(3,4,3)):
            residual = A**x+B**y-C**z
            assert residual % M == 0
            assert residual != 0  # These explicit controls only.
            if (x,y,z)==(3,3,3):
                assert residual == -3*M*(M+1)*(2*M+1)
            rows.append({'M':M,'bases':[A,B,C],'signature':[x,y,z],
                         'pairwise_coprime':True,'residual_mod_M':0,
                         'exact_nonzero_residual':residual})
    return rows


def run_exact_checks() -> dict:
    """Independent small exhaustive and huge-neighbor root/criterion controls."""
    root_checks = 0
    for n in range(0,257):
        for k in range(1,12):
            r,exact = integer_nth_root(n,k)
            assert r**k<=n<(r+1)**k
            assert exact==(r**k==n)
            root_checks += 1
    for base in (2,17,10**80+123):
        for k in (2,3,5,17):
            n=base**k
            for offset,expected in ((-1,base-1),(0,base),(1,base)):
                r,exact=integer_nth_root(n+offset,k)
                assert r==expected and exact==(offset==0)
                root_checks += 1
    assert integer_nth_root(2**4096,4096)==(2,True)
    assert integer_nth_root(2**4096,4097)==(1,False)
    assert integer_nth_root(17,10**12)==(1,False)
    assert nearest_power(17,10**12)=={'root':1,'power':1,'signed_residual':16}
    for call in (lambda:integer_nth_root(True,3),lambda:integer_nth_root(8,False),
                 lambda:integer_nth_root(8.0,3),lambda:analyze_parameter(.5,3,3,3),
                 lambda:analyze_parameter(True,3,3,3),lambda:analyze_parameter('1/2',True,3,3)):
        try:
            call()
        except (TypeError,ValueError):
            pass
        else:
            raise AssertionError('Inexact or Boolean argument was not rejected')
    reflections=0
    for t,x,y,z in [('169/512',2,3,9),('49/81',2,5,4),('4913/5041',3,7,2),('1/9',3,3,2)]:
        one=analyze_parameter(t,x,y,z)
        mirror=analyze_parameter(1-Fraction(t),y,x,z)
        A,B,C=one['primitive_bases']
        assert mirror['primitive_bases']==[B,A,C]
        reflections+=1
    # Independent small rational-box traversal uses direct power lookup tables,
    # rather than the ordered-summand enumeration or integer-root routine.
    for x,y,z in ((2,3,4),(3,3,2),(3,4,3)):
        H=128
        tables=[]
        for exponent in (x,y,z):
            table={}
            base=1
            while base**exponent<=H:
                table[base**exponent]=base
                base+=1
            tables.append(table)
        pair_set,full_set=set(),set()
        for c in range(2,H+1):
            for a in range(1,c):
                b=c-a
                if math.gcd(a,c)==1 and a in tables[0] and b in tables[1]:
                    pair_set.add((a,b,c))
                    if c in tables[2]:
                        full_set.add((a,b,c))
        observed=finite_census(x,y,z,H,include_candidates=True)
        assert pair_set=={(r['a'],r['b'],r['c']) for r in observed['pair_gate_candidates']}
        assert full_set=={(r['a'],r['b'],r['c']) for r in observed['full_primitive_lifts']}
    assert finite_census(3,3,2,9)['full_primitive_lift_count']==2
    assert finite_census(3,3,2,8)['full_primitive_lift_count']==0
    return {'small_and_large_root_cases':root_checks+4,'float_and_bool_rejection_cases':6,
            'reflection_checks':reflections,'independent_small_census_signatures':3,
            'inclusive_denominator_endpoint_checks':2,'status':'PASS'}


def run(denominator_bound=2**20) -> dict:
    checks=run_exact_checks()
    controls={}
    cases=[('primitive_exp2_left','169/512',2,3,9),
           ('primitive_exp2_fifth','49/81',2,5,4),
           ('primitive_exp2_right','4913/5041',3,7,2),
           ('nonprimitive_335','1/9',3,3,5),
           ('nonprimitive_343','1/8',3,4,3),
           ('collision_half','1/2',3,3,5),
           ('near_miss_125_343','125/343',3,3,3),
           ('certified_cycle_negative','-37/20',2,3,9),
           ('same_map_one_ninth_z2','1/9',3,3,2),
           ('small_same_map_z2','1331/51984',3,3,2),
           ('small_same_map_z5','1331/51984',3,3,5),
           ('same_map_4913_z5','4913/5041',3,7,5)]
    for name,t,x,y,z in cases:
        controls[name]=analyze_parameter(t,x,y,z)
    assert controls['primitive_exp2_left']['primitive_bases']==[13,7,2]
    assert controls['primitive_exp2_fifth']['primitive_bases']==[7,2,3]
    assert controls['primitive_exp2_right']['primitive_bases']==[17,2,71]
    assert controls['same_map_one_ninth_z2']['primitive_bases']==[1,2,3]
    assert controls['small_same_map_z2']['primitive_bases']==[11,37,228]
    assert controls['small_same_map_z5']['failed_gates']==['denominator']
    assert controls['nonprimitive_335']['failed_gates']==['denominator']
    assert controls['nonprimitive_343']['failed_gates']==['complement']
    assert controls['near_miss_125_343']['failed_gates']==['complement']
    equality_controls={
        'given_primitive':analyze_equality(13,2,7,3,2,9),
        'its_nonprimitive_weighted_scaling':analyze_equality(6656,2,448,3,8,9),
        'nonprimitive_335':analyze_equality(3,3,6,3,3,5),
        'nonprimitive_343':analyze_equality(7,3,7,4,14,3),
        'one_ninth_primitive_z2':analyze_equality(1,3,2,3,3,2),
        'small_same_map_primitive_z2':analyze_equality(11,3,37,3,228,2),
        'small_same_map_nonprimitive_z5':analyze_equality(2508,3,8436,3,228,5),
        'same_map_higher_z_nonprimitive':analyze_equality(17*71**21,3,2*71**9,7,71**13,5)}
    scaled=equality_controls['its_nonprimitive_weighted_scaling']
    assert scaled['base_gcd']==8 and scaled['primitive_lift']['primitive_bases']==[13,7,2]
    small=equality_controls['small_same_map_nonprimitive_z5']
    assert small['base_gcd']==228 and small['powered_terms_gcd']==228**3
    assert small['t']=='1331/51984' and small['primitive_lift']['primitive_bases'] is None
    giant=equality_controls['same_map_higher_z_nonprimitive']
    assert giant['base_gcd']==71**9 and giant['powered_terms_gcd']==71**63
    assert giant['t']=='4913/5041' and giant['primitive_lift']['primitive_bases'] is None
    signatures=[(2,3,9),(2,5,4),(3,3,5),(3,4,3),(3,5,7),(3,3,3),
                (3,3,2),(3,7,2),(3,7,5)]
    censuses=[finite_census(*s,denominator_bound=denominator_bound) for s in signatures]
    for census in censuses:
        s=census['signature']
        print(f"signature={s} H={denominator_bound}: pair gates={census['primitive_pair_gate_count']}, complete={census['full_primitive_lift_count']}")
    return {'scope':'Exact finite denominator census and a fixed-parameter equivalence. No Beal proof, no global exhaustion, no Lean receipt.',
            'criterion':'Reduced 0<t=a/c<1 with b=c-a has a unique primitive lift for (x,y,z) iff a,b,c are exact x-,y-,z-th powers.',
            'checks':checks,'parameter_controls':controls,'equality_representation_controls':equality_controls,
            'z_blindness_pairs':[
                {'same_dynamic_data':{'x':3,'y':3,'t':'1/9'},'z2_primitive_bases':[1,2,3],'z5_primitive_bases':None,
                 'explanation':'The beta--Newton map depends on x,y,t and does not include z.'},
                {'same_dynamic_data':{'x':3,'y':3,'t':'1331/51984'},'z2_primitive_bases':[11,37,228],'z5_primitive_bases':None,
                 'z5_nonprimitive_exact_equality':'2508^3+8436^3=228^5',
                 'explanation':'A smaller all-bases-greater-than-one control with the identical degree-five beta--Newton map.'},
                {'same_dynamic_data':{'x':3,'y':7,'t':'4913/5041'},'z2_primitive_bases':[17,2,71],'z5_primitive_bases':None,
                 'z5_nonprimitive_exact_equality':'(17*71^21)^3+(2*71^9)^7=(71^13)^5',
                 'explanation':'Even bases greater than one give the same selected Newton map with different primitive-lift status when z changes.'}],
            'censuses':censuses,'modular_controls':modular_controls(),
            'modular_control_limit':'Every fixed finite modulus admits positive pairwise-coprime residue controls. This does not rule out methods that also use bounds, valuations, varying moduli, descent, or global arithmetic.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--denominator-bound',type=int,default=2**20)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('arithmetic_results.json'))
    args=parser.parse_args()
    if args.denominator_bound<2:
        parser.error('denominator bound must be at least two')
    result=run(args.denominator_bound)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(args.output)


if __name__=='__main__':
    main()
