# replicate hitmargin enumeration (no cost table); classify B<3^y vs B>=3^y
exec(open('research-loop/research/atlas2/T0021-family-L1/oddident.py').read().split('hits = []')[0])
out=[]
for t in (3,5,7,9,27,81):
  for y in range(1,40):
    if (t-1)*y>120: break
    D=(3**(t*y)-1)//(3**y-1)
    for B in range(1,3**8):
      if B%3==0: continue
      X=3*B*D-1
      for j in range(0,60):
        m=3**(j+1)+1
        if m>X: break
        if X%m: continue
        a=X//m; fs=famshape(a)
        if not fs: continue
        l=fs[-1]; g=fs[-2] if len(fs)>1 else 2
        out.append((t,y,B,B<3**y,j,len(fs),l,g))
print("hits",len(out),"with B<3^y:",sum(o[3] for o in out))
print([o for o in out if o[3]])
print("max l-(2g+j) over all hits:", max(o[6]-(2*o[7]+o[4]) for o in out))
