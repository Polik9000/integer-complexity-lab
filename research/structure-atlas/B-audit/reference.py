"""Atlas B1. Unpruned reference, Python 3.10+, standard library only."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from math import isqrt
from typing import Iterable, Mapping, NamedTuple, TextIO


class Root(NamedTuple):
    op: str
    a: int
    b: int


@dataclass(frozen=True)
class Row:
    cost: int
    roots: tuple[Root, ...]
    trees: int  # ordered, fully parenthesized optimal binary trees


Table = dict[int, Row]


def positive(n: int) -> None:
    if type(n) is not int or n <= 0:
        raise ValueError(f"expected a positive integer, got {n!r}")


def solve(limit: int) -> Table:
    """Visit each unordered split once. Never cut off a sum or prune a tie."""
    positive(limit)
    rows = {1: Row(1, (), 1)}
    cost = [0, 1]  # 0 is padding, never an operand
    for n in range(2, limit + 1):
        best = n + 1
        roots: list[Root] = []
        for a in range(1, n // 2 + 1):
            b = n - a
            k = cost[a] + cost[b]
            if k < best:
                best = k
                roots.clear()
            if k == best:
                roots.append(Root("+", a, b))
        for a in range(2, isqrt(n) + 1):
            b, rem = divmod(n, a)
            if rem:
                continue
            k = cost[a] + cost[b]
            if k < best:
                best = k
                roots.clear()
            if k == best:
                roots.append(Root("*", a, b))
        trees = sum((2 if a != b else 1) * rows[a].trees * rows[b].trees
                    for _, a, b in roots)
        cost.append(best)
        rows[n] = Row(best, tuple(roots), trees)
    return rows


def check_shape(n: int, root: Root) -> None:
    if not isinstance(root, Root):
        raise ValueError("malformed root")
    positive(n)
    op, a, b = root
    positive(a)
    positive(b)
    if a > b or op not in ("+", "*") or (op == "*" and a == 1):
        raise ValueError("invalid root shape")
    if (a + b if op == "+" else a * b) != n:
        raise ValueError("incorrect root value")


def tight(n: int, root: Root, exact: Mapping[int, int]) -> bool | None:
    """Check one triple given trusted exact costs. None means insufficient data."""
    check_shape(n, root)
    _, a, b = root
    for x in (a, b, n):
        if x in exact:
            positive(exact[x])
    if not {n, a, b} <= exact.keys():
        return None
    return exact[n] == exact[a] + exact[b]


def facts(n: int, roots: tuple[Root, ...], *, exhaustive: bool) -> dict:
    """Input must consist of distinct, verified tight roots. No closed-world default."""
    positive(n)
    if n == 1:
        if roots:
            raise ValueError("a leaf has no root split")
        exhaustive = True
    if n > 1 and exhaustive and not roots:
        raise ValueError("empty complete nonleaf")
    plus = sum(r.op == "+" for r in roots)
    times = len(roots) - plus
    one = sum(r.op == "+" and r.a == 1 for r in roots)

    def exists(count: int) -> bool | None:
        return True if count else False if exhaustive else None

    kind = None
    if plus and times:
        kind = "both"
    elif exhaustive:
        kind = "leaf" if n == 1 else "add" if plus else "mul"
    # If nonempty, every tight root is +1 precisely when no exception exists.
    forced = False if n == 1 or len(roots) > one else True if exhaustive else None
    return dict(category=kind, can_add=exists(plus), can_multiply=exists(times),
                can_add_one=exists(one), must_add_one=forced,
                n_add=plus if exhaustive else None, n_mul=times if exhaustive else None,
                n_roots=len(roots) if exhaustive else None)


def check_observation(table: Table, n: int, cost: int, observed: Iterable[Root],
                      *, complete: bool) -> dict:
    """Audit a claimed subset or equality against the independently solved prefix."""
    positive(n)
    positive(cost)
    if type(complete) is not bool:
        raise ValueError("coverage must be explicit")
    if n not in table or table[n].cost != cost:
        raise ValueError("out of range or wrong cost")
    roots = tuple(observed)
    for r in roots:
        check_shape(n, r)
    seen, expected = set(roots), set(table[n].roots)
    if len(seen) != len(roots) or not seen <= expected or (complete and seen != expected):
        raise ValueError("duplicate, nontight or missing required root")
    return facts(n, roots, exhaustive=complete)


def expression(table: Table, n: int, root: Root | None = None) -> str:
    """Force an optional root and take the first tight root in every descendant."""
    if n == 1 and root is None:
        return "1"
    if root is None:
        root = table[n].roots[0]
    if root not in table[n].roots:
        raise ValueError("root not in reference")
    op, a, b = root
    return f"({expression(table, a)}{op}{expression(table, b)})"


def evaluate(s: str) -> tuple[int, int]:
    """Strict stack evaluator for 1 | (E+E) | (E*E). No eval, sharing or numerals."""
    stack = []
    for token in s:
        if token == "1":
            stack.append((1, 1))
        elif token in "(+*":
            stack.append(token)
        elif token == ")" and len(stack) >= 4:
            left, a, op, b = stack[-4:]
            if left != "(" or type(a) is not tuple or type(b) is not tuple or op not in ("+", "*"):
                raise ValueError("malformed binary node")
            value = a[0] + b[0] if op == "+" else a[0] * b[0]
            stack[-4:] = [(value, a[1] + b[1])]
        else:
            raise ValueError("unexpected input")
    if len(stack) != 1 or type(stack[0]) is not tuple:
        raise ValueError("incomplete or concatenated expression")
    return stack[0]


def write_rows(table: Table, out: TextIO) -> None:
    for n, row in table.items():
        data = dict(n=n, cost=row.cost, roots=row.roots, ordered_trees=row.trees,
                    expression=expression(table, n), **facts(n, row.roots, exhaustive=True))
        out.write(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    import sys

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    write_rows(solve(parser.parse_args().limit), sys.stdout)
