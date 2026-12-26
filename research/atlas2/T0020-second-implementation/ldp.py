"""Low-defect trees, exact defect comparisons, truncation, and the covering
construction of Altman, "Integer complexity and well-ordering" (arXiv:1310.2894),
Theorem 4.10 with alpha = delta(2), plus truncation (Altman TCS 2016,
arXiv:1603.06122, Prop 4.1 / Cor 4.7 / Thm 4.8; Algorithms 4-5 of A45).

Independent implementation (t0020).  Python 3 stdlib only.

Tree representation (TCS Def 3.3 / A45 Def 3.9):
    node = (label, children)   label: positive int
    children = tuple of (c, subnode), sorted canonically; c: positive int edge label
    polynomial P(node) = label * prod_j (P(sub_j) * x_j + c_j)
Each edge is one variable.  Variable order = DFS (pre-order) order of edges.
Leading coefficient = product of all vertex labels (TCS Cor 3.16).
A variable is minimal in the nesting order iff its subnode is a leaf.
"""
import mmap, math, os
from fractions import Fraction

import os as _os
TABLE = _os.environ.get('ICL_COST_BIN', 'cost.bin')   # exact table of EXP-0011
_f = open(TABLE, 'rb')
_mm = mmap.mmap(_f.fileno(), 0, access=mmap.ACCESS_READ)
LIMIT = len(_mm) - 1          # 4*10^9
LOG3_2 = math.log(2, 3)
ALPHA = 2 - 3 * LOG3_2         # delta(2)

_ub_memo = {}


def cost(n):
    """Exact integer complexity for n <= LIMIT, else None."""
    if n <= LIMIT:
        return _mm[n]
    return None


