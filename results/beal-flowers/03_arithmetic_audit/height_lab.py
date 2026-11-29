#!/usr/bin/env python3
"""Exact rational-height experiment for the beta Belyi--Newton family.

Standard library only.  Orbit arithmetic and Bezout certificates are exact.
Logarithms and displayed endpoints are floating-point approximations of a
rigorous *symbolic* height bound; they are not interval-arithmetic certificates.

Run: python height_lab.py --output height_results.json
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
import hashlib
import json
import math
from pathlib import Path


def beta_coeffs(x: int, y: int) -> list[int]:
    if x < 2 or y < 2:
        raise ValueError("Require integer exponents x,y >= 2")
    d = x + y - 1
    c = [0] * (d + 1)
    for j in range(y):
        c[x + j] = (-1)**j * math.comb(d, x+j) * math.comb(x+j-1, j)
    return c


def log_integer(n: int) -> float:
    """Log of a positive integer without converting the full integer to float."""
    if n <= 0:
        raise ValueError("Logarithm requires a positive integer")
    shift = max(0, n.bit_length() - 53)
    return math.log(n >> shift) + shift * math.log(2)


def homogeneous_eval(coeffs: list[int], r: int, s: int) -> int:
    """Evaluate sum c[i]*r**i*s**(d-i); coefficients are ascending."""
    d = len(coeffs) - 1
    return sum(c * r**i * s**(d-i) for i, c in enumerate(coeffs) if c)


def primitive_lift(x: int, y: int, t: Fraction) -> tuple[list[int], list[int]]:
    """Homogeneous lift [F:G] of N_t, both represented in degree d.

    B(X,Y)=Y**d beta(X/Y), a/b=t reduced, b>0:
      F=b*(X*B_X-B)+a*Y**d; G=b*Y*B_X.
    A common scalar content of all coefficients is removed.
    """
    if t in (0, 1):
        raise ValueError("Degenerate parameters 0 and 1 are excluded")
    c = beta_coeffs(x, y)
    d = len(c)-1
    f = [t.denominator * (i-1) * c[i] for i in range(d+1)]
    f[0] += t.numerator
    g = [0] * (d+1)
    for i in range(1, d+1):
        g[i-1] = t.denominator * i * c[i]
    content = reduce(math.gcd, (abs(v) for v in f+g))
    return [v//content for v in f], [v//content for v in g]


def solve_exact_many(matrix: list[list[int]], rhs: list[list[int]]) -> list[list[Fraction]]:
    """Gaussian elimination with multiple RHS columns over the rationals."""
    n = len(matrix)
    k = len(rhs[0])
    m = [[Fraction(v) for v in matrix[i]+rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if m[i][col]), None)
        if pivot is None:
            raise ValueError("Singular Bezout matrix: lift has a common zero")
        m[col], m[pivot] = m[pivot], m[col]
        v = m[col][col]
        m[col] = [a/v for a in m[col]]
        for i in range(n):
            if i != col and m[i][col]:
                v = m[i][col]
                m[i] = [a-v*b for a,b in zip(m[i], m[col])]
    return [row[n:n+k] for row in m]


def convolution(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return out


def height_certificate(f: list[int], g: list[int]) -> dict:
    """Exact Bezout certificate for a uniform one-step height error bound.

    Produces integer A,B,C,E of degree d-1 and D>0 such that
      A*F+B*G=D*Y**(2d-1), C*F+E*G=D*X**(2d-1).
    M=max(||F||_1,||G||_1), L=max(||A||_1+||B||_1,||C||_1+||E||_1).
    For primitive (r,s), gcd(F(r,s),G(r,s)) divides D.  These identities imply
      d*h(r:s)-log L <= h(N(r:s)) <= d*h(r:s)+log M.
    Thus C0=log(max(L,M)) is a rigorous symbolic error constant and
      |hat_h(P)-h(N**n(P))/d**n| <= C0/((d-1)*d**n).
    """
    d = len(f)-1
    n = 2*d
    matrix = [[0]*n for _ in range(n)]
    for j in range(d):
        for i in range(d+1):
            matrix[i+j][j] = f[i]
            matrix[i+j][d+j] = g[i]
    rhs = [[int(i == 0), int(i == n-1)] for i in range(n)]
    solution = solve_exact_many(matrix, rhs)
    den = math.lcm(*(q.denominator for row in solution for q in row))
    a = [int(solution[i][0]*den) for i in range(d)]
    b = [int(solution[d+i][0]*den) for i in range(d)]
    c = [int(solution[i][1]*den) for i in range(d)]
    e = [int(solution[d+i][1]*den) for i in range(d)]
    for u,v,index in [(a,b,0), (c,e,n-1)]:
        lhs = [u1+v1 for u1,v1 in zip(convolution(u,f), convolution(v,g))]
        assert lhs == [den if i == index else 0 for i in range(n)]
    L = max(sum(map(abs,a+b)), sum(map(abs,c+e)))
    M = max(sum(map(abs,f)), sum(map(abs,g)))
    return {"degree":d,"D":str(den),"A":a,"B":b,"C":c,"E":e,
            "L":str(L),"M":str(M),"error_integer_K":str(max(L,M)),
            "error_constant_log_K":log_integer(max(L,M)),
            "exact_bezout_identities_verified":True,
            "bound":"abs(hat_h(P)-h(N^n(P))/d^n) <= log(K)/((d-1)*d^n)"}


def normalize(r: int, s: int) -> tuple[int,int,int]:
    gcd = math.gcd(r,s)
    if not gcd:
        raise ArithmeticError("Homogeneous lift vanished at a projective point")
    r,s = r//gcd,s//gcd
    if s < 0 or (s == 0 and r < 0):
        r,s = -r,-s
    return r,s,gcd


def exact_step_fraction(x: int, y: int, t: Fraction, q: Fraction) -> Fraction:
    c = beta_coeffs(x,y)
    p = sum(v*q**i for i,v in enumerate(c))-t
    dp = sum(i*c[i]*q**(i-1) for i in range(1,len(c)))
    return q-p/dp


def valuation(n: int, p: int) -> int | None:
    if not n:
        return None
    v=0
    while n % p == 0:
        n//=p
        v+=1
    return v


def local_sphere_audit(x: int, y: int, t: Fraction, p: int) -> dict:
    """Symbolic local Green values when p>d and v_p(t)=-h<0.

    Uses the unscaled rational lift F=XB_X-B+tY^d, G=YB_X and input
    (w,1).  A unit rescaling of the input has no effect.  At the first
    iterate ||F,G||_p=p^h; thereafter its logarithmic norm is multiplied
    by d.  Hence G_p(w,1)=(h/d)*log(p), although the affine orbit stays
    on a bounded p-adic sphere.  The primitive integer lift differs by
    scalar b/content and shifts the local Green value accordingly.
    """
    d=x+y-1
    if p<=d or p<2 or any(p%q==0 for q in range(2,math.isqrt(p)+1)):
        raise ValueError("Require a prime p > degree")
    h=valuation(t.denominator,p)-valuation(abs(t.numerator),p)
    if h<=0:
        raise ValueError("Require v_p(t)<0")
    c=beta_coeffs(x,y)
    raw_f=[t.denominator*(i-1)*c[i] for i in range(d+1)]
    raw_f[0]+=t.numerator
    raw_g=[t.denominator*(i+1)*c[i+1] if i<d else 0 for i in range(d+1)]
    content=reduce(math.gcd,(abs(v) for v in raw_f+raw_g))
    scalar_valuation=valuation(t.denominator,p)-valuation(content,p)
    rational_coefficient=Fraction(h,d)
    integral_coefficient=rational_coefficient-Fraction(scalar_valuation,d-1)
    # At p>d, the primitive coefficient content is a p-adic unit.
    assert scalar_valuation==h
    assert integral_coefficient==Fraction(-h,d*(d-1))
    return {"p":p,"h":h,"degree":d,
            "affine_orbit_valuation_for_n_ge_1":-h,
            "rational_lift_Green_coefficient_of_log_p":str(rational_coefficient),
            "primitive_integer_lift_Green_coefficient_of_log_p":str(integral_coefficient),
            "interpretation":"Bounded affine norm does not imply zero homogeneous local Green function. Local Green functions depend on the lift."}


def orbit_height(x: int, y: int, t: Fraction, *, iterations=5,
                 bit_cap=200_000, primes=(2,3,5,7,11,13)) -> dict:
    f,g = primitive_lift(x,y,t)
    cert = height_certificate(f,g)
    d = x+y-1
    r,s,_ = normalize(x-1,d-1)
    rows=[]
    last_gcd=1
    common_valuations={p:0 for p in primes}
    local_controls=[local_sphere_audit(x,y,t,p) for p in primes
                    if p>d and valuation(t.denominator,p)>valuation(abs(t.numerator),p)]
    status="COMPLETED"
    for n in range(iterations+1):
        H=max(abs(r),abs(s))
        h=log_integer(H)
        approx=h/(d**n)
        err=cert["error_constant_log_K"]/((d-1)*d**n)
        digest=hashlib.sha256((hex(r)+"/"+hex(s)).encode()).hexdigest()
        vals={str(p):(None if not r or not s else valuation(r,p)-valuation(s,p)) for p in primes}
        row={"n":n,"h":h,"h_over_d_to_n":approx,
             "symbolic_error_bound_numeric_approx":err,
             "canonical_height_interval_numeric_approx":[max(0,approx-err),approx+err],
             "height_integer_bits":H.bit_length(),
             "numerator_bits":abs(r).bit_length(),"denominator_bits":abs(s).bit_length(),
             "projective_point_sha256":digest,"valuations":vals,
             "gcd_cancelled_bits":last_gcd.bit_length(),
             "log_gcd_cancelled":log_integer(last_gcd)}
        # log(H) > log(K)/(d-1) iff H**(d-1)>K, an exact test.
        row["strictly_positive_canonical_height_certified"]=H**(d-1)>int(cert["error_integer_K"])
        finite_local={}
        for audit in local_controls:
            p=audit["p"]
            vp_norm=common_valuations[p]+min(valuation(r,p),valuation(s,p))
            integral_coefficient=Fraction(-vp_norm,d**n)
            rational_coefficient=integral_coefficient+Fraction(audit["h"]*(d**n-1),(d-1)*d**n)
            finite_local[str(p)]={
                "primitive_integer_lift_log_norm_over_d_to_n_coefficient_of_log_p":str(integral_coefficient),
                "rational_lift_log_norm_over_d_to_n_coefficient_of_log_p":str(rational_coefficient)}
            if n>=1:
                assert rational_coefficient==Fraction(audit["h"],d)
        row["finite_local_Green_approximants"]=finite_local
        if max(abs(r).bit_length(),abs(s).bit_length()) < 512:
            row["rational_point"]=str(r) if s==1 else f"{r}/{s}"
        rows.append(row)
        if n==iterations:
            break
        predicted=d*H.bit_length()+max(abs(c).bit_length() for c in f+g)+d.bit_length()
        if predicted > bit_cap:
            status="BIT_CAP"
            break
        R=homogeneous_eval(f,r,s)
        S=homogeneous_eval(g,r,s)
        rr,ss,last_gcd=normalize(R,S)
        assert int(cert["D"]) % last_gcd == 0
        if n<2 and s and ss:
            assert Fraction(rr,ss)==exact_step_fraction(x,y,t,Fraction(r,s))
        # Exact upper/lower inequalities avoid all logarithmic rounding issues.
        Hnext=max(abs(rr),abs(ss))
        assert Hnext <= int(cert["M"]) * H**d
        assert Hnext * int(cert["L"]) >= H**d
        for p in primes:
            common_valuations[p]=d*common_valuations[p]+valuation(last_gcd,p)
        r,s=rr,ss
    return {"x":x,"y":y,"degree":d,"t":str(t),"w":str(Fraction(x-1,d-1)),
            "F":f,"G":g,"height_certificate":cert,"status":status,"rows":rows,
            "local_sphere_controls":local_controls,
            "seed_is_exact_fixed_root":sum(c*Fraction(x-1,d-1)**i for i,c in enumerate(beta_coeffs(x,y)))==t,
            "interpretation":"Exact orbit and symbolic error bound; log values and interval endpoints are floating-point approximations."}


CONTROLS=[
    ("primitive_exp2_actual",2,3,Fraction(169,512)),
    ("primitive_exp2_changed_parameter",2,3,Fraction(-169,343)),
    ("certified_four_cycle",2,3,Fraction(-37,20)),
    ("nonprimitive_3335_actual",3,3,Fraction(1,9)),
    ("root_seed_collision",3,3,Fraction(1,2)),
    ("nonprimitive_343_actual",3,4,Fraction(1,8)),
    ("nonprimitive_343_changed_parameter",3,4,Fraction(8)),
    ("synthetic_v11_minus3_a",3,3,Fraction(5,1331)),
    ("synthetic_v11_minus3_b",3,3,Fraction(6,1331)),
]


def run(iterations=5,bit_cap=200_000)->dict:
    results={}
    for name,x,y,t in CONTROLS:
        result=orbit_height(x,y,t,iterations=iterations,bit_cap=bit_cap)
        results[name]=result
        last=result["rows"][-1]
        print(f"{name}: n={last['n']} h/d^n={last['h_over_d_to_n']:.12g} "
              f"error<={last['symbolic_error_bound_numeric_approx']:.3g} "
              f"bits={last['height_integer_bits']}")
    return {"scope":"A finite exact-arithmetic experiment, not a Beal proof or a uniform exponent bound.",
            "height_definition":"h(r:s)=log max(abs(r),abs(s)) for coprime integer coordinates; hat_h_N(P)=lim h(N^n(P))/d^n.",
            "rounding":"All rational arithmetic and Bezout identities exact. Logarithms and interval endpoints are approximate floats; use the exact symbolic log(K) error bounds for rigorous statements.",
            "theorem_on_real_interval":"For every rational 0<t<1 except t=beta(w), the critical orbit approaches its real root strictly monotonically and never reaches it. Thus the orbit is infinite and the canonical height is positive by Northcott and the canonical-height comparison. This holds for all such rational t, independently of whether t comes from a Beal equality.",
            "iteration_budget":iterations,"bit_cap":bit_cap,"controls":results}


def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations",type=int,default=5)
    parser.add_argument("--bit-cap",type=int,default=200_000)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("height_results.json"))
    args=parser.parse_args()
    if args.iterations<0 or args.bit_cap<256:
        parser.error("Require nonnegative iterations and bit-cap >= 256")
    data=run(args.iterations,args.bit_cap)
    args.output.write_text(json.dumps(data,indent=2)+"\n")


if __name__=="__main__":
    main()
