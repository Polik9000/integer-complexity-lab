"""Supporting checks for items 4 and 5 of the review of PR #33 (OBSERVATION level, finite data only).

1. residue: for a = 27t + 11, b = 9t + 4 (t = 0..400) the exact path cost F(a, b) - C_*(a)
   (exact F from T0056 fpath.py, read-only import; C_* exact for a < 217697).
2. family scan: all members a = sum 3^e + 3^l + 11 (positions 3 <= e < l) with 3a <= table size;
   heads whose visible columns already drop (visibly unstable), and the least gap between positions there.
3. exact F(a, b) - C(a) for the smallest visibly unstable heads with a < 217697.
4. r = 1 heads 3^l + 11: margin profile C(a 3^k + b) - 3k - C(a), k = 0, 1, ... inside the table.
Usage: ICL_COST_BIN=TABLE python3 heads.py
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'atlas2', 'T0056-H0013-r2'))
import fpath  # noqa: E402

C, NT, cstar = fpath.C, fpath.NT, fpath.cstar


def visible_star(n):
    best, j = C(n), 0
    while 3 ** (j + 1) * n <= NT:
        j += 1
        best = min(best, C(3 ** j * n) - 3 * j)
    return best


def main():
    vals = {t: fpath.F(27 * t + 11, 9 * t + 4) - cstar(27 * t + 11) for t in range(401)}
    pos = [vals[t] for t in range(1, 401)]
    print('residue: t=0 gives', vals[0], '; t=1..400 min', min(pos), 'attained', pos.count(min(pos)), 'times')

    members, unstable = 0, []
    l = 3
    while 3 * (3 ** l + 11) <= NT:
        for r in range(0, l - 2):
            for es in itertools.combinations(range(3, l), r):
                a = 3 ** l + sum(3 ** e for e in es) + 11
                if 3 * a > NT:
                    continue
                members += 1
                if visible_star(a) < C(a):
                    p = list(es) + [l]
                    gap = min((y - x for x, y in zip(p, p[1:])), default=None)
                    unstable.append((a, l, es, gap))
        l += 1
    gaps = {}
    for *_, g in unstable:
        gaps[g] = gaps.get(g, 0) + 1
    print('family members with 3a <= table:', members, 'visibly unstable heads:', len(unstable),
          'least gap histogram:', dict(sorted(gaps.items(), key=lambda x: (x[0] is None, x[0] or 0))))
    small = sorted(u for u in unstable if u[0] < 217697)[:10]
    print('exact F(a,b) - C(a) for the smallest visibly unstable heads:')
    for a, l, es, _ in small:
        b = (a + 1) // 3
        print('  a', a, 'l', l, 'es', es, 'C(a)', C(a), 'C_*(a)', cstar(a), 'F - C(a)', fpath.F(a, b) - C(a))

    print('r = 1 heads 3^l + 11: visibly stable?, margins C(a3^k+b) - 3k - C(a) for k = 0, 1, ... inside the table')
    for l in range(3, 20):
        a = 3 ** l + 11
        b = (a + 1) // 3
        ms = [C(a * 3 ** k + b) - 3 * k - C(a) for k in range(0, 60) if a * 3 ** k + b <= NT]
        print('  l', l, visible_star(a) == C(a), ''.join(map(str, ms)))

if __name__ == '__main__':
    main()
