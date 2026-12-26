"""T0049 check of the D-recurrence for heads made of r seeds (exploratory, not a proof).

Construction: a_k = 3^l_k + c_k, c_1 = 2R(q_1; n), c_k = R(q_k; n*Q_{k-1}); U = (3^n-1)/2; h = n*Q_r; U*prod(c_k) + 1 = 3^h.
A path from the head a = prod a_k with offset x (3^i x = U a + 1, 1 <= i <= h) that peels the groups R_1, ..., R_p (and
stops at the rest R_{p+1}, possibly empty) is equivalent to integers D_0 = -1, D_1..D_p >= 1, D_{p+1} = U with
    3^{i_{t-1}} T_t = A_{R_t} D_t - D_{t-1},   T_t >= 0,  i_0 = i <= i_1 <= ...
The digit condition to prove is  sum_t s(T_t) >= n + 2 + sum_t def(R_t),  both sums run through p+1 even for an empty rest; def(empty)=0.
For nonempty R, def(R) = sum_{k in R, k != min R} sigma_k.

This script samples 'cheap' chains backwards (each D_{t-1} keeps a random subset of the base-3 windows of A_{R_t} D_t plus
its low i_{t-1} digits, so T_t is the removed part) and reports the minimum slack per chain type. It also checks the
automatic integrality of T_1 and the identity sum_{t=1}^{p+1} 3^{i_{t-1}} A_{P_{t-1}} T_t = A U + 1.
Usage: python3 drec.py [trials] [seed]
"""
import sys, random, itertools

def s(x):
    assert x >= 0
    t = 0
    while x:
        x, d = divmod(x, 3); t += d
    return t

def R(q, L):
    return sum(3**(j*L) for j in range(q))

def setup(n, qs, gap=6):
    r = len(qs)
    Q = [1]
    for q in qs: Q.append(Q[-1]*q)
    c = [2*R(qs[0], n)] + [R(qs[k], n*Q[k]) for k in range(1, r)]
    sig = [s(x) for x in c]
    h = n*Q[r]
    U = (3**n - 1)//2
    prod = 1
    for x in c: prod *= x
    assert U*prod + 1 == 3**h
    ls = []
    for k in range(r):
        ls.append(2*sum(ls) + 2*h + 2*n + gap)
    a = [3**ls[k] + c[k] for k in range(r)]
    return dict(n=n, qs=qs, c=c, sig=sig, h=h, U=U, ls=ls, a=a, r=r)

def A(P, S):
    v = 1
    for k in S: v *= P['a'][k]
    return v

def defi(P, S):
    if len(S) <= 1: return 0
    m = min(S)
    return sum(P['sig'][k] for k in S if k != m)

def windows(P, x):
    """split x into base-3 windows at the level positions l(S) (all subset sums) -> list of (lo, hi) digit ranges"""
    pos = sorted(set(sum(P['ls'][k] for k in S) for m in range(P['r']+1) for S in itertools.combinations(range(P['r']), m)))
    return pos

def chains(r):
    """all ordered set partitions of {0..r-1} into groups R_1..R_p plus a rest (possibly empty)"""
    idx = list(range(r))
    out = []
    def rec(rem, acc):
        # stop here with rest = rem
        out.append((tuple(acc), tuple(sorted(rem))))
        rem = sorted(rem)
        for m in range(1, len(rem)+1):
            for G in itertools.combinations(rem, m):
                rec([x for x in rem if x not in G], acc + [G])
    rec(idx, [])
    return out

def margin(P, chain, terms):
    """(N) counts y_p even when the last head is 1."""
    groups, rest = chain
    if len(terms) != len(groups) + 1:
        raise ValueError("the final term is mandatory")
    return sum(map(s, terms)) - P['n'] - 2 - sum(defi(P, g) for g in (*groups, rest))

