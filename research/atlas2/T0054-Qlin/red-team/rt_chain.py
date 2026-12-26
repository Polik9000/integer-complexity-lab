"""Red team T0054: print the top of T0050's ub.py decomposition chain for y = (10859*3^19 - 1)/2 (README claim:
'cesta přes děliče 2, 3 a 2188') and for y_1 = 134*3^21 + 3^14 - 3^7 + 1 (Tvrzení 3 example).
Usage: python3 rt_chain.py <cost.bin> <repo_root>"""
import sys, os
sys.path.insert(0, os.path.join(sys.argv[2], 'research', 'atlas2', 'T0050-Q-long'))
import qlib, ub
qlib.load(sys.argv[1])
for name, n in (("minus y", (10859 * 3 ** 19 - 1) // 2), ("plus y_1", 134 * 3 ** 21 + 3 ** 14 - 3 ** 7 + 1)):
    v = ub.UB(n)
    print(f"{name} = {n}: UB = {v}")
    m, sub, steps = n, True, []
    while m > qlib.LIM:
        kind, d = ub._memo[(m, sub)][1]
        if kind in ('m', 's'):
            steps.append(f"{m} = {d} * {m // d}")
            m, sub = m // d, True
        else:
            steps.append(f"{m} = {m - d} + {d}")
            m, sub = m - d, False
    steps.append(f"{m} in table, C = {qlib.C(m)}")
    for s in steps:
        print("   " + s)