def cost_ub(n):
    """An upper bound on ||n|| (exact if n <= LIMIT).  Only used for pruning
    (a pair (T,D) with ||T|| <= ub < D efficiently represents nothing)."""
    if n <= LIMIT:
        return _mm[n]
    r = _ub_memo.get(n)
    if r is not None:
        return r
    best = None
    if n % 3 == 0:
        best = cost_ub(n // 3) + 3
    if n % 2 == 0:
        c = cost_ub(n // 2) + 2
        best = c if best is None or c < best else best
    c = cost_ub(n - 1) + 1 if n % 3 != 0 or best is None else None
    if c is not None and (best is None or c < best):
        best = c
    _ub_memo[n] = best
    return best


def is_leader_num(n):
    """True/False if decidable from the table, None otherwise."""
    if n % 3:
        return True
    a, b = cost(n), cost(n // 3)
    if a is None or b is None:
        return None
    return a < b + 3


# ---------------------------------------------------------------- exact comparisons
# A real of the form  D - 3 log3 M  (D int, M positive rational) is compared with
# k*alpha = 2k - 3k log3 2 exactly:  D - 3log3 M  <  2k - 3 log3 2^k
#   <=>  3^(D-2k) * 2^(3k) < M^3   (cleared of negative powers).

def cmp_defect(D, M, k):
    """sign of (D - 3 log3 M) - k*alpha, M int or Fraction > 0.  returns -1,0,1"""
    M = Fraction(M)
    e = D - 2 * k
    lhs = Fraction(2 ** (3 * k)) * (Fraction(3) ** e)
    rhs = M ** 3
    return (lhs > rhs) - (lhs < rhs)


def cmp_defect_k2(D, M, k2):
    """same with threshold  k2/2 * alpha? not used"""
    raise NotImplementedError


# ---------------------------------------------------------------- tree utilities

def leaf(n):
    return (n, ())


def mk(label, children):
    return (label, tuple(sorted(children)))


def lead(node):
    a, ch = node
    for c, s in ch:
        a *= lead(s)
    return a


def val1(node):
    """P(1,...,1)"""
    a, ch = node
    for c, s in ch:
        a *= val1(s) + c
    return a


def deg(node):
    return sum(1 + deg(s) for c, s in node[1])


def evaluate(node, exps):
    """exps: iterator of exponents in DFS edge order"""
    a, ch = node
    v = a
    for c, s in ch:
        e = next(exps)
        v *= evaluate(s, exps) * 3 ** e + c
    return v


def eval_list(node, elist):
    return evaluate(node, iter(elist))


def tree_cost_ub(node):
    """||T|| per TCS Prop 3.23 (upper bound if some label > LIMIT)."""
    a, ch = node
    t = 0
    if not ch or a > 1:
        t += cost_ub(a)
    for c, s in ch:
        t += cost_ub(c) + tree_cost_ub(s)
    return t


def product(n1, n2):
    """n1 (x) n2 : merge roots (TCS Def 3.3 (3))"""
    return mk(n1[0] * n2[0], n1[1] + n2[1])


def plus(node, b):
    """node (x) x + b"""
    return (1, ((b, node),))


def to_str(node):
    a, ch = node
    if not ch:
        return str(a)
    parts = []
    for c, s in ch:
        parts.append('(%s)x+%d' % (to_str(s), c))
    inner = '*'.join('(' + p + ')' for p in parts)
    return inner if a == 1 else '%d*%s' % (a, inner)


def minimal_paths(node, path=()):
    """yield paths (tuple of child indices) to edges whose subnode is a leaf"""
    for i, (c, s) in enumerate(node[1]):
        if not s[1]:
            yield path + (i,)
        else:
            yield from minimal_paths(s, path + (i,))


def substitute(node, path, k):
    """3^k into the minimal edge at path; returns canonical tree"""
    a, ch = node
    i = path[0]
    if len(path) == 1:
        c, s = ch[i]
        assert not s[1]
        new_a = a * (s[0] * 3 ** k + c)
        return mk(new_a, ch[:i] + ch[i + 1:])
    c, s = ch[i]
    return mk(a, ch[:i] + ((c, substitute(s, path[1:], k)),) + ch[i + 1:])


def eval_minK(node, E):
    """P with exponent E on minimal edges, 0 elsewhere.  returns (value, sum_e)"""
    a, ch = node
    v = a
    se = 0
    for c, s in ch:
        if not s[1]:
            v *= s[0] * 3 ** E + c
            se += E
        else:
            vs, ss = eval_minK(s, E)
            v *= vs + c
            se += ss
    return v, se


def useless(node, C):
    """Sound prune test: True if (node, C) cannot efficiently 3-represent any
    *leader*.  (a) tree complexity < C  => ||P(3^e)|| <= ||T|| + 3 sum e < C + 3 sum e.
    (b) root label w with 3|w and ||w|| = ||w/3|| + 3: every N it efficiently
        represents has ||N/3|| <= ||N|| - 3, so N is not a leader.
    Both properties are inherited by all truncations, so whole branches may go."""
    if tree_cost_ub(node) < C:
        return True
    w = node[0]
    if w % 3 == 0:
        # w == 3 with children: ||N/3|| <= ||T|| - ||3|| + 3 sum e  (factor 1 dropped)
        if w == 3 and node[1]:
            return True
        if is_leader_num(w) is False:
            return True
    return False


def truncate(node, C, k, out):
    """TCS Thm 4.8 / A45 Algorithm 4: truncate (node,C) to defect s = k*alpha.
    Adds resulting pairs to dict out (tree -> min C)."""
    if useless(node, C):
        return
    d = deg(node)
    L = lead(node)
    if d == 0:
        if cmp_defect(C, L, k) < 0:
            _add(out, node, C)
        return
    if cmp_defect(C, L, k) <= 0:
        _add(out, node, C)
        return
    # smallest K >= -1 with delta_{f,C}(K+1 on minimal vars, 0 elsewhere) >= s
    K = -1
    while True:
        v, se = eval_minK(node, K + 1)
        if cmp_defect(C + 3 * se, v, k) >= 0:
            break
        K += 1
    if K < 0:
        return
    for p in minimal_paths(node):
        for kk in range(K + 1):
            truncate(substitute(node, p, kk), C + 3 * kk, k, out)


def _add(out, node, C):
    old = out.get(node)
    if old is None or C < old:
        out[node] = C


def delta0(node, C):
    """float delta_{f,C}(0,...,0)"""
    return C - 3 * math.log(val1(node), 3)


def deltaf(node, C):
    return C - 3 * math.log(lead(node), 3)
