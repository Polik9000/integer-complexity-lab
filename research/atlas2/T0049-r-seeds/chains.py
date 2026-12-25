# For r seeds: which peel chains satisfy the pure digit inequality (**):
#   sum_{I proper} w_I(m) + 1 > S_P*(s(m)+1+Def)   for all 1<=m<=U
# w_I = Q_I*s(m) (1 not in I) or Q_I*s(2m) (1 in I); S_P = prod_{k in R_P}(1+sigma_k)
import itertools, sys
def s3(x):
    t=0
    while x: t+=x%3; x//=3
    return t
def ordered_partitions(S):
    S=list(S)
    if not S: yield []; return
    for k in range(1,len(S)+1):
        for first in itertools.combinations(S,k):
            rest=[x for x in S if x not in first]
            for p in ordered_partitions(rest): yield [set(first)]+p
def check(n,qs):
    r=len(qs); U=(3**n-1)//2
    sig=[2*qs[0]]+list(qs[1:])
    def QI(I):
        p=1
        for k in I: p*=qs[k]
        return p
    def dfn(G):
        G=sorted(G); return sum(sig[k] for k in G[1:])
    fails={}
    for part in ordered_partitions(range(r)):
        # last group = peeled last (J empty) or final head (J nonempty): both give same chain R_P = union of all but last
        RP=set().union(*part[:-1]) if len(part)>1 else set()
        SP=1
        for k in RP: SP*=1+sig[k]
        Def=sum(dfn(G) for G in part)
        worst=None
        for m in range(1,U+1):
            sm,s2=s3(m),s3(2*m)
            lhs=1
            for I in itertools.product([0,1],repeat=r):
                if all(I): continue
                I=[k for k in range(r) if I[k]]
                lhs+=QI(I)*(s2 if 0 in I else sm)
            ok = lhs > SP*(sm+1+Def)
            if not ok: worst=m; break
        key=" | ".join("".join(str(k+1) for k in sorted(G)) for G in part)
        if worst is not None: fails[key]=worst
    return fails
for n,qs in [(3,(1,3)),(3,(2,5)),(3,(1,3,10)),(3,(2,5,20)),(4,(1,3,4)),(4,(2,2,2)),(4,(3,3,3)),(4,(2,5,5))]:
    f=check(n,qs)
    print(n,qs,"failing chains:",len(f),sorted(f)[:12])
