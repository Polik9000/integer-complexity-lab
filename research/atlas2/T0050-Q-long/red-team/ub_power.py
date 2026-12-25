"""T0050 red team: how often does ub.py still certify a KNOWN violation when the cofactor lies s trits beyond the table?
Take exact (table) (Q) violations Z = x*y with the largest y (from side.txt and from T1-type heads), pretend the table
ends at LIM' = LIM // 3^s (qlib.LIM is lowered; values <= LIM' are still exact), and recompute C(x) + UB(y) with the same
node cap as test.py (200 000 new nodes; abort = not certified).  This calibrates what an 'unk' in T2 means: in T2 the
cofactor at block length W is about W - 11 trits beyond the table.
Usage: python3 ub_power.py <cost.bin> <side.txt>
"""
import sys
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import qlib
import ub

LIM0 = qlib.load(sys.argv[1])
wit = []
for line in open(sys.argv[2]):
    t = line.split()
    if t[0] == 'minus':
        a, K, c, x, y, cst, bnd = int(t[1]), int(t[4]), int(t[6]), int(t[10]), int(t[11]), int(t[13]), int(t[15])
        wit.append((y, x, cst, bnd, a, K, c))
# distinct cofactors, largest first (they are the most informative), at most 24
seen, sample = set(), []
for w in sorted(wit, reverse=True):
    t = w[0]
    while t % 3 == 0:
        t //= 3
    if t in seen:          # dedupe on the 3-free part of y (c = 3c' points are shifted copies)
        continue
    seen.add(t)
    sample.append(w)
    if len(sample) == 24:
        break
print(f"{len(sample)} distinct exact violations (side regime, a < 2187), cofactor y from {min(s[0] for s in sample)}"
      f" to {max(s[0] for s in sample)}")
t0 = time.process_time()
for s in (0, 3, 6, 9, 12):
    qlib.LIM = LIM0 // 3 ** s
    ub._memo.clear()
    det, ab, exc = 0, 0, []
    for y, x, cst, bnd, a, K, c in sample:
        ub.NODES, ub.CAP = 0, 200000
        try:
            u = ub.UB(y)
        except ub.UBAbort:
            ab += 1
            continue
        finally:
            ub.CAP = None
        exc.append(u - int(qlib._C[y]))
        det += (int(qlib._C[x]) + u < bnd)
    print(f"s={s:2d} trits beyond (LIM'={qlib.LIM}): certified {det}/{len(sample)}, aborted {ab}, "
          f"UB(y)-C(y) over non-aborted: min {min(exc) if exc else '-'} max {max(exc) if exc else '-'} "
          f"mean {sum(exc)/len(exc) if exc else float('nan'):.2f}   (cpu so far {time.process_time()-t0:.0f}s)")
    sys.stdout.flush()
