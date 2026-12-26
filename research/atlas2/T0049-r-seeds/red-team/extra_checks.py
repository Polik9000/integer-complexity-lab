"""Red team T0049: extra checks used in phase2.md (uses my_vetaC.py and my_P.py from this directory).
(a) identity s(c_J U) = n prod_{k in J} sigma_k, s(c_J) = prod sigma_k, c_J U < 3^h  for n <= 4, q in {1..4}^3, all J;
(b) broad-clean chains (README definition) that really contain a node meeting R_t / a collision pair (K0, K0+{k}):
    how many, and their minimum Theorem C slack;
(c) violations of (P) (and its t = 1 analogue) by step index t, for r = 3.
Usage: python3 extra_checks.py
"""
import itertools, importlib.util, os, random, sys, collections
here = os.path.dirname(os.path.abspath(__file__))
def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(here, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sys.argv = sys.argv[:1]
mv = load("my_vetaC"); mp = load("my_P")
# (a)
bad = cnt = 0
for n in range(1, 5):
    for qs in itertools.product(range(1, 5), repeat=3):
        P = mv.setup(n, qs)
        for J in mv.subsets(range(3)):
            cJ = mv.cJ(P, J); prod = 1
            for k in J: prod *= P['sig'][k]
            cnt += 1
            bad += not (mv.s(cJ * P['U']) == n * prod and mv.s(cJ) == prod and cJ * P['U'] < 3 ** P['h'])
print(f"(a) s(c_J U) = n prod sigma_k etc.: {cnt} cases, failures {bad}")
# (b)
rng = random.Random(7)
for n, qs in [(2, (1, 1)), (2, (1, 3)), (1, (1, 1, 1)), (1, (1, 2, 2))]:
    P = mv.setup(n, qs)
    tot = withK = withcol = 0; minK = mincol = None
    for ch in mv.chains(P['r']):
        groups, rest = ch; p = len(groups); allg = list(groups) + [rest]
        for _ in range(1500 if P['r'] == 2 else 500):
            g = mv.gen_chain(P, ch, rng, broad=True, collide=True)
            if g is None: continue
            D, T, ii = g
            ev = mv.evaluate(P, ch, D, T, True)
            if ev is None: continue
            tot += 1; hasK = hascol = False
            for t in range(1, p + 1):
                pcs = mv.decompose(P, D[t], mv.subsets(range(P['r'])))
                Rt = set(allg[t - 1])
                for K in pcs:
                    if set(K) & Rt:
                        hasK = True
                        if any(tuple(sorted(set(K) - {k})) in pcs for k in set(K) & Rt): hascol = True
            if hasK: withK += 1; minK = ev[0] if minK is None else min(minK, ev[0])
            if hascol: withcol += 1; mincol = ev[0] if mincol is None else min(mincol, ev[0])
    print(f"(b) n={n} qs={qs}: valid broad chains {tot}, with a node meeting R_t {withK} (min Theorem C slack {minK}),"
          f" with a collision pair {withcol} (min slack {mincol})")
# (c)
for n, qs in [(1, (1, 1, 1)), (1, (1, 2, 2)), (2, (1, 3, 7))]:
    P = mv.setup(n, qs); rng = random.Random(5)
    cnt = collections.Counter(); worst = {}
    for ch in mv.chains(3):
        if len(ch[0]) < 2: continue
        for _ in range(1500):
            g = mp.gen(P, ch, rng)
            if g is None: continue
            D, T, ii = g
            res, slN = mp.test(P, ch, D, T)
            for t, a, b in res:
                cnt[(t, 'tested')] += 1
                if a < 0:
                    cnt[(t, 'P-viol')] += 1
                    if t not in worst or a < worst[t][0]: worst[t] = (a, b, mv.label(ch), slN)
    print(f"(c) n={n} qs={qs}: {dict(sorted(cnt.items()))}; worst per t (P, P', order, (N) slack) {worst}")
