"""Exact group and discriminant controls for beta's five-sheeted cover."""
from itertools import permutations
from pathlib import Path
import json
import sympy as sp
from transport_lab import T, beta_polynomial

t=sp.Symbol("t")


def compose(left,right):
    return tuple(left[i] for i in right)


def closure(generators):
    identity=tuple(range(5))
    known={identity}
    frontier=[identity]
    while frontier:
        permutation=frontier.pop()
        for generator in generators:
            product=compose(permutation,generator)
            if product not in known:
                known.add(product)
                frontier.append(product)
    return known


def even(permutation):
    return sum(a>b for i,a in enumerate(permutation) for b in permutation[i+1:])%2==0


def run():
    beta=beta_polynomial(3,3).as_expr()
    discriminant=sp.factor(sp.discriminant(beta-t,T))
    assert sp.expand(discriminant - 5*(900*t*(1-t))**2)==0
    # Generators are based at a common point, up to a simultaneous sheet relabel.
    g0=(1,2,0,3,4)  # (0 1 2)
    g1=(0,1,3,4,2)  # (2 3 4)
    group=closure([g0,g1])
    assert group=={g for g in permutations(range(5)) if even(g)}
    controls=[]
    for parameter in (sp.Rational(1,2),sp.Rational(1,9),sp.Rational(1331,51984),sp.Rational(-37,20)):
        p=beta-parameter
        value=sp.discriminant(p,T)
        assert value==5*(900*parameter*(1-parameter))**2
        controls.append(dict(t=str(parameter),discriminant=str(value),quadratic_subfield="Q(sqrt(5))",
                             irreducible_factor_degrees=sorted(sp.degree(f,T) for f,_ in sp.factor_list(p)[1])))
    odd=[]
    for x,y in ((3,3),(3,5),(3,7),(5,5),(5,7)):
        d=x+y-1
        disc=sp.discriminant(beta_polynomial(x,y).as_expr()-t,T)
        representative=(-1)**((d-1)//2)*d
        ratio=sp.cancel(disc/(representative*t**(x-1)*(1-t)**(y-1)))
        assert ratio.is_positive and sp.sqrt(ratio).is_Integer
        odd.append(dict(x=x,y=y,degree=d,square_class_representative=representative,
                        square_factor_constant_root=str(sp.sqrt(ratio))))
    return dict(discriminant=str(discriminant),quadratic_subfield="Q(sqrt(5)) for each rational t except 0,1",
                geometric_group="A5",generators=[g0,g1],exact_permutation_group_size=len(group),
                scalar_controls=controls,odd_signature_checks=odd)


if __name__=="__main__":
    report=run()
    Path(__file__).with_name("spectral_field_results.json").write_text(json.dumps(report,indent=2,default=int)+'\n')
    print(report['discriminant'],report['exact_permutation_group_size'])
