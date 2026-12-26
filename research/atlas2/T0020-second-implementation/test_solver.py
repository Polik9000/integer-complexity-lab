"""Validate solver.min_value against brute force on random pairs/n."""
import pickle, random, sys, time
import ldp, solver
S = pickle.load(open('S_upto_34.pkl','rb'))
random.seed(20)
pairs = list(S[34].items())
# bias: include pairs of each degree
bydeg = {}
for f, C in pairs:
    bydeg.setdefault(ldp.deg(f), []).append((f, C))
tests = 0; mism = 0; nsol = 0
t = time.time()
for d, lst in sorted(bydeg.items()):
    for f, C in random.sample(lst, min(60, len(lst))):
        V = solver.lemma61_bound(f)
        # n's: realizable ones (f at random small exponents times/over powers of 3) and random
        ns = []
        for _ in range(4):
            e = [random.randint(0, 3) for _ in range(d)]
            N = ldp.eval_list(f, e)
            sh = random.randint(-2, 2)
            if sh >= 0: ns.append(N * 3**sh)
            elif N % 3**(-sh) == 0: ns.append(N // 3**(-sh))
            else: ns.append(N)
        ns += [random.randint(1, 10**6) for _ in range(3)]
        for n in ns:
            if n > 10**9: continue
            a, _ = solver.min_value(f, C, n, V)
            b = solver.brute_min_value(f, C, n, V)
            tests += 1
            nsol += a is not None
            if a != b:
                mism += 1
                print('MISMATCH', ldp.to_str(f), C, n, a, b)
print('tests', tests, 'with solutions', nsol, 'mismatches', mism, 'secs', round(time.time()-t,1))
