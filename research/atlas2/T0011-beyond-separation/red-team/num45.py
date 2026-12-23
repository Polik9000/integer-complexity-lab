import math,sys
C=open('c1e7.bin','rb').read(); N=len(C)-1
def Cst_ub(n):
    best=None;j=0
    while 3**j*n<=N:
        v=C[3**j*n]-3*j; best=v if best is None else min(best,v); j+=1
    return best,j-1
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
log3=lambda x: math.log(x)/math.log(3)
print("(4): n_r=3^(2^r)-1")
for r in (2,3):
    n=3**(2**r)-1
    print(r,n,'s=',s3(n),'2^(r+1)=',2**(r+1),'C=',C[n],'bound 3*2^r+r-1=',3*2**r+r-1,'delta=',C[n]-3*log3(n),'r-0.96=',r-0.96)
# r=4 explicit expression
from fractions import Fraction
e4=2*4*10*82*6562
assert e4==3**16-1
cost=2+4+7+13+25  # 2, 4=1+1+1+1? C(4)=4, 10=3*3+1 ->7, 82=3^4+1 ->13, 6562=3^8+1 ->25
print('r=4: s=',s3(3**16-1),'expr cost',cost,'delta_ub',cost-3*log3(3**16-1),'r-0.96=',3.04)
for r in range(2,12):
    m=2**r; print(' r',r,'delta upper bound',3*m+r-1-3*(m+log3(1-3.0**(-m))) , '< r-0.96?', 3*m+r-1-3*(m+log3(1-3.0**(-m)))<r-0.96)
print("(5a): a=3^(2^r)+1")
def gamma_ub(a):
    # upper bound of gamma using C_* upper bounds for divisors and lower bound ceil(3log3 a) or table min for a
    lo=math.ceil(3*log3(a)-1e-12)
    cs,_=Cst_ub(a)
    best=None
    for d in range(2,a):
        if a%d==0:
            v=Cst_ub(d)[0]+Cst_ub(a//d)[0]
            best=v if best is None else min(best,v)
    return best,lo,cs
for r in (1,2,3):
    a=3**(2**r)+1
    b,lo,cs=gamma_ub(a)
    print(r,a,'min Cs(d)+Cs(a/d) ub=',b,'Cs(a) lower(ceil)=',lo,'Cs(a) table-ub=',cs,'gamma<=',b-lo,'(if Cs(a)=ub:',b-cs,') r-1=',r-1)
a=3**16+1; assert 2*(1+4*10*82*6562)==a
print('r=4 a=3^16+1: Cs(2)+C(a/2)<=2+(1+4+7+13+25)=',2+50,' ceil(3log3 a)=',math.ceil(3*log3(a)),' gamma<=',52-49)
print("(5b): a=3^(2^r)+11")
for r in (1,2,3):
    a=3**(2**r)+11
    b,lo,cs=gamma_ub(a)
    print(r,a,'min Cs(d)+Cs(a/d) ub=',b,'ceil=',lo,'Cs(a) table-ub=',cs,'C(a)=',C[a],'gamma<= (rig.)',b-lo,'(if Cs=3m+3:',b-(3*2**r+3),') r+1=',r+1,'r-1=',r-1)
a=3**16+11; assert 4*(2*10*82*6562+3)==a
print('r=4 a=3^16+11: Cs(4)+C(a/4)<=4+(2+7+13+25+3)=',4+50,' ceil=',math.ceil(3*log3(a)),' gamma<=',54-49,' if Cs(a)=51:',54-51)
