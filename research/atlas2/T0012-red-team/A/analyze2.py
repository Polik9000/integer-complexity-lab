import sys, math
L3=lambda x: math.log(x)/math.log(3)
Ls=[0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,6]
parts={'0':lambda a,b:0,'log3(a+b)':lambda a,b:L3(a+b),'2log3b+log3(a+b)':lambda a,b:2*L3(b)+L3(a+b),'log3(ab)':lambda a,b:L3(a*b),'2log3(ab)':lambda a,b:2*L3(a*b)}
best={(p,L):(-1e9,None) for p in parts for L in Ls}
for line in open(sys.argv[1]):
    a,k,b,lhs,F,delta,Ka,Jm=line.split(); a=int(a);k=int(k);b=int(b);lhs=int(lhs);F=int(F);delta=float(delta)
    if lhs>=F: continue   # only 'below' (cheaper formula) mismatches here
    for p,fn in parts.items():
        m=k-fn(a,b)
        for L in Ls:
            if delta<=L+1e-9 and m>best[(p,L)][0]: best[(p,L)]=(m,line.strip())
for p in parts:
    print('log part:',p)
    for L in Ls: print('  Lambda<=%.1f  max k-part = %s   %s'%(L, round(best[(p,L)][0],3), best[(p,L)][1]))
