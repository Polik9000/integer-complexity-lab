"""T0052 red team: check of the "Návrh" claim about u_n = (3^n - 1)/2 (un.txt).
 (1) upper bound 3(n-1) + E(n) by building the T0040 Věta 3 (b) expression (doubling u_2n = u_n(3^n+1), step
     u_(n+1) = 3u_n + 1) and parsing it with the strict parser algorithms/expression.py;
 (2) u_15 = u_5 (3^10 + 3^5 + 1) and an explicit 47-ones expression for u_15;
 (3) exact C(u_n), 2 <= n <= 20, by a second method: the repository's branch-and-bound algorithms/exact_single.py on a small
     table computed from scratch by algorithms/exact_table.py (independent of <cost.bin>); compared with un.txt.
Usage (from the repository root): python3 research/atlas2/T0052-Kmax/red-team/my_un.py
"""
import os, sys, time
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
sys.path.insert(0, root)
from algorithms.expression import evaluate
from algorithms.exact_table import complexity_table
from algorithms.exact_single import ExactSearch


def E(n):
    return n.bit_length() - 1 + bin(n).count('1') - 1


def three_pow(k):
    # 3^k with 3k ones (k >= 1)
    return '*'.join(['(1+1+1)'] * k)


def u_expr(n):
    if n == 2:
        return '(1+1)*(1+1)'
    if n % 2 == 0:
        h = n // 2
        return f'({u_expr(h)})*({three_pow(h)}+1)'
    return f'({three_pow(1)})*({u_expr(n - 1)})+1'


def main():
    t0 = time.time()
    claimed = {}
    for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'un.txt')):
        p = line.split()
        if p and p[0].isdigit():
            claimed[int(p[0])] = int(p[1])
    ok = True
    for n in range(2, 41):
        ev = evaluate(u_expr(n))
        ok &= ev.value == (3 ** n - 1) // 2 and ev.ones == 3 * (n - 1) + E(n)
    print(f"(1) binary-method expression for u_n has exactly 3(n-1)+E(n) ones and value u_n, 2 <= n <= 40: {ok}")
    u = lambda n: (3 ** n - 1) // 2
    print(f"(2) u_15 == u_5 * (3^10 + 3^5 + 1): {u(15) == u(5) * (3 ** 10 + 3 ** 5 + 1)}")
    e15 = f'({u_expr(5)})*(({three_pow(5)})*({three_pow(5)}+1)+1)'
    ev = evaluate(e15)
    print(f"    expression u_5*(3^5(3^5+1)+1): value ok {ev.value == u(15)}, ones {ev.ones}")
    tab = complexity_table(10 ** 5)
    S = ExactSearch(tab, 10 ** 5)
    print("(3) n  C(u_n) [branch-and-bound]  un.txt  3(n-1)+E(n)")
    agree = True
    for n in range(2, 21):
        c = S.complexity(u(n), 3 * (n - 1) + E(n))
        agree &= (c == claimed.get(n))
        print(f"   {n:2d}  {c:3d}  {claimed.get(n)}  {3 * (n - 1) + E(n)}{'   <-- below binary bound' if c < 3 * (n - 1) + E(n) else ''}")
    print(f"    all agree with un.txt: {agree}; runtime {time.time() - t0:.1f} s")


if __name__ == '__main__':
    main()
