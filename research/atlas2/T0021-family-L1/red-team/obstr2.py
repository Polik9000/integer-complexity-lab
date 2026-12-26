# Enumerate periodic N = B*R_t(y) (t>=3, 1<=B<3^y) of ternary length <= LEN and solve 3N-1 = a(3^{j+1}+1).
import sys
LEN=int(sys.argv[1])
def tern(n):
    d=[]
    while n: d.append(n%3); n//=3
    return d
def family(a):
    # a = 3^l + sum_{S} 3^e + 11, S subset [3,l-1]
    if a<3**3+11: return None
    x=a-11
    d=tern(x)
    if any(v>1 for v in d): return None
    if any(d[i] for i in range(min(3,len(d)))): return None
    l=len(d)-1
    S=[i for i in range(3,l) if d[i]]
    return l,S
found=[]; viol=[]
for y in range(1,LEN//3+1):
    for t in range(3,LEN//y+1):
        Rt=(3**(t*y)-1)//(3**y-1)
        for B in range(1,3**y):
            N=B*Rt
            if len(tern(N))>LEN: break
            M3=3*N-1
            j=0
            while 3**(j+1)+1<=M3:
                den=3**(j+1)+1
                if M3%den==0:
                    a=M3//den
                    f=family(a)
                    if f:
                        l,S=f
                        g=S[-1] if S else 2
                        found.append((l,S,j,y,t,B))
                        if not (j<l and l<=3*g+2*j+3): viol.append((l,S,j,y,t,B))
                j+=1
print("LEN",LEN,"found",len(found),"violations",len(viol))
for f in found[:30]: print(f)
print("VIOL",viol[:10])
