"""T0056: numerical check of Lemma P.
(1) general form: for 2 <= a <= A, 1 <= b <= B: F(a, b) <= C_*(a) + 2  ==>  b in E(a)   (no counterexample allowed);
(2) family members a = 3^l + sum 3^{l_i} + 11, b = (a + 1)/3: F(a, b) >= C_*(a) + 3, printed with C(a), C_*(a)."""
import itertools, sys
from fpath import F, cstar, C, s3, in_E

A, B = int(sys.argv[1]), int(sys.argv[2])
bad = 0
cnt = 0
low = 0
for a in range(2, A + 1):
    cs = cstar(a)
    for b in range(1, B + 1):
        f = F(a, b, budget=2) if True else None   # budget 2 gives the exact min over paths with plus cost <= 2
        cnt += 1
        if f <= cs + 2:
            low += 1
            if not in_E(a, b):
                bad += 1
                print('COUNTEREXAMPLE', a, b, f, cs)
print(f'general: pairs={cnt} with F<=C_*+2: {low} counterexamples: {bad}')

print('family members (r, l, exps, a, C(a), C_*(a), F(a,b), F-C_*):')
worst = None
for l in range(4, 11):
    for r in range(1, 5):
        for sub in itertools.combinations(range(3, l), r - 1):
            a = 3 ** l + sum(3 ** e for e in sub) + 11
            if a >= 217697 or 3 ** 7 * a > 400000000:
                continue
            b = (a + 1) // 3
            fa = F(a, b)
            cs = cstar(a)
            d = fa - cs
            if worst is None or d < worst[0]:
                worst = (d, r, l, sub)
            if d < 3:
                print('VIOLATION', r, l, sub, a, C(a), cs, fa)
print('members checked; min F - C_* =', worst)
