"""D2. Exhaust BARRIER's low-bit argument on short mixed words.

Read no inputs. Enumerate from the low end, fixing the radices and ternary
digits first. Independently reconstruct the integer from each possible set
of binary digits. Test every truncation, including the empty one.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import resource
import time


def check(ok, why):
    if not ok:
        raise ValueError(why)


def valuation(n):
    return (n & -n).bit_length()-1


def constants():
    check(5001**5001 < 4*5000**5001 and 15000*4 < 2**16, "choices")
    check(2*17**13 < 18**13 and 2*4*3**8 < 4**8 and 4**2 < 2*3**2, "tails")
    check(17-F(4998, 208) < -7 and 19-F(4998, 8) < -7, "rates")
    total = 0
    for j in range(1, 257):
        v = valuation(3**j-1)
        total += v
        check(v == (1 if j % 2 else 2+valuation(j)) and total <= 3*j, "valuation")
        # Scan the actual quotient bits, not the recurrence on remainders.
        zeros = 0
        for a in range(1, 2049):
            zeros = 0 if ((1 << a)//(3**j)) % 2 else zeros+1
            check(zeros <= 2*j, ("zero run", j, a))
        check(sum(comb(i+j-1, j-1) for i in range(41)) == comb(40+j, j), "count")


def inspect(radix, trits):
    a, b = radix.count(2), radix.count(3)
    js, place = [], []
    for pos, p in enumerate(radix):
        if p == 2:
            js.append(radix[:pos].count(3))
            place.append(pos)
    check(all(1 <= j <= b for j in js) and js == sorted(js), "order")
    values = []
    for z in range(2**a):
        digits = iter(trits)
        ds = [next(digits) if p == 3 else (z >> radix[:i].count(2)) & 1
              for i, p in enumerate(radix)]
        n = 69
        for p, d in reversed(list(zip(radix, ds))):
            n = p*n+d
        for i, j in enumerate(js):
            check((n//(3**j << i)) % 2 == ds[place[i]], "extraction")
        values.append(n)
    tested = 0
    for length in range(a+1):
        m = 1 << length
        offset = sum((3**nu*y) << sum(j <= nu for j in js[:length])
                     for nu, y in enumerate(trits))
        possible = {}
        for z, n in enumerate(values):
            low_z = z % m
            w = n % m
            prediction = offset+sum(3**j*(low_z & (1 << i)) for i, j in enumerate(js[:length]))
            check(prediction % m == w, "truncation")
            check(possible.setdefault(w, low_z) == low_z, "triangular")
            tested += 1
        check(len(possible) == m, "onto")
        # Even knowing only the signed *sum* of flips modulo m is sufficient.
        fibers = Counter((w-z) % m for w, z in possible.items())
        exponent = sum(min(cnt, valuation(3**j-1)) for j, cnt in Counter(js[:length]).items())
        check(max(fibers.values()) <= 2**exponent <= 2**(3*b), "fiber")
        decisions, expectation = {}, 0
        for w, z in possible.items():
            term = 1
            for i in range(length):
                u, v = (w >> i) & 1, (z >> i) & 1
                key = (i, w % (1 << i))
                check(decisions.setdefault(key, u ^ v) == (u ^ v), "predictable")
                # 612 times Pr(x_i=u) (3/4)^(v-u) (18/17)^[u!=v]
                term *= ((408, 324), (288, 204))[u][v]
            expectation += term
        check(expectation == 612**length, "moment")
    return len(values), tested


def main():
    constants()
    groups = words = tests = 0
    for n in range(1, 7):
        for tail in product((2, 3), repeat=n-1):
            radix = (3,)+tail
            for trits in product(range(3), repeat=radix.count(3)):
                count, checks = inspect(radix, trits)
                groups += 1
                words += count
                tests += checks
    check(words == sum(3*5**i for i in range(6)), "coverage")
    print("groups", groups, "mixed words", words, "truncations", tests)


if __name__ == "__main__":
    start, cpu = time.monotonic(), time.process_time()
    main()
    print("wall_s %.4f cpu_s %.4f maxrss_Linux_KiB %d" %
          (time.monotonic()-start, time.process_time()-cpu,
           resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
