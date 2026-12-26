import math, numpy as np, sys, random
e = 2 - 3*math.log(2,3)
print("e=%.6f 6/e=%.4f e/6=%.5f 2log3(2)/e=%.4f e/(2log3 2)=%.5f" % (e, 6/e, e/6, 2*math.log(2,3)/e, e/(2*math.log(2,3))))
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
# digit identity and 3N_i identity, random parameters
random.seed(1)
for trial in range(2000):
    L = random.randint(1, 3000)
    r = random.randint(2, 30)
    l1 = max(3, math.ceil(math.log(L+4,3)+1 - 1e-12))
    while 3**(l1-1) < L+4: l1 += 1
    ls = sorted(random.sample(range(l1, l1+80), r))
    a = sum(3**l for l in ls) + 11
    assert a % 3 == 2
    b = (a+1)//3
    k = random.randint(1, 40)
    for i in range(L):
        assert s3(b+i) == r + s3(4+i), (L, ls, i)
        N = a*3**k + b + i
        assert 3*N == a*(3**(k+1)+1) + 3*i + 1
    assert b + L - 1 < a
print("digit identity and 3N identity ok; ceil(log3(L+4)+1)>=3 always:", all(math.ceil(math.log(L+4,3)+1)>=3 for L in range(1,10**5)))
# C(n) <= 3 floor(log2 n) + 1 on table
T = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); N = len(T)-1
ok = True; worst = 0
for m in range(0, 28):
    lo, hi = 2**m, min(2**(m+1)-1, N)
    if lo > N: break
    mx = int(np.max(T[lo:hi+1]))
    worst = max(worst, mx - (3*m+1))
    if mx > 3*m+1: ok = False
print("C(n)<=3floor(log2 n)+1 up to", N, ok, "max excess", worst)
# H_0 for small L
for L in [1,2,3,5,10,22,100,1000]:
    H0 = 2 + max(int(T[3*i+1]) for i in range(L))
    print("L", L, "H0", H0, "3log2(3L)+3", round(3*math.log2(3*L)+3,2))
