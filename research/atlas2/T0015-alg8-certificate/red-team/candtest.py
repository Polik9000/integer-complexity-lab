import sys, random, time
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from build import Builder
from ldp import Table
import effs as E
tab = Table()
X = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 7
M = int(sys.argv[3]) if len(sys.argv) > 3 else 400
effs = E.make(tab, X)
random.seed(7)
report = []
class B2(Builder):
    def prune(self, cand, k1):
        S = Builder.prune(self, cand, k1)
        sample = cand if len(cand) <= M else random.sample(cand, M)
        loss = 0; nonempty = 0; r5 = 0
        for t, C, why in sample:
            before = effs(t, C, k1)
            if not before:
                continue
            nonempty += 1
            r = self.normalise(t, C, k1)
            after = set()
            if r is not None:
                if r != (t, C): r5 += 1
                for tp, Cp in self.truncate(r[0], r[1], k1, {}):
                    r2 = self.normalise(tp, Cp, k1)
                    if r2 is not None:
                        after |= effs(r2[0], r2[1], k1)
            if not before <= after:
                loss += 1
                print('LOSS k1=%d' % k1, why, t, C, sorted(before - after)[:4], flush=True)
        # union over the final S vs union over sample candidates
        covS = set()
        for p in S:
            covS |= effs(p[0], p[1], k1)
        candcov = set()
        for t, C, why in sample:
            candcov |= effs(t, C, k1)
        print('k1=%2d cand=%6d sampled=%d nonempty=%d modified(R5)=%d per-cand losses=%d  final-S misses vs sample=%d'
              % (k1, len(cand), len(sample), nonempty, r5, loss, len(candcov - covS)), flush=True)
        return S
b = B2(tab, verbose=False)
b.run(int(sys.argv[1]))
