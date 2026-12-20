"""One-sided digit lower certificates without any real arithmetic."""

import json

from common import W, admitted, gate, need, weight


def lower(n):
    v = n**3
    u = 1
    j = 0
    while u < v:
        j += 1
        u *= 3
    # r/32 <= log2(s(n)) follows from 2^r <= s(n)^32.
    r = (weight(n) ** 32).bit_length() - 1
    a, b = v**32 * 9**r, u**32 * 8**r
    k = j
    while b < a:
        k += 1
        b *= 3**32
    return j, k


def summary(pairs):
    total, better, exact = 0, 0, 0
    first = None
    for n, c in pairs:
        old, new = lower(n)
        need(old <= new <= c, n)
        total += 1
        better += old < new
        exact += old < new == c
        if first is None and old < new:
            first = [n, old, new, c]
    return [total, better, exact, first]


if __name__ == "__main__":
    gate("1m")
    c = (W / "1m/cost.bin").read_bytes()
    prices = admitted()
    print(
        json.dumps(
            dict(
                dense=summary(enumerate(c[2:], 2)),
                sparse=summary(sorted(prices.items())),
                beyond=summary(sorted((n, v) for n, v in prices.items() if n > 400_000_000)),
                mersenne=[[k, *lower(2**k - 1)] for k in range(2, 41)],
            ),
            indent=1,
        )
    )
