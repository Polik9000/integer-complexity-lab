"""T0056: all efficient-covering representations of 3^J a, a = 3^l + 3^l1 + 11 (3 <= l1 < l), with few ones.

For every pair (f, C) of a covering file (format of T0015 covering_S34.txt) we solve symbolically
    f(3^{e_1}, ..., 3^{e_d}) = 3^J (3^{p+q} + 3^p + 11),   p = l1 >= 3, q = l - l1 >= 1, e_i >= 0,
    C + 3 sum e_i <= 3(p+q) + 3J + 3,
with J = 0 (mode 'a') or J >= 1 (mode 'lead').  Output: the families of solutions (expsolve.py), each verified on sample
points, plus a brute-force cross-check of completeness on a box of small exponents.

Use (the argument in README.md):  if a is unstable, m = 3^K a (K = K(a) >= 1) is a leader with C(m) <= C(a) + 3K - 1
<= 3l + 3K + 3 and defect < 3 < 34 delta(2), so m = f(3^e) for a pair of S_34 with C(m) = C + 3 sum e (no prefactor 3^i).
Mode 'lead' lists all such representations.  Mode 'a' lists all representations of a itself with <= 3l + 3 ones, which
determines the members with C(a) <= 3l + 3.
"""
import math
import os
import sys
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
from ldp import parse_line, t_poly, fmt          # noqa: E402
from expsolve import Solver, back_substitute, fadd, fscale   # noqa: E402


def load_pairs(path):
    out = []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line:
                continue
            t, C = parse_line(line)
            poly, d = t_poly(t)
            out.append((line, t, C, poly, d))
    return out


def corner_defect_ge3(poly, d, C, bound=3):
    """True if C - 3 log3 f(1,...,1) >= bound (exact integer test 3^(C-bound) >= f(1)^3); bound = budget_extra.  The defect of the representation
    C + 3 sum e - 3 log3 f(3^e) is nondecreasing in every e_i (f multilinear with positive coefficients), so such a pair
    never represents a number with defect < 3."""
    f1 = sum(poly.values())
    return C - bound >= 0 and 3 ** (C - bound) >= f1 ** 3


def setup(poly, d, C, mode, budget_extra=3):
    """Variables: e_0..e_{d-1}, p, q, J.  Forms have length nv + 1."""
    nv = d + 3
    P, Q, J = d, d + 1, d + 2

    def unit(*idx, const=0):
        f = [0] * (nv + 1)
        for i in idx:
            f[i] += 1
        f[-1] = const
        return tuple(f)
    terms = {}
    for mask, c in poly.items():
        idx = [i for i in range(d) if (mask >> i) & 1]
        f = unit(*idx)
        terms[f] = terms.get(f, 0) + c
    for f, c in ((unit(J), -2), (unit(J, const=2), -1), (unit(J, P), -1), (unit(J, P, Q), -1)):
        terms[f] = terms.get(f, 0) + c
    cons = [unit(i) for i in range(d)]                 # e_i >= 0
    cons.append(unit(P, const=-3))                     # p >= 3
    cons.append(unit(Q, const=-1))                     # q >= 1
    cons.append(unit(J))                               # J >= 0
    # cost: 3p + 3q + 3J + budget_extra - C - 3 sum e >= 0
    f = [0] * (nv + 1)
    f[P] = f[Q] = f[J] = 3
    for i in range(d):
        f[i] = -3
    f[-1] = budget_extra - C
    cost = tuple(f)
    cons.append(cost)
    eqs = []
    if mode == 'a':
        eqs.append(unit(J))                            # J = 0
    else:
        cons.append(unit(J, const=-1))                 # J >= 1
    return nv, terms, cons, eqs, cost


def run_pair(poly, d, C, mode, budget_extra=3):
    nv, terms, cons, eqs, cost = setup(poly, d, C, mode, budget_extra)
    S = Solver(nv)
    subs = []
    for eq in eqs:
        r = S.apply_eq(eq, cons, terms, subs)
        if r is None:
            return S, [], nv, cost
        cons, terms, subs = r
    fams = S.solve(cons, terms, subs)
    return S, fams, nv, cost


def symbolic_values(subs, nv):
    """Each variable as an affine form in the free variables."""
    x = {}
    elim = {j for j, _ in subs}
    for j in range(nv):
        if j not in elim:
            f = [0] * (nv + 1)
            f[j] = 1
            x[j] = tuple(f)
    for j, eq in reversed(subs):
        acc = [0] * (nv + 1)
        acc[-1] = eq[-1]
        acc = tuple(acc)
        for i in range(nv):
            if i != j and eq[i]:
                acc = fadd(acc, fscale(x[i], eq[i]))
        x[j] = fscale(acc, -eq[j])
    return x


def fmt_form(f, names):
    parts = []
    for c, n in zip(f[:-1], names):
        if c:
            parts.append(('%+d' % c if abs(c) != 1 else ('+' if c > 0 else '-')) + n)
    if f[-1] or not parts:
        parts.append('%+d' % f[-1])
    s = ''.join(parts)
    return s[1:] if s.startswith('+') else s


def sample_points(cons, subs, nv, box=6, limit=50):
    elim = {j for j, _ in subs}
    free = [j for j in range(nv) if j not in elim]
    pts = []
    for vals in itertools.product(range(box + 1), repeat=len(free)):
        fv = dict(zip(free, vals))
        x = back_substitute(subs, nv, fv)
        # cons are expressed in the non-eliminated variables (eliminated ones have coefficient 0)
        if all(sum(c[i] * x[i] for i in range(nv)) + c[-1] >= 0 for c in cons):
            pts.append(x)
            if len(pts) >= limit:
                break
    return pts


