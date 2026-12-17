"""Replay input-only graph recovery after dense XOR coordinate scrambling."""

import argparse
from collections import Counter
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
import random

from graphic_recovery import recover_graph, solve_graphic, verify_certificate

HERE = Path(__file__).resolve().parent
SEED = 916320


def support(mask, names):
    return [label for i, label in enumerate(names) if mask >> i & 1]


def scramble(raw, target, dimension, rng):
    """The hidden transformation is used only by the generator."""
    images = [1 << i for i in range(dimension)]
    for _ in range(4 * dimension * dimension):
        i, j = rng.sample(range(dimension), 2)
        images[i] ^= images[j]

    def moved(value):
        result = 0
        while value:
            bit = value & -value
            value ^= bit
            result ^= images[bit.bit_length() - 1]
        return result

    names = rng.sample(range(10**20, 10**20 + 10000 * dimension), dimension)
    return [support(moved(value), names) for value in raw], support(moved(target), names)


def clique_input(n, costs, terminals, rng):
    edges = list(combinations(range(n), 2))
    raw = [(3 << (2 * u)) | (3 << (2 * v)) for u, v in edges]
    target = sum(3 << (2 * v) for v in terminals)
    columns, target = scramble(raw, target, 2 * n, rng)
    ordering = list(range(len(columns)))
    rng.shuffle(ordering)
    return [columns[j] for j in ordering], [costs[j] for j in ordering], target


def checked(columns, costs, target):
    result = solve_graphic(columns, costs, target, allow_external_matching=False)
    if result["recognition"]["status"] == "GRAPHIC":
        assert verify_certificate(columns, costs, target, result["recognition"]["certificate"])
    if result["status"] == "OPTIMAL":
        toggled = set()
        for j in result["selected_repairs"]:
            for check in columns[j]:
                toggled.symmetric_difference_update((check,))
        requested = set()
        for check in target:
            requested.symmetric_difference_update((check,))
        assert toggled == requested
        assert sum(costs[j] for j in result["selected_repairs"]) == result["minimum_cost"]
    return result


def summarized(result):
    graph = result["recognition"]
    certificate = graph["certificate"]
    return dict(status=result["status"], recognition_status=graph["status"],
                rank=graph["rank"], triangle_seeds=graph["triangle_seeds_tested"],
                maximum_recovered_support=max(map(len, certificate["column_coordinates"]), default=0)
                if certificate is not None else None,
                minimum_cost=result["minimum_cost"], method=result["method"],
                selected_repairs=result["selected_repairs"],
                optimality_certificate=result.get("optimality_certificate"))


def brute_cost(columns, costs, target):
    names = sorted({v for c in columns for v in c} | set(target))
    index = {v: i for i, v in enumerate(names)}
    masks = []
    for column in columns:
        value = 0
        for v in column:
            value ^= 1 << index[v]
        masks.append(value)
    demand = 0
    for v in target:
        demand ^= 1 << index[v]
    best = None
    for chosen in range(1 << len(columns)):
        total = price = 0
        for i, vector in enumerate(masks):
            if chosen >> i & 1:
                total ^= vector
                price += costs[i]
        if total == demand and (best is None or price < best):
            best = price
    return best


def row_repetitions(columns):
    rows = {}
    for j, column in enumerate(columns):
        for check in column:
            rows[check] = rows.get(check, 0) ^ (1 << j)
    return len(rows) - len(set(rows.values()))


def large_controls():
    rng = random.Random(SEED)
    records = []
    for n in (6, 12, 20):
        for trial in range(3):
            potentials = [(1 << 100) + rng.randrange(1000) for _ in range(n)]
            costs = [potentials[u] + potentials[v] for u, v in combinations(range(n), 2)]
            terminals = list(range(n))
            columns, costs, target = clique_input(n, costs, terminals, rng)
            result = checked(columns, costs, target)
            assert result["status"] == "OPTIMAL" and result["minimum_cost"] == sum(potentials)
            records.append(dict(vertices=n, trial=trial, original_repairs=len(columns),
                                maximum_scrambled_support=max(map(len, columns)),
                                repeated_nonzero_check_rows=row_repetitions(columns),
                                expected_minimum=sum(potentials), **summarized(result)))
    return records


