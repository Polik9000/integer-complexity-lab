"""Red team V: numeric check of the constants in the (RA)/(RP)-from-Věta-W derivations and of theta/W* sizes."""
import math
psi = lambda D: 1 + 2*math.log2(D+2) + math.log2(14.5 + 2.53*math.log2(D+2))
theta = lambda W: 5*math.log2(math.log2(W) + 2)
ok1 = all(math.log2(14.5+2.53*t) <= t + 3.1 for t in [1 + i/1000 for i in range(100000)])
ok2 = all(2*math.log2(14.5+2.53*t) <= t + 7.2 for t in [1 + i/1000 for i in range(100000)])
print("log2(14.5+2.53t) <= t+3.1 on [1,101]:", ok1, " 2log2(...) <= t+7.2:", ok2, " values at t=1:", math.log2(17.03), 2*math.log2(17.03))
def solve(f, X):          # min S >= 0 with f(S) >= X (f increasing)
    if f(0) >= X: return 0.0
    lo, hi = 0.0, 1.0
    while f(hi) < X: hi *= 2
    for _ in range(80):
        mid = (lo+hi)/2
        if f(mid) >= X: hi = mid
        else: lo = mid
    return hi
worstRA = worstRP = 1e9
for e in [i/10 for i in range(0, 1201)]:
    W = 2**e
    if W < 1: continue
    dmin = solve(lambda d: d + psi(d), math.log2(2*W))
    worstRA = min(worstRA, dmin - (math.log2(W) - theta(W)))
    if W >= 2:
        smin = solve(lambda S: S + 2*psi(S/2), math.log2(W/2))
        worstRP = min(worstRP, smin - (math.log2(W) - theta(W)))
print(f"RA: min over W in [1,2^120] of delta_min(W) - (log2 W - theta(W)) = {worstRA:.3f}  (note claims >= -4 with c1=0)")
print(f"RP: min over W of S_min(W) - (log2 W - theta(W)) = {worstRP:.3f}  (note claims >= -11)")
print("theta(3) =", round(theta(3), 3))
x = 1.0
while not all(e - 5*math.log2(e+2) > 0 for e in [x + i/100 for i in range(0, 20000)]): x += 0.01
print("log2 W - theta(W) > 0 for all W >= 2^%.2f" % x)
for t in (0, 2, 4, 6, 8):
    y = 1.0
    while not all(e - 5*math.log2(e+2) > t for e in [y + i/100 for i in range(0, 20000)]): y += 0.05
    print(f"  W*({t}) ~ 2^{y:.2f};  2^(t+2psi(t)+1) = 2^{t + 2*psi(t) + 1:.2f}")
