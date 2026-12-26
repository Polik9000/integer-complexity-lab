import sys, math
L3=lambda x: math.log(x)/math.log(3)
gs={'log3 b':lambda a,b:L3(b),'2log3 b':lambda a,b:2*L3(b),'log3(ab)':lambda a,b:L3(a*b),
    '2log3(ab)':lambda a,b:2*L3(a*b),'2log3 b+log3 a':lambda a,b:2*L3(b)+L3(a),'log3(a+b)':lambda a,b:L3(a+b),
    '2log3(a+b)':lambda a,b:2*L3(a+b), '1.5log3(ab)':lambda a,b:1.5*L3(a*b)}
best={(g,s):(-1e9,None) for g in gs for s in ('below','above')}
ratio={s:(0,None) for s in ('below','above')}
for line in open(sys.argv[1]):
    a,k,b,lhs,F,delta,Ka,Jm=line.split(); a=int(a);k=int(k);b=int(b);lhs=int(lhs);F=int(F)
    s='below' if lhs<F else 'above'
    for g,fn in gs.items():
        m=k-fn(a,b)
        if m>best[(g,s)][0]: best[(g,s)]=(m,line.strip())
    r=k/L3(3*a*b)
    if r>ratio[s][0]: ratio[s]=(r,line.strip())
for key,v in best.items(): print(key, round(v[0],3), v[1])
print(ratio)
