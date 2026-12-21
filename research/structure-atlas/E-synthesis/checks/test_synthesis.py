"""Finite regressions for the proof, with no inference about asymptotic onsets."""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import csv
import json
import unittest

from verify_closure import rebuild, holes

EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"


def weight(x):
    result = 0
    while x:
        x, digit = divmod(x, 3)
        result += digit
    return result


def events(seq):
    prev, pairs = 0, []
    for j, drop in enumerate(seq, 1):
        if drop:
            pairs.append((j-prev, drop))
            prev = j
    return pairs


def simulate(old, h, cap, surcharge):
    # Translate stable price to zero. Reconstruct the ordinary prices first.
    prices = [sum(old)]
    for d in old:
        prices.append(prices[-1] + 3 - d)
    values = [cap]*h + [min(cap, surcharge+min(prices[:u+1])) for u in range(len(prices))]
    return [x-y for x, y in zip(values, values[1:])]


def digits(x):
    out = Counter()
    j = 0
    while x:
        x, digit = divmod(x, 3)
        if digit:
            out[j] = digit
        j += 1
    return out


def add(a, b):
    # Sparse actual trits, no formula for their weight. Positions can be very far apart.
    value = a.copy()
    carries = 0
    for j, amount in b.items():
        while amount:
            amount, digit = divmod(value[j]+amount, 3)
            if digit:
                value[j] = digit
            else:
                value.pop(j, None)
            carries += amount
            j += 1
    return value, carries


def shift(a, places):
    if min(a)+places < 0:
        raise ValueError("nonintegral")
    return Counter({j+places: d for j, d in a.items()})


def low(a, q):
    return sum(d * 3**j for j, d in a.items() if j < q)


