"""Exact layer certificates for packing side-two cubes in a 7-periodic torus."""

from collections import Counter
from functools import lru_cache
from itertools import product


def bit_indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def compatible_masks(side):
    cells = list(product(range(side), repeat=2))
    forbidden = {0, 1, side-1}
    return [
        sum(1 << j for j, (u, v) in enumerate(cells)
            if (x-u) % side not in forbidden or (y-v) % side not in forbidden)
        for x, y in cells
    ]


def subsets(available, size, compatible):
    """Enumerate subsets that are pairwise nonconfusable in two coordinates."""
    if size == 0:
        yield 0
        return
    while available.bit_count() >= size:
        first = available & -available
        available ^= first
        for tail in subsets(available & compatible[first.bit_length()-1],
                            size-1, compatible):
            yield first | tail


def square_packing(side):
    compatible = compatible_masks(side)
    full = (1 << (side*side))-1
    # The independent number of an odd cycle is floor(side/2).
    upper = side*(side//2)//2
    optimum = set(subsets(full, upper, compatible))
    assert optimum
    return upper, optimum


def square_orbit(mask, side):
    cells = [divmod(i, side) for i in bit_indices(mask)]
    for swap, sign_x, sign_y in product((False, True), (-1, 1), (-1, 1)):
        oriented = [(y, x) if swap else (x, y) for x, y in cells]
        for a, b in product(range(side), repeat=2):
            yield sum(1 << (((sign_x*x+a) % side)*side + (sign_y*y+b) % side)
                      for x, y in oriented)


def orbit_representatives(square_codes, side):
    remaining = set(square_codes)
    representatives = []
    while remaining:
        representative = min(remaining)
        orbit = set(square_orbit(representative, side))
        assert orbit <= remaining
        remaining.difference_update(orbit)
        representatives.append((representative, len(orbit)))
    return representatives


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in compositions(total-first, parts-1):
            yield (first, *tail)


def rotations(sequence):
    return [sequence[i:] + sequence[:i] for i in range(len(sequence))]


def layer_patterns(side, square_optimum, total):
    """Solve the adjacent-pair deficit equations before trying any geometry."""
    deficit = side*square_optimum - 2*total
    assert side % 2 == 1 and 0 <= deficit < side
    canonical = set()
    for deficits in compositions(deficit, side):
        pair_sizes = [square_optimum-d for d in deficits]
        sizes = tuple(sum((-1)**k * pair_sizes[(i+k) % side] for k in range(side))//2
                      for i in range(side))
        if any(s < 0 for s in sizes):
            continue
        assert sum(sizes) == total
        assert all(sizes[i]+sizes[(i+1) % side] == pair_sizes[i] for i in range(side))
        orientations = rotations(sizes) + rotations(sizes[::-1])
        # At least one zero deficit lets us start with a maximum square packing.
        eligible = [s for s in orientations if s[0]+s[1] == square_optimum]
        # Leave the loosest comparisons for the final closure where possible.
        representative = min(eligible, key=lambda s: (
            tuple(s[i]+s[(i+1) % side] for i in range(side-1, -1, -1)), s))
        canonical.add(representative)
    return sorted(canonical)


def tight_neighbors(side, square_codes, sizes):
    """Index the decompositions of maximum square codes into adjacent layers."""
    compatible = compatible_masks(side)
    neighbors = {}
    for square in sorted(square_codes):
        for size in sizes:
            for left in subsets(square, size, compatible):
                neighbors.setdefault(left, []).append(square ^ left)
    return neighbors


def check_layers(side, pattern, representatives, tight, square_optimum):
    compatible = compatible_masks(side)
    full = (1 << (side*side))-1
    visits = Counter()

    @lru_cache(maxsize=None)
    def permitted(mask):
        allowed = full
        for i in bit_indices(mask):
            allowed &= compatible[i]
        return allowed

    for square, _ in representatives:
        # Both initial layers partition one independent set in the square.
        for first in subsets(square, pattern[0], compatible):
            closing = permitted(first)
            failed = set()

            def extend(index, last):
                if index == side:
                    return ()
                key = (index, last)
                if key in failed:
                    return None
                visits[index] += 1
                if pattern[index-1]+pattern[index] == square_optimum:
                    candidates = tight.get(last, ())
                else:
                    available = permitted(last)
                    if index == side-1:
                        available &= closing
                    candidates = subsets(available, pattern[index], compatible)
                for layer in candidates:
                    if index == side-1 and layer & ~closing:
                        continue
                    tail = extend(index+1, layer)
                    if tail is not None:
                        return (layer, *tail)
                failed.add(key)
                return None

            second = square ^ first
            tail = extend(2, second)
            if tail is not None:
                return (first, second, *tail), dict(sorted(visits.items()))
    return None, dict(sorted(visits.items()))


def boundary_profiles(side, square_codes, layer_size):
    """Compare exact allowed masks with a summary that keeps only their sizes."""
    compatible = compatible_masks(side)
    full = (1 << (side*side))-1
    can_attach = {layer for code in square_codes
                  for layer in subsets(code, layer_size, compatible)}
    mask_classes = set()
    number_classes = {}
    witness = None
    layers_count = 0
    for layer in subsets(full, layer_size, compatible):
        layers_count += 1
        mask = full
        for i in bit_indices(layer):
            mask &= compatible[i]
        mask_classes.add(mask)
        number = mask.bit_count()
        can_glue = layer in can_attach
        options = number_classes.setdefault(number, {})
        options.setdefault(can_glue, (layer, mask))
        if witness is None and len(options) == 2:
            failed_layer, failed_mask = options[False]
            passed_layer, passed_mask = options[True]
            assert next(subsets(failed_mask, layer_size, compatible), None) is None
            partner = next(subsets(passed_mask, layer_size, compatible))
            witness = {
                "allowed_cell_count": number,
                "failed": [divmod(i, side) for i in bit_indices(failed_layer)],
                "passed": [divmod(i, side) for i in bit_indices(passed_layer)],
                "partner": [divmod(i, side) for i in bit_indices(partner)],
            }
    assert witness is not None
    return {
        "layers": layers_count,
        "exact_allowed_cell_sets": len(mask_classes),
        "counts_with_both_outcomes": sorted(number for number, outcomes in number_classes.items()
                                              if len(outcomes) == 2),
        "layers_with_size_five_neighbor": len(can_attach),
        "same_size_opposite_outcome": witness,
    }


def points(side, layers):
    return [(layer, *divmod(cell, side)) for layer, mask in enumerate(layers)
            for cell in bit_indices(mask)]


def verify_cube_packing(side, anchors):
    occupied = set()
    for anchor in anchors:
        tile = {tuple((a+d) % side for a, d in zip(anchor, shift))
                for shift in product((0, 1), repeat=3)}
        assert len(tile) == 8 and occupied.isdisjoint(tile)
        occupied.update(tile)
    return len(occupied)
