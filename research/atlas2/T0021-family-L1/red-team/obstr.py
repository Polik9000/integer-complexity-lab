# Brute force for claim (E). Own code.
import itertools, sys
LMAX=int(sys.argv[1]) if len(sys.argv)>1 else 14
def reps(N):
    """all (y,t,B) with t>=3, 1<=B<3^y, N = B*(3^{ty}-1)/(3^y-1)"""
    out=[]
    y=1
    while True:
        Rt3=(3**(3*y)-1)//(3**y-1)
        if Rt3>N: break
        t=3
        while True:
            Rt=(3**(t*y)-1)//(3**y-1)
            if Rt>N: break
            if N%Rt==0:
                B=N//Rt
                if 1<=B<3**y: out.append((y,t,B))
            t+=1
        y+=1
    return out
viol=[]; viol2=[]; hits=0; jge=[]
for l in range(3,LMAX+1):
    mids=list(range(3,l))
    for r1 in range(len(mids)+1):
        for S in itertools.combinations(mids,r1):
            a=3**l+sum(3**e for e in S)+11
            assert (a+1)%3==0
            b=(a+1)//3
            g=S[-1] if S else 2
            for j in range(0,2*l+6):
                N=a*3**j+b
                R=reps(N)
                if R:
                    hits+=1
                    if j>=l: jge.append((l,S,j,R))
                    if l>3*g+2*j+3: viol.append((l,S,j,R))
                    if l>=2*g+j+1: viol2.append((l,g,j,R))
print("LMAX",LMAX,"hits",hits,"j>=l cases",len(jge),"violations of l<=3g+2j+3:",len(viol))
print(viol[:10]); print(jge[:10])
print("cases with l>=2g+j+1:",len(viol2), viol2[:20])
