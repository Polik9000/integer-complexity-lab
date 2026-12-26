import mmap, sys, subprocess
f=open(__import__('os').environ.get('ICL_COST_BIN','cost.bin'),'rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
def t3(n):
    s='';
    while n: s=str(n%3)+s; n//=3
    return s or '0'
def best(n):
    """one optimal top decomposition: product with smallest d, else sum with smallest x (search x up to n/2 lazily)"""
    c=C[n]
    if n<=5: return None
    if n%3==0 and C[n//3]+3==c: return ('*',3,n//3)
    d=2
    while d*d<=n:
        if n%d==0 and C[d]+C[n//d]==c: return ('*',d,n//d)
        d+=1
    x=1
    while 2*x<=n:
        if C[x]+C[n-x]==c: return ('+',x,n-x)
        x+=1
def show(n,depth=0,maxd=12):
    b=best(n); pad='  '*depth
    delta=C[n]-3*__import__('math').log(n,3)
    print(f"{pad}{n} [C={C[n]} d={delta:.2f}] {t3(n)}" + (f"  = {b[1]} {b[0]} {b[2]}" if b else ''))
    if b and depth<maxd:
        if b[1]>5: show(b[1],depth+1,maxd)
        show(b[2],depth+1,maxd)
for a in sys.argv[1:]: show(int(a)); print()
