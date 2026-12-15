"""Integral factor split, rational descent and independent finite controls."""
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import json
import sys

# Reuse Stage 04's exact power recognition. The comparison loop uses power tables.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"04_arithmetic_lift"))
from arithmetic_lift import integer_nth_root


def factor_split(a,b,ell):
    if a < 1 or b < 1 or gcd(a,b)!=1:
        raise ValueError("Use coprime positive bases")
    if ell<3 or ell%2==0 or any(ell%p==0 for p in range(3,isqrt(ell)+1,2)):
        raise ValueError("ell must be an odd prime")
    total=a+b
    quotient,remainder=divmod(a**ell+b**ell,total)
    delta=int(total%ell==0)
    assert remainder==0 and gcd(total,quotient)==ell**delta
    if delta:
        assert quotient%ell==0 and (quotient//ell)%ell!=0
    return total,quotient,delta


def parameters(a,b,ell,n):
    """Return exact power roots and a rational curve point, if the gates pass."""
    if n<2:
        raise ValueError("n must be at least 2")
    total,quotient,delta=factor_split(a,b,ell)
    scale=ell**((n-1)*delta)
    if total%scale:return None
    u,ok_u=integer_nth_root(total//scale,n)
    v,ok_v=integer_nth_root(quotient//ell**delta,n)
    if not (ok_u and ok_v):return None
    c=ell**delta*u*v
    assert gcd(u,v)==1 and a**ell+b**ell==c**n
    h=Q(b-a,total)
    x=Q(v,u**(ell-1))
    assert 2**ell*x**n == ell**(delta*((n-1)*(ell-1)-1))*((1+h)**ell+(1-h)**ell)
    row=dict(A=a,B=b,C=c,ell=ell,n=n,branch=delta,u=u,v=v,X=str(x),h=str(h))
    if ell==3:
        y=Q(b-a,u**n)
        assert (3*y*y==4*x**n-1) if delta==0 else (y*y==4*x**n-3**(2*n-3))
        row["Y"]=str(y)
    return row


def by_curves(bound,n):
    """Recover unordered positive (A,B) directly from S,Q on both branches."""
    hits=set()
    for delta in (0,1):
        scale=3**((n-1)*delta)
        for u in range(1,integer_nth_root(2*bound//scale,n)[0]+1):
            total=scale*u**n
            if (total%3==0)!=bool(delta):continue
            for v in range(1,integer_nth_root(bound**2//(3**delta),n)[0]+1):
                if gcd(u,v)!=1:continue
                quotient=(3**delta)*v**n
                diff,rem=divmod(4*quotient-total*total,3)
                if diff<0 or rem:continue
                gap=isqrt(diff)
                if gap*gap!=diff or (total-gap)%2:continue
                a,b=(total-gap)//2,(total+gap)//2
                if not 1<=a<=b<=bound or gcd(a,b)!=1:continue
                c=(3**delta)*u*v
                assert a**3+b**3==c**n
                hits.add((a,b,c))
    return hits


def prime_factors(value):
    p=2
    while p*p<=value:
        if value%p==0:
            yield p
            while value%p==0:value//=p
        p=3 if p==2 else p+2
    if value>1:yield value


def audit():
    bound=300
    signatures=list(range(2,10))
    pairs=[(a,b,a**3+b**3) for b in range(1,bound+1) for a in range(1,b+1) if gcd(a,b)==1]
    census={}
    for n in signatures:
        c=1
        powers={}
        while c**n<=2*bound**3:
            powers[c**n]=c
            c+=1
        truth={(a,b,powers[s]) for a,b,s in pairs if s in powers}
        assert truth==by_curves(bound,n)
        rows=[parameters(a,b,3,n) for a,b,c in sorted(truth)]
        assert all(row and row['C']==c for row,(a,b,c) in zip(rows,sorted(truth)))
        census[n]=rows
    count=0
    excluded_primes_checked=0
    for ell in (3,5,7):
        for b in range(1,31):
            for a in range(1,b+1):
                if gcd(a,b)!=1:continue
                total,quotient,delta=factor_split(a,b,ell)
                for p in prime_factors(quotient//ell**delta):
                    assert p%(2*ell)==1
                    assert pow((-a*pow(b,-1,p))%p,ell,p)==1 and (a+b)%p!=0
                    excluded_primes_checked+=1
                h=Q(b-a,total)
                assert Q(2**ell*quotient,total**(ell-1))==(1+h)**ell+(1-h)**ell
                count+=1
    controls=[parameters(11,37,3,2),parameters(56,65,3,2),parameters(1,2,3,2)]
    assert controls[0]['branch']==1 and controls[1]['branch']==0
    assert parameters(1,1,3,5) is None
    return dict(bounds={"positive_unordered_bases":bound,"right_exponents":signatures,
                        "coprime_pairs_per_exponent":len(pairs)},
                complete_lifts_by_n=census,positive_controls=controls,
                odd_prime_checks={"ell":[3,5,7],"max_base":30,"coprime_pair_signature_checks":count,
                                  "prime_divisor_checks":excluded_primes_checked},
                curve_point_failing_positivity={"X":"1","Y":"1","branch":0,"u":1,"v":1,
                                                "reconstructed_A":0,"reconstructed_B":1},
                interpretation="Finite exact equivalence checks against direct powering. Bruin already settled n=5.")


if __name__=="__main__":
    report=audit()
    Path(__file__).with_name("cube_descent_results.json").write_text(json.dumps(report,indent=2)+'\n')
    print(report['bounds'],{str(n):len(v) for n,v in report['complete_lifts_by_n'].items()},report['odd_prime_checks'])
