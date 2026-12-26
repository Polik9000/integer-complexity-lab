"""Rebuild inputs with the original generator, output sparse monomial arrays
for our own, recursive test of stable tails. Run from this directory."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path('../atlas2/T0015-alg8-certificate').resolve()))
import build, ldp, certlib
b=build.Builder(ldp.Table(),verbose=False)
b.S[1]=[(ldp.t_const(3),3,ldp.nf_of_tree(ldp.t_const(3)))]
for k in range(2,int(sys.argv[1])+1):
    b.S[k]=b.level(k)
    if k<30:continue
    print(k,len(b.S[k]),certlib.covering_sha256([(t,c) for t,c,_ in b.S[k]]),flush=True)
    with open('../../scratch-audit/level%d'%k,'w') as f:
        for t,c,_ in b.S[k]:
            pol,d=ldp.t_poly(t)
            assert all(type(m)==int for m in pol)
            print(c,d,*(pol.get(m,0) for m in range(2**d)),file=f)
