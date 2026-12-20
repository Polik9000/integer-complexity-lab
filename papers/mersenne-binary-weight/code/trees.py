#!/usr/bin/env python3
"""Explicit trees behind Lemmas 2.1-2.3 of the manuscript, checked by evaluation.

Python >= 3.10, standard library only. Every tree is built from leaves 1 with
binary + and *, evaluated exactly, and its leaves are counted. Nothing is parsed
or eval'ed. A passing run shows that the cost accounting in Section 2 is right on
the tested range; the lemmas themselves are proved in the text for all q.

All checks are explicit (no `assert`), so they also run under `python3 -O`.

Usage: python3 -I trees.py
"""

from __future__ import annotations

import itertools
import sys
from math import prod

A_COST = {2: 1, 3: 2, 5: 3, 7: 4}


class CheckFailed(Exception):
    pass


def need(ok: bool, what: str) -> None:
    """Explicit check; unlike `assert` it is not removed by `python3 -O`."""
    if not ok:
        raise CheckFailed(what)


# A tree is either the int 1 (a leaf) or a tuple (op, left, right).
def add(x, y):
    return ("+", x, y)


def mul(x, y):
    return ("*", x, y)


def value(t) -> int:
    stack, out = [(t, False)], []
    while stack:
        node, done = stack.pop()
        if node == 1:
            out.append(1)
        elif done:
            b, a = out.pop(), out.pop()
            out.append(a + b if node[0] == "+" else a * b)
        else:
            stack.append((node, True))
            stack.append((node[2], False))
            stack.append((node[1], False))
    return out[0]


def leaves(t) -> int:
    n, stack = 0, [t]
    while stack:
        node = stack.pop()
        if node == 1:
            n += 1
        else:
            stack.extend(node[1:])
    return n


ONE = 1
TWO = add(ONE, ONE)


def power_of_two(e: int):
    """2^e as a product of e copies of (1+1); 2e leaves; e >= 1."""
    t = TWO
    for _ in range(e - 1):
        t = mul(t, TWO)
    return t


def repunit(p: int, q: int):
    """R_p(2^q) = 1 + x + ... + x^(p-1), x = 2^q, with 2q(p-1) + a_p leaves."""
    x = lambda j=1: power_of_two(j * q)
    if p == 2:
        return add(ONE, x())
    if p == 3:
        return add(ONE, mul(x(), add(ONE, x())))
    if p == 5:
        return add(ONE, mul(mul(x(), add(ONE, x())), add(ONE, x(2))))
    if p == 7:
        inner = add(ONE, mul(x(), add(ONE, x())))          # R_3(x)
        return add(ONE, mul(mul(x(), inner), add(ONE, x(3))))
    raise ValueError(p)


def step(tree_q, p: int, r: int, q: int):
    """Lemma 2.1: from a tree for M_q to a tree for M_{pq+r}."""
    t = mul(tree_q, repunit(p, q))
    for _ in range(r):
        t = add(mul(TWO, t), ONE)
    return t


def binary_tree(k: int):
    """Balodis construction for k >= 2 (Lemma 2.2)."""
    bits = bin(k)[2:]
    t = add(add(ONE, ONE), ONE) if bits[1] == "0" else add(mul(TWO, add(TWO, ONE)), ONE)
    q = int(bits[:2], 2)
    for b in bits[2:]:
        t = step(t, 2, int(b), q)
        q = 2 * q + int(b)
    need(q == k, "binary_tree index")
    return t


def chain_tree(q: int):
    """M_q from M_1 = 1 by q-1 successor steps: 3q-2 leaves, so A(q) <= q-2."""
    t = ONE
    for _ in range(q - 1):
        t = add(mul(TWO, t), ONE)
    return t


