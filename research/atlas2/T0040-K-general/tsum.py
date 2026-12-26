"""T0040: tight sums / products of given w from the exact table. Usage: python3 tsum.py <cost.bin> w [w ...]"""
import numpy as np, sys, math
C=np.memmap(sys.argv[1],dtype=np.uint8,mode='r')
def tern(n):
    d=[]
    while n: d.append(n%3); n//=3
    return ''.join(map(str,d[::-1]))
for w in map(int,sys.argv[2:]):
    cw=int(C[w]); out=[]
    for x in range(1,w//2+1):
        if int(C[x])+int(C[w-x])==cw: out.append(('+',x,w-x))
        if x>200000: break
    for d in range(2,int(math.isqrt(w))+1):
        if w%d==0 and int(C[d])+int(C[w//d])==cw: out.append(('*',d,w//d))
    print(w,tern(w),'C=',cw,'delta=%.3f'%(cw-3*math.log(w,3)))
    for o in out[:12]: print('  ',o[0],o[1],o[2],tern(o[2]),'C(x)=',int(C[o[1]]),'C(y)=',int(C[o[2]]))
