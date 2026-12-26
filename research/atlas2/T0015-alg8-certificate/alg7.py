"""Algorithm 7 of Altman, "Integer complexity: algorithms and computational
results", Integers 18 (2018) A45 = arXiv:1606.03635, Sec. 6.1 -- independent
implementation written from the paper (no code from the author's programs).

Problem.  (f, C) a low-defect pair (ldp.py tree), n >= 1.  Find ALL
solutions of

        3^k n = 3^i f(3^{e_1}, ..., 3^{e_d}),      k, i, e_t >= 0,

and the minimum of the value  C + 3*sum(e) + 3i - 3k.  Only j := k - i
matters (shifting k and i together changes neither the equation nor the
value), so a solution is normalised to (e, j) with j in Z:
f(3^e) = 3^j n.  Writing n = 3^a n' (3 does not divide n') this says

        3-free part of f(3^e) == n',    and then j = v3(f(3^e)) - a.

(j >= 0: f itself 3-represents 3^j n -- Altman's Algorithm 7;  j < 0:
f-hat = f * x_{d+1} 3-represents n -- the extra brute-force loop of his
Algorithms 8/9.  Both are covered here.)  The value is
C + 3*sum(e) - 3j.

Two implementations
-------------------
solve_brute  -- Altman's Algorithm 7 literally (generalised to j < 0):
    Lemma 6.1 bounds v3(f(3^e)) <= V for all e, so f(3^e) = 3^v n' <= 3^V n';
    enumerate every e with f(3^e) <= 3^V n' (f is increasing in every
    variable, so a monotone nested loop visits exactly these) and test.
    Used as the reference in the tests.

solve        -- structural search (the one used by check_cert.py).  It
    returns exactly the same set; completeness argument:

    (P) root, 3-free target n'.  f = K * prod_i F_i with
        F_i = f_i(3^{e_i}) * 3^{x_i} + c_i  (one factor per child (T_i, c_i)
        of the root, x_i the exponent of that edge's variable).  The 3-free
        part is multiplicative, so n' = K' * prod_i D_i with D_i := (F_i)'
        (K' = 3-free part of K).  Hence every solution occurs among the
        ordered factorisations (D_1..D_r) of n'/K' -- all enumerated
        (divisors of n' by trial division; n' is small).  Moreover
        F_i = 3^{w_i} D_i with w_i = v3(F_i) <= W_i, where W_i comes from
        Lemma 6.1 applied to the polynomial f_i(z) * y + c_i (nonnegative
        integer coefficients, constant term c_i > 0); if 3 does not divide
        c_i we use the sharper W_i = max(0, Lemma61(f_i + c_i)) because for
        x_i >= 1 one has F_i = c_i (mod 3), i.e. w_i = 0, and for x_i = 0
        Lemma 6.1 applies to the polynomial f_i(z) + c_i.  So every solution
        is found by solving, for each child and each w_i in [0, W_i], the
        EXACT equation f_i(3^{e_i}) * 3^{x_i} + c_i = 3^{w_i} D_i.

    (L) exact lin equation g(3^e) * 3^x + c = F.  Then R := F - c =
        g(3^e) * 3^x > 0 and x <= v3(R); for each such x solve
        g(3^e) = R / 3^x exactly.  Finite and complete.

    (E) exact equation f_T(3^e) = N, T = (K, children).  K | N is necessary;
        M = N/K.  No child: M == 1.  One child: (L).  r >= 2 children:
        M = prod F_i with F_i >= lo_i := f_i(1,..,1) + c_i (all exponents 0
        give the minimum, by monotonicity).  Pick one pivot child; for every
        other child enumerate ALL its (e_i, x_i) with
        F_i <= M_rest / prod(lo of the still unassigned children)
        (monotone nested loop, complete for the same reason as above) and
        keep those with F_i | M_rest; the pivot then has the exact target
        M_rest / prod F_i, solved by (L).  Every solution has each F_i
        below that bound, so it is found.  No factorisation of large
        numbers is needed.

    Termination: every loop runs over a finite range (divisors, w <= W,
    x <= v3(R), values below a bound with each variable's term >= 3^m).

Each solution is re-evaluated with t_eval and asserted before it is
returned.
"""
from itertools import product as iproduct

from ldp import t_degree, t_eval, t_eval1, t_poly


# ---------------------------------------------------------------- arithmetic
def v3(n):
    assert n > 0
    a = 0
    while n % 3 == 0:
        n //= 3
        a += 1
    return a


def split3(n):
    """n = 3^a * m with 3 not dividing m; returns (a, m)."""
    a = v3(n)
    return a, n // 3 ** a


def digits3(a):
    """floor(log_3 a) + 1 for a >= 1 (number of base-3 digits)."""
    assert a >= 1
    d = 0
    while a:
        a //= 3
        d += 1
    return d


