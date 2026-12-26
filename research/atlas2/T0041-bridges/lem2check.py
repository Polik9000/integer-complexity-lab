"""T0041: random test of Lemma 2 (product dichotomy) of README. Prints the number of valid trials and failures."""
import random, math
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def clog3(x):
    t,p=0,1
    while p<x: p*=3; t+=1
    return t
random.seed(5); bad=0; tot=0; inh=0
for it in range(200000):
    alpha=random.randint(1,8); W=random.randint(1,14); beta=alpha+W
    H=random.randint(1,3**random.randint(1,6)); L=random.randint(0,3**alpha-1)
    Z=H*3**beta+L
    u=random.randint(2,3**random.randint(1,7))
    if u%3==0 or u>3**W: continue
    # force u | Z by adjusting L within [0,3^alpha): need L ≡ -H*3^beta mod u
    r=(-H*3**beta)%u
    if r>=3**alpha: continue
    L=r+u*random.randint(0,(3**alpha-1-r)//u); Z=H*3**beta+L
    assert Z%u==0; y=Z//u; tot+=1
    h0=H%u
    win=(y%3**beta)//3**alpha
    if h0==0:
        inh+=1
        if win!=0: bad+=1; print("inherit fail",H,beta,L,alpha,u)
    else:
        if s3(u)*s3(win) < 2*W-2*clog3(u): bad+=1; print("bound fail",H,beta,L,alpha,u)
print("tested",tot,"inherit",inh,"bad",bad)
