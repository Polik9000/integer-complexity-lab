import math
C=open('C1e7.bin','rb').read(); L=len(C)
l3=math.log(3)
d2=2-3*math.log(2,3); TH=12*d2
R={}
for line in open('rstar_mine.txt'):
    c,r,b=map(int,line.split()); R[c]=r
def Ustar(a):   # upper bound on C_*(a): min_i L_i(a) over table
    best=10**9; i=0; x=a
    while x<L:
        best=min(best,C[x]-3*i); i+=1; x*=3
    return best
def delta(n): return C[n]-3*math.log(n,3)
# --- approach 1: AZ families ---
fam=[]
fam+= [2**e for e in range(12)]
fam+= [5*2**e for e in range(7)]+[7*2**e for e in range(6)]+[19*2**e for e in range(4)]+[13*2**e for e in range(3)]
fam+= [55*2**e for e in range(3)]+[37*2**e for e in range(2)]+[25,17,73]
fam=sorted(set(fam))
cand1=set()
for mu in fam:
    assert mu%3
    for K in range(1,20):
        if 17*3**K>9*mu: break
        cp=(-mu)%(3**K)
        if cp==0: continue
        a=(mu+cp)//3**K
        if a<2: continue
        for k in range(max(4,K),2*K+1):
            j=k-K
            c=3**j*cp
            if c*c<=3**k:
                cand1.add((a,k,c,mu*3**j))
# --- approach 2: brute force over table, delta(N)<12delta(2) ---
cand2=set(); lowdef=0
for N in range(2,L):
    if C[N]-3*math.log(N,3) >= TH: continue
    lowdef+=1
    k=4
    while 3**k <= N+3**k:  # need a>=2: N+c>=2*3^k -> 3^k <= (N+c)/2
        P=3**k
        if 2*P > N+int(math.isqrt(P))+1: break
        c=(-N)%P
        if c>=1 and c*c<=P:
            a=(N+c)//P
            if a>=2: cand2.add((a,k,c,N))
        k+=1
print("n<=1e7 with delta<12delta(2):",lowdef)
print("AZ-family candidates:",len(cand1)," brute-force candidates:",len(cand2)," equal:",cand1==cand2)
print("diff",sorted(cand1^cand2))
for (a,k,c,N) in sorted(cand2,key=lambda t:(t[1],t[0])):
    U=Ustar(a); sig_lb=C[N]-3*k-U
    hyp_ub = (U-3*math.log(a,3)) + R[c] + (-3*math.log(1-3**(-k/2),3))
    print(f"a={a} k={k} c={c} N={N} C(N)={C[N]} Ustar(a)={U} C(a)={C[a]} sigma>={sig_lb} R*={R[c]} ok={sig_lb>R[c]} hyp_ub={hyp_ub:.4f}")
