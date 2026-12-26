# small-scale check of the digit arithmetic (Lemma 7.1) for the plan; size-independent part
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def Lnum(b):
    c=0
    while b: c+=1; b//=3
    return c
def U(q): return (3**q-1)//2
def build(pattern,m):
    idx=[j+1 for j,d in enumerate(pattern) if d>0]
    R,K=len(idx),idx[-1]
    gaps=[idx[0]]+[idx[i]-idx[i-1] for i in range(1,R)]
    G=[pattern[j-1] for j in idx]; h=[None]+gaps[::-1]; Gb=[None]+G[::-1]
    Q=[0]*(R+1); Q[R]=1
    for i in range(R,0,-1): Q[i-1]=h[i]+Q[i]+3
    g=[None]+[Gb[i]+3*(R-i)*h[i] for i in range(1,R+1)]
    D=[sum(Gb[l]+3*(R-i)*h[l] for l in range(1,i+1)) for i in range(R+1)]
    J=K; P=(2**R+2)*m; W=[m+Q[0]+2]; S=[None]; z=[None]; ep=[None]; rho=[None]; t=[None]
    for i in range(1,R+1):
        S.append(W[i-1]+1-h[i]); W.append(W[i-1]+S[i]); p=h[i]+Q[i]
        for e_ in range(3):
            num=W[i-1]-D[i-1]-g[i]-2*h[i]-2*e_
            if num%3==0: break
        ep.append(e_); z.append(num//3); rho.append(U(h[i])+(3**e_-1)*3**p); t.append(3**z[i]+rho[i])
    if not (Q[0]+J<z[1] and all(z[i]<z[i+1] for i in range(1,R)) and z[R]<P-J): return None
    c=U(Q[0])+1+3**P*U(m); a=3**(P+m+1)+c
    assert s3(a)==W[0]
    Jc=0
    for i in range(1,R+1):
        assert (a+t[i])%3**h[i]==0
        b=(a+t[i])//3**h[i]; assert b%3 and s3(b)==S[i], (pattern,m,i)
        k=max(P+J+1,Lnum(b)+1,Q[i]+1); a=a*3**k+b; Jc+=h[i]
        assert s3(a)==W[i] and a%3**Q[i]==U(Q[i])+1
        pos=[j for j in range(Q[0],P-Jc) if (a//3**j)%3]
        want=[z[l]-(Jc-sum(h[1:l])) for l in range(1,i+1)]
        assert pos==want and all((a//3**j)%3==1 for j in pos),(pos,want)
    return dict(g=g[1:],D=D[1:],S=S[1:],W=W,ep=ep[1:],z=z[1:],Q=Q)
print("Example 7.2, m=3d, d=20:", build([0,1,0,0,4],60))
n=0
for pat in ([1],[0,1,0,0,4],[2,0,1],[1,1],[3,0,0,2,1],[1,2,3]):
    for m in range(1,120):
        r=build(pat,m)
        if r: n+=1
print("digit-lemma assertions passed for",n,"(pattern,m) instances")
