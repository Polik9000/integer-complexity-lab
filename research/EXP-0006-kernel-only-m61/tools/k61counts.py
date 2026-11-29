import gzip, json, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from model_lib import work
claims={}; npr=0; small=set()
with gzip.open(sys.argv[1],"rt") as fh:
    for l in fh:
        r=json.loads(l)
        if r["type"]=="claim":
            m=int(r["m"])
            if m not in claims or claims[m][0]<r["j"]: claims[m]=(r["j"],[(int(p),int(e)) for p,e in r["f"]])
        elif r["type"]=="prime": npr+=1; small.update(int(q) for q in r["q"] if int(q)<65536)
S=P=0; hist={}; heavy=0
for m,(j,f) in claims.items():
    s,p=work(m,j,f); S+=s; P+=p
    b=min(p//50,40); hist[b]=hist.get(b,0)+1
print(json.dumps({"distinct_m":len(claims),"sum_checks":S,"prod_checks":P,"pratt_records":npr,"prod_hist_per50":dict(sorted(hist.items()))}))