def random_two_terminal_controls():
    rng = random.Random(SEED + 1)
    counts = Counter()
    strictly_cheaper_paths = 0
    for _ in range(180):
        n = rng.randrange(3, 6)
        edges = list(combinations(range(n), 2))
        prices = [rng.randrange(40) for _ in edges]
        u, v = sorted(rng.sample(range(n), 2))
        columns, costs, target = clique_input(n, prices, (u, v), rng)
        result = checked(columns, costs, target)
        expected = brute_cost(columns, costs, target)
        assert result["status"] == "OPTIMAL" and result["minimum_cost"] == expected
        counts[result["method"]] += 1
        strictly_cheaper_paths += int(expected < prices[edges.index((u, v))])
    return dict(inputs=180, methods=dict(counts), cheaper_than_direct_edge=strictly_cheaper_paths)


def negative_controls():
    rng = random.Random(SEED + 2)
    raw_fano = list(range(1, 8))
    fano, target = scramble(raw_fano, 0, 6, rng)
    fano_result = checked(fano, [1] * 7, target)
    assert fano_result["recognition"]["status"] == "NON_GRAPHIC"
    cycle = [(1 << u) | (1 << v) for u, v in ((0, 1), (1, 2), (2, 3), (0, 3))]
    columns, target = scramble(cycle, cycle[0], 4, rng)
    missed = checked(columns, [1] * 4, target)
    assert missed["recognition"]["status"] == "UNKNOWN"
    multicolumns = list(combinations(range(1, 5), 2))
    unsupported = checked(multicolumns, [1, 2, 3, 4, 5, 11], (1, 2, 3, 4))
    assert unsupported["recognition"]["status"] == "GRAPHIC" and unsupported["status"] == "UNKNOWN"
    impossible = checked([(1, 2)], [5], (3,))
    assert impossible["status"] == "INFEASIBLE"
    return dict(fano=summarized(fano_result), triangle_free_graphic_cycle=summarized(missed),
                recognized_graph_with_disabled_general_matching=summarized(unsupported),
                target_outside_span=summarized(impossible))


def edge_controls():
    empty = checked([], [], [])
    assert empty["status"] == "OPTIMAL" and empty["minimum_cost"] == 0
    duplicate = checked([(1, 2), (1, 2), (7, 7)], [9, 2, 0], (1, 2))
    assert duplicate["minimum_cost"] == 2 and duplicate["selected_repairs"] == [1]
    columns = [(1, 2), (1, 3), (2, 3)]
    valid = recover_graph(iter(columns), iter([2, 4, 6]), iter((2, 3)))
    assert valid["status"] == "GRAPHIC"
    damaged = deepcopy(valid["certificate"])
    damaged["column_coordinates"][0] = []
    assert not verify_certificate(columns, [2, 4, 6], (2, 3), damaged)
    errors = 0
    for columns, costs, target in (([(True,)], [1], ()), ([(0,)], [1], ()),
                                   ([(1,)], [-1], ()), ([(1,)], [True], ())):
        try:
            recover_graph(columns, costs, target)
        except ValueError:
            errors += 1
        else:
            raise AssertionError("an invalid input was accepted")
    return dict(empty=summarized(empty), cheapest_duplicate=summarized(duplicate),
                iterator_input=True, damaged_certificate_rejected=True, invalid_inputs_rejected=errors)


def run():
    return dict(seed=SEED, dense_scrambled_cliques=large_controls(),
                random_weighted_two_terminal=random_two_terminal_controls(),
                negative_controls=negative_controls(), edge_cases=edge_controls())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    path = HERE / "graphic_results.json"
    serialized = json.dumps(run(), indent=2, sort_keys=True) + "\n"
    if args.verify:
        if path.read_text() != serialized:
            raise SystemExit("graphic recovery replay differs")
        print("Graphic recovery and weighted certificates passed and saved results match.")
    else:
        path.write_text(serialized)
        print(f"Wrote {path.name}.")
