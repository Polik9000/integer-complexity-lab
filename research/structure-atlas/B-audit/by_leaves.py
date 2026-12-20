"""Second B1 calculation. Enumerate ordered trees by leaf budget and value."""
from collections import Counter, defaultdict
from math import comb


def first_occurrences(max_cost: int) -> dict:
    if type(max_cost) is not int or max_cost < 1:
        raise ValueError("positive budget required")
    layers = [Counter(), Counter({1: 1})]
    first = {1: (1, set(), 1)}
    for k in range(2, max_cost + 1):
        layer = Counter()
        splits = defaultdict(set)
        for i in range(1, k):
            for x, u in layers[i].items():
                for y, v in layers[k - i].items():
                    for op, z in (("+", x + y), ("*", x * y)):
                        layer[z] += u * v
                        if z not in first:  # no later layer can change a first root
                            splits[z].add((op, min(x, y), max(x, y)))
        # Every full ordered binary shape has k-1 independently labelled nodes.
        if sum(layer.values()) != (2 ** (k - 1)) * (comb(2*k - 2, k - 1) // k):
            raise ArithmeticError(f"incomplete syntax layer {k}")
        layers.append(layer)
        for z, roots in splits.items():
            first[z] = k, roots, layer[z]
    return first
