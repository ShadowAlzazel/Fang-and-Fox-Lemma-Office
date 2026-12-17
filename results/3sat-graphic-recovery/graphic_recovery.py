"""Recover a certified graph representation without seeing a row transformation.

The recognizer is complete for binary representations of clique cycle matroids.
Other inputs may return UNKNOWN. Original repair indices and costs are preserved.
"""

from heapq import heappop, heappush
from itertools import combinations
from pathlib import Path
import sys


def packed_input(columns, costs, target):
    supports = [tuple(row) for row in columns]
    costs, target = list(costs), tuple(target)
    if len(supports) != len(costs) or any(type(c) is not int or c < 0 for c in costs):
        raise ValueError("each repair needs a nonnegative integer cost")
    if any(type(v) is not int or v <= 0 for row in (*supports, target) for v in row):
        raise ValueError("check labels must be positive integers")
    labels = sorted({v for row in (*supports, target) for v in row})
    indices = {v: i for i, v in enumerate(labels)}

    def encode(row):
        value = 0
        for v in row:
            value ^= 1 << indices[v]
        return value

    return [encode(row) for row in supports], costs, encode(target)


def linear_basis(vectors):
    """Build a span basis and retain coordinates in the supplied vector list."""
    pivots = {}
    for index, value in enumerate(vectors):
        code = 1 << index
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value, code
                break
            row, previous = pivots[pivot]
            value ^= row
            code ^= previous
    return pivots


def coordinates(value, pivots):
    code = 0
    while value:
        pivot = value.bit_length() - 1
        if pivot not in pivots:
            return None
        row, previous = pivots[pivot]
        value ^= row
        code ^= previous
    return code


def positions(mask):
    result = []
    while mask:
        bit = mask & -mask
        mask ^= bit
        result.append(bit.bit_length())
    return result


def verify_certificate(columns, costs, target, certificate):
    """Independently reconstruct every input vector from the reported basis columns."""
    masks, _, demand = packed_input(columns, costs, target)
    chosen = certificate["basis_indices"]
    if len(set(chosen)) != len(chosen) or any(type(j) is not int or not 0 <= j < len(masks) for j in chosen):
        return False
    vectors = [masks[j] for j in chosen]
    if len(linear_basis(vectors)) != len(vectors):
        return False

    def reconstructed(labels):
        if len(set(labels)) != len(labels) or any(type(v) is not int or not 1 <= v <= len(vectors) for v in labels):
            return None
        result = 0
        for v in labels:
            result ^= vectors[v - 1]
        return result

    converted = certificate["column_coordinates"]
    if len(converted) != len(masks):
        return False
    if any(len(row) > 2 or reconstructed(row) != vector for row, vector in zip(converted, masks)):
        return False
    return reconstructed(certificate["target_coordinates"]) == demand


def recover_graph(columns, costs, target):
    """Return GRAPHIC with an exact linear certificate, NON_GRAPHIC, INFEASIBLE or UNKNOWN."""
    columns, target = [tuple(row) for row in columns], tuple(target)
    masks, costs, demand = packed_input(columns, costs, target)
    best = {}
    for j, value in enumerate(masks):
        if value and (value not in best or (costs[j], j) < (costs[best[value]], best[value])):
            best[value] = j
    values = sorted(best)
    rank = len(linear_basis(values))
    result = dict(status="UNKNOWN", rank=rank, unique_nonzero_columns=len(values),
                  triangle_seeds_tested=0, certificate=None, reason="")
    if coordinates(demand, linear_basis(values)) is None:
        return dict(result, status="INFEASIBLE", reason="the target lies outside the column span")
    if len(values) > rank * (rank + 1) // 2:
        return dict(result, status="NON_GRAPHIC", reason="the simplified column matroid exceeds the graphic density bound")

    def attempt(star):
        if len(star) != rank:
            return None
        pivots = linear_basis(star)
        if len(pivots) != rank:
            return None
        converted = [coordinates(value, pivots) for value in masks]
        if any(value is None or value.bit_count() > 2 for value in converted):
            return None
        target_code = coordinates(demand, pivots)
        if target_code is None:
            return None
        return dict(basis_indices=[best[value] for value in star],
                    column_coordinates=[positions(value) for value in converted],
                    target_coordinates=positions(target_code))

    certificate = attempt(values) if len(values) == rank else None
    if certificate is None:
        present = set(values)
        for first, second in combinations(values, 2):
            if first ^ second not in present:
                continue
            result["triangle_seeds_tested"] += 1
            excluded = {first, second, first ^ second}
            star = [first, second] + [value for value in values if value not in excluded
                                     and first ^ value in present and second ^ value in present]
            certificate = attempt(star)
            if certificate is not None:
                break
    if certificate is None:
        return dict(result, reason="no certified star basis was found")
    if not verify_certificate(columns, costs, target, certificate):
        raise AssertionError("recovered graph certificate does not reproduce the input")
    return dict(result, status="GRAPHIC", certificate=certificate,
                reason="every repair and target have verified graph coordinates")


