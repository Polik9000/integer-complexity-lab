"""Create tampered copies for n = 1787 (all must be REJECTED by check_cert.py)
and show, as a diagnostic, what Algorithm 7 would report on the tampered
coverings if the rebuild check (a) were skipped.

 (i)   tamper_i_cert_1787_v25.json      v + 1 instead of v
 (ii)  tamper_ii_S34.txt                covering without the pair attaining v
       tamper_ii_cert_1787.json         certificate pinned to that file's sha
 (iii) tamper_iii_S34.txt               that pair with cost lowered by 1
       tamper_iii_cert_1787.json        certificate pinned to that file's sha
 (iv)  tamper_iv_cert_1787_claim.json   claim text altered
"""
import json

from alg7 import min_value, solve
from certlib import canonical_text, covering_sha256, parse_pairs
from ldp import fmt

cert = json.load(open('cert_1787.json'))
n, v = cert['n'], cert['v']
pairs = parse_pairs(open('covering_S34.txt').read(), allow_progress=False)
assert covering_sha256(pairs) == cert['covering_sha256']
best, arg, hits = min_value(pairs, n)
assert best == v
rel = sorted({(t, C) for t, C in [(pairs[i][0], pairs[i][1]) for i, _ in arg]})
print('pairs attaining the minimum %d for n=%d: %s' % (v, n, ['%s : %d' % (fmt(t), C) for t, C in rel]))
t0, C0 = rel[0]


def dump(name, obj):
    with open(name, 'w') as fh:
        json.dump(obj, fh, indent=1)
        fh.write('\n')


dump('tamper_i_cert_1787_v25.json', dict(cert, v=v + 1))

p2 = [p for p in pairs if p != (t0, C0)]
assert len(p2) == len(pairs) - 1
open('tamper_ii_S34.txt', 'w').write(canonical_text(p2))
dump('tamper_ii_cert_1787.json', dict(cert, covering_sha256=covering_sha256(p2)))

p3 = [(t, C - 1) if (t, C) == (t0, C0) else (t, C) for t, C in pairs]
open('tamper_iii_S34.txt', 'w').write(canonical_text(p3))
dump('tamper_iii_cert_1787.json', dict(cert, covering_sha256=covering_sha256(p3)))

dump('tamper_iv_cert_1787_claim.json', dict(cert, claim='C_*(n) >= v (stable)'))

print('diagnostic (NOT a check; skipping (a) would be unsound):')
for name, P in [('(ii) pair removed', p2), ('(iii) cost - 1', p3)]:
    b, a, h = min_value(P, n)
    print('  %s: Algorithm 7 minimum on the tampered list = %s (%d pairs hit); '
          'v = %d would %s step (c)' % (name, b, h, v, 'pass' if b is None or b >= v else 'FAIL'))
b, a, h = min_value(p2, n)
print('  (ii) with the FALSE claim v = %d: step (b) %s, step (c) on the tampered list %s -> a checker '
      'that trusted the file would accept a false claim; the rebuild check (a) is what rejects it'
      % (v + 1, 'passes' if __import__('ldp').defect_lt_kalpha(v, n, 34) else 'fails',
         'passes' if b is None or b >= v + 1 else 'fails'))
