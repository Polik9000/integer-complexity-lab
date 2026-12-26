"""Brute-force check of Tvrzení 3: every solution of a*3^j + b = B*D_t(y) with t >= 3, 1 <= B < 3^y, in the T0007 family
(r <= 4, l <= 16, j <= l + 6) satisfies j < l and l <= 3g + 2j + 3 (g = l_{r-1}, or 2 for r = 1)."""
import itertools
sol = viol = 0
for r in range(1, 5):
    for l in range(r + 2, 17):
        for low in itertools.combinations(range(3, l), r - 1):
            c = 11 + sum(3**e for e in low); a = 3**l + c; b = (a + 1)//3; g = low[-1] if low else 2
            for j in range(0, l + 7):
                X = a*3**j + b
                for t in range(3, 40):
                    for y in range(1, 60):
                        if 3**((t - 1)*y) > X: break
                        D = (3**(t*y) - 1)//(3**y - 1)
                        if X % D == 0 and X//D < 3**y:
                            sol += 1
                            if not (j < l and l <= 3*g + 2*j + 3): viol += 1; print('VIOLATION', r, l, low, j, t, y, X//D)
print('solutions with B < 3^y:', sol, 'violations:', viol)
