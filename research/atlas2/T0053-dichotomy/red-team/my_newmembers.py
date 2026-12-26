"""Red team T0053: independent re-implementation of the pre-registered scan (written from PREREG.md only).

Members: a = 3^l + sum_{e in S} 3^e + 11, S subset of {3, ..., l-1}; b = (a+1)/3.
D(a) = C(a) - min_{j >= 0, 3^j a <= NT} (C(3^j a) - 3j)  (certified drop, lower bound for Delta(a)).
mu(a) >= 2 is tested from the definition: mu(a) = 1 iff some t < b with s(t) = 1, i.e. t = 3^(m-1) < b, has
gcd(3t - 1, a) > 1.  (No use of the product form of T0039 Lemma 2b.)
Exploration: primes a = 2 (mod 3) in [lo, lo + span), sieve by trial division with numpy (own code).

Usage: python3 my_newmembers.py <cost.bin> fama <l>
       python3 my_newmembers.py <cost.bin> primes <lo> <span>
"""
import sys
from math import gcd
import numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
NT = C.shape[0] - 1


def members(l):
    exps = np.arange(3, l, dtype=np.int64)
    nbits = len(exps)
    idx = np.arange(1 << nbits, dtype=np.int64)
    a = np.full(idx.shape, 3**l + 11, dtype=np.int64)
    for i, e in enumerate(exps):
        a += ((idx >> i) & 1) * (3**int(e))
    return a


def drops(a):
    """vectorised D(a) and the largest usable j"""
    ca = C[a].astype(np.int64)
    best = ca.copy()
    jmax = np.zeros(a.shape, dtype=np.int64)
    j = 0
    m = a.copy()
    while True:
        j += 1
        m = m * 3
        ok = m <= NT
        if not ok.any():
            break
        vals = np.where(ok, C[np.where(ok, m, 0)].astype(np.int64) - 3 * j, 10**6)
        best = np.minimum(best, vals)
        jmax[ok] = j
    return ca - best, jmax


def mu_ge2(a):
    b = (a + 1) // 3
    t = 1
    while t < b:
        if gcd(3 * t - 1, a) > 1:
            return False
        t *= 3
    return True


def fama(l):
    a = members(l)
    assert len(np.unique(a)) == len(a) == 2**(l - 3)
    assert np.all(a % 3 == 2)
    D, jmax = drops(a)
    mu2 = np.array([mu_ge2(int(x)) for x in a])
    n = len(a)
    unst = D >= 1
    jv, jc = np.unique(jmax, return_counts=True)
    dv, dc = np.unique(D, return_counts=True)
    print(f"l={l}: members {n}; usable j_max: {dict(zip(jv.tolist(), jc.tolist()))}")
    print(f"  D histogram: {dict(zip(dv.tolist(), dc.tolist()))}")
    p1 = 100 * unst.mean()
    print(f"  P1 share D>=1 = {p1:.3f} %  -> {'holds' if 1 <= p1 <= 12 else 'FAILS'}")
    print(f"  P2 max D = {int(D.max())}  -> {'holds' if D.max() <= 2 else 'FAILS'}")
    p3 = 100 * mu2.mean()
    print(f"  P3 share mu>=2 = {p3:.3f} %  -> {'holds' if 21 <= p3 <= 25 else 'FAILS'}")
    s1 = unst[mu2].mean(); s0 = unst[~mu2].mean()
    print(f"  P4 unstable among mu>=2: {int(unst[mu2].sum())}/{int(mu2.sum())} = {100*s1:.3f} %; "
          f"among mu<2: {int(unst[~mu2].sum())}/{int((~mu2).sum())} = {100*s0:.3f} %  -> {'holds' if s1 > s0 else 'FAILS'}")
    p5 = 100 * (mu2 | unst).mean()
    print(f"  P5 share (mu>=2 or D>=1) = {p5:.3f} %  -> {'holds' if 25 <= p5 <= 33 else 'FAILS'}")
    # restricted to members where at least one j is usable (coverage check)
    cov = jmax >= 1
    print(f"  coverage: {int(cov.sum())} members with j>=1 usable; share D>=1 among them {100*unst[cov].mean():.3f} %; "
          f"(mu>=2 or D>=1) among them {100*(mu2|unst)[cov].mean():.3f} %")
    big = a[D >= 3]
    print(f"  members with D>=3: {sorted(big.tolist())}")


def primes(lo, span):
    hi = lo + span
    r = int(hi**0.5) + 2
    # small primes by plain trial division sieve (own)
    flags = bytearray([1]) * (r + 1)
    flags[0] = flags[1] = 0
    for p in range(2, int(r**0.5) + 1):
        if flags[p]:
            flags[p*p::p] = bytearray(len(flags[p*p::p]))
    ps = [p for p in range(2, r + 1) if flags[p]]
    cand = np.arange(lo, hi, dtype=np.int64)
    cand = cand[cand % 3 == 2]
    alive = np.ones(cand.shape, dtype=bool)
    for p in ps:
        alive &= (cand % p != 0) | (cand == p)
    pr = cand[alive]
    D, jmax = drops(pr)
    dv, dc = np.unique(D, return_counts=True)
    print(f"primes = 2 mod 3 in [{lo}, {hi}): {len(pr)}; D>=1: {int((D>=1).sum())} = {100*(D>=1).mean():.3f} %; "
          f"D histogram {dict(zip(dv.tolist(), dc.tolist()))}; min usable j {int(jmax.min())}")


if __name__ == '__main__':
    if sys.argv[2] == 'fama':
        fama(int(sys.argv[3]))
    else:
        primes(int(sys.argv[3]), int(sys.argv[4]))
