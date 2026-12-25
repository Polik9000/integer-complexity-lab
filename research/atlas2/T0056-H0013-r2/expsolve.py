"""T0056: exact symbolic solver for exponential equations  sum_i c_i 3^{L_i(x)} = 0  over integer points x of a polyhedron.

c_i are nonzero integers (both signs), L_i are affine forms with integer coefficients in the parameters x, and the
polyhedron P = {x : A x + b >= 0} (integer points only).  The solver returns a finite list of *families* (P', subs) that
together contain every integer solution: every solution x lies in some family, i.e. satisfies the substitutions subs and
the inequalities of P' (it may also return families that contain no solution; they are checked separately).

Method ("peel the lowest power of 3"):
1. Merge terms with the same form.  No terms left: the equation holds on the whole current polyhedron -> family.
2. Find a form L_i that is minimal on all of P (Fourier-Motzkin test of  L_k <= L_i - 1  for every k).  If no form is
   minimal everywhere, split P along  L_k <= L_i - 1  /  L_k >= L_i  and recurse (both halves together are P).
3. Let D_k = L_k - L_i >= 0 on P.  The terms with constant D_k form the integer B = sum c_k 3^{D_k}.  Dividing the equation
   by 3^{L_i}:  B + sum_{D_k nonconstant} c_k 3^{D_k} = 0.
   - B = 0: drop those terms (their sum is 0) and recurse.
   - B != 0, G = nu_3(B) + 1: if every nonconstant D_k >= G, the left side is B mod 3^G != 0, impossible.  So some nonconstant
     D_k <= G - 1; branch (disjointly: D_1 <= G-1; D_1 >= G, D_2 <= G-1; ...) on D_k = t, t = 0..G-1, and substitute the
     equality (it eliminates one parameter, so the dimension drops).
Termination: step 3 removes terms or lowers the dimension; step 2 adds a comparison that becomes decided.
Soundness of pruning: a branch is dropped only if (a) Fourier-Motzkin elimination with integer Chvatal-Gomory rounding of
each derived inequality (valid for integer points, so stronger than the rational relaxation) proves it has no integer
point, (b) the 3-adic contradiction of step 3, or (c) an equality whose coefficient gcd does not divide its constant term
(no integer solution; normalize_eq raises Infeasible).  Truncating the Fourier-Motzkin working set (at 4000 constraints)
only drops constraints, so it can only enlarge the relaxation.
Failure modes are loud, never silent: an equality with no coefficient +-1 or the node limit raise RuntimeError, which aborts
the caller (stab_r2.py does not catch it), so a completed run certifies that neither occurred.
"""
from math import gcd


def is_const(f):
    return all(c == 0 for c in f[:-1])


def fsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def fadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def fscale(a, s):
    return tuple(x * s for x in a)


