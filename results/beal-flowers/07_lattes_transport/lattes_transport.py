"""Replay the quartic doubling map and its good-prime entry criterion."""

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, isqrt, lcm
from pathlib import Path


HERE = Path(__file__).resolve().parent
PRIME_LIMIT = 1_000_000
SEED = (919, 271, 438)
CURVE_SEED = (Fraction(73), Fraction(595))
CURVE_CONSTANT = 34_992
COORDINATES = ("m", "n", "h")


@dataclass(frozen=True)
class Entry:
    step: int
    coordinate: str
    exact_order_three: bool


def primes_through(limit):
    candidates = bytearray(b"\x01") * (limit + 1)
    candidates[0:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if candidates[prime]:
            multiples = candidates[prime * prime :: prime]
            candidates[prime * prime :: prime] = b"\x00" * len(multiples)
    return [prime for prime in range(5, limit + 1) if candidates[prime]]


def quartic_double(bases):
    """Apply the tangent map in homogeneous coordinates on m³-n³=9h³."""
    m, n, h = bases
    m_cubed = m**3
    n_cubed = n**3
    nine_h_cubed = 9 * h**3
    return (n * (m_cubed + nine_h_cubed),
            m * (n_cubed - nine_h_cubed),
            h * (m_cubed + n_cubed))


def normalize_sign(bases):
    return tuple(-value for value in bases) if bases[-1] < 0 else bases


def projective_double(u, v, modulus):
    """Double in t=m³/(9h³), including poles."""
    return ((u - v) * (u + v)**3 % modulus,
            v * (2 * u - v)**3 % modulus)


def hasse_step_limit(prime):
    """The 2-adic order of the point order is at most this many doublings."""
    upper_order = prime + 1 + isqrt(4 * prime)
    return upper_order.bit_length() - 1


def projective_entry(prime, seed=SEED):
    """Classify a primitive cubic seed at a specified prime p ≥ 5."""
    modulus = prime**2
    m, n, h = seed
    for lane, value in zip(COORDINATES, seed):
        if value % prime == 0:
            return Entry(0, lane, value % modulus != 0)

    u, v = m**3 % modulus, 9 * h**3 % modulus
    for step in range(1, hasse_step_limit(prime) + 1):
        zero_contact = u + v
        one_contact = u - 2 * v
        infinity_contact = 2 * u - v
        if zero_contact % prime == 0:
            return Entry(step, "m", zero_contact % modulus != 0)
        if one_contact % prime == 0:
            return Entry(step, "n", one_contact % modulus != 0)
        if infinity_contact % prime == 0:
            return Entry(step, "h", infinity_contact % modulus != 0)
        u, v = projective_double(u, v, modulus)
    return None


def quartic_entry(prime, seed=SEED):
    """Independent check in the three original coordinates modulo p²."""
    modulus = prime**2
    residues = tuple(value % modulus for value in seed)
    for step in range(hasse_step_limit(prime) + 1):
        marked = [index for index, value in enumerate(residues) if value % prime == 0]
        if marked:
            if len(marked) != 1:
                raise ArithmeticError("the quartic map lost primitive coordinates")
            index = marked[0]
            return Entry(step, COORDINATES[index], residues[index] != 0)
        residues = tuple(value % modulus for value in quartic_double(residues))
    return None


def coordinate_at(entry, step):
    if entry is None or step < entry.step:
        return None
    if entry.coordinate == "h" or (step - entry.step) % 2 == 0:
        return entry.coordinate
    return "n" if entry.coordinate == "m" else "m"


def elliptic_add(left, right, prime=None):
    """Reference affine chord rule over the rationals or a prime field."""
    if left is None:
        return right
    if right is None:
        return left

    def reduce(value):
        return value if prime is None else value % prime

    x, y = left
    other_x, other_y = right
    if x == other_x and reduce(y + other_y) == 0:
        return None
    if x == other_x:
        numerator, denominator = 3 * x**2, 2 * y
    else:
        numerator, denominator = other_y - y, other_x - x
    if prime is None:
        slope = numerator / denominator
    else:
        slope = numerator * pow(denominator, -1, prime) % prime
    next_x = reduce(slope**2 - x - other_x)
    next_y = reduce(slope * (x - next_x) - y)
    return next_x, next_y


def point_to_bases(point):
    x, y = point
    if y**2 != x**3 - CURVE_CONSTANT:
        raise ArithmeticError("reference point is not on the curve")
    first = (y + 324) / (6 * x)
    second = (y - 324) / (6 * x)
    h = lcm(first.denominator, second.denominator)
    return (first.numerator * (h // first.denominator),
            second.numerator * (h // second.denominator), h)


def exact_controls():
    point = CURVE_SEED
    bases = SEED
    controls = []
    for step, expected_bits in enumerate((30, 119, 474, 1894, 7575)):
        m, n, h = bases
        if bases != point_to_bases(point) or m**3 - n**3 != 9 * h**3:
            raise ArithmeticError("integer quartic and elliptic references disagree")
        terms = sorted((abs(m)**3, abs(n)**3, 9 * h**3))
        if terms[0] + terms[1] != terms[2] or any(
            gcd(left, right) != 1 for left, right in combinations(terms, 2)
        ):
            raise ArithmeticError("the reference did not give a primitive positive sum")
        if terms[-1].bit_length() != expected_bits:
            raise ArithmeticError("the reference sizes disagree with Stage 06")
        controls.append({"step": step, "bases": bases, "largest_bits": expected_bits})
        if step < 4:
            bases = normalize_sign(quartic_double(bases))
            point = elliptic_add(point, point)
    return controls


def check_group_order(prime, entry):
    point = base = tuple(int(value) % prime for value in CURVE_SEED)
    order = 1
    while point is not None:
        point = elliptic_add(point, base, prime)
        order += 1
    first_step = (order & -order).bit_length() - 1
    odd_part = order >> first_step
    if odd_part not in (1, 3):
        if entry is not None:
            raise ArithmeticError("an ineligible point order has a support")
        return
    if entry is None or entry.step != first_step:
        raise ArithmeticError("point order and modular first entry disagree")
    point = base
    for _ in range(first_step):
        point = elliptic_add(point, point, prime)
    if point is None:
        lane = "h"
    elif point[0] == 0:
        lane = "h"
    elif (point[1] + 324) % prime == 0:
        lane = "m"
    elif (point[1] - 324) % prime == 0:
        lane = "n"
    else:
        raise ArithmeticError("point did not land on the expected torsion")
    if entry.coordinate != lane:
        raise ArithmeticError("torsion and projective coordinate disagree")


def exceptional_lift():
    twice = elliptic_add(CURVE_SEED, CURVE_SEED)
    four_times = elliptic_add(twice, twice)
    five_times = elliptic_add(four_times, CURVE_SEED)
    seed = point_to_bases(five_times)
    comparison = []
    for multiple, base_seed, start in ((1, SEED, CURVE_SEED), (5, seed, five_times)):
        reduction = tuple(value.numerator * pow(value.denominator, -1, 5) % 5
                          for value in start)
        if reduction != (3, 0) or elliptic_add(reduction, reduction, 5) is not None:
            raise ArithmeticError("the seeds must give the same order-two point")
        lift = elliptic_add(start, start)
        expected_bases = point_to_bases(lift)
        actual_bases = normalize_sign(quartic_double(base_seed))
        if actual_bases != expected_bases:
            raise ArithmeticError("the 5-adic comparison disagrees with curve doubling")
        expected_term_order = 3 if multiple == 1 else 6
        entry = projective_entry(5, base_seed)
        h = actual_bases[-1]
        base_order = expected_term_order // 3
        if (entry != quartic_entry(5, base_seed)
                or entry != Entry(1, "h", expected_term_order == 3)
                or h % 5**base_order != 0 or h % 5**(base_order + 1) == 0):
            raise ArithmeticError("the 5-adic refinement did not separate the two lifts")
        seed_m, _, seed_h = base_seed
        t_mod_25 = seed_m**3 * pow(9 * seed_h**3, -1, 25) % 25
        comparison.append({
            "seed_multiple_of_Q": multiple,
            "seed_t_mod_25": t_mod_25,
            "first_step": 1,
            "coordinate": "h",
            "term_order": expected_term_order,
        })
    return {"prime": 5, "reduced_point_order": 2, "controls": comparison}


def run(prime_limit=PRIME_LIMIT):
    primes = primes_through(prime_limit)
    controls = exact_controls()
    entries = []
    point_orders_checked = 0
    exact_support_checks = 0
    for prime in primes:
        predicted = projective_entry(prime)
        if predicted != quartic_entry(prime):
            raise ArithmeticError(f"modular models disagree at {prime}")
        if prime < 1500:
            check_group_order(prime, predicted)
            point_orders_checked += 1
        modulus = prime**2
        for control in controls:
            observed = [coordinate for coordinate, value in zip(COORDINATES, control["bases"])
                        if value % prime == 0]
            coordinate = coordinate_at(predicted, control["step"])
            if observed != ([coordinate] if coordinate is not None else []):
                raise ArithmeticError(f"exact support disagrees at {prime}")
            if coordinate is not None:
                value = control["bases"][COORDINATES.index(coordinate)]
                if predicted.exact_order_three != (value % modulus != 0):
                    raise ArithmeticError(f"exact order-three test disagrees at {prime}")
                exact_support_checks += 1
        if predicted is not None:
            entries.append((prime, predicted))

    first_steps = Counter(entry.step for _, entry in entries)
    first_coordinates = Counter(entry.coordinate for _, entry in entries)
    exact_count = sum(entry.exact_order_three for _, entry in entries)
    return {
        "seed_m_n_h": SEED,
        "prime_limit_inclusive": prime_limit,
        "good_primes_checked": len(primes),
        "primes_with_entry": len(entries),
        "primes_excluded_at_every_step": len(primes) - len(entries),
        "entry_order_three": exact_count,
        "entry_order_at_least_six": len(entries) - exact_count,
        "first_entry_counts_by_step": dict(sorted(first_steps.items())),
        "first_entry_counts_by_coordinate": dict(sorted(first_coordinates.items())),
        "independent_checks": {
            "modular_quartic_prime_checks": len(primes),
            "finite_field_point_order_checks": point_orders_checked,
            "exact_integer_prime_step_checks": len(controls) * len(primes),
            "exact_integer_positive_support_checks": exact_support_checks,
        },
        "stage06_controls": [
            {
                "step": control["step"],
                "largest_bits": control["largest_bits"],
                "primes_with_support": sum(entry.step <= control["step"] for _, entry in entries),
                "order_three_primes": sum(entry.step <= control["step"] and entry.exact_order_three
                                         for _, entry in entries),
            } for control in controls
        ],
        "p_squared_countercontrol": exceptional_lift(),
        "entries": [
            {"prime": prime, "first_step": entry.step, "coordinate": entry.coordinate,
             "exact_order_three": entry.exact_order_three}
            for prime, entry in entries
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-limit", type=int, default=PRIME_LIMIT)
    parser.add_argument("--output", type=Path, default=HERE / "lattes_results.json")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.prime_limit < 5:
        parser.error("prime limit must be at least five")
    result = run(args.prime_limit)
    output = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.verify:
        if args.output.read_text() != output:
            raise SystemExit("Replay differs from the saved census.")
    else:
        args.output.write_text(output)
    print(f"Checked {result['good_primes_checked']:,} primes. "
          f"{result['primes_with_entry']:,} enter the support.")


if __name__ == "__main__":
    main()
