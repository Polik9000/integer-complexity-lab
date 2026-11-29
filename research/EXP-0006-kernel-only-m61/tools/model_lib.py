import gzip, json, glob, sys
def unpack(n):
    d=[]
    while n: d.append(n % 2**64); n//=2**64
    return list(zip(d[::2], d[1::2]))
def work(m, j, f):
    if 3**j < m**3: return (0, 0)
    t=3**j; x=1; s=0
    while 2*x<=m and (x*(m-x))**3<=t: s+=1; x+=1
    ds=[1]
    for p,e in f: ds=[a*p**k for a in ds for k in range(e+1)]
    return (s, sum(1 for a in ds if a>=2 and a*a<=m))
def filecounts(path):
    c=s=p=0
    for l in open(path):
        m,j,fac=map(int,l.split()); a,b=work(m,j,unpack(fac)); c+=1; s+=a; p+=b
    return c,s,p
