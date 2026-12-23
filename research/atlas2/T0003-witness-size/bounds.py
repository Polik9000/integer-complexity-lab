"""Explicit witness-size bounds of T0003 (README §5-§6), evaluated in log scale.

Phi(D) = (D/e) 2^(D/e) bounds M(D) and V(D) for D >= 1/2 (README Lemma 0).
Single drop (h, G):   log2 log3 w <= Xi/e + log2(Xi/e) + log2(50),  Xi = 2G + 2h + 3.
General pattern:      log2 log2 log3 w <= R + log2(2/e) + log2(m* + Q0 + 3) + 1 ... see README §6.
Also prints the manuscript-style bound shape for comparison (tower height ~ R + 2).
"""
import math, sys
e = 2 - 3 * math.log(2, 3)

def log2Phi(D):                      # log2 of (D/e) 2^(D/e)
    return math.log2(D / e) + D / e

def single(h, G):
    Xi = 2 * G + 2 * h + 3
    return Xi / e + math.log2(Xi / e) + math.log2(50)          # bound on log2 log3 w

def general(pattern):
    """pattern: list of drops d_1, d_2, ... (finite, nonzero)."""
    idx = [j + 1 for j, d in enumerate(pattern) if d > 0]
    R, K, Delta = len(idx), idx[-1], sum(pattern)
    gaps = [idx[0]] + [idx[i] - idx[i - 1] for i in range(1, R)]
    h = max(gaps)
    Pi = Delta + R * K + K + R + 1
    a = math.log2(21) + log2Phi(h + 5)                          # log2(21 Phi(h+5))
    b = math.log2(60 * Pi)
    log2_mQ = 1 + max(a, b)                                     # >= log2(m* + Q0 + 3)
    return R + math.log2(2 / e) + log2_mQ                       # bound on log2 log2 log3 w

if __name__ == "__main__":
    for (h, G) in [(1, 1), (2, 2), (3, 1), (8, 1), (1, 5)]:
        print(f"single drop h={h} G={G}: log2 log3 w <= {single(h, G):.2f}")
    for p in [[0, 1, 0, 0, 4], [1], [1, 1], [0, 0, 0, 0, 0, 0, 0, 1], [4]]:
        print(f"pattern {p}: log2 log2 log3 w <= {general(p):.2f}")
