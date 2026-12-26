#!/usr/bin/env python3
"""T0046 red team: independent re-derivation of the arithmetic behind `cubic_family` (Atlas2/Cubic.lean).

Written without looking at check_cubic.py's internals beyond its output format. Standard library only.

Part A  identities, built from explicit base-3 digit positions (not from the rep/qTail recurrences), and the
        block shape of every Z with 3^i Z = a m + 1 checked by slicing the base-3 digit string of Z.
Part B  the digit-sum inequalities (alpha)..(delta2a) of the README checked over a parameter grid by worst-case
        enumeration of the free digit sums; shows where each hypothesis is needed, and that the parity fact
        s(2m) >= 2 would let 3q1+1 <= q2 be weakened to 2q1+1 <= q2.
Part C  adversarial (NOT exhaustive) search for cheap peelings x = T + 3^v A y of the actual offsets 3^j b
        (A in {a1, a2, a}) and two-level peelings, with l1, l2 at the minimal values allowed by the arithmetic
        hypotheses. Reports the minimum found against the bound used in the proof.
Part D  constants: not_quadratic arithmetic, 9/512, the optimisation constant 4/225 (and 1/54 under the
        weakened condition).
"""
import random
import sys
import time

T0 = time.process_time()
B10 = 3 ** 10
TAB = [0] * B10
for _v in range(1, B10):
    TAB[_v] = TAB[_v // 3] + _v % 3


def s(x):
    t = 0
    while x:
        x, r = divmod(x, B10)
        t += TAB[r]
    return t


def digits3(x):
    """little-endian base-3 digits"""
    d = []
    while x:
        x, r = divmod(x, 3)
        d.append(r)
    return d


def from_positions(pos_digit):
    return sum(dg * 3 ** p for p, dg in pos_digit)


FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- Part A
def construct(n, q1, q2, l1=None, l2=None):
    h = q1 * q2 * n
    U = from_positions([(p, 1) for p in range(n)])                       # 11..1 (n ones)
    c1 = from_positions([(k * n, 2) for k in range(q1)])                 # digit 2 every n places
    c2 = from_positions([(k * q1 * n, 1) for k in range(q2)])            # digit 1 every q1 n places
    c0 = from_positions([(k * n, 2) for k in range(q1 * q2)])
    if l1 is None:
        l1 = 2 * h + n
    if l2 is None:
        l2 = l1 + 2 * h + 2 * n + 2
    a1, a2 = 3 ** l1 + c1, 3 ** l2 + c2
    a = a1 * a2
    return dict(n=n, q1=q1, q2=q2, h=h, U=U, c1=c1, c2=c2, c0=c0, l1=l1, l2=l2, a1=a1, a2=a2, a=a)


def part_A(nmax=5, q1max=2):
    cnt_par = cnt_z = 0
    for n in range(1, nmax + 1):
        for q1 in range(1, q1max + 1):
            for q2 in range(3 * q1 + 1, 2 * q1 * n):
                P = construct(n, q1, q2)
                h, U, c1, c2, c0, l1, l2, a = (P[k] for k in ("h", "U", "c1", "c2", "c0", "l1", "l2", "a"))
                check(2 * U + 1 == 3 ** n, f"U {n}")
                check(c1 * c2 == c0, f"c1c2=c0 {n,q1,q2}")
                check(U * c0 + 1 == 3 ** h, f"Uc0+1 {n,q1,q2}")
                check((s(c1), s(c2), s(c0)) == (2 * q1, q2, 2 * q1 * q2), f"weights {n,q1,q2}")
                # b by division, independent of the closed form in cubic_family
                num = U * a + 1
                check(num % 3 ** h == 0, f"3^h | Ua+1 {n,q1,q2}")
                b = num // 3 ** h
                check(num % 3 ** (h + 1) != 0, f"exact valuation h {n,q1,q2}")
                check(s(b) == 1 + n + 2 * q1 * n + q2 * n, f"s(b) {n,q1,q2}")
                check(s(a) == 1 + 2 * q1 + q2 + 2 * q1 * q2, f"s(a) {n,q1,q2}")
                cnt_par += 1
                # every Z with 3^i Z = a m + 1, 1 <= i <= h, 1 <= m <= U: slice the digit string of Z
                for m in range(1, U + 1):
                    v = a * m + 1
                    i = 0
                    while v % 3 == 0 and i < h:
                        v //= 3
                        i += 1
                    # all i' in [1, i] are admissible (3^i' | a m + 1)
                    for ip in range(1, i + 1):
                        Z = (a * m + 1) // 3 ** ip
                        d = digits3(Z)
                        # block boundaries from the proof: W < 3^(l1-ip); 3^(l1-ip) c2 m < 3^(l2-ip); HZ above l2-ip
                        Wd = d[: l1 - ip]
                        Ld = d[l1 - ip: l2 - ip]
                        Hd = d[l2 - ip:]
                        W = sum(dg * 3 ** p for p, dg in enumerate(Wd))
                        Lmid = sum(dg * 3 ** p for p, dg in enumerate(Ld))
                        H = sum(dg * 3 ** p for p, dg in enumerate(Hd))
                        check(3 ** ip * W == c0 * m + 1, f"W {n,q1,q2,m,ip}")
                        check(Lmid == c2 * m, f"Lmid {n,q1,q2,m,ip}")
                        check(H == 3 ** l1 * m + c1 * m, f"H {n,q1,q2,m,ip}")
                        check(sum(Hd) == s(m) + q1 * s(2 * m), f"sH {n,q1,q2,m,ip}")
                        check(sum(Ld) == q2 * s(m), f"sL {n,q1,q2,m,ip}")
                        check(sum(d) == s(m) + q1 * s(2 * m) + q2 * s(m) + s(W), f"sZ {n,q1,q2,m,ip}")
                        check(s(W) >= 1, "sW")
                        cnt_z += 1
    return cnt_par, cnt_z


# ---------------------------------------------------------------- Part B
def part_B(nmax=40, q1max=15, q2_lo=lambda q1: 3 * q1 + 1, s2m_min=1):
    """Worst-case enumeration of the free digit sums in the README inequalities.
    Returns list of failures (case, params, witness)."""
    bad = []
    for n in range(1, nmax + 1):
        for q1 in range(1, q1max + 1):
            for q2 in range(max(2, q2_lo(q1)), 2 * q1 * n):
                sx = 1 + n + 2 * q1 * n + q2 * n
                G = n + 2
                # (alpha)
                if not sx >= G + q2:
                    bad.append(("alpha", n, q1, q2))
                # (beta): sT = sm + q1 s2m + q2 sm + sW, sm + sy >= n, sm <= n
                for sm in range(1, n + 1):
                    sy = max(0, n - sm)
                    if sm + q1 * s2m_min + q2 * sm + 1 + sy < G + q2:
                        bad.append(("beta", n, q1, q2, sm))
                # (delta1a)
                for sy in range(0, n + 2):
                    sT = max(0, sx - (1 + 2 * q1) * sy)
                    if sT + sy < G:
                        bad.append(("d1a", n, q1, q2, sy))
                # (delta1b): need sT + sT1 + sy' >= n+2 with sm + sy' >= n
                for sm in range(1, n + 1):
                    for sT1 in range(0, sm + 2):
                        sT = max(0, sm + q1 * s2m_min + q2 * sm + 1 - (1 + 2 * q1) * sT1)
                        syp = max(0, n - sm)
                        if sT + sT1 + syp < G:
                            bad.append(("d1b", n, q1, q2, sm, sT1))
                # (delta2a)
                for sy in range(0, n + 2):
                    sT = max(0, sx - (1 + q2) * sy)
                    if sT + sy < G:
                        bad.append(("d2a", n, q1, q2, sy))
    return bad


def part_B_necessity():
    """Show the hypotheses are where the README says: violate each by one."""
    out = []
    # q2 + 1 <= 2 q1 n violated (q2 = 2 q1 n) -> (delta2a) fails at sy = n+1
    n, q1 = 3, 2
    q2 = 2 * q1 * n
    sx = 1 + n + 2 * q1 * n + q2 * n
    sy = n + 1
    out.append(("d2a with q2=2q1n", (n, q1, q2), max(0, sx - (1 + q2) * sy) + sy, "needs", n + 2))
    # q2 = 3 q1 with s(2m) = 1 (impossible by parity) -> (delta1b) fails at sm = 1, sT1 = 2
    n, q1 = 6, 2
    q2 = 3 * q1
    sm, sT1 = 1, 2
    val = max(0, sm + q1 * 1 + q2 * sm + 1 - (1 + 2 * q1) * sT1) + sT1 + (n - sm)
    out.append(("d1b with q2=3q1, s2m=1", (n, q1, q2), val, "needs", n + 2))
    return out


def parity_check(M=200000):
    for m in range(1, M + 1):
        if s(m) % 2 != m % 2:
            return f"s(m) parity fails at {m}"
        if s(2 * m) < 2:
            return f"s(2m) < 2 at {m}"
    return "ok"


# ---------------------------------------------------------------- Part C
def candidates(x, A, rng, extra=150):
    """yield (v, y) with x - 3^v A y >= 0, y >= 1: near-quotients, digit truncations, random."""
    v = 0
    while 3 ** v * A <= x:
        Av = 3 ** v * A
        y0 = x // Av
        ys = set()
        for d in range(0, 40):
            if y0 - d >= 1:
                ys.add(y0 - d)
        k = 0
        while 3 ** k <= y0:
            t = (y0 // 3 ** k) * 3 ** k
            for e in (-1, 0):
                if t + e >= 1:
                    ys.add(t + e)
            # replace low k digits by the low digits that make T small: T_low = x_low - (Av*t)_low
            k += 1
        for _ in range(extra):
            ys.add(rng.randint(1, y0))
        for y in ys:
            yield v, y
        v += 1


def part_C(params, seed=1, keep=6):
    rng = random.Random(seed)
    rows = []
    for (n, q1, q2) in params:
        P = construct(n, q1, q2)
        h, U, a1, a2, a = P["h"], P["U"], P["a1"], P["a2"], P["a"]
        b = (U * a + 1) // 3 ** h
        G = n + 2
        mins = {"beta": None, "d1a": None, "d2a": None, "d1b": None, "d2b": None}
        viol = []
        n_eval = 0
        for j in range(h):
            x = 3 ** j * b
            for name, A, need in (("beta", a, G + q2), ("d1a", a1, G), ("d2a", a2, G)):
                best = []
                for v, y in candidates(x, A, rng):
                    T = x - 3 ** v * A * y
                    val = s(T) + s(y)
                    n_eval += 1
                    if mins[name] is None or val < mins[name][0]:
                        mins[name] = (val, j, v)
                    if val < need:
                        viol.append((name, j, v, y, val))
                    best.append((val, T, y))
                if name in ("d1a", "d2a"):
                    best.sort(key=lambda z: z[0])
                    B2 = a2 if name == "d1a" else a1
                    nm2 = "d1b" if name == "d1a" else "d2b"
                    for val, T, y in best[:keep]:
                        if y < B2:
                            continue
                        for w, yp in candidates(y, B2, rng, extra=30):
                            T1 = y - 3 ** w * B2 * yp
                            val2 = s(T) + s(T1) + s(yp)
                            n_eval += 1
                            if mins[nm2] is None or val2 < mins[nm2][0]:
                                mins[nm2] = (val2, j, w)
                            if val2 < G:
                                viol.append((nm2, j, w, val2))
        rows.append(((n, q1, q2), G, mins, len(viol), viol[:3], n_eval))
    return rows


# ---------------------------------------------------------------- Part D
def part_D():
    out = {}
    ok = True
    for c in range(0, 100001):
        t = 12 * c + 12
        D = 8 * t + 2
        if not (c * D * D < 9 * t ** 3 + 3 * t ** 2 and c * D * D <= 100 * c * t * t < (108 * c + 108) * t * t == 9 * t ** 3):
            ok = False
            break
    out["not_quadratic arithmetic c<=1e5"] = ok
    out["9/512: 9t^3+3t^2 >= (9/512)(8t)^3 for t<=1e4"] = all(512 * (9 * t ** 3 + 3 * t ** 2) >= 9 * (8 * t) ** 3
                                                               for t in range(1, 10001))

    def kmax(D, lo):
        best = (0, None)
        for q1 in range(1, D):
            for q2 in range(lo(q1), D):
                n = D - 1 - 2 * q1 - q2           # use the whole budget (K increasing in n)
                if n < 1:
                    break
                if q2 + 1 > 2 * q1 * n:
                    continue
                K = q1 * q2 * n
                if K > best[0]:
                    best = (K, (q1, q2, n))
        return best

    rows = []
    for D in (25, 50, 100, 200, 400, 800, 1600):
        K3, p3 = kmax(D, lambda q1: 3 * q1 + 1)
        K2, p2 = kmax(D, lambda q1: 2 * q1 + 1)
        rows.append((D, K3, p3, round(K3 / D ** 3, 5), K2, p2, round(K2 / D ** 3, 5)))
    out["kmax"] = rows
    out["4/225"] = round(4 / 225, 5)
    out["1/54"] = round(1 / 54, 5)
    out["9/512"] = round(9 / 512, 5)
    # T0044 comparison at E = 24 (README example (4,2,15))
    out["T0044 best at E=24"] = max(q * m for q in range(1, 24) for m in range(1, 24) if 2 * q + m + 2 <= 24)
    return out


if __name__ == "__main__":
    print("== Part A (digit-position construction, block slicing) ==")
    npar4, nz4 = part_A(nmax=4)
    print(f"n<=4, q1<=2: parameter triples: {npar4}; Z instances (all admissible i, 1<=m<=U): {nz4}")
    npar, nz = part_A(nmax=5, q1max=3)
    print(f"n<=5, q1<=3: parameter triples: {npar}; Z instances: {nz}")
    print("== Part B (worst-case digit-sum enumeration, n<=40, q1<=15) ==")
    badB = part_B()
    print(f"conditions as in Lean (3q1+1<=q2, q2+1<=2q1n, s(2m)>=1): failures = {len(badB)}")
    badB2 = part_B(q2_lo=lambda q1: 2 * q1 + 1, s2m_min=2)
    print(f"weakened 2q1+1<=q2 with parity s(2m)>=2: failures = {len(badB2)}")
    badB3 = part_B(q2_lo=lambda q1: 2 * q1 + 1, s2m_min=1)
    print(f"weakened 2q1+1<=q2 WITHOUT parity: failures = {len(badB3)} (first: {badB3[:2]})")
    for r in part_B_necessity():
        print("necessity:", r)
    print("parity s(m)=m mod 2 and s(2m)>=2 for m<=2e5:", parity_check())
    print("== Part C (adversarial, not exhaustive; l1, l2 minimal) ==")
    params = [(2, 1, 3), (3, 1, 3), (3, 1, 4), (3, 1, 5), (2, 2, 7), (4, 1, 4)]
    for row in part_C(params):
        (n, q1, q2), G, mins, nv, vs, ne = row
        cond = "Lean conditions" if q2 >= 3 * q1 + 1 else "only weakened condition"
        print(f"(n,q1,q2)={n,q1,q2} [{cond}] G=n+2={G}  evals={ne}  violations={nv} {vs}")
        for k, v in mins.items():
            print(f"    min {k:5s} = {None if v is None else v[0]}  (needed: {G+q2 if k=='beta' else G})")
    print("== Part D (constants) ==")
    for k, v in part_D().items():
        if k == "kmax":
            print("D | Kmax(3q1+1) (q1,q2,n) K/D^3 | Kmax(2q1+1) (q1,q2,n) K/D^3")
            for r in v:
                print("  ", r)
        else:
            print(f"{k}: {v}")
    print(f"assertion failures: {len(FAIL)} {FAIL[:5]}")
    print(f"CPU time: {time.process_time() - T0:.1f} s")
    sys.exit(1 if FAIL or badB or badB2 else 0)
