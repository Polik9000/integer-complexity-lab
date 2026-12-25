"""Red-team checks for HLAVY.md (Věta R, Důsledek E), T0049.

Standard library only. Run from this directory:  python3 -I R-checks.py > R-checks.txt  (about 6.5 min, dominated by digit sums of 3000-digit numbers in part 2).

What is checked (none of it touches Důsledek N*, which is a black box here):
  1. construction identities: 3^h | U*A + 1, s(c_I U) = n * prod_{k in I} sigma_k, s(b) formula of the p = 0 case;
  2. the map "chain of CC -> D-recurrence -> relaxed chain": random chains peeled from x = 3^j b, then
     3^{i_{t-1}} T_t = A_{R_t} D_t - D_{t-1}, D_0 = -1, D_{p+1} = U, D_t >= 1 (1 <= t <= p), X_t >= 0, 3 | X_t,
     sum s(X_t) = sum s(T_t);
  3. combinatorics of the margin in Lemma F: Delta_h + def(S) <= sigma([r]) over all ordered partitions,
     superadditivity of def, and the exact maximum;
  4. a concrete instance where A_J divides A_S with J not a subset of S (a seed dividing another seed);
  5. arithmetic of Důsledek E and comparison with the cubic family at the same D.
"""
import itertools
import math
import random


def s3(x):
    t = 0
    while x:
        t += x % 3
        x //= 3
    return t


def rep(q, L):
    return sum(3 ** (j * L) for j in range(q))


def construction(n, q, gamma):
    r = len(q)
    Q = [1]
    for k in range(r):
        Q.append(Q[-1] * q[k])
    c = [2 * rep(q[0], n)] + [rep(q[k], n * Q[k]) for k in range(1, r)]
    sig = [s3(x) for x in c]
    h = n * Q[r]
    U = (3 ** n - 1) // 2
    ell = []
    for k in range(r):
        ell.append(gamma if k == 0 else 2 * sum(ell) + gamma)
    a = [3 ** ell[k] + c[k] for k in range(r)]
    return dict(r=r, c=c, sig=sig, h=h, U=U, ell=ell, a=a, Q=Q)


def prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def deff(R, sig):
    if not R:
        return 0
    m = min(R)
    return sum(sig[k] for k in R if k != m)


def check_identities(n, q, gamma):
    C = construction(n, q, gamma)
    r, c, sig, h, U, a = C['r'], C['c'], C['sig'], C['h'], C['U'], C['a']
    A = prod(a)
    ok = True
    # integrality of b
    ok &= (U * A + 1) % 3 ** h == 0
    b = (U * A + 1) // 3 ** h
    # s(c_I U) = n * prod sigma_k
    for I in itertools.chain.from_iterable(itertools.combinations(range(r), m) for m in range(r + 1)):
        cI = prod(c[k] for k in I)
        ok &= s3(cI * U) == n * prod(sig[k] for k in I)
    # p = 0 formula: s(b) = 1 + sum_{I proper} n prod sigma_I
    pred = 1 + sum(n * prod(sig[k] for k in I)
                   for m in range(r) for I in itertools.combinations(range(r), m))
    ok &= s3(b) == pred
    full = list(range(r))
    ok &= s3(b) >= n + 2 + deff(full, sig)
    return ok, C, A, b


def random_chain(C, A, b, j, rng):
    """Peel random seed sub-products from x = 3^j b; return (R list, T list, v list, y list, rest)."""
    r, a = C['r'], C['a']
    x = 3 ** j * b
    remaining = list(range(r))
    Rs, Ts, vs, ys = [], [], [], []
    cur = x
    while remaining and rng.random() < 0.85:
        m = rng.randint(1, len(remaining))
        R = sorted(rng.sample(remaining, m))
        AR = prod(a[k] for k in R)
        if AR > cur:
            break
        vmax = 0
        while 3 ** (vmax + 1) * AR <= cur:
            vmax += 1
        v = rng.randint(0, vmax)
        ymax = cur // (3 ** v * AR)
        # bias towards the largest y (cheap-looking chains) half of the time
        y = ymax if rng.random() < 0.5 else rng.randint(1, ymax)
        T = cur - 3 ** v * AR * y
        Rs.append(R); Ts.append(T); vs.append(v); ys.append(y)
        remaining = [k for k in remaining if k not in R]
        cur = y
    return Rs, Ts, vs, ys, remaining


def check_drec(C, A, b, j, Rs, Ts, vs, ys, rest):
    r, a, U, h = C['r'], C['a'], C['U'], C['h']
    i = h - j
    p = len(Rs)
    S = list(range(r))
    D = [-1]
    iv = [i]
    for t in range(p):
        S = [k for k in S if k not in Rs[t]]
        iv.append(iv[-1] + vs[t])
        D.append(U * prod(a[k] for k in S) - 3 ** iv[-1] * ys[t])
    D.append(U)
    Rfull = Rs + [rest]
    Tfull = Ts + [ys[-1] if p else 3 ** j * b]
    ok = True
    Xs = []
    for t in range(1, p + 2):
        X = prod(a[k] for k in Rfull[t - 1]) * D[t] - D[t - 1]
        ok &= X == 3 ** iv[t - 1] * Tfull[t - 1]
        ok &= X >= 0 and X % 3 == 0
        Xs.append(X)
    for t in range(1, p + 1):
        ok &= D[t] >= 1
    ok &= sum(s3(X) for X in Xs) == sum(s3(T) for T in Tfull)
    cost = sum(s3(T) for T in Tfull)
    need = (C['_n'] + 2) + sum(deff(R, C['sig']) for R in Rfull)
    return ok, cost - need


