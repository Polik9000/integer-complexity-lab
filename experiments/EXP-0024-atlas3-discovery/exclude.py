"""Necessary prefix tests for the four monic exceptions. See DOUBLING.md."""
from doubling import EXCEPTIONS, require, s


def gain(i, b, mod):
    z = ((1 << i)*b) % mod
    return s(z)-s(2*z)


def survival(support, depth=6):
    """Filter residues not divisible by three. Keep only the zero-gap tests."""
    starts = (0, *support)
    states = [(0, starts)]
    mod = 1
    for _ in range(depth):
        new = []
        for b, active in states:
            for digit in (0,1,2):
                v = b+digit*mod
                if v % 3 == 0:
                    continue
                g = [gain(i,v,3*mod) for i in range(9)]
                if any(sum(g[i:j]) > 0 for i in active
                       for j in range(i+1, min((a for a in starts if a>i),default=10))):
                    continue
                new.append((v,tuple(i for i in active if i == 0 or g[i-1] <= 0)))
        states = sorted(new)
        mod *= 3
        yield states


def main():
    for support in sorted(EXCEPTIONS):
        print("support",support)
        for t, states in enumerate(survival(support),1):
            print(t, states)
        for b, live in states:
            q = (-8*b) % (3**6)
            require(3 in live and (q in (1,2) or (q==16 and 2 not in support)),
                    "unexpected surviving residue")
    # Sample the eventual identities. The proof for all t uses complements.
    m = 3**6
    for q in (1,2,16):
        for a in (1,2,3):
            z = a*m-q
            row = [gain(i,z,3*m) for i in range(3)]
            print("q, a, three gains",q,a,row)
            if a!=3 and q!=16:
                require(max(sum(row[:i]) for i in (1,2,3))>0, "escape")
    for a in (1,2,3):
        v = a*m-2
        print("negative two, a, gains",a,[gain(i,v,3*m) for i in (0,1,2)])


if __name__ == "__main__":
    main()
