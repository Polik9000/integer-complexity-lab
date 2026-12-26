"""Red team T0054: independent re-certification of selected (Q) violations.

For each case (a, side, K, c, x, y) it checks, without revsearch.py:
  - Z = a*3^K -/+ c = x*y, 3-free-part conditions, a prime and a = 2 (mod 3);
  - C(a) from the EXP-0011 table equals C(a) from an own small DP (for a <= NDP), so the bound is not a table artefact;
  - an explicit expression for Z = x*y with C(x)+C(y) ones, built from the table (own reconstruction, not ub.py) or, for
    numbers beyond the table, by T0050's ub.expr_ub; the expression is checked by algorithms/expression.py (strict parser,
    value and number of ones); a tampered copy (one extra '+1' inside) must be rejected by the value check;
  - stability information: observed C_*(a) over 3^j a <= LIM (Delta_obs >= 1 means certified unstable), s(b), b=(a+1)/3;
  - the side regime.
Usage: python3 rt_certify.py <cost.bin> <repo_root>
"""
import sys, os, math
import numpy as np

PATH, REPO = sys.argv[1], sys.argv[2]
sys.path.insert(0, REPO)
from algorithms.expression import evaluate

T = np.memmap(PATH, dtype=np.uint8, mode='r')
LIM = len(T) - 1


def C(n):
    return int(T[n])


