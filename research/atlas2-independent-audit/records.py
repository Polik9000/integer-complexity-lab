"""Verify the stored expression witnesses in EXP 14,17,18,20."""
from collections import Counter
import json,mmap,re,sys
from pathlib import Path
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
special={}
for y in range(1,80):
    p=3**y
    for v,c in ((p+1,1),(p+2,2),(2*p+1,3),(4*p+1,5)):special[v]=min(special.get(v,999),c+3*y)
def parse(s):
    if s.isdigit():
        n=int(s);assert 0<n<=M
        return n,C[n]
    m=re.fullmatch(r'(\d+|\[\d+\])([+*])\((.+)\)',s)
    assert m,s
    x,op,t=m.groups()
    if x.startswith('['):n=int(x[1:-1]);d=special[n]
    else:n,d=parse(x)
    a,c=parse(t)
    return (n+a if op=='+' else n*a),d+c
for exp in (14,17,18,20):
    file,=Path('../../experiments').glob('EXP-00%d*/*.jsonl'%exp)
    cnt=Counter()
    for line in open(file):
        o=json.loads(line)
        g=o.get('region','all')
        cnt[g,'members']+=1
        a=o['a'];b=(a+1)//3
        assert a==11+3**o['l']+sum(3**t for t in o['low'])
        if a<=M:assert C[a]==o['Ca']
        cnt[g,'trials']+=len(o.get('ks',[]))
        h=o.get('viol',o.get('exprs',{}))
        cnt[g,'rows with expression']+=bool(h)
        for k,r in h.items():
            n,v=parse(r);k=int(k)
            assert n==a*3**k+b
            assert v<3*k+(o['target'] if exp==14 else o['Ca']+3)
            cnt[g,'expressions']+=1
        if exp==14:cnt[g,'persistent flag']+=o['persistent']
    print(exp,sorted(cnt.items()))

