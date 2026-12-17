"""Check the graphic boundary on actual signed-NAE compiler output."""

from itertools import combinations, product
import json
from pathlib import Path
import random
import sys

from run_graphic_recovery import brute_cost, checked, scramble

AUDIT = Path(__file__).resolve().parent.parent / "3sat-transformation-audit"
sys.path.append(str(AUDIT))
from nae_repair import compile_cycles


def check_graph(name, vertex_count, edges, expected_recognition):
    clauses = []
    for index, (u, v) in enumerate(edges):
        private = vertex_count+1+index
        signed_v = -v if index == 0 else v
        clauses.extend(((u, signed_v, private), (u, signed_v, -private)))

    _, _, active, _, costs, _, _, columns, target = compile_cycles(clauses)
    assert active == edges
    assert all(cost == 2 for cost in costs)
    assert len(columns) == len(edges)
    packed = [sum(1 << (i-1) for i in column) for column in columns]
    demand = sum(1 << (i-1) for i in target)

    subset_syndromes = [0]
    for column in packed:
        subset_syndromes += [value ^ column for value in subset_syndromes]
    kernel = {index for index, syndrome in enumerate(subset_syndromes) if syndrome == 0}
    cuts = {
        sum(1 << i for i, (u, v) in enumerate(edges) if ((shore>>(u-1)) ^ (shore>>(v-1))) & 1)
        for shore in range(1 << vertex_count)
    }
    assert kernel == cuts

    dimension = max(packed).bit_length()
    scrambled_columns, scrambled_target = scramble(packed, demand, dimension, random.Random(7126))
    result = checked(scrambled_columns, costs, scrambled_target)
    assert result["recognition"]["status"] == expected_recognition
    optimum_repair = brute_cost(scrambled_columns, costs, scrambled_target)
    witness_cost = result["minimum_cost"]
    if expected_recognition == "GRAPHIC":
        assert result["status"] == "OPTIMAL" and witness_cost == optimum_repair
    else:
        assert result["status"] == "UNKNOWN"
    return {
        "graph": name, "clauses": len(clauses), "active_edges": len(active),
        "cycle_rank": dimension, "cuts_equal_syndrome_kernel": len(kernel),
        "recognized": result["recognition"]["status"], "optimum_by_exhaustion": optimum_repair,
        "certified_graph_optimum": witness_cost,
    }


def main():
    cases = (
        ("K4", 4, list(combinations(range(1, 5), 2)), "GRAPHIC"),
        ("K3,3", 6, list(product(range(1, 4), range(4, 7))), "UNKNOWN"),
        ("K5", 5, list(combinations(range(1, 6), 2)), "UNKNOWN"),
    )
    print(json.dumps([check_graph(*case) for case in cases], indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
