"""Verify a complete B1 JSONL stream by induction using price <= claimed cost."""
import argparse
import json
from math import isqrt


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate key")
    return result


def same(a, b):
    # JSON's true, 1 and 1.0 must stay distinct even though Python equates them.
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True)


def check(lines, limit):
    if type(limit) is not int or limit <= 0:
        raise ValueError("pin a positive endpoint")
    costs = [0]
    trees = [0]
    formulas = [""]
    total = 0
    for n, line in enumerate(lines, start=1):
        if n > limit:
            raise ValueError("extra row")
        row = json.loads(line, object_pairs_hook=unique)
        if not isinstance(row, dict):
            raise ValueError(f"non-object at {n}")
        k = row.get("cost")
        if type(k) is not int or not 1 <= k <= n:
            raise ValueError(f"invalid cost at {n}")
        # A previous cost is trusted only after its whole row has passed.
        if (n == 1 and k != 1) or (n > 1 and k > costs[-1] + 1):
            raise ValueError(f"unit bound at {n}")
        roots = []
        ceiling = 3**k
        for a in range(1, n//2 + 1):
            b = n - a
            if (a*b)**3 > ceiling:
                break
            if costs[a] + costs[b] <= k:
                roots.append(["+", a, b])
        plus = len(roots)
        for a in range(2, isqrt(n) + 1):
            if n % a == 0 and costs[a] + costs[n//a] <= k:
                roots.append(["*", a, n//a])
        if n > 1 and (not roots or any(costs[a]+costs[b] < k for _, a, b in roots)):
            raise ValueError(f"unattained or beaten price at {n}")
        if n > 1:
            op, a, b = roots[0]
            text = "(" + formulas[a] + op + formulas[b] + ")"
            # Count ordered orientations explicitly, coalescing x=y.
            count = sum(trees[x]*trees[y] for _, a, b in roots
                        for x, y in {(a, b), (b, a)})
        else:
            text, count = "1", 1
        mul = len(roots) - plus
        one = n > 1 and costs[-1] == k-1
        kinds = {(False, False): "leaf", (True, False): "add",
                 (False, True): "mul", (True, True): "both"}
        expected = dict(n=n, cost=k, roots=roots, n_add=plus, n_mul=mul, n_roots=len(roots),
                        expression=text, ordered_trees=count, can_add=bool(plus),
                        can_multiply=bool(mul), can_add_one=one,
                        must_add_one=one and len(roots) == 1,
                        category=kinds[bool(plus), bool(mul)])
        if not same(row, expected):
            raise ValueError(f"row mismatch at {n}")
        costs.append(k)
        trees.append(count)
        formulas.append(text)
        total += len(roots)
    if len(costs) != limit + 1:
        raise ValueError("short interval")
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    parser.add_argument("file", type=argparse.FileType("r", encoding="ascii"))
    args = parser.parse_args()
    with args.file:
        print(f"{args.limit} rows, {check(args.file, args.limit)} tight roots")
