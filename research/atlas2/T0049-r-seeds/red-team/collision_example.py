"""Red team T0049: explicit failures of two proof steps (README Věta C and the remark on short D_t at t = 1).
(1) Věta C, broad definition (nodes K anywhere in [r]): n = 2, q = (1,3), g = 6 -> l_1 = 22, lambda = 15, c_1 = 2.
    D = 3^22 * 1 + (3^14 - 2) is level-clean with nodes K = {1} and K = {} (pieces < 3^15).  R = {1}.
    Pieces (J={1},K={}) = 3^22 (3^14 - 2) and (J={},K={1}) = 3^22 * 2 * 1 sit at the same level and carry.
    Claimed: s(a_1 D) >= s(D) + sigma_1 N(D).
(2) Remark, t = 1, "short" with c_{R_1} D_1 = 3^{l_min} - 1: n = 1, q = (1,1,1) -> c_2 = 1, l_2 = 30; R_1 = {2},
    D_1 = 3^30 - 1, i_0 = 1: T_1 = (a_2 D_1 + 1)/3 = 3^59.  Claimed s(T_1) >= s(D_1) + 1.
Usage: python3 collision_example.py
"""
def s(x):
    t = 0
    while x:
        x, d = divmod(x, 3); t += d
    return t
l1, c1, sigma1 = 22, 2, 2
D = 3**l1 + (3**14 - 2)
a1 = 3**l1 + c1
print(f"(1) s(a_1 D) = {s(a1 * D)},  s(D) + sigma_1 * N(D) = {s(D)} + {sigma1}*2 = {s(D) + 2 * sigma1}")
l2 = 30
a2 = 3**l2 + 1
D1 = 3**l2 - 1
assert (a2 * D1 + 1) % 3 == 0
T1 = (a2 * D1 + 1) // 3
print(f"(2) s(T_1) = {s(T1)},  s(D_1) + 1 = {s(D1) + 1}")