def eval_f(poly, d, e):
    return sum(c * 3 ** sum(e[i] for i in range(d) if (m >> i) & 1) for m, c in poly.items())


def check_point(poly, d, C, x, budget_extra=3):
    e = [x[i] for i in range(d)]
    p, q, J = x[d], x[d + 1], x[d + 2]
    lhs = eval_f(poly, d, e)
    rhs = 3 ** J * (3 ** (p + q) + 3 ** p + 11)
    cost = C + 3 * sum(e)
    return lhs == rhs and cost <= 3 * (p + q) + 3 * J + budget_extra and min(e + [0]) >= 0 and p >= 3 and q >= 1


def decode(n):
    """If n = 3^J (3^(p+q) + 3^p + 11) with p >= 3, q >= 1, return (J, p, q)."""
    J = 0
    while n % 3 == 0:
        n //= 3
        J += 1
    r = n - 11
    if r <= 0:
        return None
    p = 0
    while r % 3 == 0:
        r //= 3
        p += 1
    if p < 3:
        return None
    r -= 1
    if r <= 0 or r % 3:
        return None
    q = 0
    while r % 3 == 0:
        r //= 3
        q += 1
    if r != 1:
        return None
    return J, p, q


def brute(poly, d, C, mode, emax, budget_extra=3):
    sols = []
    for e in itertools.product(range(emax + 1), repeat=d):
        n = eval_f(poly, d, list(e))
        r = decode(n)
        if r is None:
            continue
        J, p, q = r
        if (mode == 'a') != (J == 0):
            continue
        if C + 3 * sum(e) <= 3 * (p + q) + 3 * J + budget_extra:
            sols.append(tuple(e) + (p, q, J))
    return sols


def in_family(x, fam, nv):
    cons, subs = fam
    for j, eq in subs:
        if sum(eq[i] * x[i] for i in range(nv)) + eq[-1] != 0:
            return False
    return all(sum(c[i] * x[i] for i in range(nv)) + c[-1] >= 0 for c in cons)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('covering')
    ap.add_argument('--mode', choices=['a', 'lead'], required=True)
    ap.add_argument('--brute', type=int, default=0, help='brute-force cross-check with exponents <= this')
    ap.add_argument('--budget-extra', type=int, default=3)
    args = ap.parse_args()
    pairs = load_pairs(args.covering)
    nskip = 0
    nfam = 0
    nmiss = 0
    nbad = 0
    nodes = 0
    nnopts = 0
    for line, t, C, poly, d in pairs:
        if corner_defect_ge3(poly, d, C, args.budget_extra):
            nskip += 1
            if args.brute:     # cross-check of the corner-defect skip: a skipped pair must have no solution in the box
                for s in brute(poly, d, C, args.mode, args.brute, args.budget_extra):
                    nmiss += 1
                    print('MISSED by skip:', line, s, flush=True)
            continue
        S, fams, nv, cost = run_pair(poly, d, C, args.mode, args.budget_extra)
        nodes += S.nodes
        names = ['e%d' % i for i in range(d)] + ['p', 'q', 'J']
        good = []
        for fam in fams:
            pts = sample_points(fam[0], fam[1], nv)
            ok = [x for x in pts if check_point(poly, d, C, x, args.budget_extra)]
            if len(ok) != len(pts):
                nbad += 1
                print('BAD family (sample point fails):', line, flush=True)
            if pts:
                good.append(fam)
                xs = symbolic_values(fam[1], nv)
                desc = ', '.join('%s=%s' % (names[j], fmt_form(xs[j], names)) for j in range(nv))
                # cost slack: 3p+3q+3J+budget - C - 3 sum e
                sl = fadd(fadd(fscale(xs[d], 3), fscale(xs[d + 1], 3)), fscale(xs[d + 2], 3))
                for i in range(d):
                    sl = fadd(sl, fscale(xs[i], -3))
                sl = sl[:-1] + (sl[-1] + args.budget_extra - C,)
                first = pts[0]
                print('FAMILY %s | %s | slack=%s | first: e=%s p=%d q=%d J=%d | npts(box)=%d' % (
                    line, desc, fmt_form(sl, names), [first[i] for i in range(d)], first[d], first[d + 1],
                    first[d + 2], len(pts)), flush=True)
                nfam += 1
            else:
                xs = symbolic_values(fam[1], nv)
                desc = ', '.join('%s=%s' % (names[j], fmt_form(xs[j], names)) for j in range(nv))
                print('FAMILY-NOPTS %s | %s | cons: %s' % (line, desc, '; '.join(
                    fmt_form(c, names) + '>=0' for c in fam[0] if any(c[:-1]))), flush=True)
                nnopts += 1
        if args.brute:
            for s in brute(poly, d, C, args.mode, args.brute, args.budget_extra):
                x = dict(enumerate(s))
                if not any(in_family(x, fam, nv) for fam in fams):
                    nmiss += 1
                    print('MISSED by solver:', line, s, flush=True)
    print('pairs %d, skipped (corner defect >= 3) %d, families with points %d, families without points in box %d, '
          'bad %d, missed %d, nodes %d' % (len(pairs), nskip, nfam, nnopts, nbad, nmiss, nodes))
    return 1 if (nbad or nmiss) else 0


if __name__ == '__main__':
    sys.exit(main())