# ---- own DP for small n (independent of the table) ----
NDP = 40000
D = [0, 1] + [10 ** 9] * (NDP - 1)
Dn = np.array(D, dtype=np.int64)
for n in range(2, NDP + 1):
    h = n // 2
    v = int((Dn[1:h + 1] + Dn[n - 1:n - h - 1:-1]).min())
    if v < Dn[n]:
        Dn[n] = v
    # push products n*m for 2 <= m <= n
    m_hi = min(n, NDP // n)
    if m_hi >= 2:
        idx = n * np.arange(2, m_hi + 1)
        Dn[idx] = np.minimum(Dn[idx], Dn[n] + Dn[2:m_hi + 1])
dp_ok = bool((Dn[1:NDP + 1] == np.asarray(T[1:NDP + 1], dtype=np.int64)).all())
print(f"own DP C(n), n <= {NDP}, agrees with the EXP-0011 table: {dp_ok}")


def len3(n):
    t = 0
    while n:
        n //= 3
        t += 1
    return t


def tf(n):
    while n % 3 == 0:
        n //= 3
    return n


def s3(n):
    t = 0
    while n:
        t += n % 3
        n //= 3
    return t


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def divisors_td(n):
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


_ex = {}


def texpr(n):
    """optimal expression for n <= LIM, reconstructed from the table (own code)"""
    if n in _ex:
        return _ex[n]
    c = C(n)
    if n == 1:
        e = '1'
    else:
        e = None
        for d in divisors_td(n):
            if d < 2 or d * d > n:
                continue
            if C(d) + C(n // d) == c:
                e = f"({texpr(d)})*({texpr(n // d)})"
                break
        if e is None:
            for x in range(1, n // 2 + 1):
                if C(x) + C(n - x) == c:
                    e = f"{texpr(x)}+{texpr(n - x)}"
                    break
    _ex[n] = e
    return e


def expr_any(n):
    if n <= LIM:
        return texpr(n), C(n), 'table'
    sys.path.insert(0, os.path.join(REPO, 'research', 'atlas2', 'T0050-Q-long'))
    import qlib, ub
    qlib.load(PATH)
    ub.CAP = 400000
    ub.NODES = 0
    v = ub.UB(n)
    return ub.expr_ub(n), v, 'ub.py'


def cstar_obs(a):
    best, j, n = None, 0, a
    while n <= LIM:
        v = C(n) - 3 * j
        best = v if best is None else min(best, v)
        j += 1
        n *= 3
    return best, j


def check(name, a, side, K, c, x):
    Z = a * 3 ** K - c if side == 'minus' else a * 3 ** K + c
    assert Z % x == 0, name
    y = Z // x
    x, y = min(x, y), max(x, y)
    ell = len3(a) - 1
    W = K - len3(c)
    Ca = C(a)
    if a <= NDP:
        assert int(Dn[a]) == Ca
    bound = 3 * K + Ca + (2 if side == 'minus' else 3)
    if side == 'minus':
        okf = tf(x) not in (1, a) and tf(y) not in (1, a)
        sr = W >= len3(a) + len3(c) + 2
    else:
        okf = tf(x) not in (1, a)
        sr = W >= 2 * (len3(c) + len3(a) + 2)
    ex, cx, sx = expr_any(x)
    ey, cy, sy = expr_any(y)
    full = f"({ex})*({ey})"
    ev = evaluate(full)
    ok_val = ev.value == Z
    tot = ev.ones
    tam = f"({ex})*({ey}+1)"
    ev2 = evaluate(tam)
    tamper_rejected = ev2.value != Z
    cs, nj = cstar_obs(a)
    b = (a + 1) // 3
    print(f"{name}: a={a} prime={is_prime(a)} a%3={a % 3} ell={ell} side={side} K={K} c={c} W={W} x={x} y={y}")
    print(f"   C(a)={Ca} (DP check {'yes' if a <= NDP else 'n/a'}), bound: cost <= {bound - 1};  C(x)<={cx} [{sx}], C(y)<={cy} [{sy}]")
    print(f"   parser: value==Z {ok_val}, ones={tot}, violation certified {ok_val and tot < bound and okf};"
          f" tf ok {okf}; side regime {sr}; tampered copy rejected {tamper_rejected}")
    print(f"   stability: C_*obs(a)={cs} over j<{nj}, Delta_obs={Ca - cs} ({'UNSTABLE (certified)' if Ca > cs else 'no drop found'});"
          f" s(b)={s3(b)}; delta(a)={Ca - 3 * math.log(a, 3):.2f}")
    return dict(a=a, Ca=Ca, x=x, y=y, cost=tot, bound=bound)


cases = [
    ("A 6803 minus W=18 (revsearch)", 6803, 'minus', 19, 1, 3280),
    ("B 10859 minus W=16 (revsearch)", 10859, 'minus', 17, 1, 2188),
    ("C 13121 plus W=17 (revsearch)", 13121, 'plus', 19, 5, 19684),
    ("D 24077 plus W=18 (revsearch)", 24077, 'plus', 19, 1, 8752),
    ("E 570107 minus W=20 (revsearch, ell=12 max)", 570107, 'minus', 21, 1, 1574720),
    ("F 42515441 minus W=19 (revsearch, ell=15 max)", 42515441, 'minus', 20, 1, 42515360),
    ("G 38263031 plus W=21 (revsearch, M > LIM)", 38263031, 'plus', 22, 1, 15692924570),
    ("H 10859 plus W=23 (T0050, Tvrzeni 3 example)", 10859, 'plus', 24, 1, 2188),
    ("I 10859 minus W=18 (T0050, x=2)", 10859, 'minus', 19, 1, 2),
]
for cs in cases:
    try:
        check(*cs)
    except Exception as ex:
        print(f"{cs[0]}: FAILED {type(ex).__name__} {ex}")
    sys.stdout.flush()

# ---- Věta 2 / Tvrzení 3 arithmetic on the README examples ----
print("# Věta 2 on case A: M=3280=(3^8-1)/2, e=8, c=1, d=2")
a, M, e, c = 6803, 3280, 8, 1
d = c * (3 ** e - 1) // M
K0 = next(k for k in range(0, 9) if (a * 3 ** k - c) % M == 0)
y0 = (a * 3 ** K0 - c) // M
t = (19 - K0) // e
Bt = C(M) + C(y0) + t * (3 * e + C(d))
DK0 = C(a) + 3 * K0 - C(a * 3 ** K0)
print(f"   K0={K0} y0={y0} t={t} (K0+te={K0 + t * e}); Horner B_t={Bt} vs (Q-) bound-1={3 * 19 + C(a) + 1};"
      f" Delta_K0={DK0}; t*C(d)={t * C(d)} <= Delta_K0+C(c)+1={DK0 + C(c) + 1}? {t * C(d) <= DK0 + C(c) + 1}")
print(f"   actual cost of the revsearch certificate: C(M)+C(r)={C(M) + C((a * 3 ** 19 - 1) // M)}")
print("# Tvrzení 3 example: a=10859, j=3, p=7, k=134")
a, j, p, k = 10859, 3, 7, 134
q = 3 ** p
print(f"   a*3^j == k(q+1)+1: {a * 3 ** j == k * (q + 1) + 1}")
G = k
for tt in range(0, 3):
    Kt = j + p + 2 * p * tt
    y = 1 + q * G
    lhs = a * 3 ** Kt + 1
    Bt = C(q + 1) + 1 + 3 * p + C(k) + tt * (6 * p + C(q - 1))
    print(f"   t={tt} K_t={Kt} identity {(lhs == (q + 1) * y)} ; Horner B_t={Bt} vs (Q+) bound-1={3 * Kt + C(a) + 2};"
          f" Delta_j={C(a) + 3 * j - C(a * 3 ** j)}; t*C(q-1)={tt * C(q - 1)}")
    G = q * q * G + (q - 1)
print(f"   y_1 == 134*3^21+3^14-3^7+1: {1 + q * (q * q * k + q - 1) == 134 * 3 ** 21 + 3 ** 14 - 3 ** 7 + 1}")
