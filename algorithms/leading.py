"""Largest distinct values at each budget and an untrusted certificate producer.

A discarded child has K strictly larger replacements, hence cannot contribute
to a top-K result. See EXP-0009. The checker uses a different, binary recurrence.
"""
from bisect import bisect_right

from .exact_single import factorize


def leading_rows(budget, width):
    """Row b (descending) is the top 'width' values using at most b ones.

    Flatten each product to expose one factor that is a sum or one.
    Padding by multiplication by one handles the smaller budgets.
    """
    if budget < 1 or width < 1:
        raise ValueError("positive budget and width required")
    rows = [[], [1]]
    atoms = [[], [1]]
    for b in range(2, budget + 1):
        # A pair of rows with one full side certifies at least width
        # distinct products >= its maximum times the other side's minimum.
        floor = max((rows[i][0] * rows[b-i][-1] for i in range(1, b)
                     if len(rows[b-i]) == width), default=1)
        sums = set()
        for i in range(1, b // 2 + 1):
            right = rows[b-i]
            for a in rows[i]:
                if a + right[0] < floor:
                    break
                for c in right:
                    if a + c < floor:
                        break
                    sums.add(a + c)
        candidates = sums.copy()
        for i in range(1, b):
            right = rows[b-i]
            for a in atoms[i]:
                if a * right[0] < floor:
                    break
                for c in right:
                    if a * c < floor:
                        break
                    candidates.add(a * c)
        row = sorted(candidates, reverse=True)[:width]
        rows.append(row)
        atoms.append([x for x in row if x in sums])
    return rows


class RankBound:
    def __init__(self, budget, width):
        self.first = {}
        self.cut = []
        for b, row in enumerate(leading_rows(budget, width)):
            self.cut.append(row[-1] if len(row) == width else 0)
            for x in row:
                self.first.setdefault(x, b)

    def lower(self, n):
        """For positive n, first appearance or first budget where n may be hidden."""
        known = self.first.get(n)
        return known if known is not None else bisect_right(self.cut, n)


class RankSearch:
    """Budget-limited exact search. Sum and product coverage match ExactSearch.

    Search decisions, the seed table and factorizations are untrusted. Save
    only the strongest claim for each value and serialize in increasing order.
    """
    def __init__(self, bound, table):
        self.bound = bound
        self.table = table
        self.exact = {}
        self.gt = {}
        self.factors = {}
        self.calls = self.adds = self.mults = 0

    def floor(self, x):
        if x < len(self.table):
            return self.table[x]
        return max(self.bound.lower(x), self.gt.get(x, 0) + 1)

    def at_most(self, n, budget):
        """min(complexity(n), budget+1). Fail closed if the seed table is too short."""
        if n < 1 or n >= 3_300_000_000_000_000_000_000_000:
            raise ValueError("outside the factorizer domain")
        if budget < 1:
            return budget + 1
        if n < len(self.table):
            return min(self.table[n], budget + 1)
        known = self.exact.get(n) or self.bound.first.get(n)
        if known is not None:
            return min(known, budget + 1)
        if self.floor(n) > budget or n**3 > 3**budget:
            return budget + 1
        self.calls += 1
        best = budget + 1
        a = 1
        while 2*a <= n and (a * (n-a))**3 <= 3**(best-1):
            if a >= len(self.table):
                raise ValueError("sum cutoff above seed table")
            self.adds += 1
            cost = self.table[a]
            if cost < best - 1:
                best = min(best, cost + self.at_most(n-a, best-1-cost))
            a += 1
        if n not in self.factors:
            self.factors[n] = tuple(sorted(factorize(n).items()))
        ds = [1]
        for p, e in self.factors[n]:
            ds = [d * p**j for d in ds for j in range(e+1)]
        for d in sorted(ds):
            if d*d > n:
                break
            if d == 1:
                continue
            self.mults += 1
            y = n // d
            ly = self.floor(y)
            if self.floor(d) + ly >= best:
                continue
            cost = self.at_most(d, best-1-ly)
            if cost + ly < best:
                best = min(best, cost + self.at_most(y, best-1-cost))
        if best <= budget:
            self.exact[n] = best
        else:
            self.gt[n] = budget
        return best

    def claims(self):
        """Supply the seed as ordinary claims, except those implied by the rank bound."""
        for n in range(2, len(self.table)):
            if self.bound.lower(n) < self.table[n]:
                yield n, self.table[n]-1, sorted(factorize(n).items())
        for n in sorted(self.factors):
            j = self.exact[n]-1 if n in self.exact else self.gt[n]
            yield n, j, self.factors[n]