def sample(P, chain, rng):
    groups, rest = chain
    p = len(groups)
    allg = list(groups) + [rest]
    i0 = rng.randint(1, P['h'])
    # shifts
    vs = [0] + [rng.choice([0, 0, 0, 1, 2]) for _ in range(p)]
    ii = [i0]
    for t in range(1, p+1): ii.append(ii[-1] + vs[t])
    D = [None]*(p+2)
    T = [None]*(p+2)
    D[p+1] = P['U']
    pos = windows(P, 0)
    for t in range(p+1, 1, -1):       # equation t: 3^{ii[t-1]} T_t = A_{R_t} D_t - D_{t-1}
        X = A(P, allg[t-1]) * D[t]
        e = ii[t-1]
        low = X % 3**e
        hi = X - low
        # keep a random subset of windows of hi (window k = digits in [pos[k], pos[k+1]) )
        keep = 0
        bounds = pos + [10**9]
        for k in range(len(pos)):
            lo_, up_ = bounds[k], bounds[k+1]
            part = (hi // 3**lo_) % (3**(up_-lo_)) * 3**lo_ if up_ < 10**8 else (hi // 3**lo_) * 3**lo_
            mode = rng.random()
            if mode < 0.45:
                keep += part
            elif mode < 0.6 and part:
                # keep a random truncation of the window part
                cut = rng.randint(lo_, lo_ + max(1, part.bit_length()))
                keep += (part // 3**cut) * 3**cut
        Dm = keep + low
        if t == p+1 and rng.random() < 0.3:
            Dm = low + (hi // 3**(e+1)) * 3**(e+1)   # nearly everything
        Tt = (X - Dm) // 3**e
        assert X - Dm == Tt * 3**e and Tt >= 0
        D[t-1] = Dm
        T[t] = Tt
    if D[1] is None or D[1] < 1 or any(D[t] < 1 for t in range(1, p+1)):
        return None
    num = A(P, allg[0]) * D[1] + 1
    assert num % 3**i0 == 0, "T_1 not integral"
    T[1] = num // 3**i0
    # y_p > 0 (T_{p+1} > 0)
    if T[p+1] <= 0:
        return None
    # identity check: sum_t 3^{ii[t-1]} A_{P_{t-1}} T_t (t=1..p) = A_{P_p} D_p + 1
    acc = 0; Pset = []
    for t in range(1, p+1):
        acc += 3**ii[t-1] * A(P, Pset) * T[t]
        Pset += list(allg[t-1])
    assert acc == A(P, Pset) * D[p] + 1
    # Closing the identity uses the last term even for an empty remainder.
    acc += 3**ii[p] * A(P, Pset) * T[p+1]
    assert acc == A(P, range(P['r'])) * P['U'] + 1
    return margin(P, chain, T[1:])

def label(chain):
    g, rest = chain
    return '|'.join(''.join(str(k+1) for k in G) for G in g) + ('/' + ''.join(str(k+1) for k in rest) if rest else '')

def topdown(chain, r):
    g, rest = chain
    allg = list(g) + ([rest] if rest else [])
    P = set()
    for G in allg[:-1]:
        P |= set(G)
        if min(P) < max(set(range(r)) - P):
            return False
    return True

if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 4949
    rng = random.Random(seed)
    for n, qs in [(2, (1, 3)), (2, (1, 3, 7)), (3, (1, 2, 5)), (2, (2, 2, 2)), (2, (1, 3, 7, 15))]:
        P = setup(n, qs)
        print(f"n={n} qs={qs} h={P['h']} sigma={P['sig']}")
        worst = {}
        for ch in chains(P['r']):
            if not ch[0]:
                continue
            best = None
            for _ in range(trials):
                v = sample(P, ch, rng)
                if v is not None and (best is None or v < best):
                    best = v
            worst[label(ch)] = (best, topdown(ch, P['r']))
        bad = [(k, v) for k, v in worst.items() if v[0] is not None and v[0] < 0]
        for k, (v, td) in sorted(worst.items(), key=lambda kv: (kv[1][0] is None, kv[1][0] if kv[1][0] is not None else 0))[:8]:
            print(f"   {k:14s} min slack {v}  {'top-down' if td else 'has inner run'}")
        print(f"   violations: {len(bad)} {bad[:5]}")