def block(tree_q, q: int, D_factors: tuple[int, ...], u: int):
    """Lemma 2.3: divide Dq+u by the factors in the given order (first factor
    first); rebuild bottom-up. Returns (tree, sum of step costs)."""
    D = prod(D_factors)
    remainders, F = [], 1
    for f in D_factors:
        remainders.append((u // F) % f)
        F *= f
    t, cost, idx = tree_q, 0, q
    for f, r in reversed(list(zip(D_factors, remainders))):
        t = step(t, f, r, idx)
        idx = f * idx + r
        cost += A_COST[f] + r
    need(idx == D * q + u, "block index")
    return t, cost


def division_run(k: int, factors: tuple[int, ...]) -> tuple[list[int], int]:
    """Divide k by the factors in the given order, as in the proof of Lemma 2.3:
    k = f1*k1 + r1, k1 = f2*k2 + r2, ... Returns (remainders, final quotient)."""
    rs = []
    for f in factors:
        rs.append(k % f)
        k //= f
    return rs, k


def main() -> int:
    checks = 0
    for p in A_COST:
        for q in range(1, 25):
            t = repunit(p, q)
            need(value(t) == sum(2 ** (j * q) for j in range(p)), f"R_{p} value, q={q}")
            need(leaves(t) == 2 * q * (p - 1) + A_COST[p], f"R_{p} leaves, q={q}")
            for r in range(p):
                base = chain_tree(q)
                u = step(base, p, r, q)
                k = p * q + r
                need(value(u) == 2**k - 1, f"step value p={p} q={q} r={r}")
                need(leaves(u) - 2 * k == (leaves(base) - 2 * q) + A_COST[p] + r,
                     f"step cost p={p} q={q} r={r}")
                checks += 1
    for k in range(2, 600):
        t = binary_tree(k)
        n, h = k.bit_length(), bin(k).count("1")
        need(value(t) == 2**k - 1 and leaves(t) == 2 * k + n + h - 4, f"Balodis k={k}")
        checks += 1
    for q in range(1, 40):
        need(leaves(chain_tree(q)) == 3 * q - 2 and value(chain_tree(q)) == 2**q - 1,
             f"chain q={q}")
    for factors in [(2, 3), (3, 2), (2, 2, 3, 5), (7, 5, 3, 2), (2, 3, 2, 7)]:
        D = prod(factors)
        for q in range(1, 6):
            base = chain_tree(q)
            for u in range(D):
                t, cost = block(base, q, factors, u)
                k = D * q + u
                need(value(t) == 2**k - 1, f"block value {factors} q={q} u={u}")
                need(leaves(t) - 2 * k == (leaves(base) - 2 * q) + cost,
                     f"block cost {factors} q={q} u={u}")
                checks += 1
    # Transfer of remainders (Lemma 2.3): for every ordering of the factors of D,
    # the division run on Dq+u has the same remainders as the run on u, and ends
    # at the quotient q; hence the block cost, and the minimum w_D(u) over
    # orderings, depend on u only. Checked directly, for all orderings and u.
    transfer = 0
    for factors in [(2, 2, 3), (2, 3, 5), (2, 2, 3, 7), (2, 3, 3, 5, 7)]:
        D = prod(factors)
        orders = sorted(set(itertools.permutations(factors)))
        for u in range(D):
            w = None
            for order in orders:
                rs_u, q_u = division_run(u, order)
                need(q_u == 0, f"run on u={u} must end at 0 ({order})")
                cost_u = sum(A_COST[f] + r for f, r in zip(order, rs_u))
                for q in (1, 2, 3, 17, 10**6 + 3):
                    rs, quot = division_run(D * q + u, order)
                    need(rs == rs_u and quot == q,
                         f"transfer fails: D={D} order={order} q={q} u={u}")
                    transfer += 1
                if q_u == 0 and len(order) <= 4:
                    _, cost = block(chain_tree(2), 2, order, u)
                    need(cost == cost_u, f"block cost != run cost ({order}, u={u})")
                w = cost_u if w is None else min(w, cost_u)
            need(w is not None and w >= 0, "w_D")
    checks += transfer
    print(f"PASS: {checks} checks ({transfer} remainder-transfer comparisons)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except CheckFailed as exc:
        sys.exit(f"FAIL: {exc}")
