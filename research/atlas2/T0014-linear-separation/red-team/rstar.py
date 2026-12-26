import math,sys
C=open('C1e7.bin','rb').read()
L=len(C)
def s3(n):
    s=0
    while n: s+=n%3; n//=3
    return s
S=[0]*L
# digit sums up to limit via recurrence
LIM=3**14
S=bytearray(LIM)
for n in range(1,LIM): S[n]=S[n//3]+n%3
def rstar(c):
    best=-C[c]; bestb=0
    d=1
    while True:
        lo=3**(d-1); hi=3**d
        # bound for b with d digits: s(b)<=2d, C(b+c)>=3log3(lo+c)
        if max(2*e-3*math.log(3**(e-1)+c,3) for e in range(d,d+60))+1e-9 <= best: break
        assert hi+c<L
        for b in range(lo,hi):
            v=S[b]-C[b+c]
            if v>best: best=v; bestb=b
        d+=1
    return best,bestb
out=[]
for c in range(1,int(sys.argv[1])+1):
    r,b=rstar(c); out.append((c,r,b))
    assert r<=-1 and r<=2-math.log(c,3)+1e-12, (c,r)
with open('rstar_mine.txt','w') as f:
    for c,r,b in out: f.write(f"{c} {r} {b}\n")
from collections import Counter
print(Counter(r for _,r,_ in out))
print([x for x in out[:30]])
