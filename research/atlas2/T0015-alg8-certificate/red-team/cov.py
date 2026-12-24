import sys, os, subprocess, time
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from build import Builder
from ldp import Table
HERE = os.path.dirname(os.path.abspath(__file__))
COST = os.environ["ICL_COST_BIN"]
LIM = int(os.environ.get("LIM", "0")) or None

def expand(t):
    """own: tree (K, ((sub,c),...)) -> (dict mask->coef, nvars)"""
    K, ch = t
    poly = {0: K}; nv = 0
    for sub, c in ch:
        sp, snv = expand(sub)
        # shift sub's variables by nv, new var index nv+snv
        fac = {}
        for m, v in sp.items():
            fac[(m << nv) | (1 << (nv + snv))] = v
        fac[0] = fac.get(0, 0) + c
        new = {}
        for m1, v1 in poly.items():
            for m2, v2 in fac.items():
                assert m1 & m2 == 0
                new[m1 | m2] = new.get(m1 | m2, 0) + v1 * v2
        poly = new; nv += snv + 1
    return poly, nv

def covered(pairs, lim=None):
    lines = []
    for t, C in pairs:
        p, nv = expand(t)
        lines.append('%d %d %d %s' % (C, nv, len(p), ' '.join('%d %d' % mc for mc in sorted(p.items()))))
    args = [os.path.join(HERE, 'effreps'), COST] + ([str(lim)] if lim else [])
    out = subprocess.run(args, input='\n'.join(lines) + '\n', capture_output=True, text=True, check=True).stdout
    return {int(l.split()[0]) for l in out.split('\n') if l}

def exactB(leaders, k):
    return {n for n, c in leaders if 3 ** c * 2 ** (3 * k) < n ** 3 * 3 ** (2 * k)}

if __name__ == '__main__':
    K = int(sys.argv[1]); lf = sys.argv[2]
    leaders = [tuple(map(int, l.split())) for l in open(lf)]
    tab = Table()
    variants = {'full': {}, 'noD2': dict(D2=False), 'notrunc': dict(trunc=False),
                'noleaf': dict(leafrule=False), 'none': dict(trunc=False, D2=False, leafrule=False)}
    sel = sys.argv[3:] or list(variants)
    res = {}
    for v in sel:
        t0 = time.time()
        b = Builder(tab, verbose=False, **variants[v]); b.run(K)
        per = {}
        for k in range(1, K + 1):
            cov = covered([(p[0], p[1]) for p in b.S[k]], LIM)
            B = {n for n in exactB(leaders, k) if LIM is None or n < LIM}
            per[k] = (len(b.S[k]), len(B), len(B - cov), len(cov - B), sorted(B - cov)[:5])
        res[v] = per
        print(v, '%.0fs' % (time.time() - t0), flush=True)
        for k in range(1, K + 1):
            print('   k=%2d |S|=%5d |B|=%6d missing=%d extra_eff=%d %s' % ((k,) + per[k]), flush=True)
