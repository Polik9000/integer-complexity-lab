"""Generate S_{k,alpha}, alpha = delta(2), by the constructive proof of
Theorem 4.10 of Altman arXiv:1310.2894 (which uses Theorem 2.9 = AZ Thm 4.4),
with pruning steps that keep the invariant

    (INV_k)  every N in B_{k alpha} is efficiently 3-represented by some
             pair of S_k.

The proof of Thm 4.10 only uses (INV_i) for i <= k to get (INV_{k+1}) for
the set built by rules (1)-(5); hence any pruning that preserves (INV_k) at
each level is sound.  Key fact: if (f,C) efficiently 3-represents N at n
then delta(N) = delta_{f,C}(n), and delta_{f,C} is increasing in each
exponent (TCS Prop 2.14).  Rules (each keeps INV_k):
  R1  some expression for the same polynomial (tree cost, TCS Prop 3.23, or
      the NF tree) costs < C  =>  (f,C) represents nothing efficiently
      (Prop 4.5 applied to the cheaper pair).
  R2  constant (c,C): keep iff C = ||c||, c a leader, delta(c) < k alpha
      (beyond the table: drop only if a factorisation shows C > ||c|| or
      ||c/3|| <= C-3).
  T   truncation to s = k alpha (TCS Prop 4.1, Cor 4.7, Thm 4.8): the
      truncations exactly cover {n : delta_{f,C}(n) < s}.  (Subsumes the
      test delta_{f,C}(0,..,0) >= k alpha  =>  drop.)
  R4  f = 3G with (G, C-3) valid  =>  every efficient N has
      ||N|| = ||N/3|| + 3, not a leader.  (Removes rules (3), (5) with v=3.)
  R5  root leaf (w, edge c), 3 | w+c, cost(f|_{x=1}/3) <= C-3  =>  leaders
      need exponent n_x >= 1; replace w by 3w and C by C+3.
  D1  equal NF (same polynomial up to renaming): keep the cheapest.
  D2  f = leaf 3-substitution of kept g with C_f >= C_g + 3 sum(m): g covers
      everything f covers; acyclic since the degree drops.
Theorem 2.9(2) is used in the sharper form
  delta_{f,C}(0) + ||b|| < (k+1) alpha + 3 log3 2
(valid since delta(a) = delta_{f,C}(n) >= delta_{f,C}(0)).
"""
import math
import sys
import time
from math import gcd

from ldp import (ALPHA, LOG3_2, Table, defect_cmp_kalpha, defect_lt_kalpha,
                 leader, nf_of_tree, nf_tree, t_const, t_cost, t_degree,
                 t_eval1, t_lead, t_leaf_paths, t_lin, t_mul, t_subst_all_leaves,
                 t_subst_leaf, fmt)


def E(n):
    """Largest number of complexity n (n >= 1)."""
    if n == 1:
        return 1
    q, r = divmod(n, 3)
    return {0: 3 ** q, 1: 4 * 3 ** (q - 1), 2: 2 * 3 ** q}[r]


def truncate(t, C, lt, le, memo):
    """TCS Thm 4.8 (arXiv:1603.06122): finite set of truncations (g, D) of
    (t, C) whose 3-represented exponent sets exactly cover
    {n : delta_{t,C}(n) < s}; each has delta(g, D) <= s (strict for
    constants).  lt(C, v) / le(C, v) decide C - 3 log3 v < s / <= s."""
    key = (t, C)
    r = memo.get(key)
    if r is not None:
        return r
    if not t[1]:
        r = [(t, C)] if lt(C, t[0]) else []
    elif le(C, t_lead(t)):                          # delta(f, C) <= s: keep
        r = [(t, C)]
    else:
        leaves = t_leaf_paths(t)
        nl = len(leaves)
        Kb = 0              # Cor 4.7: smallest K with delta(K+1 on leaves) >= s
        while lt(C + 3 * (Kb + 1) * nl, t_eval1(t_subst_all_leaves(t, Kb + 1))):
            Kb += 1
        seen = set()
        r = []
        for p in leaves:
            for m in range(Kb + 1):
                g = t_subst_leaf(t, p, m)
                for q in truncate(g, C + 3 * m, lt, le, memo):
                    if q not in seen:
                        seen.add(q)
                        r.append(q)
    memo[key] = r
    return r


