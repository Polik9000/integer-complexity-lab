"""Red team T0054: compare reverse-search violations with the T0050 envelopes (OBSERVATION there):
   minus: W*_- <= 4 delta + 0.16,  plus: W*_+ <= 4 delta + 5.58  (uncensored heads < 2187).
Reads the viol.json of revsearch.py; delta(a) = C(a) - 3 log3 a with the exact C(a) stored in the record.
Lists, per side, the records exceeding the envelope (minus: side regime only), with s(b) and the head's structure check.
Usage: python3 rt_envelope.py viol.json"""
import sys, json, math
V = json.load(open(sys.argv[1]))
def s3(n):
    t = 0
    while n:
        t += n % 3; n //= 3
    return t
for side, off in (('minus', 0.16), ('plus', 5.58)):
    ex = {}
    for d in V:
        if d['side'] != side or (side == 'minus' and not d['side_regime']):
            continue
        delta = d['Ca'] - 3 * math.log(d['a'], 3)
        exc = d['W'] - (4 * delta + off)
        if exc > 0 and exc > ex.get(d['a'], (-1,))[0]:
            ex[d['a']] = (exc, d['W'], delta, d['ell'], d['M'], d['c'], d['K'])
    print(f"# {side}: heads exceeding W <= 4 delta + {off}: {len(ex)}" + (" (side regime only)" if side == 'minus' else " (none in side regime)"))
    for a, (exc, W, delta, ell, M, c, K) in sorted(ex.items(), key=lambda t: -t[1][0])[:10]:
        print(f"   a={a} ell={ell} delta={delta:.2f} W={W} excess={exc:.2f} s(b)={s3((a + 1) // 3)} M={M} K={K} c={c} a-M={a - M}")
