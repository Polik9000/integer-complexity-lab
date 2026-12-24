"""Upper-bound search: can ||n|| <= B be shown by decompositions that reach the exact table (n <= 4e9)?
Moves: n = d * (n/d) for small d or special cheap d (3^y+1, 3^y+2, 2*3^y+1, 3^y-1 ...); n = x + (n - x) for small x.
Pruning: C(m) >= 3 log3 m (Selfridge), so a node with budget B < 3 log3 m is dead.  Returns an expression string or None."""
import mmap, math, sys
f = open(__import__('os').environ.get('ICL_COST_BIN','cost.bin'), 'rb'); C = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); NT = len(C) - 1
L3 = math.log(3)
SMALLD = [d for d in range(2, 200)]
SPECIAL = []
for y in range(1, 60):
    for v, c in ((3**y + 1, 3*y + 1), (3**y + 2, 3*y + 2), (2*3**y + 1, 3*y + 3), (4*3**y + 1, 3*y + 5)):
        SPECIAL.append((v, c))
fail = {}   # n -> largest budget known to fail
def lb(n): return 3 * math.log(n) / L3 - 1e-9
def expr(n):
    return str(n)
def search(n, B, depth=0):
    if n <= NT:
        return (str(n) if C[n] <= B else None)
    if B < lb(n): return None
    if fail.get(n, -1) >= B: return None
    # factor 3 first
    if n % 3 == 0:
        r = search(n // 3, B - 3, depth + 1)
        if r: return '3*(' + r + ')'
    for d in SMALLD:
        if d % 3 == 0: continue
        if n % d == 0 and d <= NT:
            r = search(n // d, B - C[d], depth + 1)
            if r: return f'{d}*(' + r + ')'
    for v, c in SPECIAL:
        if v < n and n % v == 0:
            q = n // v
            r = search(q, B - c, depth + 1)
            if r: return f'[{v}]*(' + r + ')'
    slack = B - lb(n)
    x = 1
    while x <= 60 and C[x] <= slack + 1e-9:
        r = search(n - x, B - C[x], depth + 1)
        if r: return f'{x}+(' + r + ')'
        x += 1
    fail[n] = max(fail.get(n, -1), B)
    return None
if __name__ == '__main__':
    n = int(sys.argv[1]); B = int(sys.argv[2]); print(search(n, B))
