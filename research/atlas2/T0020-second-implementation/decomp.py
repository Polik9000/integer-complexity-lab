"""For pairs of A not covered (as a single substitution instance) by a pair of B, try to
cover them by a finite union of pieces: split a variable x into {x = 3^0} (only for minimal
variables: a direct truncation, TCS Prop 4.1) and {x -> 3x} (shift: subnode label * 3, budget +3).
A piece is closed if it is a substitution instance of a pair of B (compare.check), or provably
useless for leaders of delta < K alpha: ldp.useless (tree cost < budget, or non-leader root),
or delta_{g,D}(0,..,0) >= K alpha (every represented N then has delta >= K alpha).
usage: decomp.py A_spec B_spec notcovered.jsonl K maxdepth out.jsonl"""
import sys, json, math, time
from multiprocessing import Pool
import ldp, compare
from ldp import deg

K = int(sys.argv[4]); MAXD = int(sys.argv[5])

def shift_paths(node, path=()):
    for i, (c, s) in enumerate(node[1]):
        yield path + (i,)
        yield from shift_paths(s, path + (i,))

def shift(node, path):
    a, ch = node
    i = path[0]
    c, s = ch[i]
    if len(path) == 1:
        s2 = (s[0] * 3, s[1])
    else:
        s2 = shift(s, path[1:])
    return ldp.mk(a, ch[:i] + ((c, s2),) + ch[i + 1:])

def closed(g, D):
    if ldp.useless(g, D):
        return 'useless'
    if ldp.cmp_defect(D, ldp.val1(g), K) >= 0:
        return 'defect>=K'
    r = compare.check((g, D))
    if r[2] is not None:
        return 'instance'
    return None

def cover(g, D, depth, stats):
    st = closed(g, D)
    if st:
        stats[st] = stats.get(st, 0) + 1
        return True
    if depth >= MAXD or deg(g) == 0:
        return False
    # try each minimal variable as split variable
    for p in ldp.minimal_paths(g):
        # path in shift coordinates equals minimal path
        zero = ldp.substitute(g, p, 0)
        sh = shift(g, p)
        st1 = dict(stats)
        if cover(zero, D, depth + 1, st1) and cover(sh, D + 3, depth + 1, st1):
            stats.clear(); stats.update(st1)
            return True
    # shift-only on non-minimal variables (x -> 3x covers e>=1; e=0 slice not representable)
    return False

def job(item):
    s, D = item
    g = None
    return s

if __name__ == '__main__':
    A = compare.load(sys.argv[1])
    names = {r[0] for r in map(json.loads, open(sys.argv[3])) if r[2] is None}
    items = [(f, C) for f, C in A.items() if ldp.to_str(f) in names]
    def work(it):
        f, C = it
        stats = {}
        ok = cover(f, C, 0, stats)
        return (ldp.to_str(f), C, ok, stats)
    t = time.time()
    from collections import Counter
    cnt = Counter()
    compare.init(sys.argv[2])
    import multiprocessing as mp
    with mp.get_context('fork').Pool(4) as p, open(sys.argv[6], 'w') as fh:
        for r in p.imap(work, items, chunksize=10):
            fh.write(json.dumps(r) + '\n'); cnt[r[2]] += 1
    print(dict(cnt), 'secs', round(time.time() - t, 1))
