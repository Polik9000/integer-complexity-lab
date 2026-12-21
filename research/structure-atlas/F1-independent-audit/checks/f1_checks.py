#!/usr/bin/env python3
"""F1 audit: numerical sanity checks of intermediate claims of PROOF.md (Atlas E, SHA 6dfb0af).

Written for the F1 audit independently of the Atlas E checks (which were not read).
Every check below is a FINITE check. It can refute a claim (counterexample) but it
proves nothing asymptotic. Evidence status of each passing check: OBSERVATION /
COMPUTATIONALLY VERIFIED for the finite range stated, never PROVEN.

Usage:
    python3 f1_checks.py TABLE.bin [section ...]
TABLE.bin: bytes C(0..N) produced by ctable.c (byte n = C(n)).
Sections: digits, recurrence, ties, powerplus, planning, construction, insertion, single
(default: all).
"""
import json
import math
import random
import sys
from functools import lru_cache
from itertools import product

import numpy as np

LOG3 = math.log(3.0)
E = 2 - 3 * math.log(2) / LOG3          # e = 2 - 3 log_3 2
TOL = 1e-9

C_TAB = None
NMAX = 0


def C(n):
    if n < 1 or n > NMAX:
        raise ValueError(f"C({n}) outside table")
    return int(C_TAB[n])


_POW3 = {}


def _p3(k):
    if k not in _POW3:
        _POW3[k] = 3 ** k
    return _POW3[k]


def digits3_fixed(n, width):
    """Exactly `width` base-3 digits of n < 3^width, least significant first
    (divide and conquer, subquadratic in practice)."""
    if width <= 64:
        d = []
        for _ in range(width):
            n, r = divmod(n, 3)
            d.append(r)
        return d
    half = width // 2
    hi, lo = divmod(n, _p3(half))
    return digits3_fixed(lo, half) + digits3_fixed(hi, width - half)


def digits3(n):
    if n == 0:
        return []
    width = 1
    while _p3(width) <= n:
        width *= 2
    d = digits3_fixed(n, width)
    while d and d[-1] == 0:
        d.pop()
    return d


def s3(n):
    if n < 3 ** 40:
        s = 0
        while n:
            s += n % 3
            n //= 3
        return s
    return sum(digits3(n))


def nu3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def stable_info(n):
    """Return (C_* estimate, K estimate, j_last) using all j with 3^j n <= NMAX.
    The minimum over the computable range is only an upper bound for C_*(n) in
    general; it is exact whenever the true K(n) lies in range (always the case
    for the small n used here, by inspection of the trajectories)."""
    best = None
    K = 0
    j = 0
    m = n
    while m <= NMAX:
        v = C(m) - 3 * j
        if best is None or v < best:
            best, K = v, j
        j += 1
        m *= 3
    return best, K, j - 1


def divisors(n):
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


# ---------------------------------------------------------------- section: digits
def check_digits(out):
    """Digit lemma, defect gap and s <= C on the whole table, in chunks."""
    chunk = 10_000_000
    viol_weight = viol_gap = viol_sC = 0
    eq_sC = []
    worst_margin = float("inf")
    n0 = 1
    while n0 <= NMAX:
        n1 = min(NMAX, n0 + chunk - 1)
        n = np.arange(n0, n1 + 1, dtype=np.int64)
        c = C_TAB[n0:n1 + 1].astype(np.float64)
        s = np.zeros_like(n)
        m = n.copy()
        while True:
            nz = m > 0
            if not nz.any():
                break
            s += m % 3
            m //= 3
        delta = c - 3 * np.log(n.astype(np.float64)) / LOG3
        # digit lemma: s <= 2^(delta/e)  <=>  log2 s <= delta/e
        margin = delta / E - np.log2(s.astype(np.float64))
        worst_margin = min(worst_margin, float(margin.min()))
        viol_weight += int((margin < -TOL).sum())
        # defect gap: delta >= e unless n is a positive power of 3
        is_pow3 = (s == 1) & (n > 1)
        viol_gap += int(((delta < E - TOL) & ~is_pow3).sum())
        # s <= C, equality only at 1, 2
        viol_sC += int((s > c).sum())
        eq = n[(s == c)]
        eq_sC.extend(int(x) for x in eq[:10])
        n0 = n1 + 1
    out["digits"] = {
        "range": f"1..{NMAX}",
        "digit_lemma_violations": viol_weight,
        "digit_lemma_min_margin_(delta/e - log2 s)": worst_margin,
        "defect_gap_violations": viol_gap,
        "s_gt_C_violations": viol_sC,
        "s_eq_C_at": eq_sC,
    }


