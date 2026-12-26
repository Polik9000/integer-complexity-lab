"""Recover an optimal expression for n <= 4e9 from the exact table (tight sum or tight product at each node).
Usage: python3 expr_from_table.py <cost.bin> n"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
sys.setrecursionlimit(10000)
memo = {}
def ex(n):
    if n in memo: return memo[n]
    if n == 1: return '1'
    c = int(C[n])
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0 and int(C[d]) + int(C[n // d]) == c:
            memo[n] = f"({ex(d)})*({ex(n // d)})"; return memo[n]
    for x in range(1, n // 2 + 1):
        if int(C[x]) + int(C[n - x]) == c:
            memo[n] = f"{ex(x)}+{ex(n - x)}"; return memo[n]
    raise ValueError(n)
n = int(sys.argv[2]); e = ex(n)
print(n, 'C =', int(C[n])); print(e)
