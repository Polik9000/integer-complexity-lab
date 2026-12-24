# Independent check of family a_m: identity, digit sum, expression cost, log bound, side condition
import sys, math, subprocess
from fractions import Fraction
sys.path.insert(0, '.')  # run from the repository root
from algorithms.expression import evaluate
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def E(n): return n.bit_length()-1 + bin(n).count('1') - 1
# my own repunit builder: R_n=(3^n-1)/2, binary method on n (independent code)
def rep(n):
    if n == 1: return "1", 1
    if n == 2: return "(1+1)*(1+1)", 4
    if n % 2 == 0:
        e, c = rep(n//2); t = n//2
        return f"({e})*({'*'.join(['(1+1+1)']*t)}+1)", c + 3*t + 1
    e, c = rep(n-1)
    return f"(1+1+1)*({e})+1", c + 4
def a_of(m): return 1 + 4*(3**m+1)*(1 + (3**m-3)//2*(3**(2*m-1)+1))
bad = []
minmargin = 9
for m in range(2, 301):
    a = a_of(m); t = 3**m
    assert 3*a == 2*t**4 - 4*t**3 - 3
    assert a + 1 == 3**(3*m-1)*(2*t-4)
    assert (2*t-4) % 3 != 0
    assert s3(2*t-4) == 2*m, m
    re, rc = rep(m-1)
    assert rc == 3*(m-1) - 3 + E(m-1) or m-1 == 1, (m, rc)
    th = lambda e: '*'.join(['(1+1+1)']*e)
    ex = f"1+(1+1)*(1+1)*({th(m)}+1)*(1+(1+1+1)*({re})*({th(2*m-1)}+1))"
    ones = ex.count('1')
    ev = evaluate(ex)
    assert ev.value == a, m
    if m >= 3: assert ones == 12*m + 2 + E(m-1), (m, ones, 12*m+2+E(m-1))
    # log bound: 3 log3 a - 12m  (exact-ish via scaling)
    sh = 4*m - 40
    x = a // 3**sh if sh > 0 else a
    l3 = (sh if sh > 0 else 0) + math.log(x, 3)
    marg = 3*l3 - (12*m - 1.141)
    if m >= 5: minmargin = min(minmargin, marg)
    if m >= 5 and marg <= 0: bad.append(m)
    # side condition: Delta(a)+2 < 2m using Delta <= ones - ceil(3log3 a)
    D = ones - math.ceil(3*l3)
    if m >= 3 and not (D + 2 < 2*m): bad.append(('side', m))
    if m in (2,3,4,5,6,7,18,155,295): print(m, ones, "3log3a-12m=%.5f" % (3*l3-12*m), "Delta<=", D, "s(A)=", 2*m)
print("bad", bad, "min margin over m>=5: %.6f" % minmargin)
# compare with repo expression for some m
for m in (5, 7, 18, 155, 295):
    out = subprocess.run([sys.executable, '-I', 'research/atlas2/T0040-K-general/family_am.py', '0', '--expr', str(m)], capture_output=True, text=True).stdout.strip()
    ev = evaluate(out)
    print("repo expr m=%d value_ok=%s ones=%d bound=%d" % (m, ev.value == a_of(m), out.count('1'), 12*m+2+E(m-1)))
