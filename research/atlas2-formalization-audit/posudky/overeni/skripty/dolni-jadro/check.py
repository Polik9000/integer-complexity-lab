#!/usr/bin/env python3
"""verify2-dolni-jadro: own recomputation (not derived from the reviewed recompute.py)."""
def s(x):            # ternary digit sum
    t = 0
    while x: t += x % 3; x //= 3
    return t
def clog3(m):        # least k with 3^k >= m (m >= 1)
    k, p = 0, 1
    while p < m: k += 1; p *= 3
    return k
def cdiv(a, b): return -(-a // b)

# --- ZAROVNANI.md (PR #32, lines 21-25), literal
def Gamma0(r, h, n, C):
    w0 = h + n; Na = 2**r * C; B = 2*Na*(h+1)
    d0 = cdiv(C + B, 2) + 2; lam = h + 2 + clog3(Na); Lam = Na*lam
    d1 = d0 + Lam; w1 = w0 + d1; ws = w1 + r*(h + d1) + n
    return d1, ws, ws + 2*h + 3*d1 + clog3(r+1) + 4

def data(n, qs):     # constants c_k, sigma_k, h, C0 per README/ZAROVNANI
    R = lambda q, L: sum(3**(j*L) for j in range(q))
    cs, Q = [2*R(qs[0], n)], qs[0]
    for q in qs[1:]: cs.append(R(q, n*Q)); Q *= q
    h = n*Q; U = (3**n - 1)//2
    prod = 1
    for c in cs: prod *= c
    assert U*prod + 1 == 3**h, (n, qs)
    sig = [s(c) for c in cs]
    return len(qs), h, n + 1 + sum(sig[1:]), sig

for n, qs, expect in [(1,(1,2),1001),(1,(1,2,2),5107),(1,(2,2,2,2),41128),(3,(1,1),None)]:
    r, h, C0, sig = data(n, qs)
    d1, ws, G = Gamma0(r, h, n, C0)
    print(f"n={n} q={qs}: r={r} h={h} sigma={sig} C0={C0} delta1={d1} w*={ws} Gamma0={G} expect={expect}")
    assert expect is None or G == expect

# --- PR #33 counterexample n=3, q=(1,1): U=13, c1=2 at level i, c2=1 at level j
bad = 0
pairs = [(i, j) for i in range(1, 60) for j in range(i+1, i+80)] + [(1496, 4488), (1496, 1496*3+7), (5000, 20000)]
for i, j in pairs:
    A = (3**j + 1)*(3**i + 2); U = 13
    D0, D1, D2 = -1, 1, U
    X1 = A*D1 - D0; X2 = 1*D2 - D1          # R1 = {1,2}, R2 = empty
    ok = (X1 == A + 1 and X2 == 12 and X1 % 3 == 0 and X2 % 3 == 0
          and X1 + A*X2 == 13*A + 1           # Z_{p+1} = A U + 1
          and s(X1//3) == 5 and s(X2//3) == 2 and s(X1) == 5
          and s(U) == 3)
    d_R1 = (2 + 1) - 2                       # sigma(R1) - sigma_min = sigma_2 = 1
    target = 3 + 2 + d_R1 + 0                # n + 2 + d(R1) + d(empty)
    ok = ok and target == 6 and s(X1//3) < target and s(X1//3) + s(X2//3) == 7 >= target
    if not ok: bad += 1; print("FAIL", i, j)
print(f"counterexample: {len(pairs)} level pairs (incl. i=1, j=i+1 and (1496,4488)), {bad} failures")

# Separated(gamma 2 3 3 5) for levels [j, i] (decreasing): i >= G and j >= 2*i + G
G = Gamma0(2, 3, 3, 5)[2]
print("Gamma0(r=2,h=3,n=3,C0=5) =", G, "; (1496,4488) separated:", 1496 >= G and 4488 >= 2*1496 + G)
