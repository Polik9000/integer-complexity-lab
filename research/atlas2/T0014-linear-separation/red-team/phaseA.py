import math
C=open('C1e7.bin','rb').read()
def s3(n):
    s=0
    while n: s+=n%3; n//=3
    return s
# upper bound construction cost for 3^k+b via the factorization
def ub(p,j,q):
    m=2**p
    cost1=2+sum(3*2**i+1 for i in range(p))        # 3^m-1 = 2*prod(3^{2^i}+1)
    inner=3*j+sum(3*m*2**i+1 for i in range(q))    # 3^j*prod(3^{m2^i}+1)
    if j==0 and q==0: inner=1
    return cost1+inner+1
for p in range(1,4):
    m=2**p
    for j in range(m):
        b=3**m-1-3**j
        assert s3(b)==2*m-1
        for q in range(0,2*m-p-2):
            k=j+m*2**q
            N=3**k+b
            # identity check
            P=1
            for i in range(q): P*=3**(m*2**i)+1
            assert N==(3**m-1)*(3**j*P+1)
            u=ub(p,j,q)
            assert u<=3*k+p+q+1, (p,j,q,u,3*k+p+q+1)
            if q<=2*m-p-3: assert p+q+1<2*m-1
            if N<len(C):
                assert C[N]<=u
print("identity and cost bound OK for p<=3")
# small-table illustration
for p in (1,2):
    m=2**p
    for j in range(m):
        b=3**m-1-3**j
        row=[]
        for k in range(1,15):
            N=3**k+b
            if N>=len(C): break
            row.append((k,C[N]-3*k))
        print("p",p,"b",b,"s(b)",s3(b),"C(3^k+b)-3k:",row)
