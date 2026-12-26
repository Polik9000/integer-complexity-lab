"""Low-defect pairs (Altman, arXiv:1310.2894 Def. 4.1; arXiv:1603.06122 Sec. 3).

Independent implementation written from the papers only.

Representations
---------------
* Tree  T = (K, children), children = sorted tuple of (T_child, c).
  This is Altman's low-defect tree (TCS Def. 3.3): root label K, one edge
  (label c) per child.  A constant n is (n, ()).  The product T1 (x) T2 merges
  roots (labels multiply, children are concatenated); T (x) x + c is the tree
  (1, ((T, c),)).
* NF    canonical form of the *polynomial* up to renaming of variables:
  NF = (K, factors) with factors a sorted tuple of primitive L-nodes (H, c),
  meaning poly = K * prod (poly(H) * x_L + c), gcd(content(H), c) = 1.
  (Z[x] is a UFD; a primitive polynomial linear in x_L with nonzero constant
  term is irreducible, and its distinguished variable is the unique variable
  whose vanishing makes it constant, so NF is canonical.)  Only the easy
  direction (NF equal => polynomials equal up to renaming) is needed for
  soundness, and that holds because NF is a recipe for the polynomial.
* Pair  (tree, C): C is the base complexity (an upper bound for ||f||).
"""
import math
import mmap
import os
from math import gcd

TABLE_PATH = os.environ.get('ICL_COST_BIN', 'cost.bin')  # the 4e9 table of EXP-0011


class Table:
    """Exact integer complexities ||n|| for 1 <= n < N (byte n of cost.bin)."""

    def __init__(self, path=TABLE_PATH):
        self._f = open(path, 'rb')
        self.mm = mmap.mmap(self._f.fileno(), 0, access=mmap.ACCESS_READ)
        self.N = len(self.mm)

    def has(self, n):
        return 1 <= n < self.N

    def __call__(self, n):
        if not (1 <= n < self.N):
            raise KeyError(n)
        return self.mm[n]

    def get(self, n, default=None):
        return self.mm[n] if 1 <= n < self.N else default


# ---------------------------------------------------------------- trees
def t_const(n):
    assert n >= 1
    return (n, ())


def t_mul(a, b):
    return (a[0] * b[0], tuple(sorted(a[1] + b[1])))


def t_lin(t, c):
    assert c >= 1
    return (1, ((t, c),))


def t_degree(t):
    return sum(1 + t_degree(ch) for ch, _ in t[1])


def t_cost(t, cx):
    """Prop 3.23(2) of arXiv:1603.06122: sum of ||edge labels|| + ||leaf
    labels|| + ||non-leaf labels > 1||.  cx(n) returns ||n|| or None if
    unknown; returns None if some needed complexity is unknown."""
    K, ch = t
    tot = 0
    if not ch or K > 1:
        v = cx(K)
        if v is None:
            return None
        tot += v
    for sub, c in ch:
        v = cx(c)
        s = t_cost(sub, cx)
        if v is None or s is None:
            return None
        tot += v + s
    return tot


def t_eval(t, vals):
    """Evaluate with variable values taken from iterator vals in DFS order
    (the same order as t_vars)."""
    K, ch = t
    r = K
    for sub, c in ch:
        r *= t_eval(sub, vals) * next(vals) + c
    return r


def t_eval1(t):
    K, ch = t
    r = K
    for sub, c in ch:
        r *= t_eval1(sub) + c
    return r


def t_lead(t):
    """Leading coefficient = product of vertex labels (TCS Cor. 3.16)."""
    K, ch = t
    r = K
    for sub, _ in ch:
        r *= t_lead(sub)
    return r


# ---------------------------------------------------------------- NF
def nf_mul(a, b):
    return (a[0] * b[0], tuple(sorted(a[1] + b[1])))


def nf_scale(a, s):
    return (a[0] * s, a[1])


