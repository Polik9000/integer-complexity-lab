"""T0052: Bateman-Horn-type heuristic count of primes in a_m = (2*3^m - 4)*3^(3m-1) - 1 (R-0366). Heuristic, not a proof.
For each prime l <= L, rho_l = share of residues m mod ord_l(3) with a_m != 0 (mod l); kappa = prod rho_l / (1 - 1/l).
Expected number of prime a_m with m0 <= m <= M is about sum kappa / ln(a_m).
Usage: python3 heur.py L
"""
import sys, math


def primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def main():
    L = int(sys.argv[1])
    kappa = 1.0
    for l in primes(L):
        if l == 3:
            kappa *= 1 / (1 - 1 / 3)       # a_m = -1 mod 3 for every m
            continue
        # period in m: ord_l(3) (for l = 2 any m works the same)
        o, x = 1, 3 % l
        while x != 1 % l:
            x = x * 3 % l; o += 1
            if o > l:
                break
        bad = 0
        for m in range(1, o + 1):
            a = ((2 * pow(3, m, l) - 4) * pow(3, (3 * m - 1) % (l - 1) if l > 2 else 0, l) - 1) % l if l > 2 else 1
            if l == 2:
                a = 1                          # a_m is odd
            if a == 0:
                bad += 1
        rho = 1 - bad / o
        kappa *= rho / (1 - 1 / l)
    print(f"primes l <= {L}: kappa = {kappa:.4f}")
    lna = lambda m: math.log(2) + m * math.log(3) + math.log1p(-2 / 3 ** min(m, 600)) + (3 * m - 1) * math.log(3)
    for M in (100, 300, 1400, 10 ** 4, 10 ** 6):
        e = sum(kappa / lna(m) for m in range(5, M + 1))
        print(f"  expected number of prime a_m, 5 <= m <= {M}: {e:.2f}")
    e2 = sum(kappa / lna(2 ** j + 1) for j in range(2, 200))
    print(f"  expected number of prime a_m with m = 2^j + 1, j >= 2: {e2:.3f} (finite sum)")
    print("observed (R-0366): m = 5, 7, 18, 155, 295 for m <= 1400 (5 primes)")


if __name__ == '__main__':
    main()
