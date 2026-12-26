import mmap
exec(open('oddident.py').read().split('hits = []')[0])
f=open(__import__('os').environ.get('ICL_COST_BIN','cost.bin'),'rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ); NT=len(C)-1
def cs(x):
    b,p,j=10**9,1,0
    while x*p<=NT: b=min(b,C[x*p]-3*j); p*=3; j+=1
    return b
def cub(n):  # cost upper bound: table, else 3-adic Horner bound
    if n<=NT: return C[n]
    if n%3==0: return 3+cub(n//3)
    return cub(n-n%3)+n%3 if n%3 else None
def s3(n):
    s=0
    while n: s+=n%3; n//=3
    return s
import itertools
out=[]
for t in (3,5,7,9,27,81):
  for y in range(1,40):
    if (t-1)*y>120: break
    D=(3**(t*y)-1)//(3**y-1); R=3**y-1; M=t*y
    eta=cub(D)+cub(R)-3*M
    for B in range(1,3**8):
      if B%3==0 or C[B]>40: continue
      X=3*B*D-1
      for j in range(0,60):
        m=3**(j+1)+1
        if m>X: break
        if X%m: continue
        a=X//m; fs=famshape(a)
        if not fs: continue
        l=fs[-1]; lr1=fs[-2] if len(fs)>1 else 0; r=len(fs); b=(a+1)//3
        assert s3(b)==r+2
        Ca=cub(a); Cs=cs(a) if a<=NT else None
        margin=(r+2)-eta-C[B]-((Ca-Cs) if Cs is not None else 0)
        out.append((margin,t,y,B,C[B],j,r,l,lr1,eta,a<=NT))
out.sort(reverse=True)
print('hits',len(out))
for o in out[:25]: print(o)
print('gapped (l>=2*lr1+2) with margin>0:',[o for o in out if o[0]>0 and o[7]>=2*o[8]+2])
