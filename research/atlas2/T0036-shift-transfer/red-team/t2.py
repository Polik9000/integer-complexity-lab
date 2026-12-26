# Randomized check of the T2 mechanism with proxy CN = C + 3*sum(n), C = 1 (only uses sum n_i <= CN/3).
import random, math, sys
sys.path.insert(0, 'scratch/redteam/R/code')
from m1 import rand
def digits(N):
    d=[]
    while N: d.append(N%3); N//=3
    return d
random.seed(1)
stats=dict(tested=0, case1=0, win_fail=0, split_fail=0, estar_gt_k=0)
for it in range(40000):
    f, d = rand(random.randint(1,5))
    if d == 0: continue
    n = [random.randint(0,6) for _ in range(d)]
    for _ in range(random.randint(1,2)):
        n[random.randrange(d)] += random.randint(10,80)
    ex = {S: sum(n[i] for i in S) for S in f}
    N = sum(c*3**ex[S] for S, c in f.items())
    if N % 3 == 0: continue
    mu = math.log(sum(f.values()), 3)
    sigma = math.ceil(mu - 1e-12) + d + 1
    CN = 1 + 3*sum(n)
    D = digits(N)
    # all decompositions N = a 3^k + b with digit k nonzero, b < 3^l, l = floor(log3 a), l < k
    for k in range(1, len(D)):
        if D[k] == 0: continue
        a = N // 3**k; b = N % 3**k
        l = len(digits(a)) - 1
        if l >= k or b >= 3**l: continue
        stats['tested'] += 1
        exps = sorted(set(ex.values()))
        big = [e for e in exps if e >= l + sigma]
        if not big: continue
        es = big[0]
        if es > k: stats['estar_gt_k'] += 1
        # window claim: every window (p-sigma, p] for p in [es+sigma, k) has an exponent
        for p in range(es + sigma, k):
            if not any(p - sigma < e <= p for e in exps): stats['win_fail'] += 1; break
        if 2*(es - l - sigma) > CN/3:
            stats['case1'] += 1
            bigvars = [v for v in range(d) if n[v] >= es - l - sigma]
            ok = len(bigvars) == 1
            if ok:
                v = bigvars[0]
                A = sum(c*3**ex[S] for S, c in f.items() if v in S)
                B = sum(c*3**ex[S] for S, c in f.items() if v not in S)
                ok = (A == a*3**k and B == b)
            if not ok: stats['split_fail'] += 1
print(stats)
