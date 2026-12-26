#!/usr/bin/env python3
"""T0046-self: numerical sanity check of the arithmetic identities behind `cubic_family`
(Atlas2/Cubic.lean). It does NOT check the path lower bound (the numbers are astronomically
large there); that is done by the Lean proof. Standard library only, runs in < 1 s."""

def s(x):
    t = 0
    while x:
        t += x % 3
        x //= 3
    return t

def qOnes(n):            # (3^n - 1)/2
    return (3**n - 1) // 2

def rep(L, q):           # 1 + 3^L + ... + 3^((q-1)L)
    return sum(3**(i*L) for i in range(q))

def qTail(n, q):         # 2 rep(n, q)
    return 2 * rep(n, q)

checked = 0
rows = []
for n in range(1, 5):
    for q1 in range(1, 3):
        for q2 in range(3*q1 + 1, 2*q1*n):          # q2 >= 3q1+1, q2+1 <= 2 q1 n
            h = q1*q2*n
            U, c1, c2 = qOnes(n), qTail(n, q1), rep(q1*n, q2)
            assert U*c1*c2 + 1 == 3**h                   # wrap: U c0 + 1 = 3^h
            assert c1*c2 == qTail(n, q1*q2)              # c0_eq
            assert s(c1) == 2*q1 and s(c2) == q2         # weights of the two seed tails
            assert s(c1*c2) == 2*q1*q2                   # weight seen by the wrap
            l1 = 2*h + n
            l2 = l1 + 2*h + 2*n + 2
            a1, a2 = 3**l1 + c1, 3**l2 + c2
            a = a1*a2
            b = 3**(l2-h)*(3**l1*U + c1*U) + (3**(l1-h)*(c2*U) + 1)
            assert 3**h * b == U*a + 1                   # hb in cubic_family
            assert s(b) == 1 + n + 2*q1*n + q2*n
            assert s(a1) == 1 + 2*q1 and s(a2) == 1 + q2
            # zfull: every Z with 3^i Z = a m + 1 (1 <= i <= h, 1 <= m <= U)
            for m in range(1, U + 1):
                for i in range(1, h + 1):
                    if (a*m + 1) % 3**i:
                        continue
                    Z = (a*m + 1) // 3**i
                    W = (c1*c2*m + 1) // 3**i
                    assert 3**i * W == c1*c2*m + 1
                    assert s(Z) == s(m) + q1*s(2*m) + q2*s(m) + s(W)
                    assert s(3**l1*m + c1*m) == s(m) + q1*s(2*m)
                    checked += 1
            rows.append((n, q1, q2, h, 2*q1 + q2 + n + 1))

print(f"zfull instances checked: {checked}")
print("n q1 q2 | K >= h | delta_st <= E | quadratic family (T0044) best K at the same E")
for n, q1, q2, h, E in rows:
    # T0044: K >= q n with delta_st <= 2q + n + 2; best over q, n' with 2q + n' + 2 <= E
    best = max((q*m for q in range(1, E) for m in range(1, E) if 2*q + m + 2 <= E), default=0)
    print(f"{n} {q1} {q2} | {h} | {E} | {best}")
print("OK")
