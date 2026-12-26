"""T0050 (after the red team): excess of the cheapest bridge over 3K for a few minus-side heads, inside the table.

For a prime head a, c = 1 and every K with a*3^K - 1 factorizations checkable exactly (y <= LIM), prints
    f_a(K) = min{ C(x) + C(y) : a*3^K - 1 = x*y, 2 <= x <= y, tf(x), tf(y) not in {1, a} } - 3K
next to the (Q-) bound C(a) + 2 (a violation is f_a(K) < C(a) + 2) and the floor C_*(a) - C(1) of Lemma 3.
Exact (table values only); points with a cofactor beyond the table are skipped.
Usage: python3 excess.py <cost.bin> [heads...]
"""
import sys
import qlib


def f_excess(a, K):
    Z = a * 3 ** K - 1
    best = None
    for x in qlib.divisors(Z):
        if x < 2 or x * x > Z:
            continue
        y = Z // x
        if qlib.tf(x) in (1, a) or qlib.tf(y) in (1, a):
            continue
        if y > qlib.LIM:
            return None
        v = qlib.C(x) + qlib.C(y)
        best = v if best is None else min(best, v)
    return None if best is None else best - 3 * K


def main():
    qlib.load(sys.argv[1])
    heads = [int(t) for t in sys.argv[2:]] or [59, 107, 347]
    for a in heads:
        Ca = qlib.C(a)
        cs, _ = qlib.cstar_obs(a)
        row = []
        K = 1
        while a * 3 ** K - 1 <= qlib.LIM * qlib.LIM:
            v = f_excess(a, K)
            if v is None and a * 3 ** K > 4 * qlib.LIM:
                break
            row.append(f"{K}:{'-' if v is None else v}")
            K += 1
        print(f"a={a} C(a)={Ca} C*_obs(a)={cs} bound C(a)+2={Ca + 2} floor C*-1={cs - 1}")
        print("   K:f_a(K)  " + ' '.join(row))


if __name__ == '__main__':
    main()
