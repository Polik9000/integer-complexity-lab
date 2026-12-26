"""Small certificates, threshold counterexamples and exact cost identities."""
import json,sys,math,mmap
from pathlib import Path
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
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
def verify(a):
    assert value(a['expression'])==(int(a['n']),a['ones'])
certs=sorted(Path('../../certificates/atlas2').glob('*.json'))
for f in certs:
    a=json.loads(f.read_text());verify(a)
    n=int(a['n'])
    if n<=M:assert C[n]<=a['ones']
    for k in ('ones','n','expression'):
        mod={**a,k:a[k]+'+1' if k=='expression' else int(a[k])+1}
        try:verify(mod)
        except AssertionError:continue
        raise AssertionError(k)
    print(f.stem,a['ones'],C[n] if n<=M else '-')
print('certificates and mutations',len(certs),3*len(certs))
def pock(node):
    tag,n,*aux=node
    assert n>=2
    if tag=='small':
        assert all(n%d for d in range(2,math.isqrt(n)+1))
    else:
        assert tag=='pock'
        F=1;seen=set()
        for p,e,a,child in aux[0]:
            assert p not in seen and e>=1 and pock(child)==p
            F*=p**e;seen.add(p)
            assert pow(a,n-1,n)==1 and math.gcd(n,pow(a,(n-1)//p,n)-1)==1
        assert (n-1)%F==0 and F*F>n
    return n
def s(n):return s(n//3)+n%3 if n else 0
E=(81**24-1)//80
a=999*E+11;b=(a+1)//3;D=(9**49-1)//8
assert a==pock(json.loads(Path('../atlas2/T0021-family-L1/cert_a24.json').read_text()))
assert E==math.prod(3**t+1 for t in (4,8,16))*(3**32*(3**32+1)+1)
assert a==2+9*(111*E+1) and 37*D==3*a+b and D==1+90*E and 8*D+1==3**98
assert 3**294<a**3<=3**295 and s(b)==74
assert (3*98+295+74+3)-(295+6+11+307+1)==46
print('prime H11',a,'kmax',1+98*2**45)
a=3**10+3**7+11
assert C[a]==34 and 3**16*a+(a+1)//3==2636482541503
for cap in [400000000,M]:
    cnt=0;bad=[]
    for l in range(3,12):
        if 3**(2*l+2)>cap:break
        for mask in range(1<<(l-3)):
            L=[i for i in range(3,l) if mask>>(i-3)&1]+[l]
            a=sum(3**i for i in L)+11
            k=l+max([2]+L[:-1])
            while True:
                N=3**k*a+(a+1)//3
                if N>cap:break
                cnt+=1
                if C[N]<=C[a]+3*k+2:bad.append((L,k,N,C[N],C[a]))
                k+=1
    print('H13',cap,cnt,bad)
    if cap==400000000:assert (cnt,len(bad))==(66,5)
# Counterexample to the e* assertion. Even k>ell is possible.
# f=(3x+1)y+1, d=2, ceil(log3(5))=2. k=10, ell=8.
l=8;k=10;N=(3**l+1)*3**k+1
assert C[N]==3*(k+l)+2 and (l+5)>k and k>=2*5
print('T36',N,C[N],'e*',k+l-1,'k',k)
for L in (4,10,20):
    y=3**(3*L)+1;z=3**L+2
    assert s(z*y+1)==5 and s(12)==2
a=123707;n=a*3**4
assert n==10020267 and C[n]==50 and C[n-1]==49 and C[3*n]-15==37
print('T14 tight sum before stabilization',a,C[n],C[n-1],C[3*n]-15)
assert (C[299],C[897],C[598],C[856],C[107])==(19,21,20,21,16)
assert 3**4*(107**3)<598**3 and 3**5*107**3<856**3
