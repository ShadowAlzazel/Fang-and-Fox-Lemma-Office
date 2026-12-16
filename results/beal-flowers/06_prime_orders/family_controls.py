"""Exact dyadic controls from the elliptic curve in Proposition 7.4.

OpenAI, Beal's conjecture and primes of order three, December 14, 2026.
https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026

Let B=34992, Q=(73,595), and (X,Y)=2^j Q on Y^2=X^3-B.
The paper's map gives x=(Y+324)/(6X), y=(Y-324)/(6X), so
x^3-y^3=9. Clearing the least common denominator h gives signed
bases m,n with m^3-n^3=9h^3.

Let s=3X^2/(2Y) be the tangent slope. Doubling gives T=s^2-2X and
Y'=s(X-T)-Y. At 2, v_2(X)=-2j implies v_2(Y)=-3j because B is
even. The terms s^2 and -2X have distinct valuations -2j-2 and
1-2j, so v_2(T)=-2(j+1). Starting at X=73, this gives
v_2(x)=v_2(y)=-j-1 and v_2(h)=j+1.

At 3, X and Y stay units because s is divisible by 3, so T is
congruent to X and Y' to -Y mod 3. Thus x and y both have valuation
-1. At 73, X starts at valuation one and Y is a unit. The terms
s^2 and -2X have valuations four and one, so X stays at valuation
one. Since Y^2-324^2 is congruent to -4B mod 73, the numerators
Y+324 and Y-324 are units. This gives v_3(h)=v_73(h)=1.

At p=271 or 919, write T=X(2Q'). Initially X^3-4B=271*919. If p divides
X^3-4B, the tangent formula gives T-X=-3X(X^3-4B)/(4(X^3-B)).
Hence T is congruent to X mod p. Factoring T^3-X^3 gives
(T^3-4B)/(X^3-4B)=1-3X(T^2+TX+X^2)/(4(X^3-B)), which is congruent
to -2 mod p since X^3 is congruent to 4B. This preserves valuation
one. Doubling also sends Y to -Y mod p. Since the product
(Y+324)(Y-324)=X^3-4B, one numerator has valuation one and the
other has valuation zero. The denominator 6X is a unit. Thus m
and n exchange the two primes at each doubling, with valuation one.

Because 3 divides h, a prime common to two terms would divide all
of m,n,h, contradicting the minimal denominator. The two cubes and
9h^3 are therefore pairwise coprime and 3-full. Orders 5 at 3 and 3
at 73 exclude 9h^3 from being a perfect power. Taking magnitudes and
sorting keeps the identity a+b=c even when the bases are signed.
The largest term is at least 9h^3 and grows without bound because
h is divisible by 2^(j+1).
"""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod


CURVE_CONSTANT = 34_992
SEED_POINT = Fraction(73), Fraction(595)
TRACKED_PRIMES = (2, 3, 73, 271, 919)


def double(point):
    """Double an affine point on the curve using rational arithmetic."""
    x, y = point
    slope = 3 * x**2 / (2 * y)
    next_x = slope**2 - 2 * x
    return next_x, slope * (x - next_x) - y


def valuation(value, prime):
    value = abs(value)
    if not value:
        raise ValueError("the valuation of zero is unbounded")
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return order


def factor_small_base(value):
    """Factor the small seed and first double by deterministic trial division."""
    remaining = abs(value)
    factors = {}
    candidate = 2
    while candidate**2 <= remaining:
        order = valuation(remaining, candidate)
        if order:
            factors[candidate] = order
            remaining //= candidate**order
        candidate = 3 if candidate == 2 else candidate + 2
    if remaining > 1:
        factors[remaining] = 1
    return factors


def cube_factors(factors):
    return {prime: 3 * order for prime, order in factors.items()}


def family_controls(max_doublings=4):
    """Return independently checked controls from Q through 2^max_doublings Q."""
    if type(max_doublings) is not int or max_doublings < 0:
        raise ValueError("max_doublings must be a nonnegative integer")
    point = SEED_POINT
    controls = []
    for doublings in range(max_doublings + 1):
        x_coordinate, y_coordinate = point
        if y_coordinate**2 != x_coordinate**3 - CURVE_CONSTANT:
            raise ArithmeticError("the doubled point left the elliptic curve")
        x = (y_coordinate + 324) / (6 * x_coordinate)
        y = (y_coordinate - 324) / (6 * x_coordinate)
        h = lcm(x.denominator, y.denominator)
        m = x.numerator * (h // x.denominator)
        n = y.numerator * (h // y.denominator)
        if m**3 - n**3 != 9 * h**3:
            raise ArithmeticError("the cleared rational identity failed")
        values = (abs(m)**3, abs(n)**3, 9 * h**3)
        terms = sorted(values)
        if terms[0] == 0 or terms[0] + terms[1] != terms[2]:
            raise ArithmeticError("the normalized terms do not give a positive sum")
        if any(gcd(left, right) != 1 for left, right in combinations(terms, 2)):
            raise ArithmeticError("the normalized sum is not primitive")

        m_prime, n_prime = (271, 919) if doublings % 2 else (919, 271)
        expected = {
            (0, m_prime): 3,
            (1, n_prime): 3,
            (2, 2): 3 * (doublings + 1),
            (2, 3): 5,
            (2, 73): 3,
        }
        if any(valuation(values[index], p) != order
               for (index, p), order in expected.items()):
            raise ArithmeticError("the dyadic valuation recurrence failed")

        if doublings <= 1:
            known = [cube_factors(factor_small_base(base)) for base in (m, n, h)]
            known[2][3] += 2
            if any(prod(p**e for p, e in factors.items()) != value
                   for value, factors in zip(values, known)):
                raise ArithmeticError("a complete factorization did not reconstruct its term")
        else:
            known = [{p: order for p in TRACKED_PRIMES
                      if (order := valuation(value, p))} for value in values]
        known_sorted = [factors for _, factors in sorted(zip(values, known), key=lambda pair: pair[0])]
        controls.append({
            "doublings": doublings,
            "multiple_of_Q": 1 << doublings,
            "signed_bases_m_n_h": (m, n, h),
            "terms": terms,
            "largest_bits": terms[-1].bit_length(),
            "beyond_two_to_65": terms[-1] >= 2**65,
            "nonpower_term_index": terms.index(values[2]),
            "nonpower_valuations": {3: 5, 73: 3},
            "term_factorizations_complete": doublings <= 1,
            "known_prime_orders": known_sorted,
            "known_order_three_primes": [sorted(p for p, e in factors.items()
                                                if p >= 5 and e == 3)
                                          for factors in known_sorted],
        })
        if doublings < max_doublings:
            point = double(point)
    return controls


if __name__ == "__main__":
    for case in family_controls():
        print(f"{case['multiple_of_Q']:>2} Q  "
              f"{case['largest_bits']:>4} bits  "
              f"order-three primes by term {case['known_order_three_primes']}")
