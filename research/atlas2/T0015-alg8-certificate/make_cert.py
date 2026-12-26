"""Produce certificates  C_*(n) >= v  with v = min_j L_j(n) from the table.

    python3 make_cert.py n [n ...]      (n:v to certify a chosen v instead)

K = 34 if (v-1) - 3log3 n < 34 delta(2), else 40 if < 40 delta(2), else
the number is reported infeasible.  Writes cert_<n>.json and the canonical
covering file covering_S<K>.txt (whose sha256 is covering_sha256).
"""
import json
import os
import sys

from alg7 import min_value
from certlib import CLAIM_TEXT, HERE, canonical_text, covering_sha256, rebuild, table_levels
from ldp import Table, defect_lt_kalpha, fmt


def main():
    tab = Table()
    cov = {}
    for arg in sys.argv[1:]:
        n, _, vs = arg.partition(':')
        n = int(n)
        L = table_levels(n, tab)
        v = int(vs) if vs else min(L)
        K = next((k for k in (34, 40) if defect_lt_kalpha(v - 1, n, k)), None)
        if K is None:
            k_need = next(k for k in range(41, 200) if defect_lt_kalpha(v - 1, n, k))
            print('n=%d v=%d: INFEASIBLE with K <= 40 (needs K >= %d)' % (n, v, k_need))
            continue
        if K not in cov:
            cov[K] = rebuild(K)
            with open(os.path.join(HERE, 'covering_S%d.txt' % K), 'w') as fh:
                fh.write(canonical_text(cov[K]))
        best, arg, hits = min_value(cov[K], n)
        cert = {'n': n, 'v': v, 'K_covering': K, 'covering_sha256': covering_sha256(cov[K]),
                'claim': CLAIM_TEXT}
        name = 'cert_%d.json' % n if not vs else 'cert_%d_v%d.json' % (n, v)
        with open(os.path.join(HERE, name), 'w') as fh:
            json.dump(cert, fh, indent=1)
            fh.write('\n')
        print('n=%d v=%d K=%d alg7-min=%s hits=%d -> %s' % (n, v, K, best, hits, name))


if __name__ == '__main__':
    main()
