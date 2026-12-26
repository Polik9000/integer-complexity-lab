"""T0049: numeric check of Lemma R: every positive multiple x of R(q;L) has s(x) >= q, of 2R(q;L) has s(x) >= 2q.
Checks all multiples x = c*D with D < Dmax. Usage: python3 lemmaR.py
"""
def s(x):
    t = 0
    while x:
        x, d = divmod(x, 3); t += d
    return t

def R(q, L):
    return sum(3 ** (j * L) for j in range(q))

bad = 0
for q in range(1, 7):
    for L in range(1, 5):
        for mult in (1, 2):
            c = mult * R(q, L)
            m = min(s(c * D) for D in range(1, 20000))
            need = mult * q
            if m < need:
                bad += 1
                print("violation", q, L, mult, m)
            elif m == need:
                pass
print("checked q <= 6, L <= 4, D < 20000; violations:", bad)
