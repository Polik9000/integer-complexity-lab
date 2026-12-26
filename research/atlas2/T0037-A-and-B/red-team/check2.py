import numpy as np, math, random
C = np.memmap('~/data/exp0011/cost.bin', dtype=np.uint8, mode='r'); NT = len(C) - 1
def cst_ub(n):
    best = int(C[n]); m = n; j = 0
    while m * 3 <= NT:
        m *= 3; j += 1; best = min(best, int(C[m]) - 3 * j)
    return best
a = 2391482; print('example', a, 'C', int(C[a]), 'cst_ub(2)', cst_ub(2), 'cst_ub(e)', cst_ub(a//2), 'sum', cst_ub(2)+cst_ub(a//2), 'C+2', int(C[a])+2)
# odd r: is d=2 split itself flagged? reuse sampler seed 37
rng = random.Random(37); seen=set(); odd=odd2=0
for l in range(5,20):
    pool=list(range(3,l))
    for _ in range(400):
        k=rng.randint(0,len(pool)); low=sorted(rng.sample(pool,k)); a=3**l+sum(3**e for e in low)+11; r=k+1
        if a in seen or r%2==0: continue
        seen.add(a); odd+=1; odd2 += (cst_ub(2)+cst_ub(a//2) <= int(C[a])+2)
print('odd r distinct', odd, 'with d=2 flagged', odd2)
# r=1 threshold for strict d=2 split via R-0341: delta_st(e) <= 2+3log3(2) ; s(e)=l
print('2^(2+3log3 2+2.39267)=', 2**(2+3*math.log(2,3)+2.39267))
# prefix example
print('C(4)=', int(C[4]))
