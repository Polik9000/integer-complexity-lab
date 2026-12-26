def pattern(n):
    """return (J,p,q) if n = 3^J(3^(p+q)+3^p+11), p>=3, q>=1, else None"""
    J = 0
    while n % 3 == 0:
        n //= 3; J += 1
    m = n - 11
    if m <= 0 or m % 3: 
        return None
    p = 0
    while m % 3 == 0:
        m //= 3; p += 1
    if p < 3: return None
    m -= 1
    if m <= 0: return None
    q = 0
    while m % 3 == 0:
        m //= 3; q += 1
    if m != 1 or q < 1: return None
    return J, p, q

def fval(poly, e):
    s = 0
    for mask, c in poly.items():
        x = sum(e[i] for i in range(len(e)) if mask >> i & 1)
        s += c * 3 ** x
    return s