# ---------------------------------------------------------------- recurrence F
class FEval:
    """F(a,b) of Theorem A for ordinary complexity, evaluated exactly by
    branch and bound over the recurrence.

    Bounds used (both re-proved in the audit, PROOF-CHECK.md section 4):
      * F(a',b') >= C_*(a')            (lower bound of (1));
      * F(a',b') <= C_*(a') + s(b')    (the pure path: subtract units, divide by 3).
    Add x is only tried when C(x) + C_*(a') can still beat the incumbent; since
    C(x) >= 3 log_3 x this bounds x.  C_* is taken from the table (stable_info)."""

    def __init__(self):
        self.exact = {}
        self.lower = {}
        self.cstar = {}

    def Cstar(self, a):
        if a not in self.cstar:
            self.cstar[a] = stable_info(a)[0]
        return self.cstar[a]

    def F(self, a, b):
        cs = self.Cstar(a)
        v = self._G(a, b, cs + s3(b))
        assert v is not None
        return v

    def _G(self, a, b, bud):
        """min path cost from (a,b) if it is <= bud, else None (exact memo + lower bounds)."""
        key = (a, b)
        if key in self.exact:
            v = self.exact[key]
            return v if v <= bud else None
        if self.lower.get(key, -1) > bud:
            return None
        cs = self.Cstar(a)
        if b == 0:
            self.exact[key] = cs
            return cs if cs <= bud else None
        if cs > bud:
            self.lower[key] = max(self.lower.get(key, -1), cs)
            return None
        pure = cs + s3(b)                 # achievable (pure path)
        target = min(bud, pure - 1)       # look for paths of cost <= target
        found = None
        # additions: need C(x) + C_*(a) <= target, and C(x) >= 3 log_3 x
        x = 1
        while x <= b and 3 * math.log(x) / LOG3 + cs <= target + 1e-12:
            cx = C(x)
            if cx + cs <= target:
                r = self._G(a, b - x, target - cx)
                if r is not None:
                    found = cx + r
                    target = found - 1
            x += 1
        # multipliers d = 3^r u, 3 !| u, u | a, d | b, d >= 2
        r_max = nu3(b)
        b3free = b // 3 ** r_max
        for u in divisors(math.gcd(a, b3free)):
            if u % 3 == 0:
                continue
            for r in range(0, r_max + 1):
                d = 3 ** r * u
                if d < 2:
                    continue
                price = C(d) - 3 * r
                if price + self.Cstar(a // u) <= target:
                    rr = self._G(a // u, b // d, target - price)
                    if rr is not None:
                        found = price + rr
                        target = found - 1
        if found is not None:
            self.exact[key] = found       # every branch that could beat it was searched
            return found
        if pure <= bud:
            self.exact[key] = pure        # nothing cheaper than the pure path exists
            return pure
        self.lower[key] = max(self.lower.get(key, -1), bud + 1)
        return None

    def labels(self, a, b):
        """All minimizing labels at (a,b), b>0: ('add', x) or ('mul', d)."""
        target = self.F(a, b)
        labs = []
        for x in range(1, b + 1):
            if C(x) + self.F(a, b - x) == target:
                labs.append(("add", x))
        r_max = nu3(b)
        b3free = b // 3 ** r_max
        for u in divisors(math.gcd(a, b3free)):
            if u % 3 == 0:
                continue
            for r in range(0, r_max + 1):
                d = 3 ** r * u
                if d >= 2 and C(d) - 3 * r + self.F(a // u, b // d) == target:
                    labs.append(("mul", d))
        return sorted(labs)


def check_recurrence(out, amax=60, bmax=60):
    """Theorem A: C(a 3^k + b) - 3k = F(a,b) for large k; and the
    whole-trajectory form L_j(N) - 3k = F(a, 3^j b)."""
    fe = FEval()
    n_pairs = 0
    eventually_equal = 0
    not_stabilised = []
    onsets = []
    traj_checked = traj_bad = 0
    above_F, below_at_last = [], 0
    for a in range(1, amax + 1):
        for b in range(1, bmax + 1):
            n_pairs += 1
            Fab = fe.F(a, b)
            ks = []
            k = 0
            while a * 3 ** k + b <= NMAX:
                ks.append(k)
                k += 1
            vals = [C(a * 3 ** k + b) - 3 * k for k in ks]
            above_F.extend((a, b, k, v) for k, v in zip(ks, vals) if k >= 6 and v > Fab)
            eq = [v == Fab for v in vals]
            if not eq[-1] and vals[-1] < Fab:
                below_at_last += 1
            if eq[-1]:
                eventually_equal += 1
                k0 = len(eq)
                while k0 > 0 and eq[k0 - 1]:
                    k0 -= 1
                onsets.append(k0)
            else:
                not_stabilised.append((a, b, Fab, C(a * 3 ** ks[-1] + b) - 3 * ks[-1], ks[-1]))
            # trajectory: largest k with at least 4 triplings in range
            for k in ks[::-1]:
                N = a * 3 ** k + b
                if N * 27 <= NMAX:
                    j = 0
                    while N * 3 ** j <= NMAX:
                        traj_checked += 1
                        if C(N * 3 ** j) - 3 * j - 3 * k != fe.F(a, 3 ** j * b):
                            traj_bad += 1
                        j += 1
                    break
    out["recurrence"] = {
        "pairs": f"1<=a<={amax}, 1<=b<={bmax}",
        "n_pairs": n_pairs,
        "equal_at_largest_k_in_table": eventually_equal,
        "not_equal_at_largest_k_(a,b,F,C-3k,k)": not_stabilised[:20],
        "n_not_equal_at_largest_k": len(not_stabilised),
        "of_which_strictly_below_F": below_at_last,
        "upper_bound_violations_C-3k>F_for_k>=6": len(above_F),
        "trajectory_1_17": [C(3 ** k + 17) - 3 * k for k in range(0, 18)],
        "max_observed_onset_k": max(onsets) if onsets else None,
        "onset_histogram": {str(v): onsets.count(v) for v in sorted(set(onsets))},
        "trajectory_points_checked": traj_checked,
        "trajectory_mismatches_(includes_pre_onset_k)": traj_bad,
    }
    return fe


def optimal_roots(N):
    """All unordered optimal root operations of N from the table."""
    c = C(N)
    roots = []
    for d in divisors(N):
        if 2 <= d and d * d <= N and C(d) + C(N // d) == c:
            roots.append(("mul", d))
    x = 1
    while 2 * x <= N:
        # C(x)+C(N-x) >= 3 log_3(x(N-x)) is increasing in x on [1, N/2]
        if 3 * math.log(x * (N - x)) / LOG3 > c + 1e-9:
            break
        if C(x) + C(N - x) == c:
            roots.append(("add", x))
        x += 1
    return sorted(roots)


def check_ties(out, fe, amax=20, bmax=20):
    """Tie statement of Theorem A at the largest k in the table."""
    agree = disagree = 0
    bad = []
    for a in range(1, amax + 1):
        for b in range(1, bmax + 1):
            k = 0
            while a * 3 ** (k + 1) + b <= NMAX:
                k += 1
            N = a * 3 ** k + b
            if C(N) - 3 * k != fe.F(a, b):
                continue  # onset not reached in table
            if optimal_roots(N) == fe.labels(a, b):
                agree += 1
            else:
                disagree += 1
                bad.append((a, b, k))
    out["ties"] = {"pairs_with_onset_reached": agree + disagree, "agree": agree,
                   "disagree": disagree, "examples": bad[:10]}


def check_powerplus(out, cmax=400):
    """Section 4: C(3^l + c) = 3l + s(c) eventually; stability; gamma growth."""
    bad = []
    onset = {}
    for c in range(1, cmax + 1):
        ls = [l for l in range(0, 40) if 3 ** l + c <= NMAX]
        eq = [C(3 ** l + c) - 3 * l == s3(c) for l in ls]
        if not eq[-1]:
            bad.append(c)
        else:
            k0 = len(eq)
            while k0 > 0 and eq[k0 - 1]:
                k0 -= 1
            onset[c] = ls[k0] if k0 < len(ls) else None
    above = sum(1 for c in range(1, cmax + 1) for l in range(0, 40)
                if 3 ** l > c and 3 ** l + c <= NMAX and C(3 ** l + c) - 3 * l > s3(c))
    below = sum(1 for c in bad if C(3 ** max(l for l in range(40) if 3 ** l + c <= NMAX) + c)
                - 3 * max(l for l in range(40) if 3 ** l + c <= NMAX) < s3(c))
    out["powerplus"] = {"c_range": f"1..{cmax}", "not_equal_at_largest_l": bad,
                        "n_not_equal": len(bad), "of_which_below_s(c)": below,
                        "upper_bound_violations_(3^l>c)": above,
                        "max_onset_l": max(v for v in onset.values() if v is not None)}


# ---------------------------------------------------------------- planning (section 7)
def drops_from_traj(vals):
    """vals[j] = L_j - const for j = 0..J; return list of (index, size)."""
    return [(j, vals[j - 1] - vals[j]) for j in range(1, len(vals)) if vals[j - 1] != vals[j]]


def insert(old_drops, Ca, Delta_a, S, Ct, h, J):
    """Formula (4) as an oracle: old_drops = chronological list of (index, size) of a.
    Returns new trajectory values for j = 0..J (with C_*(a) = Ca - Delta_a)."""
    drop_at = dict(old_drops)
    cord, run = [], []
    cur = Ca
    for v in range(J + 1):
        if v > 0:
            cur = cur + 3 - drop_at.get(v, 0)      # C(3^v a) = C(3^{v-1} a) + 3 - d_v(a)
        cord.append(cur)
        run.append(cur if v == 0 else min(run[-1], cur))
    first = Ca - Delta_a + S
    return [first if j < h else min(first, 1 + Ct + run[j - h]) for j in range(J + 1)]


def plan(target):
    """target: chronological list of (h, G): drop of size G at distance h from previous.
    Runs the reverse plan of section 7 with the oracle (4); returns final drop list."""
    R = len(target)
    # reverse numbering: chronological (h_R,G_R),...,(h_1,G_1)
    hs = {R - idx: h for idx, (h, G) in enumerate(target)}
    Gs = {R - idx: G for idx, (h, G) in enumerate(target)}
    drops = []          # drops of a_0: stable
    Delta = 0
    Ca = 100            # arbitrary base
    for i in range(1, R + 1):
        g = Gs[i] + 3 * (R - i) * hs[i]
        D_prev = sum(Gs[l] + 3 * (R - i + 1) * hs[l] for l in range(1, i))
        assert D_prev == Delta, (D_prev, Delta)
        # choose S, C(t) with S - 1 - C(t) - Delta = g (any split works for the oracle)
        Ct = 7
        S = g + 1 + Ct + Delta
        J = sum(hs.values()) + 5
        vals = insert([(idx, f) for (idx, f) in drops], Ca, Delta, S, Ct, hs[i], J)
        new = drops_from_traj(vals)
        Ca = vals[0]
        Delta = sum(f for (_, f) in new)
        drops = new
        # stage-i prediction: entries l = i..1 with waits h_l, sizes G_l + 3(R-i)h_l
        pred, pos = [], 0
        for l in range(i, 0, -1):
            pos += hs[l]
            pred.append((pos, Gs[l] + 3 * (R - i) * hs[l]))
        if drops != pred:
            return None, (i, drops, pred)
    return drops, None


def check_planning(out, trials=4000, seed=1):
    rnd = random.Random(seed)
    exhaustive = bad = 0
    examples = []
    for R in range(1, 4):
        for hs in product(range(1, 4), repeat=R):
            for Gs in product(range(1, 5), repeat=R):
                target = list(zip(hs, Gs))
                res, err = plan(target)
                exhaustive += 1
                want, pos = [], 0
                for (h, G) in target:
                    pos += h
                    want.append((pos, G))
                if res != want:
                    bad += 1
                    examples.append((target, err))
    rand_bad = 0
    for _ in range(trials):
        R = rnd.randint(1, 7)
        target = [(rnd.randint(1, 6), rnd.randint(1, 30)) for _ in range(R)]
        res, err = plan(target)
        want, pos = [], 0
        for (h, G) in target:
            pos += h
            want.append((pos, G))
        if res != want:
            rand_bad += 1
            examples.append((target, err))
    out["planning"] = {"exhaustive_lists": exhaustive, "exhaustive_failures": bad,
                       "random_lists": trials, "random_failures": rand_bad,
                       "examples": examples[:5]}


# ---------------------------------------------------------------- construction (section 8)
def U(q):
    return (3 ** q - 1) // 2


def construct(target, m=None, extra=0, rnd=None):
    """Sections 8.1-8.2 with explicit integers. Checks only digit/arithmetic claims
    (stability of t_i and the complexity statements are NOT checked here)."""
    R = len(target)
    hs = {R - idx: h for idx, (h, G) in enumerate(target)}
    Gs = {R - idx: G for idx, (h, G) in enumerate(target)}
    H = sum(hs.values())
    Q = {R: 1}
    for i in range(R, 0, -1):
        Q[i - 1] = hs[i] + Q[i] + 3
    g = {i: Gs[i] + 3 * (R - i) * hs[i] for i in range(1, R + 1)}
    D = {0: 0}
    for i in range(1, R + 1):
        D[i] = sum(Gs[l] + 3 * (R - i) * hs[l] for l in range(1, i + 1))

    def formal(m):
        M = (2 ** R + 2) * m
        W = {0: m + Q[0] + 2}
        z, eps, S, p, r = {}, {}, {}, {}, {}
        for i in range(1, R + 1):
            h = hs[i]
            num0 = W[i - 1] - D[i - 1] - g[i] - 2 * h
            cands = [e for e in (0, 1, 2) if (num0 - 2 * e) % 3 == 0]
            assert len(cands) == 1
            eps[i] = cands[0]
            z[i] = (num0 - 2 * eps[i]) // 3
            p[i] = h + Q[i]
            r[i] = U(h) + (3 ** eps[i] - 1) * 3 ** p[i]
            S[i] = W[i - 1] + 1 - h
            W[i] = W[i - 1] + S[i]
        return M, W, z, eps, S, p, r

    if m is None:
        m = 1
        while True:
            M, W, z, eps, S, p, r = formal(m)
            zs = [z[i] for i in range(1, R + 1)]
            ok = all(S[i] > 0 for i in S) and all(zz > 0 for zz in zs)
            ok = ok and Q[0] + H < zs[0] and all(zs[i] < zs[i + 1] for i in range(R - 1)) and zs[-1] < M - H
            if ok:
                break
            m += 1
    M, W, z, eps, S, p, r = formal(m)
    report = {"m": m, "problems": []}
    prob = report["problems"]
    for i in range(1, R + 1):
        assert s3(r[i]) == hs[i] + 2 * eps[i]
        # identity (5) with C(t_i) := 3 z_i + h_i + 2 eps_i
        if S[i] - 1 - (3 * z[i] + hs[i] + 2 * eps[i]) - D[i - 1] != g[i]:
            prob.append(("identity5", i))
    c = U(Q[0]) + 1 + 3 ** M * U(m)
    ell = M + m + 1 + (rnd.randint(0, extra) if rnd else 0)
    a = 3 ** ell + c
    if s3(a) != W[0]:
        prob.append(("W0", s3(a), W[0]))
    for i in range(1, R + 1):
        h = hs[i]
        t = 3 ** z[i] + r[i]
        da = digits3(a)
        if len(da) > z[i] and da[z[i]] != 0:
            prob.append(("digit_z_nonzero", i))
        low = a % 3 ** Q[i - 1]
        if low != U(Q[i - 1]) + 1:
            prob.append(("lowblock_before", i))
        if not a > t:
            prob.append(("a_le_t", i))
        if (a + t) % 3 ** h != 0:
            prob.append(("not_divisible", i))
            break
        # carries in a + t: (s(a)+s(t)-s(a+t))/2 should be h + eps
        carries = (s3(a) + s3(t) - s3(a + t)) // 2
        if carries != h + eps[i]:
            prob.append(("carries", i, carries, h + eps[i]))
        b = (a + t) // 3 ** h
        if s3(b) != S[i]:
            prob.append(("S", i, s3(b), S[i]))
        if b % 3 == 0:
            prob.append(("3|b", i))
        if not (0 < b < a):
            prob.append(("b_range", i))
        k = max(M + H + 1, Q[i] + 1)
        while 3 ** k <= b:
            k += 1
        if rnd:
            k += rnd.randint(0, extra)
        a_new = a * 3 ** k + b
        if s3(a_new) != W[i]:
            prob.append(("W", i, s3(a_new), W[i]))
        if a_new % 3 ** Q[i] != U(Q[i]) + 1:
            prob.append(("lowblock_after", i))
        if a_new % 3 == 0:
            prob.append(("3|a", i))
        a = a_new
    report["digits_of_final_a"] = len(digits3(a))
    return report


def check_construction(out, seed=2):
    rnd = random.Random(seed)
    total = fails = 0
    examples = []
    for R in range(1, 4):
        for hs in product(range(1, 4), repeat=R):
            for Gs in product(range(1, 4), repeat=R):
                rep = construct(list(zip(hs, Gs)))
                total += 1
                if rep["problems"]:
                    fails += 1
                    examples.append((list(zip(hs, Gs)), rep))
    # a_i is roughly a_{i-1}^2 (3^{k_i} > b_i ~ a_{i-1}), so digits double per stage;
    # R <= 4 keeps the integers below ~10^5 ternary digits.
    for _ in range(60):
        R = rnd.randint(1, 4)
        target = [(rnd.randint(1, 4), rnd.randint(1, 15)) for _ in range(R)]
        m0 = construct(target)["m"]
        for mm in (m0, m0 + rnd.randint(1, 20)):
            rep = construct(target, m=mm, extra=7, rnd=rnd)
            total += 1
            if rep["problems"]:
                fails += 1
                examples.append((target, rep))
    out["construction"] = {"runs": total, "runs_with_problems": fails, "examples": examples[:5]}


# ---------------------------------------------------------------- insertion lemma (section 6)
def gamma(a, fe):
    """gamma(a) with C_* estimated from the table (upper bounds for C_*; see stable_info)."""
    best = None
    for d in divisors(a):
        if 1 < d < a and d * d <= a:
            v = fe.Cstar(d) + fe.Cstar(a // d) - fe.Cstar(a)
            if best is None or v < best:
                best = v
    return best if best is not None else math.inf


def check_insertion(out, fe, budget=60):
    """Search small parameter sets (h,t,a) that satisfy ALL hypotheses of section 6
    (gamma and C_* evaluated from the table) and compare F(a, 3^j b) with (4)."""
    results = []
    tested = 0
    for t in (2, 5, 7, 8, 10):
        cs, K, _ = stable_info(t)
        if K != 0:
            continue
        for h in (1, 2):
            # a = 3^L + c with small c, a = -t mod 3^h
            for L in range(5, 13):
                for c in range(1, 3 ** h * 6):
                    a = 3 ** L + c
                    if a % 3 == 0 or (a + t) % 3 ** h:
                        continue
                    b = (a + t) // 3 ** h
                    S, W = s3(b), s3(a)
                    B = -(-S // 3)
                    if not (a > 3 ** B and a >= t * 3 ** (B + (W * S) // 2)):
                        continue
                    if a * 3 ** 5 > NMAX:
                        continue
                    g = gamma(a, fe)
                    if not g > S:
                        continue
                    tested += 1
                    cstar_a = fe.Cstar(a)
                    ok = True
                    rows = []
                    j = 0
                    while 3 ** j * b <= NMAX and j <= h + 4:
                        lhs = fe.F(a, 3 ** j * b)
                        inner = [C(3 ** v * a) for v in range(0, j - h + 1) if 3 ** v * a <= NMAX]
                        rhs = min([cstar_a + S] + ([1 + C(t) + min(inner)] if inner else []))
                        rows.append((j, lhs, rhs))
                        ok = ok and lhs == rhs
                        j += 1
                    results.append({"t": t, "h": h, "a": a, "b": b, "S": S, "W": W,
                                    "gamma>=": g, "ok": ok, "rows": rows})
                    if tested >= budget:
                        break
                if tested >= budget:
                    break
            if tested >= budget:
                break
        if tested >= budget:
            break
    out["insertion"] = {"parameter_sets": tested,
                        "failures": [r for r in results if not r["ok"]][:5],
                        "sample": results[:3]}


def check_single(out, fe):
    """Section 5 at the level of F: a = 3^l + 3^h B0 - 1, b = (a+1)/3^h."""
    res = []
    for h in (1, 2, 3):
        for G in (1, 2, 3):
            B0 = sum(3 ** i for i in range(G + 1))
            c = 3 ** h * B0 - 1
            for l in range(h + G + 1, 16):
                a = 3 ** l + c
                if a * 3 ** 4 > NMAX:
                    break
                cs, K, _ = stable_info(a)
                if K != 0:
                    continue
                if not gamma(a, fe) > G + 2:
                    continue
                b = (a + 1) // 3 ** h
                vals = []
                j = 0
                while 3 ** j * b <= NMAX and j <= h + 3:
                    vals.append(fe.F(a, 3 ** j * b) - C(a))
                    j += 1
                expect = [G + 2 if jj < h else 2 for jj in range(len(vals))]
                res.append({"h": h, "G": G, "l": l, "ok": vals == expect, "vals": vals})
                break
    out["single"] = {"cases": len(res), "failures": [r for r in res if not r["ok"]], "sample": res[:4]}


def main():
    global C_TAB, NMAX
    path = sys.argv[1]
    sections = sys.argv[2:] or ["digits", "recurrence", "ties", "powerplus", "planning",
                                "construction", "insertion", "single", "insertion_drop"]
    C_TAB = np.memmap(path, dtype=np.uint8, mode="r")
    NMAX = len(C_TAB) - 1
    sys.setrecursionlimit(100000)
    out = {"table_N": NMAX}
    fe = None
    for sec in sections:
        if sec == "digits":
            check_digits(out)
        elif sec == "recurrence":
            fe = check_recurrence(out)
        elif sec == "ties":
            fe = fe or FEval()
            check_ties(out, fe)
        elif sec == "powerplus":
            check_powerplus(out)
        elif sec == "planning":
            check_planning(out)
        elif sec == "construction":
            check_construction(out)
        elif sec == "insertion":
            fe = fe or FEval()
            check_insertion(out, fe)
        elif sec == "single":
            fe = fe or FEval()
            check_single(out, fe)
        elif sec == "insertion_drop":
            fe = fe or FEval()
            check_insertion_drop(out, fe)
        print(json.dumps({sec: out.get(sec)}, default=str), flush=True)
    return out


# ---------------------------------------------------------------- insertion with an actual drop
def check_insertion_drop(out, fe, limit=40):
    """Parameter sets for section 6 where the second score wins (g > 0), so (4)
    predicts a genuine new drop: t = 2 (stable, C(t) = 2), h = 1, sparse a with
    s(a) = W, s(b) = S, all hypotheses of section 6 checked with table values."""
    from itertools import combinations
    t, h = 2, 1
    results = []
    for W in (4, 5):
        S_target = W
        for L in range(11, 16):
            for (p, q) in combinations(range(1, L), 2):
                digs = [L, p, q] if W == 4 else None
                cands = []
                if W == 4:
                    cands = [3 ** L + 3 ** p + 3 ** q + 1]
                else:
                    cands = [2 * 3 ** L + 3 ** p + 3 ** q + 1, 3 ** L + 2 * 3 ** p + 3 ** q + 1,
                             3 ** L + 3 ** p + 2 * 3 ** q + 1]
                for a in cands:
                    if q == 1 and a // 3 % 3 == 2:
                        continue
                    if (a + t) % 3 ** h or a % 3 == 0:
                        continue
                    b = (a + t) // 3 ** h
                    S, Wa = s3(b), s3(a)
                    if S != S_target or Wa > W:
                        continue
                    B = -(-S // 3)
                    if not (a > 3 ** B and a >= t * 3 ** (B + (W * S) // 2)):
                        continue
                    if a * 27 > NMAX:
                        continue
                    cs, K, jl = stable_info(a)
                    Delta = C(a) - cs
                    g = S - 1 - C(t) - Delta
                    if g <= 0:
                        continue
                    gm = gamma(a, fe)
                    if not gm > S:
                        continue
                    rows, ok = [], True
                    j = 0
                    while 3 ** j * b <= NMAX and j <= 4:
                        lhs = fe.F(a, 3 ** j * b)
                        inner = [C(3 ** v * a) for v in range(0, j - h + 1) if 3 ** v * a <= NMAX]
                        rhs = min([cs + S] + ([1 + C(t) + min(inner)] if inner else []))
                        rows.append((j, lhs, rhs))
                        ok = ok and lhs == rhs
                        j += 1
                    drops = [rows[i - 1][1] - rows[i][1] for i in range(1, len(rows))]
                    results.append({"a": a, "b": b, "W": W, "S": S, "g": g, "Delta_a": Delta,
                                    "K_est": K, "ok": ok, "drops_F": drops})
                    if len(results) >= limit:
                        break
                if len(results) >= limit:
                    break
            if len(results) >= limit:
                break
    out["insertion_drop"] = {"parameter_sets": len(results),
                             "failures": [r for r in results if not r["ok"]][:5],
                             "with_drop_g_at_h": sum(1 for r in results if r["drops_F"][:1] == [r["g"]]),
                             "sample": results[:3]}


if __name__ == "__main__":
    main()
