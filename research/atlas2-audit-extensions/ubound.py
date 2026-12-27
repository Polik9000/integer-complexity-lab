"""Independent evaluator of the H-0010 bound over a covering file (review of PR #33, item 2).

Written from the mathematical statement, not from sharp.py. Input: a covering file in the format of
cover.py (lines `C d p_0 ... p_{2^d-1}`, coefficients indexed by subsets of the d variables).
Claim checked: for every pair (f, C) and every e in N^d with delta_{f,C}(e) < k*alpha,
    log2 s3(f(3^e)) - delta_{f,C}(e) <= c_k,   delta_{f,C}(e) = C + 3*sum(e) - 3*log3 f(3^e),
where c_k = (k+2) - cost(N_k) + 3*log3 N_k and N_k = 2^15 * prod_{i<k-2} (3^(10*2^i)+1).

Method (branch and bound on single variables; balanced variable choice, unlike the rotation of sharp.py):
  * node = (p, C); w = sum of s3 over coefficients bounds s3(f(3^e)) for all e (subadditivity, s3(3x)=s3(x));
  * f(3^e) <= 3^(sum e) f(1,..,1) (non-negative coefficients), so over the node
        log2 s3 - delta <= UB := log2 w - C + 3 log3 f(1,..,1),
    and delta >= DMIN := C - 3 log3 f(1,..,1);
  * DMIN >= k*alpha: no point of the node is in range, drop it;
  * UB <= c_k: done;
  * otherwise split a variable with the fewest shifts so far: e_i = 0 (merge) or e_i >= 1
    (multiply the monomials containing x_i by 3, C += 3).
Decisions closer than 1e-9 to a threshold are redone with 80-digit arithmetic (mpmath); an exact tie at
c_k is accepted only through the integer identity UB = c_k (w a power of two and f(1)^3 3^E = N_k^3).
Usage: python3 ubound.py FILE k alpha_num alpha_den [strict]
"""
import math
import sys

from mpmath import mp, mpf, log as mlog

mp.dps = 80
LN3 = math.log(3.0)
LN2 = math.log(2.0)


def s3(n):
    t = 0
    while n:
        n, r = divmod(n, 3486784401)  # 3^20
        while r:
            r, d = divmod(r, 3)
            t += d
    return t


def setup(k):
    nk = 2 ** 15
    for i in range(k - 2):
        nk *= 3 ** (10 << i) + 1
    cost = 30 * 2 ** (k - 2) + k - 2
    assert s3(nk) == 2 ** (k + 2)
    return nk, cost


def main():
    path, k, an, ad = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    NK, COST = setup(k)
    # optional negative control 'strict': an exact tie with c_k is rejected (must fail, at N_k up to powers of 3)
    strict = len(sys.argv) > 5 and sys.argv[5] == 'strict'
    ck_f = (k + 2) - COST + 3 * math.log(NK) / LN3
    ck_m = (k + 2) - COST + 3 * mlog(NK) / mlog(3)
    lim_f = k * an / ad
    lim_m = mpf(k * an) / ad
    stats = {'pairs': 0, 'nodes': 0, 'ties': 0, 'hp': 0, 'maxdepth': 0, 'drop': 0, 'done': 0}

    def dmin_ge_lim(v, c):
        # C - 3 log3 v >= k*alpha ?  exact: 3^(ad*C - an*k) >= v^(3*ad)
        e = ad * c - an * k
        if e < 0:
            return False
        return 3 ** e >= v ** (3 * ad)

    def ub_le_ck(w, v, c):
        x = math.log2(w) - c + 3 * math.log(v) / LN3
        if x < ck_f - 1e-9:
            return True
        if x > ck_f + 1e-9:
            return False
        stats['hp'] += 1
        xm = mlog(w) / mlog(2) - c + 3 * mlog(v) / mlog(3)
        if xm < ck_m - mpf(10) ** -60:
            return True
        if xm > ck_m + mpf(10) ** -60:
            return False
        # exact tie: require w = 2^m and v^3 * 3^(COST - c - (k+2) + m) == NK^3
        m = w.bit_length() - 1
        assert w == 1 << m, (w, v, c)
        E = COST - c - (k + 2) + m
        lhs = v ** 3 * 3 ** max(E, 0)
        rhs = NK ** 3 * 3 ** max(-E, 0)
        assert lhs == rhs
        assert not strict, ('strict mode: tie with c_k', w, v, c)
        stats['ties'] += 1
        return True

    def node(p, c, depth, sh):
        # sh[i] = number of shifts already applied to variable i (balanced splitting:
        # always split a variable with the fewest shifts, so all exponents grow together)
        stats['nodes'] += 1
        stats['maxdepth'] = max(stats['maxdepth'], depth)
        assert depth < 400
        v = sum(p)
        # quick float screen of DMIN, exact decision near the threshold
        dmin = c - 3 * math.log(v) / LN3
        if dmin > lim_f + 1e-9 or (dmin > lim_f - 1e-9 and dmin_ge_lim(v, c)):
            stats['drop'] += 1
            return
        w = sum(s3(x) for x in p)
        if ub_le_ck(w, v, c):
            stats['done'] += 1
            return
        d = len(p).bit_length() - 1
        assert d > 0, ('violation at a point', p, c)
        i = min(range(d), key=lambda t: (sh[t], t))
        bi = 1 << i
        merged = [x + p[j | bi] for j, x in enumerate(p) if not j & bi]
        shifted = [3 * x if j & bi else x for j, x in enumerate(p)]
        node(merged, c, depth + 1, sh[:i] + sh[i + 1:])
        node(shifted, c + 3, depth + 1, sh[:i] + [sh[i] + 1] + sh[i + 1:])

    with open(path) as fh:
        for line in fh:
            c, d, *p = map(int, line.split())
            assert len(p) == 1 << d and p[0] > 0
            stats['pairs'] += 1
            node(p, c, 0, [0] * d)
    print('file', path, 'k', k, 'alpha', an, '/', ad, 'c_k', mp.nstr(ck_m, 30), stats, 'BOUND PASS')


if __name__ == '__main__':
    main()
