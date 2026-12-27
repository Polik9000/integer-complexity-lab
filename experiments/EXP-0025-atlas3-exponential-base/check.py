"""EXP-0025. Exact arithmetic checks for the base-two construction.

No floating-point comparisons. The finite cost windows never certify an
infinite tail. Run with a path to the exact 0..100,000,000 byte table.
"""
import argparse
import hashlib
import itertools
import math
from fractions import Fraction
from pathlib import Path

TABLE_SHA = "34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6"


def require(condition, data):
    if not condition:
        raise ValueError(data)


def weight(n):
    s = 0
    while n:
        n, digit = divmod(n, 3)
        s += digit
    return s


def brute_table(limit):
    """All additive splits and all multiplicative splits, no pruning."""
    c = [0, 1]
    for n in range(2, limit + 1):
        best = min(c[a]+c[n-a] for a in range(1, n//2 + 1))
        for d in range(2, math.isqrt(n)+1):
            if n % d == 0:
                best = min(best, c[d]+c[n//d])
        c.append(best)
    return bytes(c)


def old_optima(limit):
    """Original R, including the double charge for q1 and the factor n."""
    # Each unrestricted part is positive. ways[0] represents the empty product.
    ways = [1]
    for m in range(1, limit+1):
        ways.append(max(i*ways[m-i] for i in range(1, m+1)))
    # Reserve one part n and at least one q_i, i > 1.
    two = [0, 0] + [max(n*ways[m-n] for n in range(1, m)) for m in range(2, limit+1)]
    return {d: max(q*two[d-1-2*q] for q in range(1, (d-3)//2+1))
            for d in range(5, limit+1)}


def partition(m):
    if m < 4:
        raise ValueError(m)
    return 3**(m//3) if m % 3 == 0 else (4*3**((m-4)//3) if m % 3 == 1
                                          else 2*3**((m-2)//3))


def family(r, ell, k):
    h = 2**r
    if ell <= h or k < 1:
        raise ValueError((r, ell, k))
    block = 2*(3**h-1)
    a = (3**ell+1)*block+1
    b = 3**(ell-h)*block+2
    return block, a, b, 3**k*a+b, 3*(k+ell+h)+r+5


def verify_constants():
    require(3**1892 < 2**3000 < 3**1893, "p")
    require(93**1000 * 2**107 > 100**1000, "gap")
    require((4*17**3 < 32**3 and 64**2*193 < 200*63**2), "large sum")
    require(82**6 < 2*81**6, "shift repetition")
    require(160**60 > 3**37*81**60 and 7**20 < 2**57, "block")
    require(sum(Fraction(2, (2*i+1)*2**(2*i+1)) for i in range(3)) >
            Fraction(109, 100), "log")
    require(sum(Fraction(996, 1000)**i / math.factorial(i) for i in range(7)) >
            Fraction(27, 10), "exp")
    require(Fraction(2*1000*100*10, 107*109*27) < Fraction(64, 10), "stationary")
    require(Fraction(64*27, 10*25) < 7, "weight")
    for cost in range(5, 13):
        for u in range(5, 64):
            if (u-1)**3 <= 3**(cost-1):
                require(u*u <= 2**cost, ("small", cost, u))
    for m, cost in enumerate((2, 3, 4, 5, 5, 6, 6, 6), 2):
        require((3*m-1)**3 > 3**(cost+2), ("terminal", m))
    require((30**3*8 < 29**3*9 and 7*30**2 < 8*29**2 and 7*30**2 < 16*28**2
             and 7*9**2 < 16*8**2), "valuation")


def check_large(r):
    h = 2**r
    ell, k = 790*h, 3190*h
    B, a, b, n, price = family(r, ell, k)
    product, cost = 4, 4
    for i in range(r):
        product *= 3**(2**i)+1
        cost += 3*2**i+1
    require(product == B and cost == 3*h+r+1, ("product", r))
    require(weight(B) == 2*h and weight(B+1) == 2*h+1, ("weights", r))
    require(math.gcd(a, b) == 1 and (a+1) == b*3**h, ("offset", r))
    require(n*3**h == a*(3**(k+h)+1)+1, ("late", r))
    require(cost+3*ell+2+3*(k+h)+2 == price+3*h, ("price", r))
    scale = 3**(k+ell+h)
    require(160*scale < 81*n < 162*scale, ("size", r))
    require(3**(price-r-4) < n**3, ("defect", r))
    # Check (4) at the largest possible j in each range.
    require(ell-h-1 > 2*(h+1)+8*h+49*2**(r+2)+2, ("a", r))
    require(ell-h-1 > 2*(h+1)+49*2**(r+4)+2, ("split", r))
    require(k-ell-1 > ell+1+32*h+ell+h+1+49*2**(r+4)+2, ("N", r))
    for i in range(r):
        j = 2**i
        # Include the boundary at which the inside exponent is zero.
        for level in (h+j, 2*h+1):
            B, _, _, short, _ = family(r, level, j)
            f = 3**j+1
            T = 3**(level-h-j)*(3**(j+h)+1)+1
            require(f*((B//f)*3**j*T+1)+1 == short, ("early", r, level, j))
            if j == 1:
                require(5*((B//5)*3*T+1) == short, ("five", r, level))
    return h, k+ell+h+1, price


def optimize(c, h, width):
    """Test all t, low coefficients 1..width and the first positive lift y."""
    u = 3**h
    rows, winners = 0, []
    best = None
    for t in range(1, u+1):
        B = t*(u-1)
        for low in range(1, width+1):
            y = (t*low-2) % u + 1
            value = Fraction(3**(c[B]+weight(low)+c[y]+2), B**3)
            rows += 1
            if best is None or value < best:
                best, winners = value, []
            if value == best:
                winners.append((t, low, y))
    return rows, winners


def small_windows(c, r):
    h = 2**r
    for level in itertools.count(h+1):
        if family(r, level, 1)[3] * 3**h >= len(c):
            return
        k = 1
        while True:
            _, _, _, n, p = family(r, level, k)
            if n * 3**h >= len(c):
                break
            yield level, k, n, p, tuple(c[n*3**j]-3*j for j in range(h+1))
            k += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    args = parser.parse_args()
    c = args.table.read_bytes()
    require(len(c) == 100_000_001 and hashlib.sha256(c).hexdigest() == TABLE_SHA, "table")
    require(brute_table(8192) == c[:8193], "independent prefix")
    verify_constants()
    print("C(1..8192) unpruned = table prefix. D1/D2 finite checks OK.")
    opt = old_optima(1000)
    for d in range(7, 1001):
        require(opt[d] == partition(d-3), ("R", d))
    print("R budgets 7..1000 OK. D, old maximum, dyadic bound")
    for d in (7, 9, 12, 16, 20, 32, 64):
        print(d, opt[d], 2**(d-4))
    print("r, h, ternary length, P (price and identities checked, not a C oracle)")
    for r in range(2, 9):
        print(r, *check_large(r))
    for h in (4, 8):
        rows, winners = optimize(c, h, 64)
        require(winners == [(2, 1, 1)], (h, winners))
        print("h, triples, minimizers", h, rows, winners)
    print("Actual finite windows: r, l, k, n, P, L_0..L_h")
    for r in (2, 3):
        for row in small_windows(c, r):
            print(r, *row)


if __name__ == "__main__":
    main()