def ones(h):
    return (3**h-1)//2


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = [0, 1]
        cls.roots = {}
        for n, price, a, m, _, _ in rebuild(32769):
            cls.c.append(price)
            if n <= 4096:
                cls.roots[n] = (a, m)

    def test_complements(self):
        for n in (3, 4, 6, 8):
            self.assertFalse(holes(n, self.roots[n][1]))
        self.assertEqual(self.roots[4][1], [2])
        self.assertEqual(self.roots[230], ([], [2, 5]))
        self.assertEqual(self.roots[3772], ([], [46]))
        self.assertEqual(self.c[3772], 25)
        self.assertEqual([(x, self.c[x]+self.c[3772//x]) for x in range(2, 62) if 3772%x == 0],
                         [(2, 26), (4, 26), (23, 26), (41, 26), (46, 25)])
        self.assertTrue(holes(3772, [46]))
        self.assertTrue(holes(230, [2, 5]))
        self.assertFalse(holes(16, [4]))
        with (EVIDENCE / "single.csv").open() as f:
            rows = [list(map(int, row)) for row in list(csv.reader(f))[1:]]
        self.assertEqual(rows[0], [3772, 25, 46, 82, 2, 1886, 1])
        self.assertEqual(len({n for n, *_ in rows}), 1113)
        self.assertEqual(sum(r[0] <= 200000 for r in rows), 183)
        for n, cost, x, y, g, l, solid in rows:
            self.assertEqual((x*y, gcd(x, y), n//g), (n, g, l))
            self.assertTrue(1 < g < x <= y < l < n)
            self.assertIn(solid, (0, 1))
            self.assertLessEqual(cost, 46)
        for part in json.loads((EVIDENCE / "closure.json").read_text()).values():
            for i in (0, 1):
                self.assertEqual(sum(part["gcdHole"+suffix][i] for suffix in ("Zero", "Single", "")),
                                 part["gcdHoleAll"][i])

    def test_small_stability_inputs(self):
        # Finite part of D1 section 12. The proof of the reduction is separate.
        values = set(range(2, 107)) | {115, 230}
        pairs = 0
        for n in values:
            self.assertTrue(all(x in values for x in range(2, n) if n%x == 0))
            self.assertLess(3**(8*self.c[n]), 3**23*n**24)
            y = n
            while 3*y <= 512:
                self.assertEqual(self.c[3*y], self.c[y]+3)
                y *= 3
                pairs += 1
        self.assertEqual(pairs, 184)
        for x, prices in ((107, [16, 18]), (3641, [26, 29, 31]), (683, [22, 23, 26])):
            self.assertEqual([self.c[x*3**j] for j in range(len(prices))], prices)
        for n in (321, 32769, 2049, 230):
            self.assertLess(3**self.c[n] * 107**3, 3**16*n**3)
        self.assertEqual([self.c[i] for i in (512, 513)], [18, 18])
        self.assertEqual([self.c[i] for i in (53, 73, 79)], [13, 13, 14])
        self.assertEqual(self.roots[6][0], [])
        # Exact, positive-integer comparisons in the small-defect reduction.
        self.assertGreater(9**10, 3 * 8**10)  # e > 1/10
        self.assertLess(2**10 * 3**3, 3**10)
        self.assertLess(2**8 * 3**5, 5**8)
        self.assertLess(513**120, 3 * 509**120)
        self.assertLess(32**30, 3 * 31**30)
        self.assertLess(32**3, 3 * 30**3)
        for x, y, cost, times in ((5, 4, 1, 3), (8, 7, 1, 5), (5, 3, 2, 5), (2, 1, 3, 5)):
            self.assertGreater(3**cost * y**3 * 8**times, x**3 * 9**times)
        # Numerical slack for B. 2.501 * (35/22) < 3.98 and 3 log_2 3 < 5.
        self.assertLess(3**22, 2**35)
        self.assertLess(2501 * 35, 3980 * 22)
        self.assertLess(3**3, 2**5)
        # Includes 1, positive powers of 3, and all exact ties in this range.
        for n, cost in enumerate(self.c[1:], 1):
            s = weight(n)
            self.assertEqual(s == cost, n in (1, 2))
            r = (s**32).bit_length() - 1
            self.assertGreaterEqual(3**(32*cost) * 8**r, n**96 * 9**r)

    def test_quotients_and_early_ties(self):
        self.assertEqual(self.roots[20][1], [2, 4])
        self.assertIn(4, self.roots[84][1])
        self.assertEqual(divmod(9*44, 79), (5, 1))
        self.assertEqual(weight(44), 6)
        self.assertEqual([79*3**u % 73 for u in range(7)], [6, 18, 54, 16, 48, 71, 67])
        self.assertEqual(weight(79*3**6//73), 6)
        self.assertEqual([687*3**u % 683 for u in range(11)],
                         [4, 12, 36, 108, 324, 289, 184, 552, 290, 187, 561])
        self.assertEqual(weight(687*3**11//683), 8)
        self.assertEqual(weight(229), 7)
        for h in range(1, 10):
            for size in range(1, 13):
                ell = h+size+1
                a = 3**ell+3**h*ones(size+1)-1
                b, r = divmod(a+1, 3**h)
                self.assertEqual((r, b%3, weight(b)), (0, 1, size+2))
                self.assertLess(3**(h-1)*b, a)

    def test_forward_records(self):
        for seq in product(range(4), repeat=7):
            plan = events(seq)
            old = [0]*10
            for index in reversed(range(len(plan))):
                h, size = plan[index]
                g = size + 3*index*h
                old = simulate(old, h, sum(old)+g+5, 5)
                self.assertEqual(events(old), [(q, f+3*index*q) for q, f in plan[index:]])
            self.assertEqual(old[:7], list(seq))
            self.assertFalse(any(old[7:]))
        self.assertEqual(simulate([3, 0], 1, 9, 5), [1, 0, 0])
        self.assertEqual(simulate([4, 0], 1, 10, 5), [1, 1, 0])

    def test_simplified_digits(self):
        stats = Counter()
        targets = [events(seq) for seq in product(range(3), repeat=4) if any(seq)]
        targets += [[(2, 1), (3, 4)], [(13, 17), (1, 8), (2, 3)], [(1, 1)]*6]
        for target in targets:
            R = len(target)
            H = sum(q for q, _ in target)
            initial = 1+H+3*R
            for residue in range(3):
                m = 6*(initial+H+sum(f+3*R*q for q, f in target)+2)+residue
                M = (2**R+2)*m
                Q = initial
                W = m+Q+2
                ell = M+m+1+4*(2**R*(W+2))**2
                a = digits(ones(Q)+1) + Counter({M+j: 1 for j in range(m)}) + Counter({ell: 1})
                old = [0]*9
                last = Q+H
                for idx in reversed(range(R)):
                    h, size = target[idx]
                    g = size + 3*idx*h
                    self.assertEqual(a.total(), W)
                    self.assertEqual(low(a, Q), ones(Q)+1)
                    self.assertEqual(sum(old), sum(f+3*(idx+1)*q for q, f in target[idx+1:]))
                    Q -= h+3
                    opts = []
                    for eps in range(3):
                        r = ones(h)+(3**eps-1)*3**(h+Q)
                        tmp, count = add(a, digits(r))
                        self.assertEqual((count, min(tmp)), (h+eps, h))
                        budget = tmp.total() - weight(r) - sum(old) - g
                        if budget % 3 == 0:
                            opts.append((eps, r, budget//3))
                    self.assertEqual(len(opts), 1)
                    eps, r, z = opts[0]
                    self.assertEqual(3*z, W-sum(old)-g-2*h-2*eps)
                    self.assertTrue(last < z < M-H)
                    self.assertNotIn(z, a)
                    last = z
                    t = Counter({z: 1}) + digits(r)
                    total, carries = add(a, t)
                    self.assertEqual(carries, h+eps)
                    b = shift(total, -h)
                    S = W+1-h
                    self.assertEqual((b.total(), low(b, Q)), (S, ones(Q)+1))
                    self.assertGreaterEqual(max(a), z+1+(S+2)//3+W*S//2)
                    # Only the algebraic price predicted for t is used in this test.
                    old = simulate(old, h, S, 1+3*z+weight(r))
                    self.assertEqual(events(old), [(q, f+3*idx*q) for q, f in target[idx:]])
                    stats[eps] += 1
                    stats["common2"] += int(a.total()%2 == t.total()%2 == 0)
                    k = max(M+H, max(b))+1
                    a = shift(a, k) + b
                    W += S
                    self.assertEqual((a.total(), low(a, Q)), (W, ones(Q)+1))
        self.assertTrue(all(stats[i] > 0 for i in (0, 1, 2, "common2")))
        print("Digit stages", dict(stats))


if __name__ == "__main__":
    unittest.main()