def lemma61(coeffs):
    """Altman arXiv:1606.03635 Lemma 6.1 (b = 3): for a polynomial with
    nonnegative integer coefficients and positive constant term, v3 of any
    value at powers of 3 is <= sum over the positive coefficients of
    (floor(log3 a) + 1), minus 1.  coeffs: the positive coefficients.

    Proof (re-checked from the paper).  The value is A_0 + sum_{i>=1} A_i 3^{l_i}
    (A_0 the constant term); order the other terms by increasing v3 and let
    S_i be the partial sums, D_i := sum_{j<=i} (floor(log3 A_j) + 1) - 1.
    Let h be the first i with v3(A_{i+1} 3^{l_{i+1}}) > v3(S_i) (h = s if
    none).  For i <= h:  floor(log3 S_i) <= D_i, by induction, since
    floor(log3 A_{i+1}3^{l_{i+1}}) = l_{i+1} + floor(log3 A_{i+1})
    <= v3(S_i) + floor(log3 A_{i+1}) <= floor(log3 S_i) + floor(log3 A_{i+1})
    and floor(log3(x+y)) <= max(floor log3 x, floor log3 y) + 1.  For
    i >= h all later terms have larger valuation than S_h, so v3(S_s) =
    v3(S_h) <= floor(log3 S_h) <= D_h <= D_s.  Tested in test_alg7.py."""
    cs = [a for a in coeffs if a]
    assert all(a > 0 for a in cs)
    return sum(digits3(a) for a in cs) - 1


