"""Referee spot-check for phase 1 (B)/(C): exact F(a,b) by path DP, and table lookups.
Read-only use of ~/data/exp0011/cost.bin (C(n) at byte offset n)."""
import sys
import numpy as np

T = np.memmap('~/data/exp0011/cost.bin', dtype=np.uint8, mode='r')
NMAX = len(T) - 1

def C(n):
    assert 1 <= n <= NMAX, n
    return int(T[n])

def s(n):
    t = 0
    while n:
        t += n % 3; n //= 3
    return t

def Lj(n, j):
    return C(3**j * n) - 3*j

def cstar(n):
    # min over j within the table (an upper bound for C_*(n); exact when it meets ceil(3 log3 n) bound or stabilises)
    best, K = None, None
    j = 0
    while 3**j * n <= NMAX:
        v = Lj(n, j)
        if best is None or v < best:
            best, K = v, j
        j += 1
    return best, K

def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]

def sigma(a):
    return max(s(U) for U in divisors(a))

def Ftable(a, B):
    """G[c][y] = F(c,y) for c | a, 0<=y<=B, by the recursion over the last Path constructor."""
    divs = divisors(a)
    Cx = np.array([0] + [C(x) for x in range(1, B+1)], dtype=np.int64)
    G = {c: np.full(B+1, 10**9, dtype=np.int64) for c in divs}
    cst = {c: cstar(c)[0] for c in divs}
    for c in divs:
        G[c][0] = cst[c]
    # precompute times moves: (u, r, mult=3^r u, Lur)
    moves = {}
    for c in divs:
        mv = []
        for u in divisors(c):
            if u % 3 == 0:
                continue
            r = 0
            while 3**r * u <= B:
                if 3**r * u > 1:
                    mv.append((u, r, 3**r*u, Lj(u, r)))
                r += 1
        moves[c] = mv
    for y in range(1, B+1):
        for c in divs:
            g = G[c]
            # plus: x = 1..y, cost C(x) + G[c][y-x]
            best = int(np.min(Cx[1:y+1] + g[y-1::-1][:y]))
            for (u, r, M, Lur) in moves[c]:
                if y % M == 0:
                    v = Lur + int(G[c//u][y//M])
                    if v < best:
                        best = v
            g[y] = best
    return G

if __name__ == '__main__':
    # sanity: OEIS A005245 first terms
    ref = [1,2,3,4,5,5,6,6,6,7,8,7,8,8,8,8,9,8,9,9]
    assert [C(n) for n in range(1, 21)] == ref
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    m = 2**p
    for a in [2, 4, 5, 7]:
        cs, K = cstar(a)
        sg = sigma(a)
        j = max(1, K)
        assert a*3**j < 3**m
        b = 3**m - 1 - a*3**j
        assert s(b) == 2*m - s(a) and b % 3 != 0
        G = Ftable(a, b)
        Fab = int(G[a][b])
        lb = cs + -(-s(b) // sg)
        print(f"a={a} C*={cs} K={K} sigma={sg} j={j} m={m} b={b} s(b)={s(b)} F(a,b)={Fab} lowerA={lb} pure={cs+s(b)}")
        qmax = (2*m - s(a)) // sg - p - 2
        for q in range(0, max(qmax, -1) + 1):
            k = j + m * 2**q
            N = a*3**k + b
            # identity check
            R = sum(3**(m*i) for i in range(2**q))
            assert (3**m - 1) * (a*3**j*R + 1) == N
            ub = 3*k + cs + p + q + 1
            if N <= NMAX:
                print(f"   q={q} k={k} C(N)-3k={C(N)-3*k}  claimed<= {cs+p+q+1}  F={Fab}  ok={C(N) <= ub < 3*k+Fab}")
            else:
                print(f"   q={q} k={k} beyond table; claimed C-3k <= {cs+p+q+1} < F={Fab}: {cs+p+q+1 < Fab}")
        # full k trajectory in table
        traj = []
        k = 0
        while a*3**k + b <= NMAX:
            traj.append(C(a*3**k + b) - 3*k); k += 1
        print("   C(a3^k+b)-3k, k=0..:", traj)