def vertex_potentials(vertices, edge_prices):
    """Certify 2*c(u,v)=p(u)+p(v) with nonnegative integral doubled potentials."""
    if len(vertices) < 3 or len(edge_prices) != len(vertices) * (len(vertices) - 1) // 2:
        return None
    first, second, third = vertices[:3]
    at = lambda u, v: edge_prices[tuple(sorted((u, v)))][0]
    potentials = {first: at(first, second) + at(first, third) - at(second, third)}
    for v in vertices[1:]:
        potentials[v] = 2 * at(first, v) - potentials[first]
    if any(p < 0 for p in potentials.values()):
        return None
    if any(2 * price != potentials[u] + potentials[v] for (u, v), (price, _) in edge_prices.items()):
        return None
    return potentials


def solve_graphic(columns, costs, target, *, allow_external_matching=True):
    """Solve a certified graphic repair when a supported exact graph method applies."""
    columns, costs, target = [tuple(c) for c in columns], list(costs), tuple(target)
    found = recover_graph(columns, costs, target)
    result = dict(recognition=found, status="UNKNOWN", selected_repairs=None,
                  minimum_cost=None, method=None)
    if found["status"] == "INFEASIBLE":
        return dict(result, status="INFEASIBLE")
    if found["status"] != "GRAPHIC":
        return result
    certificate = found["certificate"]
    prices = {}
    for index, row in enumerate(certificate["column_coordinates"]):
        if not row:
            continue
        edge = tuple(row) if len(row) == 2 else (0, row[0])
        pair = costs[index], index
        if edge not in prices or pair < prices[edge]:
            prices[edge] = pair
    vertices = list(range(found["rank"] + 1))
    odd = list(certificate["target_coordinates"])
    if len(odd) % 2:
        odd.insert(0, 0)
    adjacency = {v: [] for v in vertices}
    for (u, v), (price, index) in prices.items():
        adjacency[u].append((v, price, index))
        adjacency[v].append((u, price, index))
    selected = []
    certificate_cost = 0
    optimality_certificate = None
    if not odd:
        method = "empty T-join"
        optimality_certificate = dict(kind="nonnegative costs", lower_bound=0)
    elif (potentials := vertex_potentials(vertices, prices)) is not None:
        for i in range(0, len(odd), 2):
            selected.append(prices[tuple(sorted((odd[i], odd[i + 1])))][1])
        certificate_cost = sum(potentials[v] for v in odd) // 2
        method = "nonnegative vertex-potential certificate"
        optimality_certificate = dict(kind="doubled vertex potentials", terminals=odd,
                                      potentials=[potentials[v] for v in vertices],
                                      lower_bound=certificate_cost)
    elif len(odd) == 2:
        source, goal = odd
        distance, previous = {source: 0}, {}
        queue = [(0, source)]
        while queue:
            cost, u = heappop(queue)
            if cost != distance[u]:
                continue
            for v, weight, index in adjacency[u]:
                proposed = cost + weight
                if proposed < distance.get(v, float("inf")):
                    distance[v] = proposed
                    previous[v] = u, index
                    heappush(queue, (proposed, v))
        at = goal
        while at != source:
            at, index = previous[at]
            selected.append(index)
        certificate_cost = distance[goal]
        method = "two-terminal shortest path"
        if any(abs(distance[u] - distance[v]) > price for (u, v), (price, _) in prices.items()):
            raise AssertionError("shortest-path labels fail an edge inequality")
        optimality_certificate = dict(kind="shortest-path distance labels", terminals=odd,
                                      distances=[distance[v] for v in vertices],
                                      lower_bound=certificate_cost)
    elif allow_external_matching:
        try:
            import networkx  # The existing exact T-join routine imports this for >=4 terminals.
        except ImportError:
            return dict(result, reason="general matching requires the optional networkx dependency")
        audit = Path(__file__).resolve().parent.parent / "3sat-transformation-audit"
        if str(audit) not in sys.path:
            sys.path.append(str(audit))
        from mixed_repair import minimum_t_join
        certificate_cost, mask = minimum_t_join(adjacency, odd)
        selected = [j for j in range(len(columns)) if mask >> j & 1]
        method = "existing minimum-weight T-join"
    else:
        return dict(result, reason="no enabled graph optimizer covers these weights and terminals")
    selected.sort()
    masks, _, demand = packed_input(columns, costs, target)
    actual = 0
    for j in selected:
        actual ^= masks[j]
    total_cost = sum(costs[j] for j in selected)
    if actual != demand or total_cost != certificate_cost:
        raise AssertionError("graph optimum fails the original repair or its cost certificate")
    return dict(result, status="OPTIMAL", selected_repairs=selected,
                minimum_cost=total_cost, method=method, optimality_certificate=optimality_certificate)
