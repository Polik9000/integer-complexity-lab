"""T0021: check every hypothesis of Lean `dipG` for one member of the T0007 family.

a = 999*E + 11, E = (81^24 - 1)/80 (t = 49, m = 24), b = (a+1)/3, D = (9^49 - 1)/8, R = 8, B = 37, M = 98, j = 1.
Checks: family shape, identity 3a + b = B*D, D*R + 1 = 3^M, primality of a (Pocklington certificate cert_a24.json,
checked by pock_check.py), cost upper bounds by expressions accepted by the strict parser algorithms/expression.py,
star a >= v0 := least v with 3^v >= a^3 (Selfridge bound ||n|| >= 3 log_3 n applied to 3^K a), s(b),
and the inequality of dipG; numeric spot checks of the full expression for q = 0, 1, 2.
Usage: python3 instance24.py   (from this directory; needs the repository root on sys.path)"""
import os, sys, subprocess, math
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from algorithms.expression import evaluate
m = 24; t = 2*m + 1; y = 2; M = t*y; j = 1; B = 37; R = 8
E_ = (81**m - 1)//80; a = 999*E_ + 11; b = (a + 1)//3; D = (9**t - 1)//8
def s3(n):
    s = 0
    while n: s += n % 3; n //= 3
    return s
def digits3(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
# family shape a = 3^l + sum_{i<r} 3^{l_i} + 11, 3 <= l_1 < ... < l_{r-1} < l
assert a % 27 == 11 and all(x in (0, 1) for x in digits3((a - 11)//27))
ex = [i + 3 for i, x in enumerate(digits3((a - 11)//27)) if x]
l = ex[-1]; r = len(ex)
assert (a + 1) % 3 == 0 and a % 3 != 0 and b % 3 != 0 and b < a and s3(b) == r + 2
assert 3*a + b == B*D and D*R + 1 == 3**M and a*3**j <= B*D
print(f'family member: l = {l}, r = {r}, s(b) = {s3(b)}, a has {len(str(a))} digits')
out = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pock_check.py'),
                      os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cert_a24.json')], capture_output=True, text=True)
assert out.stdout.strip() == f'PRIME {a}', out.stdout
print('a prime (Pocklington certificate accepted)')
def pow3(e): return '*'.join(['(1+1+1)']*e) if e > 0 else '1'
fac = [f'({pow3(4*2**i)}+1)' for i in range(3)]
Eexpr = '*'.join(fac + [f'({pow3(32)}*({pow3(32)}+1)+1)'])                      # E = prod_{i<3}(81^(2^i)+1) * (81^16+81^8+1)
e111 = '((1+1+1)*((1+1)*(1+1)*(1+1+1)*(1+1+1)+1))'                               # 111 = 3*37
X = {'E': (Eexpr, E_),
     'a': (f'((1+1)+(1+1+1)*(1+1+1)*({e111}*{Eexpr}+1))', a),                    # a = 2 + 9(111E + 1)
     '3a': (f'(1+1+1)*((1+1)+(1+1+1)*(1+1+1)*({e111}*{Eexpr}+1))', 3*a),
     'D': (f'(1+(1+1+1)*(1+1+1)*(1+1)*(1+1+1+1+1)*{Eexpr})', D),               # D = 1 + 90E
     'R': ('((1+1)*(1+1)*(1+1))', R),
     'B': ('((1+1)*(1+1)*(1+1+1)*(1+1+1)+1)', B)}
cost = {}
for k, (s, v) in X.items():
    ev = evaluate(s); assert ev.value == v, k; cost[k] = ev.ones
print('cost upper bounds:', cost)
v0 = 0
while 3**v0 < a**3: v0 += 1
print('star a >=', v0, '(least v with 3^v >= a^3)')
lhs0 = cost['D'] + cost['R'] + cost['B'] + cost['3a'] + 1
rhs = 3*M + v0 + s3(b) + 3*j
qmax = rhs - lhs0 - 1
print(f'dipG inequality: {lhs0} + q < {rhs}, holds for q <= {qmax}; k = 1 + 98*2^q up to {1 + M*2**qmax}')
for q in range(3):                                                              # full expression, spot check
    k = j + M*2**q
    P = '*'.join(f'({pow3(M*2**i)}+1)' for i in range(q)) or '1'
    full = f'{X["D"][0]}*({X["3a"][0]}*{X["R"][0]}*{P}+{X["B"][0]})'
    ev = evaluate(full)
    assert ev.value == a*3**k + b
    bound = 3*k + v0 + s3(b)
    print(f'q={q}: k={k}, expression with {ev.ones} ones evaluates to a*3^k+b; 3k + F lower bound = {bound}; dip margin {bound - ev.ones}')
    if '--write-certs' in sys.argv and q in (0, 2):
        import json
        cid = f'ATLAS2-T0021-N{k}'
        cert = {'id': cid, 'n': str(a*3**k + b), 'n_form': f'a*3^{k} + b, a = 999*(81^24-1)/80 + 11, b = (a+1)/3',
                'claim': f'||a*3^{k} + b|| <= {ev.ones}', 'ones': ev.ones,
                'evidence_status': 'COMPUTATIONALLY VERIFIED (upper bound only)',
                'provenance': {'source': 'loop task T0021, research/atlas2/T0021-family-L1/instance24.py',
                               'repository': 'Polik9000/integer-complexity-lab, branch research/loop', 'date': '2026-12-24'},
                'method': 'factorization a*3^k + b = D*(3a*R*prod_{i<q}(3^(98*2^i)+1) + 37), D = (9^49-1)/8, R = 8 (Lean dipG_factor)',
                'notes': f'With F(a,b) = C_*(a) + s(b) >= 295 + 74 (a prime, R-0338) this is a dip of at least {bound - ev.ones} below 3k + F(a,b) (R-0339, refutes H-0011 at k = {k} >= 342 when q = 2).',
                'expression': full}
        out = os.path.join(ROOT, 'certificates', 'atlas2', cid + '.json')
        json.dump(cert, open(out, 'w'), indent=2); print('wrote', out)
lam0 = (cost['a'] - 3*math.log(a, 3)) + s3(b)
print(f'(L1) threshold for this (a,b): c1*(Lambda0+1) + c0*(log3(a+b)+1) <= c1*{lam0 + 1:.2f} + c0*{math.log(a + b, 3) + 1:.2f}')
