# Branch-and-bound upper bound for  sup { log2 s(f(3^e)) - delta_{f,C}(e) : e in N^r, delta_{f,C}(e) < K }
# per pair, with a global running threshold tau (the best attained value found so far).
#
# Validity of the box bound: for a box prod_i [lo_i, hi_i] (hi_i may be infinite), with fixed coords F (lo=hi)
# and free coords R, f(3^e) = sum_{T subset R} h_T * 3^{sum_{i in T} e_i}, h_T = sum_{S: S cap R = T} c_S 3^{sum_{i in S cap F} lo_i}.
# Ternary digit sum is subadditive and invariant under *3, so s(f(3^e)) <= sigma := sum_T s(h_T) on the whole box.
# delta_{f,C}(e) = C - 3 log3( sum_S c_S 3^{-sum_{i notin S} e_i} ) is nondecreasing in every e_i (coefficients >= 0),
# so delta >= delta(lo) on the box. Hence value <= log2(sigma) - delta(lo); and if delta(lo) >= K the box has no point in the region.
import math, pickle, sys, time, heapq

L3 = math.log(3); L2 = math.log(2)
TS = [0] * 59049
for i in range(1, 59049):
    TS[i] = TS[i // 3] + i % 3
P10 = 59049
def s3(n):
    t = 0
    while n:
        n, r = divmod(n, P10)
        t += TS[r]
    return t

def evalf(r, c, e):
    tot = 0
    for m, a in enumerate(c):
        if a:
            x = 0
            for i in range(r):
                if m >> i & 1:
                    x += e[i]
            tot += a * 3 ** x
    return tot

def delta_at(r, c, C, e):
    full = (1 << r) - 1
    g = 0.0
    for m, a in enumerate(c):
        if a:
            x = 0
            for i in range(r):
                if not (m >> i & 1):
                    x += e[i]
            g += a * 3.0 ** (-x)
    return C - 3 * math.log(g) / L3

def sigma_box(r, c, lo, fixed):
    h = {}
    for m, a in enumerate(c):
        if a:
            T = 0; x = 0
            for i in range(r):
                if m >> i & 1:
                    if fixed[i]:
                        x += lo[i]
                    else:
                        T |= 1 << i
            h[T] = h.get(T, 0) + a * 3 ** x
    return sum(s3(v) for v in h.values())

EPS = 1e-9
INF = None

class Result:
    pass

def run(pairs, K, maxpops=200000, tau0=-1e9, verbose=True):
    """pairs: dict (r, coeffs) -> C."""
    t0 = time.time()
    roots = []
    for (r, c), C in pairs.items():
        d0 = delta_at(r, c, C, [0] * r)
        if d0 >= K + EPS:
            continue  # cannot happen after the filter, kept for safety
        sig = sum(s3(a) for a in c if a)
        roots.append((math.log(sig) / L2 - d0, r, c, C))
    roots.sort(key=lambda t: -t[0])
    if verbose:
        sys.stderr.write('roots computed %d in %.1fs, top root UB %.6f\n' % (len(roots), time.time() - t0, roots[0][0]))
    tau = tau0
    best_list = []      # (value, r, c, C, e)
    pair_bounds = []    # (bound, r, c, C, best_value_of_pair)
    borderline = []
    capped = []
    npairs_explored = 0
    total_pops = 0
    for idx, (ub0, r, c, C) in enumerate(roots):
        if ub0 <= tau:
            # all remaining pairs: root bound <= tau
            rest_max = ub0
            break
        npairs_explored += 1
        pair_best = -1e9; pair_best_e = None
        leaf_max = -1e9
        stack = [(tuple([0] * r), tuple([None] * r))]
        pops = 0
        while stack:
            lo, hi = stack.pop()
            pops += 1
            dlo = delta_at(r, c, C, lo)
            if dlo >= K + EPS:
                continue
            if abs(dlo - K) <= EPS:
                borderline.append((r, c, C, lo, dlo))
            N = evalf(r, c, lo)
            v = math.log(s3(N)) / L2 - dlo
            if v > pair_best:
                pair_best, pair_best_e = v, lo
            if v > tau:
                tau = v
            fixed = [hi[i] is not None and hi[i] == lo[i] for i in range(r)]
            if all(fixed):
                leaf_max = max(leaf_max, v)
                continue
            ub = math.log(sigma_box(r, c, lo, fixed)) / L2 - dlo
            if ub <= tau + 1e-12 or pops > maxpops:
                if pops > maxpops:
                    capped.append((r, c, C, lo, hi, ub))
                leaf_max = max(leaf_max, ub)
                continue
            # split the free coordinate with the smallest lo (round robin-like)
            free = [i for i in range(r) if not fixed[i]]
            i = min(free, key=lambda j: (lo[j], j))
            lo2 = list(lo); lo2[i] += 1
            if hi[i] is None or lo2[i] <= hi[i]:
                stack.append((tuple(lo2), hi))
            hi1 = list(hi); hi1[i] = lo[i]
            stack.append((lo, tuple(hi1)))
        total_pops += pops
        pair_bounds.append((max(leaf_max, pair_best), r, c, C, pair_best, pair_best_e))
        best_list.append((pair_best, r, c, C, pair_best_e))
    else:
        rest_max = -1e9
    res = Result()
    res.tau = tau
    res.rest_max = rest_max
    res.pair_bounds = pair_bounds
    res.best_list = sorted(best_list, key=lambda t: -t[0])
    res.borderline = borderline
    res.capped = capped
    res.nexplored = npairs_explored
    res.total_pops = total_pops
    res.nroots = len(roots)
    res.time = time.time() - t0
    return res

if __name__ == '__main__':
    k = int(sys.argv[1]); mode = sys.argv[2]
    K = k * 0.99
    pairs = pickle.load(open('S%d_%s.pkl' % (k, mode), 'rb'))
    res = run(pairs, K)
    U = max([b[0] for b in res.pair_bounds] + [res.rest_max])
    print('k=%d mode=%s pairs=%d explored=%d pops=%d time=%.1fs' % (k, mode, res.nroots, res.nexplored, res.total_pops, res.time))
    print('global upper bound U = %.12f   (max root bound of unexplored pairs %.12f)' % (U, res.rest_max))
    print('max attained A = %.12f' % res.best_list[0][0])
    print('capped boxes:', len(res.capped), ' borderline points:', len(res.borderline))
    for b in res.best_list[:12]:
        v, r, c, C, e = b
        print('  %.12f  r=%d coeffs=%s C=%d e=%s N=%d' % (v, r, c, C, e, evalf(r, c, e)))
    pickle.dump({'U': U, 'best': res.best_list[:200], 'pb': sorted(res.pair_bounds, key=lambda t: -t[0])[:200],
                 'capped': res.capped, 'borderline': res.borderline}, open('res%d_%s.pkl' % (k, mode), 'wb'))