class Builder:
    def __init__(self, tab, D2=True, leafrule=True, trunc=True, verbose=True):
        self.tab = tab
        self.cx = tab.get
        self.D2 = D2
        self.leafrule = leafrule
        self.trunc = trunc
        self.verbose = verbose
        self.S = {}           # k -> list of (tree, C, nf)
        self._ub = {}
        self.stats = {}
        self.Balpha = self.compute_Balpha()
        self.Talpha = self.compute_Talpha()

    # ------------------------------------------------------------ ingredients
    def compute_Balpha(self):
        # AZ Prop 5.3: B_{delta(2)} = {3}.  Cross-check on the table for
        # small n (all leaders n <= 10^5 with delta(n) < delta(2)).
        found = [n for n in range(1, 10 ** 5)
                 if leader(n, self.tab) and defect_lt_kalpha(self.tab(n), n, 1)]
        assert found == [3], found
        return [3]

    def is_solid(self, b):
        c = self.tab(b)
        return all(self.tab(a) + self.tab(b - a) > c for a in range(1, b // 2 + 1))

    def m_irreducible(self, n):
        c = self.tab(n)
        return all(not (n % u == 0 and self.tab(u) + self.tab(n // u) == c)
                   for u in range(2, int(math.isqrt(n)) + 1))

    def compute_Talpha(self):
        # AZ Def 4.3 / arXiv:1310.2894 Defs 2.8: 1 together with the
        # m-irreducible n with 1/(n-1) > 3^((1-alpha)/3) - 1 that do not
        # satisfy ||n|| = ||n-b|| + ||b|| for a solid b with 1 < b <= n/2.
        bound = 1 / (3 ** ((1 - ALPHA) / 3) - 1) + 1     # n < bound
        assert abs(bound - round(bound)) > 1e-6
        T = [1]
        for n in range(2, math.ceil(bound)):
            if not self.m_irreducible(n):
                continue
            if any(self.is_solid(b) and self.tab(n) == self.tab(n - b) + self.tab(b)
                   for b in range(2, n // 2 + 1)):
                continue
            T.append(n)
        assert T == [1, 2, 3], T      # AZ Sec. 5.4: T_{delta(2)} = {1,2,3}
        return T

    def solids_upto_cost(self, cmax):
        out = []
        for b in range(1, E(cmax) + 1):
            if self.tab(b) <= cmax and self.is_solid(b):
                out.append(b)
        return out

    # ------------------------------------------------------------ pruning
    def ub_cost(self, n):
        """||n|| if in the table, else an upper bound min(||a|| + ||n/a||)
        over factorisations with both factors in the table (None if none)."""
        if self.tab.has(n):
            return self.tab(n)
        if n in self._ub:
            return self._ub[n]
        # divisors from the factorisation over primes < 10^4
        m, fac, p = n, [], 2
        while p < 10 ** 4 and p * p <= m:
            while m % p == 0:
                fac.append(p)
                m //= p
            p += 1
        divs = {1}
        for q in fac:
            divs |= {d * q for d in divs}
        best = None
        for a in divs:
            if a > 1 and n // a > 1 and self.tab.has(a) and self.tab.has(n // a):
                v = self.tab(a) + self.tab(n // a)
                best = v if best is None else min(best, v)
        self._ub[n] = best
        return best

    def cost_of_label(self, w, nonleaf):
        if nonleaf and w == 1:
            return 0
        return self.cx(w)

    def normalise(self, t, C, k):
        """Apply the single-pair rules to candidate (t, C) for level k.
        Returns (t', C') to keep (covering every leader of B_{k alpha} that
        (t, C) covers), or None (covers none)."""
        while True:
            # (R1) minimal base complexity: if some expression for the same
            # polynomial is cheaper than C, (t, C) efficiently 3-represents
            # nothing (Prop 4.5).
            tc = t_cost(t, self.cx)
            if tc is not None:
                if tc < C:
                    return None
                assert tc == C, (fmt(t), tc, C)
            nf = nf_of_tree(t)
            nc = t_cost(nf_tree(nf), self.cx)
            if nc is not None and nc < C:
                return None
            K, ch = t
            if not ch:
                # (R2) constant: it 3-represents only K.
                if self.tab.has(K):
                    if not (C == self.tab(K) and leader(K, self.tab)
                            and defect_lt_kalpha(C, K, k)):
                        return None
                    return t, C
                # beyond the table: (R2') drop if a factorisation proves
                # C > ||K||, or proves ||K/3|| <= C - 3 (then K is not a
                # leader or the pair is useless); otherwise keep.
                ub = self.ub_cost(K)
                if ub is not None and ub < C:
                    return None
                if K % 3 == 0:
                    ub3 = self.ub_cost(K // 3)
                    if ub3 is not None and ub3 <= C - 3:
                        return None
                return (t, C) if defect_lt_kalpha(C, K, k) else None
            # (R3) minimum defect delta_{f,C}(0..0) must be < k alpha
            # (delta_{f,C} is nondecreasing in each exponent).
            if not defect_lt_kalpha(C, t_eval1(t), k):
                return None
            # (R4) f = 3*G with (G, C-3) a valid pair  =>  no leaders.
            if K % 3 == 0 and self.tab.has(K):
                if self.cx(K) - self.cost_of_label(K // 3, True) >= 3:
                    return None
            # (R5) root leaf (w, edge c) with f|_{x=1} = 3*G, ||G|| <= C-3:
            # every leader it covers has exponent of x >= 1, so replace
            # x -> 3x (w -> 3w) at cost C + 3.
            if self.leafrule:
                changed = False
                for idx, (sub, c) in enumerate(ch):
                    if sub[1]:
                        continue
                    w = sub[0]
                    if (w + c) % 3:
                        continue
                    G = (K * ((w + c) // 3), ch[:idx] + ch[idx + 1:])
                    gc = t_cost(G, self.cx)
                    if gc is None or gc > C - 3:
                        continue
                    t = (K, tuple(sorted(ch[:idx] + ((((3 * w), ()), c),) + ch[idx + 1:])))
                    C = C + 3
                    changed = True
                    self.stats['leafrule'] = self.stats.get('leafrule', 0) + 1
                    break
                if changed:
                    continue
            return t, C

    # ------------------------------------------------------------ generation
    def level(self, k1):
        """Build S_{k1} (k1 >= 2) from S_1..S_{k1-1}."""
        k = k1 - 1
        cand = []
        if k1 == 2:
            S1 = self.S[1]
            for a in S1:
                for b in S1:
                    cand.append((t_mul(a[0], b[0]), a[1] + b[1], 'p'))
                    for c in S1:
                        cand.append((t_mul(t_mul(a[0], b[0]), c[0]), a[1] + b[1] + c[1], 'p'))
        else:
            for i in range(2, k + 1):
                j = k + 2 - i
                if j < i or j < 2 or j > k:
                    continue
                Si, Sj = self.S[i], self.S[j]
                for x, a in enumerate(Si):
                    for y, b in enumerate(Sj):
                        if i == j and y < x:
                            continue
                        cand.append((t_mul(a[0], b[0]), a[1] + b[1], 'p'))
        bmax = (k + 1) * ALPHA + 3 * LOG3_2
        solids = self.solids_upto_cost(math.floor(bmax - 1e-12))
        for (f, C, _) in self.S[k]:
            F1 = t_eval1(f)
            for b in solids:
                cb = self.tab(b)
                # delta_{f,C}(0) + ||b|| < (k+1) alpha + 3 log3 2  (exact)
                if not defect_lt_kalpha(C + cb, 2 * F1, k + 1):
                    continue
                L = t_lin(f, b)
                cand.append((L, C + cb, 'l'))
                for v in self.Balpha:
                    cand.append((t_mul(t_const(v), L), C + cb + self.tab(v), 'v'))
        for n in self.Talpha:
            cand.append((t_const(n), self.tab(n), 'T'))
            for v in self.Balpha:
                cand.append((t_const(v * n), self.tab(v * n), 'T'))
        return self.prune(cand, k1)

    # ------------------------------------------------------------ truncation
    def truncate(self, t, C, k, memo):
        return truncate(t, C, lambda c, v: defect_lt_kalpha(c, v, k),
                        lambda c, v: defect_cmp_kalpha(c, v, k) <= 0, memo)

    def prune(self, cand, k1):
        st = {'cand': len(cand)}
        best = {}
        memo = {}
        for t, C, why in cand:
            r = self.normalise(t, C, k1)
            if r is None:
                continue
            pieces = self.truncate(r[0], r[1], k1, memo) if self.trunc else [r]
            for (tp, Cp) in pieces:
                r2 = self.normalise(tp, Cp, k1)
                if r2 is None:
                    continue
                t2, C2 = r2
                nf = nf_of_tree(t2)
                o = best.get(nf)
                if o is None or C2 < o[1]:
                    best[nf] = (t2, C2, nf)
        st['after_single'] = len(best)
        S = list(best.values())
        if self.D2:
            S = self.dominance(S, k1)
        st['kept'] = len(S)
        self.stats[k1] = st
        S.sort(key=lambda p: (t_degree(p[0]), p[1], p[2]))
        return S

    # ------------------------------------------------------------ dominance
    def dominance(self, S, k1):
        """(D2) drop f if f = g(..3^m..) for a kept g (leaf 3-substitutions,
        i.e. a truncation of g) with C_f >= C_g + 3*sum(m): then every N
        that (f, C_f) efficiently 3-represents is efficiently 3-represented
        by (g, C_g) (Prop 4.5 squeezes ||N|| between C_g + 3 sum and C_f + 3
        sum).  Specialisation strictly lowers the degree, so the relation is
        acyclic and dropping every dominated pair keeps all maximal ones."""
        by_nf = {p[2]: p for p in S}
        maxF1 = {}
        for p in S:
            d = t_degree(p[0])
            maxF1[d] = max(maxF1.get(d, 0), t_eval1(p[0]))
        dominated = set()
        for g in S:
            if not g[0][1]:
                continue
            stack = [(g[0], g[1])]
            seen = {(g[0], g[1])}
            while stack:
                t, D = stack.pop()
                for p in t_leaf_paths(t):
                    m = 0
                    while True:
                        t2 = t_subst_leaf(t, p, m)
                        d2 = t_degree(t2)
                        if t_eval1(t2) > maxF1.get(d2, 0) and all(
                                t_eval1(t2) > maxF1.get(j, 0) for j in range(d2 + 1)):
                            break
                        D2 = D + 3 * m
                        nf2 = nf_of_tree(t2)
                        f = by_nf.get(nf2)
                        if f is not None and f[1] >= D2:
                            dominated.add(nf2)
                        if (t2, D2) not in seen and t2[1]:
                            seen.add((t2, D2))
                            stack.append((t2, D2))
                        m += 1
        return [p for p in S if p[2] not in dominated]

    def run(self, K):
        self.S[1] = [(t_const(3), 3, nf_of_tree(t_const(3)))]
        self.stats[1] = {'kept': 1}
        for k1 in range(2, K + 1):
            t0 = time.time()
            self.S[k1] = self.level(k1)
            if self.verbose:
                print('k=%2d  |S_k|=%6d  %s  %.1fs' % (k1, len(self.S[k1]), self.stats[k1],
                                                    time.time() - t0), flush=True)
        return self.S


if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    flags = dict(a.split('=') for a in sys.argv[2:])
    b = Builder(Table(), D2=flags.get('D2', '1') == '1', trunc=flags.get('trunc', '1') == '1',
                leafrule=flags.get('leaf', '1') == '1')
    b.run(K)
    for p in b.S[K]:
        print(fmt(p[0]), ':', p[1])
