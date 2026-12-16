#!/usr/bin/env python3
"""Exact rational unramified contact orders and clipped first-jet diagnostics.

The local formula is taken from Absolute spectral height inequalities on the
projective line, main.tex lines 316--339 (December 14, 2026 manuscript).
The normalization here is ord_p(p)=1; multiply c,d by log(p) to recover its
nu_v normalization. No Fontaine-ring lifts are constructed by this program.

The manuscript's opening global theorem assumes a NONRATIONAL algebraic point.
Computing its local order formula at a rational point does not apply that
global theorem to the rational point. Ramified first jets are outside scope.

Run: python prime_jet.py --output prime_jet_results.json
Standard library only. Importable public functions include order_profile,
local_profile, tripod_profile, layer_one, layer_two, window_gain,
plateau_weight_interval, and optimal_window_weight.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isclose, isqrt, log, sqrt
from pathlib import Path

SOURCE = {
    "repository": "openai/math",
    "path": "preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex",
    "blob_sha": "35e2df39e877a246ec713b755ec3d49077cfd6c3",
    "definition_lines": [274, 299],
    "unramified_order_lines": [316, 339],
    "window_lines": [350, 377],
}


def _integer(value, name="integer"):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer, excluding bool")
    return value


def _rational(value, name="rational"):
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError(f"{name} must be exact (int, Fraction, or rational string)")
    if not isinstance(value, (int, Fraction, str)):
        raise TypeError(f"{name} must be an int, Fraction, or rational string")
    return Fraction(value)


def _prime(p):
    _integer(p, "p")
    if p < 2 or any(p % q == 0 for q in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")
    return p


def _valuation_integer(n, p):
    """Finite integer valuation; caller has checked nonzero n and prime p."""
    count = 0
    n = abs(n)
    while n % p == 0:
        n //= p
        count += 1
    return count


def valuation(numerator, denominator, p):
    """Exact ord_p(numerator/denominator), rejecting the zero coordinate."""
    _integer(numerator, "numerator")
    _integer(denominator, "denominator")
    _prime(p)
    if numerator == 0:
        raise ValueError("the zero coordinate has infinite contact, outside this diagnostic")
    if denominator == 0:
        raise ZeroDivisionError("denominator must be nonzero")
    return _valuation_integer(numerator,p)-_valuation_integer(denominator,p)


def order_profile(p, m):
    """Clipped jet order for an integral nonzero unramified coordinate.

    m=ord_p(t)>=0. For m>0, d=min(m,ord_p(partial t)) equals
    m-1 if p does not divide m, and m otherwise. For m=0, d=0.
    This does not determine the unclipped jet order for a general unit factor.
    """
    _prime(p)
    _integer(m,"m")
    if m < 0:
        raise ValueError("use an integral coordinate: m must be nonnegative")
    d = 0 if m == 0 else m if m % p == 0 else m-1
    return {
        "p":p, "contact_order_m":m,
        "contact_c_over_log_p":m, "clipped_jet_d_over_log_p":d,
        "order_loss":m-d,
        "p_divides_positive_contact_order":m>0 and m%p==0,
        "unclipped_jet_order_determined":m>0 and m%p!=0,
        "unclipped_jet_order_if_determined":m-1 if m>0 and m%p!=0 else None,
        "normalization":"ord_p(p)=1; multiply c and d by log(p)",
    }


def local_profile(numerator, denominator, p):
    """Profile of a rational point relative to coordinate lines 0/infinity.

    A pole uses the reciprocal integral coordinate, exactly as in the paper.
    Units have m=d=0. A target such as 1 is handled by passing 1-t instead.
    """
    original_order = valuation(numerator,denominator,p)
    q = Fraction(numerator,denominator)
    coordinate = q if original_order >= 0 else 1/q
    result = order_profile(p,abs(original_order))
    result.update({
        "original_rational":str(q), "original_order":original_order,
        "integral_coordinate":str(coordinate),
        "used_reciprocal":original_order<0,
        "local_scope":"rational and unramified; clipped order only",
    })
    return result


def _prime_factors(n):
    n=abs(n)
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p += 1 if p==2 else 2
    if n>1: out.append(n)
    return out


def tripod_profile(numerator, denominator, primes=None):
    """Exact 0,1,infinity contacts for reduced t=a/c in (0,1).

    p|a uses t, p|(c-a) uses 1-t, and p|c uses 1/t. The pairwise
    coprimality of a,c-a,c makes these cases disjoint. There is no z input:
    fixed t has fixed orders, independent of a proposed exponent label.
    """
    _integer(numerator,"numerator")
    _integer(denominator,"denominator")
    q=Fraction(numerator,denominator)
    if not 0<q<1:
        raise ValueError("tripod requires 0<t<1")
    a,c=q.numerator,q.denominator
    b=c-a
    ps=sorted(set(_prime_factors(a)+_prime_factors(b)+_prime_factors(c))) if primes is None else sorted(set(primes))
    rows=[]
    for p in ps:
        _prime(p)
        if a%p==0:
            coordinate,target=q,"0"
        elif b%p==0:
            coordinate,target=1-q,"1"
        elif c%p==0:
            coordinate,target=1/q,"infinity"
        else:
            coordinate,target=q,"none"
        row=local_profile(coordinate.numerator,coordinate.denominator,p)
        row["target"]=target
        row["target_coordinate"]={"0":"t","1":"1-t","infinity":"1/t","none":"t (unit)"}[target]
        rows.append(row)
    return {"t":str(q),"a":a,"b":b,"c":c,"rows":rows,
            "signature_exponent_z_is_not_an_input":True}


def layer_one(x,c):
    """Exact I_1(x)=min(x/2,c-x/2), for x,c>=0."""
    x,c=_rational(x,"x"),_rational(c,"c")
    if x<0 or c<0: raise ValueError("x,c must be nonnegative")
    return min(x/2,c-x/2)


def layer_two(x,c,d):
    """Exact isolated I_2(x)=min(x,d,2c-x); d<=c, c,x>=0."""
    x,c,d=_rational(x,"x"),_rational(c,"c"),_rational(d,"d")
    if x<0 or c<0 or d>c: raise ValueError("require x,c>=0 and d<=c")
    return min(x,d,2*c-x)


def plateau_weight_interval(T,c,d):
    """Weights w with I2(u*w)=d for every 1<=u<T, for d>=0.

    Returns the exact closed permissible interval, or None if it is empty.
    The endpoint at u=T is obtained by continuity.
    """
    T,c,d=_rational(T,"T"),_rational(c,"c"),_rational(d,"d")
    if T<=1 or c<0 or not 0<=d<=c: raise ValueError("require T>1 and 0<=d<=c")
    lo,hi=d,(2*c-d)/T
    return (lo,hi) if lo<=hi else None


def window_gain(T,c,d):
    """Numerical b_T(c,d), the paper's isolated optimized layer-two gain.

    This is not its full global gain G_v; Frobenius-overlap deductions and
    archimedean quadratic terms are not implemented. Output is a float.
    """
    T,c,d=_rational(T,"T"),_rational(c,"c"),_rational(d,"d")
    if T<=1 or c<0 or d>c: raise ValueError("require T>1,c>=0,d<=c")
    penalty=max(sqrt(float(T*max(d,0)))-sqrt(float(2*c-d)),0.0)**2
    return float(d)-penalty/float(T-1)


def optimal_window_weight(T,c,d):
    """A numerical optimizing w for the isolated normalized I2 average."""
    T,c,d=_rational(T,"T"),_rational(c,"c"),_rational(d,"d")
    if T<=1 or c<0 or d>c: raise ValueError("require T>1,c>=0,d<=c")
    if d<=0: return 0.0
    interval=plateau_weight_interval(T,c,d)
    return float(d) if interval else sqrt(float(d*(2*c-d)/T))


def normalized_window_average(T,w,c,d):
    """Numerically integrate min(u*w,d,2c-u*w) exactly by pieces.

    The only numerical operations are arithmetic/log on the explicit
    antiderivatives; this is a separate check on the b_T formula.
    """
    T,w,c,d=map(float,(T,w,c,d))
    if T<=1 or w<0 or c<0 or d>c: raise ValueError("invalid window data")
    if w==0: return min(0.0,d)
    cuts=sorted(set([1.0,T]+[z for z in (d/w,(2*c-d)/w,c/w) if 1<z<T]))
    integral=0.0
    for left,right in zip(cuts,cuts[1:]):
        mid=(left+right)/2
        values=[w*mid,d,2*c-w*mid]
        which=min(range(3),key=lambda j:values[j])
        if which==0: integral+=w*log(right/left)
        elif which==1: integral+=d*(1/left-1/right)
        else: integral+=2*c*(1/left-1/right)-w*log(right/left)
    return integral/(1-1/T)


def pure_prime_power_check(p,m):
    """Exact first-order xi expansion of p^m-(p-xi)^m at xi=0.

    The coefficient is m*p^(m-1). No ring lift for a general unit factor
    is simulated. m=0 has coefficient zero and infinite unclipped order.
    """
    profile=order_profile(p,m)
    coefficient=m*p**(m-1) if m else 0
    coefficient_order=_valuation_integer(coefficient,p) if coefficient else None
    clipped=min(m,coefficient_order) if coefficient_order is not None else m
    assert clipped==profile["clipped_jet_d_over_log_p"]
    if m:
        assert coefficient_order==m-1+_valuation_integer(m,p)
    return {"p":p,"m":m,"first_order_coefficient":str(coefficient),
            "unclipped_coefficient_order":coefficient_order,
            "clipped_order":clipped,"formula_verified":True}


def run_checks():
    primes=[2,3,5,7,11,13,17,19]
    pure=[pure_prime_power_check(p,m) for p in primes for m in range(33)]
    rational_cases=0
    for p in primes:
        for signed_order in range(-12,13):
            for unit in [1,p+1,2*p+1]:
                q=Fraction(p**signed_order*unit) if signed_order>=0 else Fraction(unit,p**(-signed_order))
                profile=local_profile(q.numerator,q.denominator,p)
                assert profile["original_order"]==signed_order
                assert profile["contact_order_m"]==abs(signed_order)
                assert profile["used_reciprocal"]==(signed_order<0)
                rational_cases+=1
    double_odd=order_profile(3,2)
    double_two=order_profile(2,2)
    assert double_odd["clipped_jet_d_over_log_p"]==1
    assert double_two["clipped_jet_d_over_log_p"]==2
    assert order_profile(3,3)["clipped_jet_d_over_log_p"]==3
    assert order_profile(2,3)["clipped_jet_d_over_log_p"]==2
    windows=[]
    for T in [2,3,5,10]:
        for c in range(9):
            for d in range(c+1):
                gain=window_gain(T,c,d)
                w=optimal_window_weight(T,c,d)
                average=normalized_window_average(T,w,c,d)
                assert isclose(gain,average,abs_tol=2e-12,rel_tol=2e-12)
                interval=plateau_weight_interval(T,c,d)
                assert (interval is not None)==(T*d<=2*c-d)
                if interval:
                    for scale in [Fraction(1),Fraction(T+1,2),Fraction(T)]:
                        assert layer_two(scale*interval[0],c,d)==d
                windows.append({"T":T,"c":c,"d":d,"b_T":gain,"weight":w,
                    "piecewise_average":average,"plateau_possible":interval is not None})
    assert layer_one(2,2)==1
    assert layer_two(2,2,1)==1
    assert window_gain(3,2,1)==1
    invalid=0
    for thunk in [lambda:order_profile(4,3),lambda:order_profile(2,-1),
                  lambda:order_profile(True,3),lambda:local_profile(0,1,2),
                  lambda:local_profile(1,0,2),lambda:layer_two(1.0,2,1),
                  lambda:window_gain(1,2,1),lambda:tripod_profile(3,2)]:
        try: thunk()
        except (ValueError,TypeError,ZeroDivisionError): invalid+=1
        else: raise AssertionError("invalid input was accepted")
    tripod=tripod_profile(1331,51984)
    expected={2:("infinity",4,4),3:("infinity",2,1),11:("0",3,2),
              19:("infinity",2,1),37:("1",3,2)}
    actual={r["p"]:(r["target"],r["contact_order_m"],r["clipped_jet_d_over_log_p"])
            for r in tripod["rows"]}
    assert actual==expected
    # Different exponent labels and nonprimitive scaling leave fixed t unchanged.
    assert 11**3+37**3==228**2
    assert 2508**3+8436**3==228**5
    assert Fraction(11**3,228**2)==Fraction(2508**3,228**5)
    return {"schema":"beal-stage06-prime-jet-v1", "status":"EXACT_ORDERS_AND_NUMERICAL_WINDOWS_PASS",
        "source":SOURCE,
        "checks":{"pure_prime_power_cases":len(pure),"rational_local_cases":rational_cases,
                  "window_comparisons_numeric":len(windows),"invalid_inputs_rejected":invalid},
        "pure_prime_power_checks":pure,
        "small_order_controls":[order_profile(p,m) for p in [2,3,5] for m in range(7)],
        "shared_parameter_tripod":tripod,
        "isolated_window_checks":windows,
        "scope":[
          "Exact rational unramified contact and clipped jet orders; no Fontaine-ring lift is constructed.",
          "Pure-power coefficients are exact first-order xi expansions, not an additive derivation on Q.",
          "Rational local controls do not invoke the paper's nonrational global theorem.",
          "b_T is only the isolated optimized I2 contribution; full G_v overlap corrections and archimedean quadratic forms are absent.",
          "A fixed rational t determines these orders without determining a unique exponent z; a supplied z can still be tested against denominator valuations.",
          "No ramified jets, global Beal obstruction, or Beal proof is claimed."]}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("prime_jet_results.json"))
    args=parser.parse_args()
    results=run_checks()
    args.output.write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":results["status"],"checks":results["checks"],"output":str(args.output)}))
