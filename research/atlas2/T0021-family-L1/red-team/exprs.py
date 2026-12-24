# Own expression construction; verified with the repo's strict parser (evaluate).
import sys
sys.path.insert(0,'~/integer-complexity-lab')
from algorithms.expression import evaluate
def one(): return "1"
def num_small(n):
    T={1:"1",2:"(1+1)",3:"(1+1+1)"}
    return T[n]
def pow3(m):
    assert m>=1
    return "("+"*".join(["(1+1+1)"]*m)+")"
def mul(*xs): return "("+"*".join(xs)+")"
def add(*xs): return "("+"+".join(xs)+")"
TWO="(1+1)"; THREE="(1+1+1)"
E8=mul(TWO,TWO,TWO)                    # 8, 6 ones
E9=mul(THREE,THREE)                    # 9, 6
E10=add(E9,"1")                        # 10, 7
E37=add("1",mul(TWO,TWO,THREE,THREE))  # 37, 11
E82=add("1",pow3(4))                   # 82, 13
def one_plus_pow3(m): return add("1",pow3(m))
# E = sum_{i<24} 81^i = (1+3^4)(1+3^8)(1+3^16)(1+3^32(1+3^32))
EE=mul(E82, one_plus_pow3(8), one_plus_pow3(16), add("1",mul(pow3(32),one_plus_pow3(32))))
# D = 1 + 9*10*E
ED=add("1",mul(E9,E10,EE))
# a = 9*(3*37*E+1)+2
EA=add(mul(E9,add(mul(THREE,E37,EE),"1")),TWO)
E3A=mul(THREE,EA)
m=24;E=(81**m-1)//80;a=999*E+11;b=(a+1)//3;D=(9**49-1)//8
for name,ex,val in [("8",E8,8),("37",E37,37),("E",EE,E),("D",ED,D),("a",EA,a),("3a",E3A,3*a)]:
    ev=evaluate(ex)
    print(name, ev.value==val, ev.ones)
# full dip expressions for small q: D*(3a*R*prod_{i<q}(3^{98*2^i}+1)+37)
M=98;j=1
for q in range(0,5):
    k=j+M*2**q
    inner=[E3A,E8]+[one_plus_pow3(M*2**i) for i in range(q)]
    ex=mul(ED, add(mul(*inner),E37))
    ev=evaluate(ex)
    assert ev.value==a*3**k+b
    U=295+6+11+307+3*M*(2**q-1)+q
    print("q",q,"k",k,"ones",ev.ones,"formula",U,"3k+369 (F lower bound)",3*k+295+74, "dip margin",3*k+369-ev.ones)