def ordered_partitions(items):
    """All sequences of disjoint nonempty blocks whose union is a subset of items (histories), with rest."""
    items = list(items)
    yield [], items
    for m in range(1, len(items) + 1):
        for R in itertools.combinations(items, m):
            rest = [k for k in items if k not in R]
            for tail, left in ordered_partitions(rest):
                yield [list(R)] + tail, left


def main():
    rng = random.Random(4949)
    print("1. construction identities and p = 0 digit sum")
    params = [(1, (1, 2)), (2, (1, 2)), (3, (1, 3)), (1, (1, 2, 2)), (2, (1, 2, 3)), (3, (1, 3, 3)),
              (1, (2, 2, 2)), (1, (1, 2, 2, 2)), (2, (1, 2, 2, 2)), (3, (1, 3, 3, 3)), (1, (1, 3, 2, 2, 2))]
    allok = True
    store = []
    for n, q in params:
        C0 = construction(n, q, 1)
        gamma = 2 * C0['h'] + 2 * n + 1
        ok, C, A, b = check_identities(n, q, gamma)
        C['_n'] = n
        store.append((n, q, C, A, b))
        print(f"  n={n} q={q} h={C['h']} ell={C['ell']} digits(A)~{len(str(A))} ok={ok}")
        allok &= ok
    print("  all identities ok:", allok)

    print("2. CC chain -> D-recurrence -> relaxed chain (random chains)")
    total = 0
    bad = 0
    minslack = None
    for n, q, C, A, b in store:
        for _ in range(4000):
            j = rng.randrange(C['h'])
            Rs, Ts, vs, ys, rest = random_chain(C, A, b, j, rng)
            ok, slack = check_drec(C, A, b, j, Rs, Ts, vs, ys, rest)
            total += 1
            bad += (not ok)
            minslack = slack if minslack is None else min(minslack, slack)
    print(f"  chains={total} identity/positivity failures={bad}; min slack of (N) on these random chains={minslack}"
          " (OBSERVATION only; random chains are not adversarial, N* is a black box)")

    print("3. margin combinatorics of Lemma F")
    worst_ok = True
    super_ok = True
    for r in range(1, 7):
        for _ in range(30):
            sig = [rng.randint(1, 9) for _ in range(r)]
            tot = sum(sig)
            mx = 0
            for hist, S in ordered_partitions(range(r)):
                val = sum(deff(R, sig) for R in hist) + deff(S, sig)
                mx = max(mx, val)
                worst_ok &= val <= tot
            # exact maximum should be sigma([r]) - sigma_1
            worst_ok &= mx == tot - sig[0]
            for m1 in range(1, r + 1):
                for J in itertools.combinations(range(r), m1):
                    rest = [k for k in range(r) if k not in J]
                    for m2 in range(1, len(rest) + 1):
                        for J2 in itertools.combinations(rest, m2):
                            super_ok &= deff(list(J) + list(J2), sig) >= deff(J, sig) + deff(J2, sig)
    print(f"  Delta_h + def(S) <= sigma([r]) and max = sigma([r]) - sigma_1: {worst_ok}; def superadditive: {super_ok}")

    print("4. seed dividing a product of other seeds (J not a subset of S)")
    found = None
    a1 = 3 ** 4 + 2  # 83, prime
    for l3 in range(5, 400):
        for c3 in (rep(3, 3), rep(2, 3)):
            if (3 ** l3 + c3) % a1 == 0:
                found = (l3, c3)
                break
        if found:
            break
    if found:
        l3, c3 = found
        print(f"  a_1 = 3^4+2 = {a1} divides a_3 = 3^{l3}+{c3}; so u = a_1 is a multiplier of the head A_{{2,3}}"
              " that is not a seed split relative to S = {2,3}; Lemma P(ii) (RelGap relative to S) covers it.")
    else:
        print("  no instance found in range")

    print("5. Důsledek E arithmetic")
    ok = True
    for r in range(2, 41):
        n, q = 3, [1] + [3] * (r - 1)
        h = n * prod(q)
        sig = [2 * q[0]] + q[1:]
        E = sum(sig) + n + 1
        ok &= h == 3 ** r and E == 3 * r + 3
    for D in range(9, 400):
        r = D // 3 - 1
        ok &= r >= 2 and 3 * r + 3 <= D and 3 ** r == 3 ** (D // 3 - 1)
    print("  h = 3^r, sigma+n+1 = 3r+3, and D >= 9 -> r = floor(D/3)-1 >= 2 with 3r+3 <= D:", ok)
    print(f"  base 3^(1/3) = {3 ** (1 / 3):.6f} = 2^{math.log2(3) / 3:.6f}; 2^(1/2) = {2 ** 0.5:.6f};"
          f" 2^(2/3) = {2 ** (2 / 3):.6f}")
    print("  integer maximum of q^(1/q):", max(range(1, 20), key=lambda t: t ** (1 / t)))
    print("  D, 3^(floor(D/3)-1) [E], best cubic q1*q2*n with 2q1+q2+n+1 <= D, 2q1+1 <= q2, q2+1 <= 2q1 n [T0046]:")
    for D in range(9, 31, 3):
        best = 0
        for q1 in range(1, D):
            for q2 in range(2 * q1 + 1, D):
                for n in range(1, D):
                    if 2 * q1 + q2 + n + 1 <= D and q2 + 1 <= 2 * q1 * n:
                        best = max(best, q1 * q2 * n)
        print(f"    D={D}: E gives {3 ** (D // 3 - 1)}, cubic gives {best}")


if __name__ == "__main__":
    main()
