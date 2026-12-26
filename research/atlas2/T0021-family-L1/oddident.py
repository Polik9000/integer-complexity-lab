# search family members with a*3^j + b = B*D, D = (3^(t y)-1)/(3^y-1) odd (t odd), b=(a+1)/3, i.e. a(3^(j+1)+1) = 3BD-1
def famshape(a):
    if a % 27 != 11: return None
    m = (a - 11) // 27; digs = []; e = 3
    while m:
        d = m % 3
        if d > 1: return None
        if d: digs.append(e)
        m //= 3; e += 1
    return digs if digs else None
hits = []
for t in (3, 5, 7, 9, 27):
    for y in range(1, 40):
        if (t - 1) * y > 80: break
        D = (3**(t*y) - 1) // (3**y - 1)
        for B in range(1, 3**7):
            if B % 3 == 0: continue
            X = 3 * B * D - 1
            for j in range(0, 60):
                m = 3**(j + 1) + 1
                if m > X: break
                if X % m: continue
                a = X // m
                fs = famshape(a)
                if fs: hits.append((t, y, B, j, a, fs))
print(len(hits))
for h in hits[:40]: print(h)
