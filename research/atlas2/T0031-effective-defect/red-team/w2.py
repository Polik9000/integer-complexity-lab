import math
def lg3(x): return math.log(x,3)
worst=-1e9
for D in [0,0.3,1,2,5,10,30,100,185,200,1000,1e4]:
    x=D+2; a=1-1/x
    beta=max(512,1+2.731*x); t=1+2.731*x; c=lg3(beta*t)
    Kmax=math.floor(D/a)+1
    L={1:lg3(beta)}
    for K in range(2,Kmax+40):
        cands=[c]  # cases (4),(5)
        if K==2: cands.append(3*lg3(beta))
        else: cands += [L[i]+L[K+1-i] for i in range(2,K)]
        b=2*3**(K*a/3)
        # case (3) dominates (2): beta*(F+b); use log-sum
        cands.append(lg3(beta)+L[K-1]+lg3(1+b*3**(-L[K-1])))
        L[K]=max(cands)
        worst=max(worst,L[K]-c*K*K)
    print(D,Kmax,round(c,3),[round(L[K]/(K*K),3) for K in (1,2,3,Kmax)])
print("max L_K - cK^2 =",worst)
