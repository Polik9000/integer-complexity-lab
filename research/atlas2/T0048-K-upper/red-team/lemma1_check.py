#!/usr/bin/env python3
"""Red team T0048: exploratory table check of Lemma 1 for leaders with observed K >= KMIN.

Usage: python3 lemma1_check.py <cost.bin> [B] [KMIN]

For every 3-free n in [2, B] the observed shifts L_j(n) = C(3^j n) - 3j (3^j n inside the table) are
computed; K_obs = first observed minimizer. For n with K_obs >= KMIN, m = 3^K_obs n is split recursively
along tight products (any divisor a with C(a) + C(m/a) = C(m)) into terminal factors w = 3^v u.
Checks (all in exact integers, no floats except the reported defects):
  A  no terminal factor is a power of 3 (in particular none is 3)
  B  t <= delta(m)/e
  C  (Lemma 1 (c), observed form) C(w) - 3v == min_j {C(3^j u) - 3j : 3^j u in table}
  D  (red-team corollary with T0013 Tvrzeni 1) for v >= 1: first observed minimizer of u equals v
  E  (Veta 1 step) every tight sum w = x + y, x <= y, has v <= len3(x) + s(y)/2
Limits: K and delta_st are only observed inside the table (shifts 3^j n <= 4e9); this is exploration,
not verification.  The table is read only through numpy.memmap.
"""
import math
import sys

import numpy as np

E = 2 - 3 * math.log(2, 3)


def main():
    path = sys.argv[1]
    B = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
    KMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    cost = np.memmap(path, dtype=np.uint8, mode="r")
    NMAX = len(cost) - 1

    def C(x):
        return int(cost[x])

    # ---- observed K for 3-free n <= B (vectorized) ----
    n = np.arange(2, B + 1, dtype=np.int64)
    n = n[n % 3 != 0]
    best = cost[n].astype(np.int16)
    K = np.zeros(len(n), dtype=np.int8)
    nshift = np.ones(len(n), dtype=np.int8)
    j = 1
    while True:
        idx = n * 3**j
        ok = idx <= NMAX
        if not ok.any():
            break
        Lj = np.full(len(n), 32767, dtype=np.int16)
        Lj[ok] = cost[idx[ok]].astype(np.int16) - 3 * j
        better = Lj < best
        best = np.where(better, Lj, best)
        K = np.where(better, j, K)
        nshift = np.where(ok, j + 1, nshift)
        j += 1
    sel = np.nonzero(K >= KMIN)[0]
    print(f"B={B} KMIN={KMIN}: 3-free n tested {len(n)}, with K_obs>=KMIN: {len(sel)}")
    hist = np.bincount(K.astype(np.int64))
    print("histogram of K_obs:", {i: int(c) for i, c in enumerate(hist) if c})

    # ---- primes for trial division ----
    lim = int(math.isqrt(NMAX)) + 1
    sieve = bytearray([1]) * (lim + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(lim**0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(range(p * p, lim + 1, p)))
    primes = [p for p in range(lim + 1) if sieve[p]]

    def divisors(w):
        fs = []
        x = w
        for p in primes:
            if p * p > x:
                break
            if x % p == 0:
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                fs.append((p, e))
        if x > 1:
            fs.append((x, 1))
        ds = [1]
        for p, e in fs:
            ds = [d * p**k for d in ds for k in range(e + 1)]
        return sorted(ds)

    def terminal(w):
        for a in divisors(w):
            if a < 2:
                continue
            if a * a > w:
                break
            if C(a) + C(w // a) == C(w):
                return terminal(a) + terminal(w // a)
        return [w]

    def lmin_obs(u):
        best, kfirst, j = None, None, 0
        while 3**j * u <= NMAX:
            L = C(3**j * u) - 3 * j
            if best is None or L < best:
                best, kfirst = L, j
            j += 1
        return best, kfirst, j

    def len3(x):
        L = 0
        while x:
            x //= 3
            L += 1
        return L

    def s3(x):
        t = 0
        while x:
            t += x % 3
            x //= 3
        return t

    fails = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    nfac = 0
    nfac_v = 0
    tmax = 0
    worst_E = None
    examples = []
    for i in sel:
        nn = int(n[i])
        k = int(K[i])
        m = 3**k * nn
        Cm = C(m)
        dm = Cm - 3 * math.log(m, 3)
        ws = terminal(m)
        assert math.prod(ws) == m and sum(C(w) for w in ws) == Cm
        tmax = max(tmax, len(ws))
        if len(ws) > dm / E + 1e-9:
            fails["B"] += 1
        rec = []
        for w in ws:
            nfac += 1
            v, u = 0, w
            while u % 3 == 0:
                u //= 3
                v += 1
            if u == 1:
                fails["A"] += 1
                rec.append((w, "POW3"))
                continue
            lv = C(w) - 3 * v
            lm, kf, ns = lmin_obs(u)
            if lv != lm:
                fails["C"] += 1
                print("  C-fail: n=%d K_obs=%d m=%d factors=%s w=%d v=%d u=%d C(w)-3v=%d Lmin_obs(u)=%d Kfirst_obs(u)=%d shifts(u)=%d"
                      % (nn, k, m, ws, w, v, u, lv, lm, kf, ns))
            if v >= 1:
                nfac_v += 1
                if kf != v:
                    fails["D"] += 1
                    print("  D-fail: n=%d w=%d v=%d u=%d Kfirst_obs(u)=%d" % (nn, w, v, u, kf))
                dw = C(w) - 3 * math.log(w, 3)
                xmax = int(2 * 3 ** (dw / 3)) + 2
                for x in range(1, min(xmax, w // 2) + 1):
                    y = w - x
                    if C(x) + C(y) == C(w):
                        bound = len3(x) + s3(y) / 2
                        slack = bound - v
                        if slack < 0:
                            fails["E"] += 1
                        if worst_E is None or slack < worst_E[0]:
                            worst_E = (slack, w, x, v)
            rec.append((w, v, u, lv, lm, kf, ns))
        if len(examples) < 12 or k >= 6:
            examples.append((nn, k, round(dm, 4), rec))
    print(f"terminal factors: {nfac} (with v>=1: {nfac_v}); max t = {tmax}")
    print("failures:", fails)
    print("worst slack in E (len3 x + s(y)/2 - v, w, x, v):", worst_E)
    print("examples (n, K_obs, delta(m), [(w, v, u, C(w)-3v, Lmin_obs(u), Kfirst_obs(u), #shifts)]):")
    for ex in examples[:40]:
        print("  ", ex)


if __name__ == "__main__":
    main()
