"""Exact integer thresholds. Bin k is [k/20, (k+1)/20)."""
import sys

Q = 20


def endpoints(top):
    # floor(3^(j/(3Q))) by doubling and binary search, including exact powers.
    last, power = 0, 1
    while last < top:
        lo, hi = max(last, 1), max(last, 1) * 2 + 1
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if mid ** (3 * Q) <= power:
                lo = mid
            else:
                hi = mid
        yield lo
        last = lo
        power *= 3


if __name__ == "__main__":
    print(*endpoints(int(sys.argv[1])), sep="\n")
