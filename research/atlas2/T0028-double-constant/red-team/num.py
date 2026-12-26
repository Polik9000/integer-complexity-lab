import math
e=2-3*math.log(2,3)
def M(D): return math.ceil(2**(D/e))
def T(D): return math.ceil(2*3**(D/3))
def B(D): return math.ceil(math.log(T(D),3))
def V(D): return math.floor(D/e)*(B(D)+M(D)//2)
def Phi(D): return (D/e)*2**(D/e)
print("e",e,"e/ln2",e/math.log(2),"e/(2ln2)",e/(2*math.log(2)))
bad=0
# Lemma 0 on grid
D=0.5
while D<80:
    if M(D)>Phi(D) or V(D)>Phi(D): bad+=1; print("L0 fail",D)
    D+=0.01
print("Lemma0 grid fails",bad)
for r in range(1,40):
    # kappa_B(1,c) with log3(c+1)<=l+1, L(c)<=l+1 ; use symbolic l: compare constant parts
    # kappa_B(1,c) = 2M(r+2)+V(r+3)+4*log3(c+1)+3 + 4V(r+2) + L(c) <= const + 5l
    kB = 2*M(r+2)+V(r+3)+4*1+3+4*V(r+2)+1   # minus 5l
    A = 7*Phi(r+4)+10
    gam = 2*M(r+4)+1                          # minus 3l  (2*floor log3 c <= 2l, log3(1+c)<=l+1)
    # kappa(delta(a)+2,a,b) worst Lambda -> r+4 ; 4log3(a+b+1)<=4(l_r+1)
    kap = 2*M(r+4)+V(r+5)+4+3                  # minus 4 l_r
    Ap = 3*Phi(r+5)+10
    ok = kB<=A and gam<A and kap<=Ap
    if not ok or r<4: print(r, ok, kB/A, gam/A, kap/Ap)
