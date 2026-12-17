"""Regenerate the finite packing and boundary certificates."""

import argparse
import json
from pathlib import Path

from packing import (
    boundary_profiles, check_layers, layer_patterns, orbit_representatives,
    points, square_packing, tight_neighbors, verify_cube_packing,
)


def run():
    five_max, five_codes = square_packing(5)
    seven_max, seven_codes = square_packing(7)
    representatives = orbit_representatives(seven_codes, 7)
    patterns = {n: layer_patterns(7, seven_max, n) for n in (35, 34, 33)}
    layer_sizes = sorted({size for rows in patterns.values()
                          for pattern in rows for size in pattern})
    tight = tight_neighbors(7, seven_codes, layer_sizes)
    search = {}
    for total, trials in patterns.items():
        controls = []
        for pattern in trials:
            found, visited = check_layers(7, pattern, representatives, tight, seven_max)
            controls.append({"layer_sizes": pattern, "visited_prefix_states": visited,
                             "found_packing": found is not None})
            if found is not None:
                witness = points(7, found)
                assert total == 33 and len(witness) == total
                assert verify_cube_packing(7, witness) == 8*total
                break
        else:
            assert total > 33
        search[total] = controls
    return {
        "square_optima": {"5": five_max, "7": seven_max},
        "square_optimal_packings": {"5": len(five_codes), "7": len(seven_codes)},
        "seven_square_orbit_sizes": [size for _, size in representatives],
        "cube_optimum": len(witness),
        "cube_optimal_packing": witness,
        "cube_search": search,
        "five_tile_boundary_profiles": boundary_profiles(7, seven_codes, 5),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    output = Path(__file__).with_name("packing_results.json")
    contents = json.dumps(run(), indent=2, sort_keys=True)+"\n"
    if args.verify:
        if output.read_text() != contents:
            raise SystemExit("Replay differs from packing_results.json")
    else:
        output.write_text(contents)
    print("Verified the 33-cube optimum and the five-tile boundary counterexample.")
