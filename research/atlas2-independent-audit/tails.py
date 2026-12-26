"""Look for stabilizing leaders beyond the table by partial specialization.
Needs levels.py and scan.txt. No use of algorithms 7/8 or of v3 bounds from the paper.
Usage: python3 tails.py /tmp/c4.bin alt5 (after cover.py) or 42 (after levels.py)"""
import sys,mmap
from pathlib import Path
file=open(sys.argv[1],'rb')
C=mmap.mmap(file.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
independent=sys.argv[2]=='alt5'
k=44 if independent else int(sys.argv[2])
def fact3(n):
    v=0
    while n%3==0:
        n//=3;v+=1
    return n,v
def covered(n,v):
    # A missing lower bound C_*(n)>=v would give a leader below k*delta(2).
    if independent:return 3**(4*(v-1))<n**12*3**19
    return 3**(v-1)*8**k<n**3*9**k
def observed(n):
    j=0
    while n<=M//3:n*=3;j+=1
    return C[n]-3*j
targets={};outside=[]
def want(n,v):
    n,a=fact3(n)
    v-=3*a
    if not covered(n,v):outside.append(n);return
    targets[n]=max(targets.get(n,0),v)
prefix={line.split()[1]:int(line.split()[2]) for line in open('scan.txt') if line.startswith('prefix')}
for n in list(prefix.values())+[107,3641,3643,14513,38249,249779,217697,98999,590399]:
    want(n,observed(n))
for n in range(1,1081079):
    if n%3:want(n,C[n]-(1 if n<683 else 2 if n<166571 else 3))
print('level',sys.argv[2],'normalized targets',len(targets),'outside',sorted(set(outside))[:40],len(outside))
assert all(observed(n)>=v for n,v in targets.items())
if independent:print("1081079 covered?",covered(1081079,C[1081079]-3))
if independent:
    countlate=0
    for n in range(1,1+M//3**9):
        if covered(n,C[n]) and observed(n)==C[n]:
            want(n,C[n]);countlate+=1
    print('extra late-drop checks',countlate,'total distinct targets',len(targets))
    assert countlate==194250
limit=max(targets)
nodes=0;tails=0;matched=0
def spec(p,b,t):
    return [x+t*p[m+b] for m,x in enumerate(p) if not m&b]
def large(p,c,u):
    # all remaining exponents >u, so v3(value)=u exactly
    if len(p)==1:return leaf(p[0],c)
    z=u+1
    while True:
        q=spec(p,1,3**z)
        if sum(q)>limit*3**u:break
        large(q,c+3*z,u)
        z+=1
def leaf(value,c):
    global tails,matched
    if value<=M:return
    n,u=fact3(value)
    if n>limit:return
    tails+=1
    if n in targets:
        matched+=1
        assert c-3*u>=targets[n],(n,u,c,targets[n])
def visit(p,c):
    global nodes
    nodes+=1
    if len(p)==1:return leaf(p[0],c)
    assert p[0]>0 and p[-1]>0
    u=fact3(p[0])[1]
    if limit*3**u>M:large(p,c,u)
    # Else v3(value) must exceed u. At least one exponent must then be <=u.
    # Duplicating boundary points is harmless.
    for i in range(len(p).bit_length()-1):
        for z in range(u+1):visit(spec(p,1<<i,3**z),c+3*z)
count=0
for line in open('../../scratch-audit/'+('alt5' if independent else 'level%d'%k)):
    c,d,*p=map(int,line.split());assert len(p)==1<<d
    visit(p,c);count+=1
assert count==({34:8280,40:48966,42:92901,43:129294,44:179701}[k] if not independent else 3016096)
print('pairs',count,'nodes',nodes,'beyond-table leaves with multiplicities',tails,'target hits',matched)
for pat,n in prefix.items():
    nf,a=fact3(n);v=observed(n)
    assert C[n]-sum(map(int,pat))==v
    print(pat,n,v,'EXACT' if targets.get(nf,-1000)>=v-3*a else 'PREFIX')
print('additional exact (n,star)',[(n,observed(n)) for n in (107,3641,3643,14513,38249,249779,217697,98999,590399) if targets.get(n,0)>=observed(n)])
for cutoff,d in [(683,2),(166571,3),(1081079,4)]:
    fail=[n for n in range(1,cutoff) if n%3 and targets.get(n,0)<C[n]-d+1]
    print('Delta <',d,'below',cutoff,'unresolved cores',len(fail),fail[:8])
    if k==44:assert not fail
