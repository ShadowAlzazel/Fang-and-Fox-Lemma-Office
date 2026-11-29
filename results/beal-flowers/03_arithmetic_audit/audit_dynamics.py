#!/usr/bin/env python3
"""Independent Stage 02 dynamics audit; never modifies uploaded originals.

Run with Python 3.11+. mpmath is optional and enables a 100-digit cycle check.
The original-classifier regressions intentionally reproduce its logic so that
the distinction between terminal near recurrence and attraction is testable.
"""
from __future__ import annotations

import cmath
import json
import math
from fractions import Fraction as Q
from pathlib import Path


def coefficients(x, y):
    c = [0] * (x + y)
    for j in range(y):
        c[x + j] = (-1)**j * math.comb(x+y-1, x+j) * math.comb(x+j-1, j)
    return c


def beta(x, y, z):
    v = 0
    for c in reversed(coefficients(x, y)):
        v = v*z+c
    return v


def beta_prime(x, y, z):
    k = math.factorial(x+y-1)//(math.factorial(x-1)*math.factorial(y-1))
    return k*z**(x-1)*(1-z)**(y-1)


def newton(x, y, t, z):
    return z-(beta(x,y,z)-t)/beta_prime(x,y,z)


def derivative(x, y, z, next_z):
    return (z-next_z)*((x-1)-(x+y-2)*z)/(z*(1-z))


def original_classifier_recurrence(x, y, t, iterations=300):
    """Reproduce the uploaded Python's fixed-tolerance recurrence rule."""
    z = complex((x-1)/(x+y-2))
    orbit = [z]
    for step in range(iterations):
        bp = beta_prime(x,y,z)
        if abs(bp) < 1e-15:
            return {"original_label":"POLE_ESCAPE"}
        nxt = z-(beta(x,y,z)-t)/bp
        if not math.isfinite(abs(nxt)) or abs(nxt)>1e8:
            return {"original_label":"POLE_ESCAPE"}
        if abs(nxt-z)<1e-9 and abs(beta(x,y,nxt)-t)<1e-6:
            return {"original_label":"ROOT"}
        z=nxt
        orbit.append(z)
    for p in range(2,33):
        if abs(orbit[-1]-orbit[-1-p])<1e-5:
            points=orbit[-p:]
            multiplier=1+0j
            for a,b in zip(points,points[1:]+points[:1]):
                multiplier*=derivative(x,y,a,b)
            return {"original_label":"CYCLE", "period":p,
                    "multiplier_abs":abs(multiplier),
                    "attraction_test_passes":abs(multiplier)<1,
                    "note":"Approximate tail recurrence is not a certified periodic orbit."}
    return {"original_label":"CHAOTIC", "audited_label":"UNRESOLVED"}


def run():
    thresholds=[]
    for x,y in [(2,3),(3,3),(3,4),(3,5)]:
        w=Q(x-1,x+y-2)
        b,bp=beta(x,y,w),beta_prime(x,y,w)
        minus,plus=b-w*bp,b+(1-w)*bp
        assert newton(x,y,minus,w)==0
        assert newton(x,y,plus,w)==1
        thresholds.append({"x":x,"y":y,"w":str(w),"beta_w":str(b),
                           "beta_prime_w":str(bp),"t_minus":str(minus),"t_plus":str(plus)})

    t=Q(125,343)
    true_transform=-t/(1-t)
    separately_normalized=-Q(125,216)
    assert true_transform!=separately_normalized
    near_miss={"equation_residual":125+216-343,"t0":str(t),
               "true_S3_t2":str(true_transform),
               "uploaded_t2":str(separately_normalized),
               "normalization_defect":str(Q(125+216,343)-1)}

    omega=cmath.exp(2j*math.pi/3)
    mobius=lambda z:(z+omega)/(omega*z+1)
    third_at_zero=mobius(mobius(mobius(0)))
    assert abs(third_at_zero)>1e-6

    regressions=[]
    for x,y,t in [(2,3,-2.072475),(2,3,-0.0684250000000004),(3,4,5.961245)]:
        regressions.append({"x":x,"y":y,"t":repr(t),
                            **original_classifier_recurrence(x,y,t)})
    assert any(v.get("multiplier_abs",0)>1 for v in regressions)

    result={"thresholds_exact":thresholds,"near_miss_coordinate_audit":near_miss,
            "omega_mobius_order_check":{"M_cubed_0":[third_at_zero.real,third_at_zero.imag],
                                        "is_order_3":False},
            "original_classifier_regressions":regressions,
            "interpretation":"Finite unresolved iterates do not establish chaos or a Mandelbrot copy."}
    # At t=beta(w), the extra critical seed coincides with a root. This parameter
    # is not excluded by the uploaded hypothesis t not in {0,1}.
    w=Q(1,2)
    t_collision=beta(3,3,w)
    assert t_collision==Q(1,2) and newton(3,3,t_collision,w)==w
    result["critical_collision"]={"x":3,"y":3,"w":str(w),"t":str(t_collision),
        "conclusion":"The distinguished critical seed is a fixed root here, not a distinct free critical point."}
    t=Q(1,9)
    base_step=newton(3,3,t,w)
    result["coordinate_operations"]={
        "original_t":"1/9", "original_seed":"1/2", "original_first_iterate":str(base_step),
        "state_conjugacy":"M(z)=i*z: new seed i/2, map u ↦ i*N_(1/9)(u/i), first iterate i*"+str(base_step),
        "parameter_relabeling":"u=i*t: displayed map at u=i/9 must be N_(u/i)=N_(1/9).",
        "parameter_replacement":"Keeping beta fixed and instead using N_(i/9) at seed 1/2 gives 7/30 + (8/135)*i.",
        "warning":"Parameter replacement requires a new arithmetic bridge; it is not the specified state conjugacy or a relabeling."}
    try:
        import mpmath as mp
    except ImportError:
        result["high_precision_cycle"]={"status":"skipped: install mpmath"}
    else:
        mp.mp.dps=100
        t=-mp.mpf(37)/20
        z=mp.mpf(1)/3
        for _ in range(1000):
            z=newton(2,3,t,z)
        points=[]
        for _ in range(4):
            points.append(z)
            z=newton(2,3,t,z)
        multiplier=mp.mpf(1)
        for a,b in zip(points,points[1:]+points[:1]):
            multiplier*=derivative(2,3,a,b)
        closure=abs(z-points[0])
        assert closure<mp.mpf('1e-90') and abs(multiplier)<1
        assert min(abs(beta(2,3,a)-t) for a in points)>1
        result["high_precision_cycle"]={"x":2,"y":3,"t":"-37/20","period":4,
            "points":[mp.nstr(a,65) for a in points],"closure_error":mp.nstr(closure,8),
            "multiplier":mp.nstr(multiplier,65),"arithmetic_status":"Numerical attracting cycle; not a Beal certificate.",
            "state_conjugacy":"L(z)=i*z; conjugated map u ↦ i*N_t(u/i); same multiplier by the chain rule."}
    out=Path(__file__).with_name('dynamics_audit_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(out)


if __name__=='__main__':
    run()
