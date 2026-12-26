exec(open('fact.py').read().split("def rho")[0])
ps=[]
for m in range(1,70):
    E=(81**m-1)//80; a=999*E+11
    if probprime(a): ps.append(m)
print("probable prime m<70:",ps)
