"""Exhaustive bounded census of primitive sums of 3-full integers."""

from collections import Counter
from functools import reduce
from math import gcd, prod

from height_checks import primes_through


def integer_root(n, k):
    """Return floor(n**(1/k)) by exact integer comparisons."""
    lower, upper = 0, 1 << ((n.bit_length() + k - 1) // k)
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle**k <= n:
            lower = middle
        else:
            upper = middle
    return upper if upper**k <= n else lower


def factor_orders(n):
    factors = {}
    prime = 2
    while prime * prime <= n:
        order = 0
        while n % prime == 0:
            n //= prime
            order += 1
        if order:
            factors[prime] = order
        prime = 3 if prime == 2 else prime + 2
    if n > 1:
        factors[n] = 1
    return factors


def three_full_numbers(limit):
    """Generate a^3 b^4 c^5 with b,c squarefree and coprime."""
    candidates = {
        k for k in range(1, integer_root(limit, 4) + 1)
        if all(order == 1 for order in factor_orders(k).values())
    }
    quartics = [(b, b**4) for b in sorted(candidates)]
    quintics = [(c, c**5) for c in sorted(candidates) if c**5 <= limit]
    numbers = set()
    for b, fourth in quartics:
        for c, fifth in quintics:
            product = fourth * fifth
            if product > limit:
                break
            if gcd(b, c) == 1:
                for a in range(1, integer_root(limit // product, 3) + 1):
                    value = a**3 * product
                    assert value not in numbers, "the canonical representation must be unique"
                    numbers.add(value)
    return numbers


def term_profile(n):
    orders = factor_orders(n)
    assert all(order >= 3 for order in orders.values())
    return {
        "factor_orders": orders,
        "maximal_power_exponent": reduce(gcd, orders.values(), 0),
        "p3": prod(p for p, order in orders.items() if p >= 5 and order == 3),
    }


def accepts_exponent_above_two(profile):
    power = profile["maximal_power_exponent"]
    return power == 0 or power >= 3


def profile_sum(terms):
    a, b, c = terms
    assert a + b == c and gcd(a, b) == 1
    profiles = [term_profile(n) for n in terms]
    return {"terms": list(terms), "profiles": profiles}


def bounded_census(limit):
    numbers = three_full_numbers(limit)
    ordered = sorted(numbers)
    sums = []
    for i, a in enumerate(ordered):
        if 2 * a > limit:
            break
        for j in range(i, len(ordered)):
            b = ordered[j]
            if a + b > limit:
                break
            if a + b in numbers and gcd(a, b) == 1:
                sums.append(profile_sum((a, b, a + b)))
    sums.sort(key=lambda row: (row["terms"][2], row["terms"][0]))

    power_counts = Counter()
    radical_counts = Counter()
    for row in sums:
        profiles = row["profiles"]
        power_counts[sum(map(accepts_exponent_above_two, profiles))] += 1
        radical_signature = tuple(profile["p3"] for profile in profiles)
        radical_counts[sum(radical > 1 for radical in radical_signature)] += 1

    return {
        "limit": limit,
        "enumerated_3_full_numbers": len(numbers),
        "primitive_sums": len(sums),
        "counts_by_terms_allowing_exponent_above_two": dict(sorted(power_counts.items())),
        "counts_by_terms_with_p3_above_one": dict(sorted(radical_counts.items())),
        "sums": sums,
    }


def verify_small_census(limit=50000):
    """Independent full scan based on factoring every integer."""
    expected = {
        n for n in range(1, limit + 1)
        if all(order >= 3 for order in factor_orders(n).values())
    }
    assert three_full_numbers(limit) == expected
    direct_sums = {
        (a, c-a, c)
        for c in expected for a in expected
        if 2*a <= c and c-a in expected and gcd(a, c-a) == 1
    }
    observed_sums = {tuple(row["terms"]) for row in bounded_census(limit)["sums"]}
    assert observed_sums == direct_sums
    return {"limit": limit, "number_count": len(expected), "sum_count": len(direct_sums)}


def verify_full_census(record):
    """Regenerate by distinct prime powers and scan sums by largest term."""
    limit = record["limit"]
    primes = primes_through(integer_root(limit, 3))
    generated = set()

    def enumerate_products(start, current):
        assert current not in generated
        generated.add(current)
        for index in range(start, len(primes)):
            prime = primes[index]
            value = current * prime**3
            if value > limit:
                break
            while value <= limit:
                enumerate_products(index+1, value)
                value *= prime

    enumerate_products(0, 1)
    assert generated == three_full_numbers(limit)
    ordered = sorted(generated)
    observed_sums = set()
    for c in ordered:
        for a in ordered:
            if 2*a > c:
                break
            if c-a in generated and gcd(a, c) == 1:
                observed_sums.add((a, c-a, c))
    assert observed_sums == {tuple(row["terms"]) for row in record["sums"]}
    return {"generator": "ordered distinct prime powers", "sum_scan": "largest term first",
            "number_count": len(generated), "sum_count": len(observed_sums)}
