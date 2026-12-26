import math
e = 2 - 3*math.log(2,3)
L2 = math.log2
def log3(x): return math.log(x,3)
def M(D): return math.ceil(2**(D/e))
def T(D): return math.ceil(2*3**(D/3))
def B(D): return math.ceil(log3(T(D)))
def V(D): return math.floor(D/e)*(B(D)+M(D)//2)
def Phi(D): return (D/e)*2**(D/e)
def lPhi(D): return D/e + L2(D/e)
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def Lnum(b): # number of ternary digits
    c=0
    while b: c+=1; b//=3
    return c
def kappa(Lam,a,b): return 2*M(Lam)+V(Lam+1)+3*log3(b+1)+log3(a+b)+3
def kappaB1(c):  # kappa_B(1,c), delta_st(1)=0
    L0=s3(c); return kappa(L0,1,c)+4*V(L0)+Lnum(c)

# Lemma 0 spot check
bad=[D/100 for D in range(50,3000) if not (M(D/100)<=Phi(D/100) and V(D/100)<=Phi(D/100))]
print("Lemma0 violations on [0.5,30):", bad[:5])

def plan(pattern, m=None, verbose=True):
    idx=[j+1 for j,d in enumerate(pattern) if d>0]
    R,K,Delta=len(idx),idx[-1],sum(pattern)
    gaps=[idx[0]]+[idx[i]-idx[i-1] for i in range(1,R)]
    G=[pattern[j-1] for j in idx]
    # backward numbering: (h_1,G_1) is LAST chronological pair
    h=[None]+gaps[::-1]; Gb=[None]+G[::-1]
    hmax=max(gaps); Pi=Delta+R*K+K+R+1
    Q=[0]*(R+1); Q[R]=1
    for i in range(R,0,-1): Q[i-1]=h[i]+Q[i]+3
    g=[None]+[Gb[i]+3*(R-i)*h[i] for i in range(1,R+1)]
    D=[sum(Gb[l]+3*(R-i)*h[l] for l in range(1,i+1)) for i in range(R+1)]
    Gam=Delta+3*R*K
    assert all(g[i]<=Gam and D[i]<=Gam for i in range(1,R+1))
    assert all(D[i-1]+g[i]<=Gam for i in range(1,R+1))
    Z0=7*Phi(hmax+5)+5*Q[0]+4
    mstar=3*Z0+3*Q[0]+3*K+2*Gam+3*hmax+6
    if m is None: m=math.ceil(mstar)
    J=K; P=(2**R+2)*m
    W=[m+Q[0]+2]; S=[None]; z=[None]; eps=[None]; rho=[None]; p=[None]
    for i in range(1,R+1):
        S.append(W[i-1]+1-h[i]); W.append(W[i-1]+S[i]); p.append(h[i]+Q[i])
        for ep in range(3):
            num=W[i-1]-D[i-1]-g[i]-2*h[i]-2*ep
            if num%3==0: break
        eps.append(ep); z.append(num//3)
        rho.append((3**h[i]-1)//2+(3**ep-1)*3**p[i])
        assert S[i]-1-(3*z[i]+h[i]+2*ep)-D[i-1]==g[i]
    out=dict(R=R,K=K,Delta=Delta,h=hmax,Pi=Pi,Q=Q,g=g,D=D,Gam=Gam,Z0=Z0,mstar=mstar,m=m,P=P,W=W,S=S,z=z,eps=eps,rho=rho)
    return out

def check_big(pattern):
    o=plan(pattern)
    R,K,Q,W,S,z,P,Z0,m=o['R'],o['K'],o['Q'],o['W'],o['S'],o['z'],o['P'],o['Z0'],o['m']
    # step-1 checks
    kb=[kappaB1(r) for r in o['rho'][1:]]
    c1 = z[1]>=max(Z0,Q[0]+K+1)
    c2 = all(z[i+1]>z[i] for i in range(1,R))
    c3 = z[R] < P-K and Q[0]+K<z[1]
    c4 = all(math.log(o['rho'][i]+1,3)<=Q[i-1]-1 for i in range(1,R+1))
    c5 = all(kb[i-1]<=Z0 and z[i]>=kb[i-1] for i in range(1,R+1))
    WR=W[R]
    c6 = WR <= 2**R*(o['mstar']+Q[0]+3)
    c7 = o['mstar']+Q[0]+3 <= 21*Phi(o['h']+5)+60*o['Pi']
    # log-scale sizes. alpha_i/Phi(W_R): construction (ceil choices) ~ c0=7, c_i=7c_{i-1}+7 ; bound 17*7^R
    lP=lPhi(WR)
    c=7.0; cs=[c]
    for i in range(R): c=7*c+7; cs.append(c)
    l2ell = L2(7)+lP       # log2 ell*  (lower-order terms < 2^{-1e20} relative)
    l2k = [L2(7+6*cs[i-1])+lP for i in range(1,R+1)]   # log2 k_i*  (k_i* ~ 7Phi+6 alpha_{i-1})
    constr = L2(L2(cs[R])+lP)       # log2 log2 log3 a_R for the explicit choices
    bound17 = L2(L2(17*7**R)+lP)
    mid = L2(2/e)+R+L2(o['mstar']+Q[0]+3)
    final = R+L2(2/e)+1+max(L2(21)+lPhi(o['h']+5), L2(60*o['Pi']))
    stated = R+5.23+max((o['h']+5)/e+L2((o['h']+5)/e)+4.40, L2(o['Pi'])+5.91)
    print(f"pattern {pattern}: R={R} K={K} Delta={o['Delta']} h={o['h']} Pi={o['Pi']} Q0={Q[0]} Gamma={o['Gam']}")
    print(f"  Z0={Z0:.4e} m*={o['mstar']:.6e} (log2 {L2(o['mstar']):.3f})  W_R={WR:.6e} (log2 {L2(WR):.3f}) P=log2 {L2(P):.3f}")
    print(f"  eps={o['eps'][1:]} z (log2)={[round(L2(x),3) for x in z[1:]]}  kappaB(1,rho_i)={[round(x) for x in kb]}")
    print(f"  checks z1>=max(Z0,Q0+K+1):{c1} increasing:{c2} (27)ends:{c3} log3(rho+1)<=Q-1:{c4} kappaB<=Z0<=z:{c5} W_R<=2^R(m*+Q0+3):{c6} m*+Q0+3<=21Phi+60Pi:{c7}")
    print(f"  log2 Phi(W_R)={lP:.6e}; log2log2 ell*={L2(l2ell):.4f}; log2log2 k_i*={[round(L2(x),4) for x in l2k]}")
    print(f"  log2log2log3 a_R (construction)={constr:.4f}; via 17*7^R Phi: {bound17:.4f}; log2(2/e)+R+log2(m*+Q0+3)={mid:.4f}; final(exact consts)={final:.4f}; stated formula={stated:.4f}")
    return o

for pat in ([1],[0,1,0,0,4],[2,0,1],[1,1],[0,0,0,0,0,0,0,1],[3,0,0,0,0,0,0,0,0,0,2]):
    check_big(pat)
print("constants: log2(2/e)=%.5f log2 21=%.5f log2 60=%.5f log2 17=%.5f log2 7=%.5f"%(L2(2/e),L2(21),L2(60),L2(17),L2(7)))
