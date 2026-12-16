"""Check published height inequalities with certified integer log bounds."""

from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def primes_through(limit):
    flags = bytearray(b"\x01") * (limit+1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = b"\x00"*((limit-p*p)//p+1)
    return [p for p in range(2, limit+1) if flags[p]]


def known_radicals(terms, prime_limit):
    """Return only primes whose exact order is three and that were scanned."""
    primes = [p for p in primes_through(prime_limit) if p >= 5]
    return [[p for p in primes if n % p**3 == 0 and n % p**4 != 0] for n in terms]


def log2_interval(n, precision=64):
    """Enclose log2(n) by a rational interval of length at most 1/precision."""
    power = n**precision
    floor_log = power.bit_length()-1
    ceiling_log = floor_log + bool(power & (power-1))
    return Fraction(floor_log, precision), Fraction(ceiling_log, precision)


def check_height(largest, partial_radical, intercept, slope):
    lower_height, upper_height = log2_interval(largest)
    lower_radical, upper_radical = log2_interval(partial_radical)
    lower_margin = intercept + slope*lower_radical - upper_height
    lower_unseen = (lower_height-intercept)/slope - upper_radical
    return {
        "known_radical": partial_radical,
        "certified_from_scanned_primes": lower_margin > 0,
        "certified_lower_margin_bits": str(lower_margin),
        "lower_bound_unseen_radical_bits_if_theorem_applies": str(max(Fraction(0), lower_unseen)),
        "exceeds_constant_threshold": largest > 2**intercept,
    }


def check_family_terms(terms, prime_limit):
    scan = known_radicals(terms, prime_limit)
    largest = max(terms)
    pairs = []
    for i, j in combinations(range(3), 2):
        proof = check_height(largest, prod(scan[i]+scan[j]), 65, Fraction(37500, 5027))
        pairs.append({"term_indices": [i, j], **proof})
    total = check_height(largest, prod(p for row in scan for p in row), 42,
                         Fraction(17550000, 4362877))
    return {
        "prime_limit": prime_limit,
        "scanned_exact_order_three_primes": scan,
        "pair_bounds": pairs,
        "total_bound": total,
    }
