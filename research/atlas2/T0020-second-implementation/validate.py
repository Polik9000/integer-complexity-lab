"""Finite-range validation of covering sets S_k against the exact table:
   (1) every leader N <= 4e9 with delta(N) < k alpha is efficiently 3-represented
       by some pair of S_k;
   (2) every N <= 4e9 efficiently represented by a pair of S_k has delta(N) < k alpha
       (good-covering property, as a check of the exact defect arithmetic).
usage: validate.py S_upto_K.pkl leaders40.bin k1,k2,...
"""
import sys, pickle, math, struct, time
import ldp
from ldp import cost, cmp_defect, LIMIT

ALPHA = ldp.ALPHA


def level(N, c):
    """smallest integer k >= 0 with delta(N) < k alpha (exact)"""
    d = c - 3 * math.log(N, 3)
    q = d / ALPHA
    m = math.floor(q)
    if abs(q - round(q)) < 1e-7:
        m = round(q)
        # is delta < m alpha ?
        return m if cmp_defect(c, N, m) < 0 else m + 1
    return m + 1


def enum(node, bound):
    """all (value, sum_e) of the node polynomial at powers of 3 with value <= bound"""
    a, ch = node
    if a > bound:
        return []
    B = bound // a
    res = [(1, 0)]
    for c, s in ch:
        fac = []
        for sv, se in enum(s, B - c):
            x = 0
            F = sv + c
            p = sv
            while p + c <= B:
                fac.append((p + c, se + x))
                p *= 3
                x += 1
        new = []
        for v, e in res:
            lim = B // v
            for F, fe in fac:
                if F <= lim:
                    new.append((v * F, e + fe))
        res = new
        if not res:
            return []
    return [(a * v, e) for v, e in res]


def represented(S, bound=LIMIT):
    rep = set()
    for f, C in S.items():
        for v, e in enum(f, bound):
            if cost(v) == C + 3 * e:
                rep.add(v)
    return rep


def load_leaders(path):
    data = open(path, 'rb').read()
    out = {}
    for i in range(0, len(data), 5):
        N, = struct.unpack_from('<I', data, i)
        c = data[i + 4]
        out[N] = level(N, c)
    return out


if __name__ == '__main__':
    S = pickle.load(open(sys.argv[1], 'rb'))
    t = time.time()
    lev = load_leaders(sys.argv[2])
    print('leaders loaded', len(lev), round(time.time() - t, 1), flush=True)
    for k in map(int, sys.argv[3].split(',')):
        t = time.time()
        rep = represented(S[k])
        Lk = {N for N, l in lev.items() if l <= k}
        miss = Lk - rep
        repL = {N for N in rep if N in lev or ldp.is_leader_num(N)}
        bad = [N for N in rep if level(N, cost(N)) > k]
        print('k=%d |S_k|=%d leaders(delta<k a)=%d represented=%d (leaders among them %d) '
              'missing=%d outside_A=%d  [%.1fs]' % (k, len(S[k]), len(Lk), len(rep), len(repL),
                                                     len(miss), len(bad), time.time() - t), flush=True)
        if miss:
            print('  missing sample', sorted(miss)[:20])
        if bad:
            print('  outside sample', sorted(bad)[:20])
