"""Bounds using a different covering, produced by cover.py.
Run with data path first (as required by sharp.py)."""
import sys
import sharp as w
w.nodes=0;w.hit=set()
a,cost=w.nk(5)
assert w.s(a)==128 and cost==243 and a**3*9**43>3**cost*8**43
count=0
for line in open('../../scratch-audit/alt5'):
    c,d,*p=map(int,line.split())
    assert len(p)==2**d
    w.check(5,tuple(p),c)
    count+=1
print('pairs',count,'nodes',w.nodes,'bound at N5 PASS',a,cost)
