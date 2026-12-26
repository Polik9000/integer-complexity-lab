"""T0052 red team: independent check of heur.py (Bateman-Horn-type count of primes among a_m).

a_m is computed from the T0040 definition a_m = 1 + 4(3^m+1)(1 + B_m(3^(2m-1)+1)), B_m = (3^m-3)/2 (not from the closed
form used in heur.py); B_m mod l uses the inverse of 2.
 (1) kappa_prod = prod_{l<=L} rho_l/(1-1/l), rho_l = share of m mod ord_l(3) with l not | a_m (marginals, as heur.py);
 (2) kappa_emp  = (share of m in [5, M] with no prime factor <= L) / prod_{l<=L}(1-1/l)  (joint sieve on actual m:
     catches correlations between primes whose orders share factors, ignored by the product of marginals);
 (3) E_sieve(M) = sum_{5<=m<=M, a_m survives the sieve} 1/(prod(1-1/l) ln a_m), the same count with m-specific weights;
 (4) the same for the sparse subsequence m = 2^j + 1 (uses the m-specific sieve, not the average kappa);
 (5) irreducibility of f(x) = 2x^4 - 4x^3 - 3 (a_m = f(3^m)/3) over Q via a prime p with f irreducible mod p.
Usage: python3 my_heur.py L M
"""
import sys, math


def primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def am_mod(m, l):
    """a_m mod l from the T0040 definition (l prime)."""
    if l == 2:
        return 1  # a_m = 1 + 4(...) is odd
    t = pow(3, m, l)
    inv2 = pow(2, l - 2, l)
    B = (t - 3) * inv2 % l
    return (1 + 4 * (t + 1) * (1 + B * (pow(3, 2 * m - 1, l) + 1))) % l


def order3(l):
    if l in (2, 3):
        return 1
    o, x = 1, 3 % l
    while x != 1:
        x = x * 3 % l; o += 1
    return o


def ln_am(m):
    # a_m = (2*3^m - 4) 3^(3m-1) - 1; ln exact enough via logs of the leading terms
    return math.log(2) + (4 * m - 1) * math.log(3) + math.log1p(-2 / 3 ** min(m, 700))


def irreducible_mod_p(p):
    # f = 2x^4 - 4x^3 - 3 mod p, p odd, p != 3: no root and no monic quadratic factor => irreducible
    inv2 = pow(2, p - 2, p)
    g = [(-3 * inv2) % p, 0, 0, (-4 * inv2) % p, 1]  # monic: x^4 - 2x^3 - 3/2, coefficients low..high
    ev = lambda x: sum(g[i] * pow(x, i, p) for i in range(5)) % p
    if any(ev(x) == 0 for x in range(p)):
        return False
    for b in range(p):
        for c in range(p):
            # divide g by x^2 + b x + c
            r = g[:]
            for k in (4, 3, 2):
                q = r[k]
                if q:
                    r[k] = 0; r[k - 1] = (r[k - 1] - q * b) % p; r[k - 2] = (r[k - 2] - q * c) % p
            if r[0] == 0 and r[1] == 0:
                return False
    return True


def main():
    L, M = int(sys.argv[1]), int(sys.argv[2])
    P = primes(L)
    # closed form vs definition, small m
    for m in range(2, 40):
        Bm = (3 ** m - 3) // 2
        a_def = 1 + 4 * (3 ** m + 1) * (1 + Bm * (3 ** (2 * m - 1) + 1))
        assert a_def == (2 * 3 ** m - 4) * 3 ** (3 * m - 1) - 1
    mert = 1.0
    kprod = 1.0
    bad = {}
    for l in P:
        o = order3(l) if l > 3 else 1
        if l == 3:
            assert all(am_mod(m, 3) == 2 for m in range(1, 10))
        bs = [r for r in range(o) if am_mod(r + o, l) == 0]   # residues r = m mod o (use m = r + o >= 1)
        bad[l] = (o, set(bs))
        kprod *= (1 - len(bs) / o) / (1 - 1 / l)
        mert *= (1 - 1 / l)
    surv = [False] * (M + 1)
    for m in range(5, M + 1):
        ok = True
        for l in P:
            o, bs = bad[l]
            if bs and (m % o) in bs:
                ok = False; break
        surv[m] = ok
    dens = sum(surv[5:]) / (M - 4)
    print(f"L = {L}, M = {M}")
    print(f"  kappa_prod (marginals, as heur.py) = {kprod:.4f}")
    print(f"  kappa_emp  (joint sieve over 5 <= m <= M) = {dens / mert:.4f}")
    for MM in (300, 1400, M):
        if MM > M:
            continue
        e = sum(1 / (mert * ln_am(m)) for m in range(5, MM + 1) if surv[m])
        e2 = sum(kprod / ln_am(m) for m in range(5, MM + 1))
        print(f"  5 <= m <= {MM}: E_sieve = {e:.2f}, E_kappa_prod = {e2:.2f}")
    known = [5, 7, 18, 155, 295]
    print(f"  known primes m = {known}: all survive the sieve: {all(surv[m] for m in known)}")
    tot, rows = 0.0, []
    for j in range(2, 60):
        m = 2 ** j + 1
        ok = all(not (bad[l][1] and (m % bad[l][0]) in bad[l][1]) for l in P)
        w = 1 / (mert * ln_am(m)) if ok else 0.0
        tot += w
        if j <= 12:
            rows.append(f"j={j}:{'s' if ok else 'x'}")
    tail = sum(1 / (mert * ln_am(2 ** j + 1)) for j in range(11, 60))
    print(f"  m = 2^j+1, 2 <= j < 60: E_sieve = {tot:.3f}; survivors {' '.join(rows)}")
    print(f"  m = 2^j+1, j >= 11 (beyond the searched m <= 1400), upper bound with weight 1: {tail:.5f}")
    ps = [p for p in primes(200) if p > 3 and irreducible_mod_p(p)]
    print(f"  f = 2x^4-4x^3-3 irreducible mod p for p in {ps[:8]} -> irreducible over Q: {bool(ps)}")


if __name__ == '__main__':
    main()
