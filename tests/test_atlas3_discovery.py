"""Small independent checks for Atlas III D / EXP-0024."""
import csv
import importlib.util
import io
from pathlib import Path
import shutil
import subprocess

import pytest

HERE = Path(__file__).resolve().parents[1] / "experiments/EXP-0024-atlas3-discovery"


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name+".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


control = load("control")


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    path = tmp_path_factory.mktemp("discovery")
    c = control.independent(4096)
    (path / "table").write_bytes(c)
    return path, c


def test_roots_and_size(data):
    path, c = data
    assert list(c[:16]) == [0,1,2,3,4,5,5,6,6,6,7,8,7,8,8,8]
    adds = prods = 0
    for n in range(2,301):
        for x in range(1,n//2+1):
            adds += c[x]+c[n-x] == c[n]
            prods += x>1 and x*x<=n and n%x==0 and c[x]+c[n//x]==c[n]
    assert control.roots(c[:301]) == dict(leaf=1,sums=adds,products=prods,splits=adds+prods)
    with pytest.raises(ValueError):
        control.verify(path / "table")


def run(path, name, *args):
    if not shutil.which("g++"):
        pytest.skip("g++ required")
    target = path / name
    subprocess.run(["g++","-std=c++17","-O2",HERE/(name+".cpp"),"-o",target], check=True)
    out = subprocess.check_output([target,path/"table",*map(str,args)], text=True)
    return list(csv.DictReader(io.StringIO(out)))


def test_scan(data):
    path,c = data
    lo, hi = 119, len(c)-1
    got = run(path,"scan",lo,hi)
    from collections import defaultdict
    expected = defaultdict(list)
    for n in range(lo+1,hi+1):
        expected["fibre",c[n],0].append(n)
        x,h = n,0
        while x>5:
            x,h = c[x],h+1
        expected["height",h,0].append(n)
        t = (3*n+1)//2 if n%2 else n//2
        if t<=hi:
            expected["collatz",n%2,c[t]-c[n]].append(n)
        if n==lo+1 or c[n]!=c[n-1]:
            j=n+1
            while j<=hi and c[j]==c[n]:
                j+=1
            expected["run",j-n,0].append(n)
    for q in [2,3,4,5,6,7,8,10,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        for n in range(1,hi+1):
            if lo<q*n<=hi:
                expected["saving",q,c[n]+c[q]-c[q*n]].append(n)
            if lo<q*q*n<=hi and c[n]>=c[q*n]>=c[q*q*n]:
                i,j=c[n]-c[q*n],c[q*n]-c[q*q*n]
                expected["pair",q,(i>0)+2*(j>0)].append(n)
                if q==2:
                    expected["double",i,j].append(n)
    observed = {}
    for r in got:
        t,a,b = r["type"],int(r["a"]),int(r["b"])
        if t=="record":
            n=int(r["first"])
            assert int(r["last"])==a*n and c[n]+c[a]-c[n*a]==b
            continue
        observed[t,a,b] = tuple(int(r[k]) for k in ("count","first","last"))
    assert observed == {k:(len(v),min(v),max(v)) for k,v in expected.items()}
    assert subprocess.run([path/"scan",path/"table","0","9999"]).returncode != 0


def test_blocks(data):
    path,c=data
    rows=run(path,"blocks",1,2048)
    # Minimum number of distinct non-adjacent Fibonacci terms, by enumeration.
    z={0:0}
    prev=z.copy()
    a,b=1,2
    while a<=2048:
        prev,z=z,{**z, **{n+a:w+1 for n,w in prev.items()}}
        a,b=b,a+b
    from collections import defaultdict
    expected=defaultdict(list)
    for n in range(1,2049):
        x=n
        factors=[]
        while x>1:
            p=next(d for d in range(2,x+1) if x%d==0)
            x//=p
            factors.append(p)
        w=sum(n//3**i%3 for i in range(8))
        for name,value in dict(omega=len(set(factors)),Omega=len(factors),Zeckendorf=z[n],
                               binary=n.bit_count(),ternary=w,mod6=n%6,cost=c[n]).items():
            expected[name,value].append(n)
    for row in rows:
        group=expected.pop((row["feature"],int(row["value"])))
        assert [int(row[k]) for k in ("count","sum_C","tight","strict_drop","equal")]==[
            len(group),sum(c[n] for n in group),
            sum(c[2*n]-c[n]==2 for n in group),
            sum(c[2*n]<c[n] for n in group),sum(c[2*n]==c[n] for n in group)]
    assert not expected


def test_segment_and_cross(data):
    path,c=data
    if not shutil.which("g++"):
        pytest.skip("g++ required")
    for name in ("segment","cross"):
        subprocess.run(["g++","-std=c++17","-O2",HERE/(name+".cpp"),"-o",path/name],check=True)
    subprocess.run([path/"segment",path/"mini","4096"],check=True)
    assert (path/"mini").read_bytes()==c
    assert subprocess.run([path/"segment",path/"mini","73"]).returncode!=0
    assert (path/"mini").read_bytes()==c
    assert subprocess.run([path/"cross",path/"mini"]).returncode!=0


def test_freeze_and_outputs():
    def read(name):
        with (HERE/name).open() as f:
            return list(csv.DictReader(f))

    assert control.roots(bytes([0,1]))["splits"]==0
    for name, length in [("low.csv",400000000),("high.csv",3600000000)]:
        rows=read(name)
        for t in ("fibre","height","run"):
            assert sum(int(r["count"])*(int(r["a"]) if t=="run" else 1)
                       for r in rows if r["type"]==t)==length
    candidates=read("candidates.csv")
    assert len(candidates)==27
    assert all(int(r["Cn"])-int(r["C4n"])==2 and int(r["Cn"])-int(r["C2n"])!=1
               for r in candidates)


def test_mixed_and_calibration():
    from functools import lru_cache
    import itertools
    m = load("doubling")
    c = control.independent(700)
    # Independent unrestricted recurrence, including arbitrary summands
    # and grouped divisors. Only the small unpadded section is sampled.
    @lru_cache(None)
    def affine(a, b):
        if not b:
            return m.price(a)
        best = min(c[x]+affine(a,b-x) for x in range(1,b+1))
        for d in range(2,b+1):
            if b % d:
                continue
            u, shift = d, 0
            while u % 3 == 0:
                u, shift = u//3, shift+1
            if a % u == 0:
                best = min(best, c[d]-3*shift+affine(a//u,b//d))
        return best
    for a in m.divisors(40):
        for b in range(250):
            assert affine(a,b)==m.price(a)+m.mixed(b,a)
            assert m.mixed(b,a)==m.grid(b,a)
        for b in range(1,8):
            assert m.mixed(9*a*b,a)==m.mixed(a*b,a)
    assert [m.mixed(3301*a,a) for a in (1,2,4)]==[9,6,3]
    for top, nominal in [(2**15,30),(5*2**10,25)]:
        assert 3**(nominal-1)*10**3 < 3*9**3*top**3
    with pytest.raises(ValueError):
        m.matrix(2**16,1)
    with pytest.raises(ValueError):
        m.matrix(25,1)
    assert any(not witness for _,witness in m.cover(5,[(1,1)]))
    # Tiny arbitrary radix strings, including those with a factor 5.
    for bases in itertools.product((2,3,5),repeat=3):
        for x in range(1,90):
            q, v = x, 0
            for b in bases:
                q,r = divmod(q,b)
                v += r
            assert v+m.s(q)<=c[x]


def test_profile_certificates():
    import sys
    for script, out in (("doubling.py","supports.csv"),("exclude.py","exclusion.txt")):
        got = subprocess.check_output([sys.executable,HERE/script])
        assert got==(HERE/out).read_bytes()
    with (HERE/"supports.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len({r["support_in_time_order"] for r in rows if r["steps"]=="10"})==1024
    assert {r["support_in_time_order"] for r in rows if r["states"]=="excluded"}=={
        "001000100","011000100","001000010","001000110"}
    assert all(ok for ok,_ in load("score").score())


def test_short_obstruction_independent():
    # Exhaust residues directly. A zero stretch after i admits no gain
    # while the first binary cut of a maximizing i-path is still ahead.
    m = load("doubling")
    for support in m.EXCEPTIONS:
        good=[]
        for n in range(1,729):
            if n%3==0:
                continue
            live={0,*support}
            for p in (3,9,27,81,243,729):
                gains=[]
                for i in range(9):
                    low=(n<<i)%p
                    gains.append(m.s(low)-m.s(low+low))
                for i in live:
                    x=0
                    for j in range(i+1,10):
                        if j in support:
                            break
                        x+=gains[j-1]
                        if x>0:
                            break
                    if x>0:
                        break
                else:
                    live={i for i in live if i==0 or gains[i-1]<=0}
                    continue
                break
            else:
                assert 3 in live
                good.append(n)
        assert good==([91,727] if 8 in support else [91,182])
