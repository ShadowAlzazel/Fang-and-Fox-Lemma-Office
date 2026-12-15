#!/usr/bin/env python3
"""An exact ordinary-resultant ledger, not a minimal-resultant computation."""
from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm
from pathlib import Path
import json

from height_lab import CONTROLS, beta_coeffs, primitive_lift


def bareiss_determinant(matrix):
    """Fraction-free determinant with exact divisibility checks."""
    a = [row[:] for row in matrix]
    size, sign, previous = len(a), 1, 1
    for k in range(size - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k+1, size) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1, size):
            for j in range(k+1, size):
                numerator = a[i][j]*pivot-a[i][k]*a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator//previous
            a[i][k] = 0
        previous = pivot
    return sign*a[-1][-1]


def homogeneous_resultant_abs(f, g):
    d = len(f)-1
    matrix = [[0]*(2*d) for _ in range(2*d)]
    for shift in range(d):
        for i in range(d+1):
            matrix[i+shift][shift] = f[i]
            matrix[i+shift][d+shift] = g[i]
    return abs(bareiss_determinant(matrix))


def formula(x, y, t):
    d = x+y-1
    k = factorial(d)//(factorial(x-1)*factorial(y-1))
    lead = (-1)**(y-1)*comb(d-1,y-1)
    a,b = t.numerator,t.denominator
    # Unnormalized integral lift F=b(X B_X-B)+aY^d, G=bY B_X.
    unscaled = abs((b*k)**d * a**(x-1) * (a-b)**(y-1) * b*(d-1)*lead)
    c = beta_coeffs(x,y)
    raw_f = [b*(i-1)*v for i,v in enumerate(c)]
    raw_f[0] += a
    raw_g = [b*(i+1)*c[i+1] for i in range(d)]+[0]
    content = reduce(gcd, (abs(v) for v in raw_f+raw_g))
    assert unscaled % content**(2*d) == 0
    return unscaled//content**(2*d), content


def factor_integer(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[str(p)] = result.get(str(p),0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        result[str(n)] = result.get(str(n),0)+1
    return result


def run():
    controls = []
    for name,x,y,t in CONTROLS:
        f,g = primitive_lift(x,y,t)
        actual = homogeneous_resultant_abs(f,g)
        expected,content = formula(x,y,t)
        assert actual == expected and actual > 0
        controls.append({"control":name,"x":x,"y":y,"t":str(t),
                         "absolute_homogeneous_resultant":str(actual),
                         "factorization":factor_integer(actual),
                         "removed_scalar_content":content,
                         "independent_determinant_matches_formula":True})
    # lambda=(3-sqrt(5))/2 is an algebraic unit, its conjugate is (3+sqrt(5))/2.
    # Minimal polynomial L^2-3L+1 gives norm 1. Both lie on opposite sides of 1.
    scaling=[]
    for A,x,B,y,C,z in [(13,2,7,3,2,9),(3,3,6,3,3,5)]:
        degree=lcm(x,y,z)
        AA,BB,CC=A*2**(degree//x),B*2**(degree//y),C*2**(degree//z)
        assert A**x+B**y==C**z and AA**x+BB**y==CC**z
        assert Fraction(A**x,C**z)==Fraction(AA**x,CC**z)
        scaling.append({'original':[A,x,B,y,C,z],'scaled':[AA,x,BB,y,CC,z],
                        'unchanged_parameter':str(Fraction(A**x,C**z)),
                        'original_gcd':gcd(gcd(A,B),C),'scaled_gcd':gcd(gcd(AA,BB),CC)})
    result = {"ordinary_resultant_only":True,"minimal_resultant_computed":False,
              "controls":controls,
              "weighted_scaling_controls":scaling,
              "golden_unit_control":{"minimal_polynomial":[1,-3,1],"norm":1,
                  "small_real_embedding":"(3-sqrt(5))/2 = phi^(-2)",
                  "other_real_embedding":"(3+sqrt(5))/2 = phi^2",
                  "conclusion":"An algebraic integer may contract at one archimedean place; all embeddings must be accounted for."}}
    target = Path(__file__).with_name('resultant_results.json')
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(f'Checked {len(controls)} ordinary homogeneous resultants exactly.')
    return result


if __name__ == '__main__':
    run()
