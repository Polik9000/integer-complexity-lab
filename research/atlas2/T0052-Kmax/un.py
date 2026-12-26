"""T0052: exact cost of u_n = (3^n - 1)/2 from the table vs the binary-method bound 3(n-1) + E(n) (T0040 Lemma (b)).
Usage: python3 un.py <cost.bin>
"""
import sys, math
import numpy as np


def E(n):
    return n.bit_length() - 1 + bin(n).count('1') - 1


def main():
    C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
    LIM = len(C) - 1
    print(" n   C(u_n)  3(n-1)+E(n)  C(u_n)-3(n-1)  log2 n  delta(u_n)")
    n = 2
    while (3 ** n - 1) // 2 <= LIM:
        u = (3 ** n - 1) // 2
        c = int(C[u])
        print(f"{n:2d}  {c:6d}  {3*(n-1)+E(n):11d}  {c-3*(n-1):13d}  {math.log2(n):6.2f}  {c-3*math.log(u)/math.log(3):10.3f}")
        n += 1


if __name__ == '__main__':
    main()