def nf_lin(h, c):
    """NF of poly(h) * x + c, content pulled out."""
    d = gcd(h[0], c)
    return (d, (((h[0] // d, h[1]), c // d),))


def nf_of_tree(t):
    K, ch = t
    r = (K, ())
    for sub, c in ch:
        r = nf_mul(r, nf_lin(nf_of_tree(sub), c))
    return r


def nf_tree(nf):
    """The canonical tree whose polynomial is nf (contents pushed to the
    root of each factor)."""
    K, fs = nf
    return (K, tuple(sorted((nf_tree(h), c) for h, c in fs)))


# ---------------------------------------------------------------- printing / parsing
def fmt(t):
    """Altman's output format: reduced low-defect expression (TCS Def. 3.6),
    '(E)3^_+c' for E (x) x + c."""
    K, ch = t
    if not ch:
        return str(K)
    lins = ['(' + fmt(sub) + ')3^_+' + str(c) for sub, c in ch]
    if K == 1 and len(lins) == 1:
        return lins[0]
    return ('' if K == 1 else str(K)) + ''.join('(' + l + ')' for l in lins)


class ParseError(ValueError):
    pass


class _P:
    def __init__(self, s):
        self.s = s
        self.i = 0

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ''

    def eat(self, tok):
        if not self.s.startswith(tok, self.i):
            raise ParseError('expected %r at %d in %r' % (tok, self.i, self.s))
        self.i += len(tok)

    def num(self):
        j = self.i
        while self.i < len(self.s) and self.s[self.i].isdigit():
            self.i += 1
        if j == self.i:
            raise ParseError('expected integer at %d in %r' % (j, self.s))
        if self.s[j] == '0':
            raise ParseError('zero / leading zero at %d in %r' % (j, self.s))
        return int(self.s[j:self.i])

    # expr  := INT group* | group ( '3^_+' INT | group* )
    # group := '(' expr ')'
    # Products only take parenthesised lins as factors ('2(3)' is rejected).
    def expr(self):
        if self.peek().isdigit():
            t = t_const(self.num())
            while self.peek() == '(':
                t = t_mul(t, self.factor())
            return t
        if self.peek() != '(':
            raise ParseError('unexpected %r at %d in %r' % (self.peek(), self.i, self.s))
        j = self.i
        g = self.group()
        if self.s.startswith('3^_+', self.i):
            self.i += 4
            return t_lin(g, self.num())
        if not _is_lin(g) or self.peek() != '(':
            raise ParseError('parenthesised expression must be a lin or a product of '
                             '>= 2 lins at %d in %r' % (j, self.s))
        t = g
        while self.peek() == '(':
            t = t_mul(t, self.factor())
        return t

    def factor(self):
        j = self.i
        g = self.group()
        if not _is_lin(g):
            raise ParseError('product factor is not a lin at %d in %r' % (j, self.s))
        return g

    def group(self):
        self.eat('(')
        t = self.expr()
        self.eat(')')
        return t


def _is_lin(t):
    return t[0] == 1 and len(t[1]) == 1


def parse_expr(s):
    p = _P(s.strip())
    t = p.expr()
    if p.i != len(p.s):
        raise ParseError('trailing input at %d in %r' % (p.i, p.s))
    return t


def parse_line(line):
    """'EXPR : C' -> (tree, C)."""
    if line.count(' : ') != 1:
        raise ParseError('bad line %r' % line)
    e, c = line.split(' : ')
    if not c.isdigit():
        raise ParseError('bad cost in %r' % line)
    return parse_expr(e), int(c)


def parse_layers(text):
    """Altman's lowdefect output: '--k' headers followed by pair lines.
    Lines that are neither are reported back as 'other'."""
    layers = {}
    other = []
    cur = None
    for line in text.splitlines():
        if not line.strip():
            continue
        if line.startswith('--') and line[2:].isdigit():
            cur = int(line[2:])
            layers[cur] = []
            continue
        try:
            pair = parse_line(line)
        except ParseError:
            other.append(line)
            continue
        if cur is None:
            raise ParseError('pair before first layer header')
        layers[cur].append(pair)
    return layers, other


# ---------------------------------------------------------------- defects (exact)
LOG3_2 = math.log(2, 3)
ALPHA = 2 - 3 * LOG3_2  # delta(2)


def defect(C, v):
    return C - 3 * math.log(v, 3)


def defect_lt_kalpha(C, v, k):
    """Exact test of  C - 3 log_3 v  <  k * delta(2) = 2k - 3k log_3 2,
    i.e. 3^C * 2^(3k) < v^3 * 3^(2k)."""
    return 3 ** C * 2 ** (3 * k) < v ** 3 * 3 ** (2 * k)


def defect_cmp_kalpha(C, v, k):
    """Sign of (C - 3 log_3 v) - k*delta(2), exactly."""
    a = 3 ** C * 2 ** (3 * k)
    b = v ** 3 * 3 ** (2 * k)
    return (a > b) - (a < b)


def leader(n, cx):
    """n is a leader iff 3 does not divide n or ||n|| < ||n/3|| + 3."""
    return n % 3 != 0 or cx(n) < cx(n // 3) + 3


# ---------------------------------------------------------------- leaves / substitution
def t_leaf_paths(t, prefix=()):
    """Paths (tuples of child indices) to the leaves (minimal variables in
    the nesting ordering, TCS Def. 3.11 / Prop. 3.13) of a tree of degree >= 1."""
    out = []
    for i, (sub, c) in enumerate(t[1]):
        if sub[1]:
            out.extend(t_leaf_paths(sub, prefix + (i,)))
        else:
            out.append(prefix + (i,))
    return out


def t_subst_leaf(t, path, m):
    """3-substitute x = 3^m into the leaf at path (TCS Prop. 4.1): the leaf
    (label w, edge c) is removed and its parent's label multiplied by
    w*3^m + c.  Cost goes up by 3m."""
    K, ch = t
    i = path[0]
    sub, c = ch[i]
    rest = ch[:i] + ch[i + 1:]
    if len(path) == 1:
        assert not sub[1]
        return (K * (sub[0] * 3 ** m + c), rest)
    new = t_subst_leaf(sub, path[1:], m)
    return (K, tuple(sorted(rest + ((new, c),))))


def t_subst_all_leaves(t, m):
    """Value tree with every leaf substituted by 3^m (others untouched)."""
    paths = t_leaf_paths(t)
    # substitute deepest-last-index first so earlier paths stay valid:
    # do it recursively instead
    K, ch = t
    r = K
    newch = []
    for sub, c in ch:
        if sub[1]:
            newch.append((t_subst_all_leaves(sub, m), c))
        else:
            r *= sub[0] * 3 ** m + c
    return (r, tuple(sorted(newch)))


# ---------------------------------------------------------------- 3-representations
def t_vars_count(t):
    return t_degree(t)


def eff_reps(t, C, X, tab, nmax=None):
    """All (N, n) with N = f(3^n1,...,3^nr) <= X (variables in t_eval order)
    and ||N|| == C + 3*sum(n) (efficient 3-representation, Def 4.6).
    Uses monotonicity of f in every variable to bound the search."""
    r = t_degree(t)
    out = []
    vals = [1] * r

    def rec(i, s):
        if i == r:
            N = t_eval(t, iter(vals))
            if N <= X and tab.has(N) and tab(N) == C + 3 * s:
                out.append((N, tuple(vals)))
            return
        m = 0
        while True:
            vals[i] = 3 ** m
            for j in range(i + 1, r):
                vals[j] = 1
            if t_eval(t, iter(vals)) > X:
                break
            rec(i + 1, s + m)
            m += 1
        vals[i] = 1

    rec(0, 0)
    return out


def t_poly(t):
    """Explicit multilinear coefficients: dict bitmask -> coeff, variables
    numbered in t_eval (DFS) order."""
    def rec(u, base):
        K, ch = u
        poly = {0: K}
        nv = 0
        for sub, c in ch:
            sp, snv = rec(sub, base + nv)
            # factor = sub * x + c, x gets index base + nv + snv
            xbit = 1 << (base + nv + snv)
            fac = {m | xbit: v for m, v in sp.items()}
            fac[0] = fac.get(0, 0) + c
            newp = {}
            for m1, v1 in poly.items():
                for m2, v2 in fac.items():
                    newp[m1 | m2] = newp.get(m1 | m2, 0) + v1 * v2
            poly = newp
            nv += snv + 1
        return poly, nv
    p, nv = rec(t, 0)
    return p, nv
