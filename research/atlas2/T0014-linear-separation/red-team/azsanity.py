import math
C=open('C1e7.bin','rb').read(); L=len(C)
TH=12*(2-3*math.log(2,3))
S=set(); comp={}
def add(n,cpx):
    if n<L: S.add(n); comp.setdefault(n,set()).add(cpx)
for k in range(0,16):
    P=3**k
    if k>=1: add(P,3*k)
    for a in range(12):
        if a or k: add(2**a*P,2*a+3*k)
    for base,cst,amax in ((5,5,6),(7,6,5),(19,9,3),(13,8,2),(55,12,2),(37,11,1),(25,10,0),(17,9,0),(73,13,0)):
        for a in range(amax+1): add(base*2**a*P,cst+2*a+3*k)
    for a in range(3):
        for b in range(3-a):
            for l in range(16):
                if b==0 and l==0: continue
                add(2**a*(2**b*3**l+1)*P,2*(a+b)+3*(l+k)+1)
add(1,1)
T={n for n in range(1,L) if C[n]-3*math.log(n,3)<TH}
print(len(S),len(T),S==T, sorted(S^T)[:10])
bad=[n for n in S if C[n] not in comp[n] or len(comp[n])>1 and min(comp[n])!=C[n]]
print("complexity mismatches:",[(n,C[n],comp[n]) for n in bad][:10])
