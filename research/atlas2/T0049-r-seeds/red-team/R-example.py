"""Red-team example for HLAVY.md, Lemma P/F: a seed can divide another seed.

Then A_J divides A_S with J not a subset of S (e.g. a_1 | a_3, J = {1}, S = {2,3}), so a path on the head A_S
may peel u = a_1, which is NOT a seed split relative to S. HLAVY's definition of a seed split is relative to S,
so Lemma P(ii) has to (and does) cover this factorization by the margin. Standard library, < 1 s.
Run: python3 -I R-example.py > R-example.txt
"""


def rep(q, L):
    return sum(3 ** (j * L) for j in range(q))


def main():
    hits = 0
    for l1 in range(2, 13):
        a1 = 3 ** l1 + 2          # seed with c_1 = 2R(1;1) = 2 (n = 1, q_1 = 1)
        for q in (2, 3):
            for L in range(1, 7):
                c3 = rep(q, L)
                for l3 in range(l1 + 1, 3000):
                    if (pow(3, l3, a1) + c3) % a1 == 0:
                        if hits < 8:
                            print(f"a1 = 3^{l1}+2 = {a1} divides 3^{l3} + R({q};{L}) = 3^{l3} + {c3}")
                        hits += 1
                        break
    print("instances (one per (l1, q, L) triple):", hits)


if __name__ == "__main__":
    main()
