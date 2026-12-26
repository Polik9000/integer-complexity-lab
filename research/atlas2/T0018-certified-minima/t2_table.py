"""Task-2 table from batch_cert JSONL output(s)."""
import json, sys
from patterns import PATTERNS
recs = {}
for path in sys.argv[1:]:
    for l in open(path):
        r = json.loads(l)
        recs.setdefault(r['n'], []).append(r)
print('| pattern | n | C(n) | v = C_* | K used | verdict | alg7 min | pairs w/ sol. | time s | full pattern = listed |')
print('|---|---:|---:|---:|---:|---|---|---:|---:|---|')
nc = ni = 0
for pat, n in PATTERNS:
    for r in recs.get(n, []):
        ok = r.get('drops') == pat
        if r['verdict'] == 'ACCEPT':
            nc += ok
        if r['verdict'] == 'INFEASIBLE':
            ni += 1
        print('| %s | %d | %d | %d | %s | %s | %s | %s | %s | %s |' % (
            pat, n, r['C'], r['v'], r['K'] if r['verdict'] != 'INFEASIBLE' else '(needs %s)' % r['note'].split()[-1],
            r['verdict'], r.get('alg7_min', '-') if r.get('alg7_min') is not None else ('+inf' if 'alg7_min' in r else '-'),
            r.get('hits', '-'), r['time'], ('yes' if ok else 'NO') if r['verdict'] == 'ACCEPT' else '-'))
print('certified with matching pattern: %d; infeasible: %d' % (nc, ni))
