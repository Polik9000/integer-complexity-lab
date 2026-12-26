"""T0050 red team: does an exponential envelope W* <= 2^delta + c fit the training data (explore_small.txt) as well as
the linear one W* <= 4 delta + c?  Uncensored heads (W* <= edge - 2), 5 <= a < 2187, exact delta from the table.
Usage: python3 envelope.py <cost.bin> <explore_small.txt>"""
import sys, math
import numpy as np
cost = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
rows = []
for line in open(sys.argv[2]):
    t = line.split(); a = int(t[0])
    if a < 5: continue
    d = int(cost[a]) - 3 * math.log(a, 3)
    rows.append((a, d, int(t[3]), int(t[4]), int(t[5]), int(t[6])))
models = {'4*delta': lambda d: 4 * d, '2^delta': lambda d: 2 ** d, '1.5*2^delta': lambda d: 1.5 * 2 ** d,
          'const 0': lambda d: 0.0}
for side, iw, ie in (('minus', 2, 3), ('plus', 4, 5)):
    unc = [r for r in rows if r[iw] >= 0 and r[iw] <= r[ie] - 2]
    print(f"{side}: {len(unc)} uncensored heads, delta {min(r[1] for r in unc):.2f}..{max(r[1] for r in unc):.2f}")
    for name, f in models.items():
        c = max(r[iw] - f(r[1]) for r in unc)
        tight = sum(1 for r in unc if r[iw] - f(r[1]) >= c - 1)
        print(f"   W* <= {name} + {c:6.2f}   heads within 1 of envelope: {tight:3d}   "
              f"envelope at delta=5.6: {f(5.6) + c:6.1f}  at delta=6.7: {f(6.7) + c:6.1f}")
