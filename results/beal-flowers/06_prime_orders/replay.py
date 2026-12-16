"""Replay and save the bounded census and exact dyadic height controls."""

import argparse
from fractions import Fraction
import json
from pathlib import Path

from family_controls import family_controls
from height_checks import check_family_terms, check_height
from prime_jet import tripod_profile
from prime_order_census import bounded_census, verify_full_census, verify_small_census


def run():
    census = bounded_census(10**10)
    small_control = verify_small_census()
    independent_control = verify_full_census(census)
    family = family_controls()
    prime_limit = 1_000_000
    previous_cube_primes, previous_third_primes = set(), set()
    for sample in family:
        height = check_family_terms(sample["terms"], prime_limit)
        scanned = height["scanned_exact_order_three_primes"]
        for found, known in zip(scanned, sample["known_order_three_primes"]):
            known = [p for p in known if p <= prime_limit]
            assert set(known) <= set(found)
            if sample["term_factorizations_complete"]:
                assert known == found
        if sample["doublings"] == 1:
            assert all(case["certified_from_scanned_primes"]
                       and case["exceeds_constant_threshold"]
                       for case in [*height["pair_bounds"], height["total_bound"]])
        third_index = sample["nonpower_term_index"]
        cube_primes = {p for i, group in enumerate(scanned) if i != third_index for p in group}
        third_primes = set(scanned[third_index])
        assert previous_cube_primes <= cube_primes
        assert previous_third_primes <= third_primes
        sample["new_cube_primes_in_scan"] = sorted(cube_primes-previous_cube_primes)
        sample["new_third_term_primes_in_scan"] = sorted(third_primes-previous_third_primes)
        previous_cube_primes, previous_third_primes = cube_primes, third_primes
        sample["height"] = height

    check = check_height(2**65+1, 1, 65, Fraction(37500, 5027))
    assert check["exceeds_constant_threshold"] and not check["certified_from_scanned_primes"]
    a, _, c = family[0]["terms"]
    return {
        "small_factorization_check": small_control,
        "independent_full_check": independent_control,
        "census": census,
        "order_three_tripod_seed": tripod_profile(a, c),
        "elliptic_doubling_controls": family,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    output = Path(__file__).with_name("prime_order_results.json")
    result = json.dumps(run(), sort_keys=True, indent=2)+"\n"
    if args.verify:
        if output.read_text() != result:
            raise SystemExit("The replay differs from the saved results")
    else:
        output.write_text(result)
    print("Bounded census, independent enumeration, and exact elliptic controls passed.")
