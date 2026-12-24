import itertools, mmap, sys
f=open(__import__('os').environ.get('ICL_COST_BIN','cost.bin'),'rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ); NN=len(C)-1
def cs(x):
    b,p,j=10**9,1,0
    while x*p<=NN: b=min(b,C[x*p]-3*j); p*=3; j+=1
    return b
rows=[]
for R in (1,2,3,4):
  for l in range(3,21):
    for low in itertools.combinations(range(3,l),R-1):
        c=11+sum(3**e for e in low); a=3**l+c
        if a>NN: continue
        b=(a+1)//3; t=cs(a)+2+R; k=1
        while a*3**k+b<=NN:
            N=a*3**k+b; v=C[N]-3*k
            if v<t: rows.append((R,l,low,k,N,v,t,C[a],cs(a)))
            k+=1
for r in rows: print(*r)
print('dips',len(rows))
