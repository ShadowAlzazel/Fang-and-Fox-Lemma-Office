# Certified interval arithmetic with exact Fractions (own code, not from the repo).
from fractions import Fraction as F
from math import isqrt

PREC = F(1, 10**40)

class I:
    def __init__(s, lo, hi=None):
        s.lo = F(lo); s.hi = F(lo if hi is None else hi)
        assert s.lo <= s.hi
    def __add__(s, o): o = c(o); return I(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-c(o))
    def __rsub__(s, o): return c(o) - s
    def __mul__(s, o):
        o = c(o); ps = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I(min(ps), max(ps))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = c(o); assert o.lo > 0 or o.hi < 0
        return s * I(1/o.hi, 1/o.lo) if o.lo > 0 else s * I(1/o.hi, 1/o.lo)
    def __rtruediv__(s, o): return c(o) / s
    def __repr__(s): return f"[{float(s.lo):.9f}, {float(s.hi):.9f}]"

def c(x): return x if isinstance(x, I) else I(x)

def _atanh_series(y):  # y rational, 0<=y<1/2 ; returns interval
    y = F(y); s = F(0); t = y; k = 0
    while True:
        term = t / (2*k+1)
        s += term
        t *= y*y; k += 1
        rem = t / (2*k+1) / (1 - y*y)
        if rem < PREC: return I(s, s+rem)

LOG2 = 2*_atanh_series(F(1,3))

def log_r(x):  # rational x > 0
    x = F(x); assert x > 0
    m = 0
    while x > 2: x /= 2; m += 1
    while x < F(1,2): x *= 2; m -= 1
    # now 1/2 <= x <= 2 ; y=(x-1)/(x+1) in [-1/3,1/3]
    y = (x-1)/(x+1)
    a = 2*_atanh_series(abs(y))
    if y < 0: a = -a
    return a + m*LOG2

def log(x):
    x = c(x); return I(log_r(x.lo).lo, log_r(x.hi).hi)

def exp_r(x):
    x = F(x); n = 0
    while abs(x) > F(1,2): x /= 2; n += 1
    s = F(0); t = F(1); k = 0
    while True:
        s += t; k += 1; t = t*x/k
        rem = abs(t)*2
        if rem < PREC: break
    r = I(s-rem, s+rem)
    for _ in range(n): r = r*r
    return r

def exp(x):
    x = c(x); return I(exp_r(x.lo).lo, exp_r(x.hi).hi)

def sqrt_r(x):
    x = F(x); assert x >= 0
    S = 10**40
    num = x.numerator * S*S; den = x.denominator
    lo = isqrt(num // den)
    lo_f = F(lo, S); hi_f = F(lo+1, S)
    assert lo_f*lo_f <= x <= hi_f*hi_f
    return I(lo_f, hi_f)

def sqrt(x):
    x = c(x); return I(sqrt_r(x.lo).lo, sqrt_r(x.hi).hi)

def imax(a, b):
    a, b = c(a), c(b); return I(max(a.lo, b.lo), max(a.hi, b.hi))
