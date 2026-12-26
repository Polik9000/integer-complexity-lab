"""Red team T0049: explicit chain where the t = 1 analogue of (P) fails although (N) holds with large slack.
n = 1, q = (1,1,1), g = 6 (drec.setup): l = (10, 30, 90), c = (2, 1, 1), U = 1, h = 1.  Order 2|1/3:
R_1 = {2}, R_2 = {1}, rest = {3};  i_0 = 1, i_1 = 1, i_2 = 2.
  D_3 = U = 1,  D_2 = 3^90 - 3^10 + 1  (borrow block: 2s on positions 10..89),
  D_1 = 3^100 + (3^90 - 3^25) + (3^18 - 3^10) + 2   (copies the 2-blocks of E_2 = a_1 D_2).
t = 1 analogue of (P) (what the Lemma-O telescoping needs):  s(T_1) >= s_W(D_1) + 1,  W = supp(E_2).
Usage: python3 p_counterexample.py
"""
def s(x):
    t = 0
    while x:
        x, d = divmod(x, 3); t += d
    return t
def digs(x):
    d = []
    while x:
        x, r = divmod(x, 3); d.append(r)
    return d
l1, l2, l3 = 10, 30, 90
a1, a2, a3 = 3**l1 + 2, 3**l2 + 1, 3**l3 + 1
U, i0, i1, i2 = 1, 1, 1, 2
D3 = U
D2 = 3**90 - 3**10 + 1
D1 = 3**100 + (3**90 - 3**25) + (3**18 - 3**10) + 2
E3, E2 = a3 * D3, a1 * D2
assert (E3 - D2) % 3**i2 == 0 and E3 >= D2; T3 = (E3 - D2) // 3**i2
assert (E2 - D1) % 3**i1 == 0 and E2 >= D1; T2 = (E2 - D1) // 3**i1
assert (a2 * D1 + 1) % 3**i0 == 0; T1 = (a2 * D1 + 1) // 3**i0
assert T3 >= 1 and T2 >= 0 and D1 >= 1 and D2 >= 1
W = [g for g, v in enumerate(digs(E2)) if v]
sW = sum(v for g, v in enumerate(digs(D1)) if g in set(W))
need_N = 1 + 2 + 0
print(f"s(T1)={s(T1)} s(T2)={s(T2)} s(T3)={s(T3)} total={s(T1)+s(T2)+s(T3)}  (N) needs {need_N}")
print(f"t=1 analogue of (P): s(T1)={s(T1)} vs s_W(D1)+1={sW+1}  -> deficit {s(T1)-sW-1}")
print(f"s(D1)={s(D1)}, s(E2)={s(E2)}, s(a2*D1)={s(a2*D1)}")

# ---- r = 4 analogue: (P) itself (t = 2) fails.  n = 1, q = (1,1,1,1): l = (10, 30, 90, 270), c = (2,1,1,1), U = 1.
# Order 3|2|1/4: R_1 = {3}, R_2 = {2}, R_3 = {1}, rest = {4}; i_0 = i_1 = i_2 = 1, i_3 = 2.
L1, L2, L3, L4 = 10, 30, 90, 270
b1, b2, b3, b4 = 3**L1 + 2, 3**L2 + 1, 3**L3 + 1, 3**L4 + 1
d4 = 1
d3 = 3**L4 - 3**L1 + 1
e3 = b1 * d3
d2 = 3**(L4 + L1) + (3**L4 - 3**25) + (3**18 - 3**10) + 2
e2 = b2 * d2
d1 = e2                                   # T_2 = 0
t4 = (b4 * d4 - d3); assert t4 % 9 == 0 and t4 > 0; t4 //= 9
t3 = (e3 - d2); assert t3 % 3 == 0 and t3 >= 0; t3 //= 3
t2 = 0
num = b3 * d1 + 1; assert num % 3 == 0; t1 = num // 3
Wd = set(g for g, v in enumerate(digs(e3)) if v)
sW2 = sum(v for g, v in enumerate(digs(d2)) if g in Wd)
print(f"r=4: s(T1..T4) = {s(t1)}, {s(t2)}, {s(t3)}, {s(t4)}; total {s(t1)+s(t2)+s(t3)+s(t4)}, (N) needs 3")
print(f"r=4: (P) at t=2: s(a_2 D_2) = {s(e2)} vs s_W(D_2) + sigma_2 = {sW2 + 1}  -> deficit {s(e2) - sW2 - 1}")
