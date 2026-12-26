"""Feed our own covering at 3.80 to the original T0056 symbolic solver.
Check every output family by substitution, no sampling or reliance on a finite box."""
import sys
sys.path.insert(0,'../atlas2/T0056-H0013-r2')
from stab_r2 import run_pair,symbolic_values
for mode in ['a','lead']:
    solved=nodes=families=0
    for line in open('../../scratch-audit/alt4'):
        c,d,*f=map(int,line.split())
        assert len(f)==2**d
        if c>=3 and sum(f)**3<=3**(c-3):continue
        p={i:x for i,x in enumerate(f) if x}
        S,fams,nv,cost=run_pair(p,d,c,mode)
        nodes+=S.nodes;solved+=1
        for cond,subs in fams:
            families+=1
            values=symbolic_values(subs,nv);X=[values[i] for i in range(nv)]
            P,Q,J=X[-3:]
            slack=[3*(P[m]+Q[m]+J[m]-sum(row[m] for row in X[:d]))+(3-c if m==nv else 0) for m in range(nv+1)]
            ok=(not any(slack) and not any(Q[:-1]) and
                (Q[-1]==2 or (Q[-1] in (1,4) and not any(P[:-1]) and P[-1]==3)))
            assert ok,(p,X,slack)
    print(mode,solved,nodes,families,flush=True)