def tighten(f):
    """Chvatal-Gomory rounding of  sum a_j x_j + c >= 0  over integers."""
    g = 0
    for c in f[:-1]:
        g = gcd(g, c)
    if g == 0:
        return f
    return tuple(c // g for c in f[:-1]) + (f[-1] // g,)


class Infeasible(Exception):
    pass


def feasible(cons, nv):
    """False only if the system {f >= 0 : f in cons} has no rational (hence no integer) solution."""
    cs = set()
    for f in cons:
        f = tighten(f)
        if is_const(f):
            if f[-1] < 0:
                return False
            continue
        cs.add(f)
    for j in range(nv):
        pos = [f for f in cs if f[j] > 0]
        neg = [f for f in cs if f[j] < 0]
        new = set(f for f in cs if f[j] == 0)
        for p in pos:
            for n in neg:
                r = tighten(fadd(fscale(p, -n[j]), fscale(n, p[j])))
                if is_const(r):
                    if r[-1] < 0:
                        return False
                    continue
                new.add(r)
        cs = new
        if len(cs) > 4000:
            # keep the test sound: dropping constraints can only make the relaxation larger
            cs = set(sorted(cs)[:4000])
    return True


def add_con(cons, c):
    c = tighten(c)
    if c in cons:
        return cons
    return cons + [c]


def substitute(f, eq, j):
    """eq: form with eq[j] = +-1 meaning eq(x) = 0; eliminate x_j from f."""
    if f[j] == 0:
        return f
    return fsub(f, fscale(eq, f[j] * eq[j]))


def unit_var(eq):
    for j, c in enumerate(eq[:-1]):
        if c in (1, -1):
            return j
    return None


def normalize_eq(eq):
    g = 0
    for c in eq[:-1]:
        g = gcd(g, c)
    if g == 0:
        if eq[-1] != 0:
            raise Infeasible
        return None                     # trivially true
    if eq[-1] % g:
        raise Infeasible
    return tuple(c // g for c in eq)


def v3(n):
    assert n != 0
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


class Solver:
    def __init__(self, nv, max_nodes=10**7, trace=None):
        self.nv = nv
        self.trace = trace
        self.families = []
        self.nodes = 0
        self.max_nodes = max_nodes
        self.feas_calls = 0

    def feas(self, cons):
        self.feas_calls += 1
        return feasible(cons, self.nv)

    def apply_eq(self, eq, cons, terms, subs):
        """Return (cons, terms, subs) after imposing eq(x) = 0, or None if infeasible."""
        try:
            eq = normalize_eq(eq)
        except Infeasible:
            return None
        if eq is None:
            return cons, terms, subs
        j = unit_var(eq)
        if j is None:
            raise RuntimeError('equality without a unit coefficient: %r' % (eq,))
        cons2 = [substitute(f, eq, j) for f in cons]
        terms2 = {}
        for f, c in terms.items():
            g = substitute(f, eq, j)
            terms2[g] = terms2.get(g, 0) + c
        subs2 = subs + [(j, eq)]
        return cons2, terms2, subs2

    def solve(self, cons, terms, subs=()):
        subs = list(subs)
        stack = [(cons, terms, subs)]
        while stack:
            cons, terms, subs = stack.pop()
            self.nodes += 1
            if self.nodes > self.max_nodes:
                raise RuntimeError('node limit')
            terms = {f: c for f, c in terms.items() if c != 0}
            if self.trace:
                self.trace(self.nodes, cons, terms, subs)
            if not self.feas(cons):
                continue
            if not terms:
                self.families.append((cons, subs))
                continue
            forms = sorted(terms)
            imin = None
            witness = None
            for i in forms:
                ok = True
                for k in forms:
                    if k == i:
                        continue
                    c = fsub(i, k)
                    c = c[:-1] + (c[-1] - 1,)          # L_i - L_k - 1 >= 0, i.e. L_k <= L_i - 1
                    if self.feas(cons + [c]):
                        ok = False
                        if witness is None:
                            witness = (i, k)
                        break
                if ok:
                    imin = i
                    break
            if imin is None:
                # no form is minimal on all of P, so some pair (i, k) is undecided on P: both L_k <= L_i - 1 and
                # L_k >= L_i are feasible (if every pair were decided, the order would be a total preorder on P and it
                # would have a minimum).  Split on it; in each half that pair is decided, so the splitting terminates.
                split = None
                for i in forms:
                    for k in forms:
                        if k == i:
                            continue
                        c1 = fsub(i, k)
                        c1 = c1[:-1] + (c1[-1] - 1,)
                        c2 = fsub(k, i)
                        if self.feas(cons + [c1]) and self.feas(cons + [c2]):
                            split = (c1, c2)
                            break
                    if split:
                        break
                if split is None:
                    raise RuntimeError('no minimum and no undecided pair')
                c1, c2 = split
                stack.append((add_con(cons, c1), terms, subs))
                stack.append((add_con(cons, c2), terms, subs))
                continue
            B = 0
            nonconst = []
            for f, c in terms.items():
                D = fsub(f, imin)
                if is_const(D):
                    assert D[-1] >= 0
                    B += c * 3 ** D[-1]
                else:
                    nonconst.append((f, D))
            if B == 0:
                stack.append((cons, {f: terms[f] for f, _ in nonconst}, subs))
                continue
            G = v3(abs(B)) + 1
            prev = []
            for f, D in nonconst:
                for t in range(G):
                    eq = D[:-1] + (D[-1] - t,)
                    r = self.apply_eq(eq, cons + prev, terms, subs)
                    if r is not None:
                        stack.append(r)
                prev = add_con(prev, D[:-1] + (D[-1] - G,))      # D >= G in the later branches
            # the branch "all nonconstant D >= G" is impossible (B mod 3^G != 0)
        return self.families


def back_substitute(subs, nv, free_vals):
    """Given values for the free variables (dict j -> value), recover the eliminated ones (in reverse order)."""
    x = dict(free_vals)
    for j, eq in reversed(subs):
        # eq[j] x_j + rest = 0 with eq[j] = +-1
        rest = eq[-1] + sum(eq[i] * x.get(i, 0) for i in range(nv) if i != j)
        x[j] = -eq[j] * rest
    return x
