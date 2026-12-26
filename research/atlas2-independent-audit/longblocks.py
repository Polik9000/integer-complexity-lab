"""Replay all positive maximum-width claims of T2, with no CPU timeout.
Use the repo to propose expressions, check the tree independently."""
from pathlib import Path
import math,mmap,sys,re
P=Path('../atlas2/T0050-Q-long')
sys.path.insert(0,str(P.resolve()))
import qlib,ub
qlib.load(sys.argv[1])
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
def value(expr):
    tokens=iter(expr+'$')
    def eat():
        nonlocal t
        t=next(tokens)
    def atom():
        if t=='1':eat();return 1
        assert t=='(';eat();a=term();assert t==')';eat();return a
    def product():
        a=atom()
        while t=='*':eat();a*=atom()
        return a
    def term():
        a=product()
        while t=='+':eat();a+=product()
        return a
    assert set(expr)<=set('1+*()')
    t=next(tokens);x=term();assert t=='$'
    return x,expr.count('1')
def core(x):
    while x%3==0:x//=3
    return x
def expression(x):
    if x<len(C):return C[x]
    v,cost=value(ub.expr_ub(x))
    assert x==v
    return cost
data=(P/'test.txt').read_text()
rows=[list(map(int,t)) for t in re.findall(r'^a=(\d+) .*W\*_minus>=(-?\d+) W\*_plus>=(-?\d+)',data,re.M)]
assert len(rows)==24
heads=sorted((a for a in range(2187,19683) if all(a%i for i in range(2,math.isqrt(a)+1))),key=lambda a:-C[a]+3*math.log(a,3))
assert heads[:24]==[r[0] for r in rows]
for a,m,p in rows:
    for side,w in [(-1,m),(1,p)]:
        if w<0:continue
        k=w+1
        fun=qlib.minus_violation if side<0 else qlib.plus_violation
        for b in (1,2):
            ub.NODES,ub.CAP=0,200000
            try:status,t=fun(a,C[a],k,b,ub=ub.UB)
            except ub.UBAbort:continue
            if status!='viol':continue
            x,y,c,_=t
            assert 2<=x<=y and x*y==a*3**k+side*b and core(x) not in (1,a)
            if side<0:assert core(y) not in (1,a)
            cost=expression(x)+expression(y)
            assert cost==c and cost<3*k+C[a]+(2 if side<0 else 3)
            print(a,side,w,b,x,y,cost,flush=True)
            break
        else:raise ValueError((a,side,w))
        ub._memo.clear()
for line in (P/'explore_small.txt').read_text().splitlines():
    t=line.split()
    a=int(t[0])
    if a<5:continue
    for i,base in [(3,17),(5,558)]:
        w,edge=map(int,t[i:i+2])
        if not (0<=w<=edge-2):continue
        # w <= 4 delta(a)+base/100  iff  a^1200 <= 3^(400*C[a]+base-100*w)
        assert a**1200<=3**(400*C[a]+base-100*w)
        if i==3 and a**1200>3**(400*C[a]+16-100*w):print('counterexample',a,C[a],w,edge)