def factorize(n):
    """Trial division (n is the 3-free part of the input, small)."""
    assert n >= 1
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_from(fac):
    ds = [1]
    for p, e in fac.items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def ordered_factorisations(M, r, divs):
    """All (D_1..D_r) of positive integers with product M (divs: a list
    containing every divisor of M)."""
    if r == 1:
        yield (M,)
        return
    for d in divs:
        if d > M:
            break
        if M % d == 0:
            for rest in ordered_factorisations(M // d, r - 1, divs):
                yield (d,) + rest


# ---------------------------------------------------------------- bounds
def lin_vbound(sub, c, cache):
    """Upper bound W on v3(f_sub(3^e) * 3^x + c) over all e, x >= 0."""
    key = (sub, c)
    w = cache.get(key)
    if w is None:
        poly, _ = t_poly(sub)
        if c % 3:
            p = dict(poly)
            p[0] = p.get(0, 0) + c                # polynomial f_sub + c (x = 0)
            w = max(0, lemma61(p.values()))        # x >= 1: value = c mod 3
        else:
            w = lemma61(list(poly.values()) + [c])  # polynomial f_sub * y + c
        cache[key] = w
    return w


# ---------------------------------------------------------------- enumeration
def enum_upto(t, X):
    """All exponent tuples e (t_eval order) with f_t(3^e) <= X, as
    (value, e).  f_t is increasing in every variable and tends to infinity
    in each, so this nested loop terminates and visits every such e."""
    r = t_degree(t)
    out = []
    vals = [1] * r
    exps = [0] * r

    def rec(i):
        if i == r:
            val = t_eval(t, iter(vals))
            if val <= X:
                out.append((val, tuple(exps)))
            return
        m = 0
        while True:
            vals[i] = 3 ** m
            exps[i] = m
            for j in range(i + 1, r):
                vals[j] = 1
                exps[j] = 0
            if t_eval(t, iter(vals)) > X:
                break
            rec(i + 1)
            m += 1
        vals[i] = 1
        exps[i] = 0

    if r == 0:
        v = t_eval(t, iter(()))
        return [(v, ())] if v <= X else []
    rec(0)
    return out


# ---------------------------------------------------------------- exact solver
class Solver:
    def __init__(self):
        self.memo = {}
        self.wcache = {}
        self.enum_memo = {}

    def lin_exact(self, sub, c, F):
        """All (e_sub, x) with f_sub(3^e_sub) * 3^x + c == F  -- step (L)."""
        R = F - c
        out = []
        if R <= 0:
            return out
        lo = t_eval1(sub)
        x = 0
        while True:
            if R < lo:
                break
            for s in self.exact(sub, R):
                out.append((s, x))
            if R % 3:
                break
            R //= 3
            x += 1
        return out

    def lin_values(self, sub, c, X):
        """All (F, e_sub + (x,)) with F = f_sub(3^e_sub) * 3^x + c <= X."""
        key = (sub, c, X)
        r = self.enum_memo.get(key)
        if r is None:
            r = enum_upto((1, ((sub, c),)), X)
            self.enum_memo[key] = r
        return r

    def exact(self, t, N):
        """All e with f_t(3^e) == N  -- step (E)."""
        key = (t, N)
        r = self.memo.get(key)
        if r is not None:
            return r
        K, ch = t
        out = []
        if N > 0 and N % K == 0:
            M = N // K
            if not ch:
                if M == 1:
                    out.append(())
            elif len(ch) == 1:
                sub, c = ch[0]
                out = [s + (x,) for s, x in self.lin_exact(sub, c, M)]
            else:
                out = self._exact_product(ch, M)
        self.memo[key] = out
        return out

    def _exact_product(self, ch, M):
        r = len(ch)
        lo = [t_eval1(sub) + c for sub, c in ch]
        pivot = max(range(r), key=lambda i: (t_degree(ch[i][0]), i))
        others = [i for i in range(r) if i != pivot]
        parts = [None] * r            # per child: exponent tuple (sub exps + (x,))
        out = []

        def rec(k, Mrest):
            if k == len(others):
                sub, c = ch[pivot]
                for s, x in self.lin_exact(sub, c, Mrest):
                    parts[pivot] = s + (x,)
                    out.append(tuple(e for p in parts for e in p))
                parts[pivot] = None
                return
            i = others[k]
            unassigned = others[k + 1:] + [pivot]
            prod_lo = 1
            for l in unassigned:
                prod_lo *= lo[l]
            bound = Mrest // prod_lo
            if bound < lo[i]:
                return
            sub, c = ch[i]
            for F, e in self.lin_values(sub, c, bound):
                if Mrest % F == 0:
                    parts[i] = e
                    rec(k + 1, Mrest // F)
            parts[i] = None

        rec(0, M)
        return out

    # ------------------------------------------------------------ step (P)
    def free(self, t, nf, divs):
        """All (e, v) with f_t(3^e) == 3^v * nf (nf 3-free, divs = divisors
        of nf)."""
        K, ch = t
        a, Kf = split3(K)
        out = []
        if nf % Kf:
            return out
        M = nf // Kf
        if not ch:
            if M == 1:
                out.append(((), a))
            return out
        for Ds in ordered_factorisations(M, len(ch), divs):
            per = []
            for (sub, c), D in zip(ch, Ds):
                lst = []
                W = lin_vbound(sub, c, self.wcache)
                for w in range(W + 1):
                    for s, x in self.lin_exact(sub, c, 3 ** w * D):
                        lst.append((s + (x,), w))
                if not lst:
                    break
                per.append(lst)
            else:
                for combo in iproduct(*per):
                    e = tuple(x for p, _ in combo for x in p)
                    out.append((e, a + sum(w for _, w in combo)))
        return out


def _finish(t, C, n, raw):
    """Normalise (e, v) to solution records, re-verifying each."""
    a, nf = split3(n)
    sols = []
    for e, v in raw:
        val = t_eval(t, iter([3 ** x for x in e]))
        assert val == 3 ** v * nf, (t, e, v, val)
        j = v - a
        assert (val == 3 ** j * n) if j >= 0 else (val * 3 ** (-j) == n)
        sols.append({'e': e, 'j': j, 'value': C + 3 * sum(e) - 3 * j})
    sols.sort(key=lambda s: (s['value'], s['j'], s['e']))
    return sols


def solve(t, C, n, solver=None, divs=None):
    """All solutions of 3^k n = 3^i f(3^e) for the pair (t, C), normalised
    to (e, j = k - i); each with value C + 3 sum(e) - 3j.  Sorted by value."""
    solver = solver or Solver()
    a, nf = split3(n)
    if divs is None:
        divs = divisors_from(factorize(nf))
    raw = set(solver.free(t, nf, divs))
    return _finish(t, C, n, raw)


def solve_brute(t, C, n):
    """Altman's Algorithm 7 literally (Lemma 6.1 bound on v3 for the whole
    polynomial, then all e with f(3^e) <= 3^V n'), generalised to j < 0."""
    a, nf = split3(n)
    poly, _ = t_poly(t)
    V = lemma61(poly.values())
    raw = set()
    for val, e in enum_upto(t, 3 ** V * nf):
        b, m = split3(val)
        if m == nf:
            raw.add((e, b))
    return _finish(t, C, n, raw)


def min_value(pairs, n):
    """Minimum value over all pairs (list of (tree, C)) and all solutions;
    returns (minimum or None, list of (pair index, solution) attaining it,
    number of pairs with at least one solution)."""
    a, nf = split3(n)
    divs = divisors_from(factorize(nf))
    best, arg, hits = None, [], 0
    for idx, (t, C) in enumerate(pairs):
        sols = solve(t, C, n, Solver(), divs)
        if not sols:
            continue
        hits += 1
        m = sols[0]['value']
        if best is None or m < best:
            best, arg = m, [(idx, s) for s in sols if s['value'] == m]
        elif m == best:
            arg.extend((idx, s) for s in sols if s['value'] == m)
    return best, arg, hits
