"""Small, exact primitives for the structure atlas. No third-party dependencies."""
from array import array
import hashlib
import json
from math import isqrt, log
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from algorithms.expression import evaluate  # noqa: E402
from algorithms.exact_table import LIM  # noqa: E402

CV = "COMPUTATIONALLY VERIFIED"
C_SRC = ROOT / "algorithms/c/complexity_table.c"


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(path):
    with path.open("rb") as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def encode(row):
    return json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def natural(s):
    require(type(s) is str and s.isascii() and s.isdecimal() and s[0] != "0", "decimal key")
    return int(s)


def parse(text, n, cost):
    """Check syntax with the project parser, then use a precedence stack independently."""
    require(type(n) is int and n > 0 and type(cost) is int and cost > 0, "claim type")
    ev = evaluate(text)
    require((ev.value, ev.ones) == (n, cost), ("expression", n, cost, ev))
    stack, operators, nodes = [], [], []

    def reduce():
        op = operators.pop()
        (a, u), (b, v) = sorted((stack.pop(), stack.pop()))
        value = a*b if op == "*" else a+b
        nodes.append((value, op, a, b, u, v))
        stack.append((value, u+v))

    for ch in text:
        if ch.isspace():
            continue
        if ch == "1":
            stack.append((1, 1))
        elif ch == "(":
            operators.append(ch)
        elif ch == ")":
            while operators[-1] != "(":
                reduce()
            operators.pop()
        else:
            while operators and operators[-1] != "(" and (ch == "+" or operators[-1] == "*"):
                reduce()
            operators.append(ch)
    while operators:
        reduce()
    require(stack == [(n, cost)], "independent evaluation")
    return nodes


def build_table(n, file):
    require(type(n) is int and 1 <= n <= 400_000_000, "table limit")
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "cost"
        subprocess.run(["gcc", "-O3", "-std=gnu11", str(C_SRC), "-o", str(exe)], check=True)
        result = subprocess.run([exe, str(n), file], text=True, capture_output=True, check=True)
    require(file.stat().st_size == n+1, "table size")
    return result.stdout.strip()


def reference(limit):
    """Independent, unpruned sum and trial-divisor DP. No table as input."""
    values = [0, 1]
    yield 1, 1, []
    for n in range(2, limit+1):
        best, hits = n+1, []
        for a in range(1, n//2+1):
            t = values[a] + values[n-a]
            if t < best:
                best, hits = t, []
            if t == best:
                hits.append(("+", a, n-a))
        for a in range(2, isqrt(n)+1):
            if n % a:
                continue
            t = values[a] + values[n//a]
            if t < best:
                best, hits = t, []
            if t == best:
                hits.append(("*", a, n//a))
        values.append(best)
        yield n, best, sorted(hits)


def sieve(limit):
    spf = array("I", range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if spf[p] == p:
            for j in range(p*p, limit+1, p):
                if spf[j] == j:
                    spf[j] = p
    return spf


def factors(n, spf):
    pairs = []
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        pairs.append((p, e))
    return pairs


def validate_factors(n, pairs, primes):
    # 'primes' comes from a second sieve or verified primality witnesses.
    prev, total = 1, 1
    for p, e in pairs:
        require(type(p) is type(e) is int and prev < p <= n and p in primes
                and 0 < e <= n.bit_length(), ("factor", n))
        total *= p**e
        prev = p
    require(total == n, ("incomplete", n))


def splits(n, c, pairs):
    """All tight roots. Multiplication first, then increasing smaller operand."""
    ds = [1]
    for p, e in pairs:
        ds = [x*p**i for i in range(e+1) for x in ds]
    for a in sorted(d for d in ds if 1 < d and d*d <= n):
        b = n//a
        if c[a] + c[b] == c[n]:
            yield "*", a, b, c[a], c[b]
    limit = LIM[c[n]]
    for a in range(1, n//2+1):
        b = n-a
        if a*b > limit:
            break
        if c[a] + c[b] == c[n]:
            yield "+", a, b, c[a], c[b]


def counts(c):
    """Independent product sieve and a looser sum cutoff. Reject missed improvements."""
    size = len(c)
    require(size >= 2 and c[:2] == bytes([0, 1]) and 0 < min(c[1:]) <= max(c) <= 81,
            "bad table")
    count = array("I", [0]) * size
    for a in range(2, isqrt(size-1)+1):
        for b in range(a, (size-1)//a+1):
            n, t = a*b, c[a]+c[b]
            if t < c[n]:
                raise ValueError(("cheaper product", n, a))
            count[n] += t == c[n]
    for n in range(2, size):
        t = c[n]
        power = 3**t
        require(n**3 <= power and t <= c[n-1]+1, ("bound", n))
        for a in range(1, n//2+1):
            if (a*n)**3 > 8*power:
                break
            v = c[a]+c[n-a]
            if v < t:
                raise ValueError(("cheaper sum", n, a))
            count[n] += v == t
        require(count[n] > 0, ("no witness", n))
    return count


def root_info(scope, roots):
    add = sum(op == "+" for op, *_ in roots)
    mul = len(roots)-add
    unit = any(op == "+" and a == 1 for op, a, *_ in roots)
    if scope in ("ALL", "LEAF"):
        category = ("leaf", "add-only", "mul-only", "both")[bool(add)+2*bool(mul)]
        return category, int(add > 0), int(mul > 0), add, mul, int(unit), int(unit and len(roots) == 1)
    # A missing type or +1 is undecided. Any other witness rules out mandatory +1.
    return (None, 1 if add else None, 1 if mul else None, None, None,
            1 if unit else None, 0 if len(roots) > int(unit) else None)


def arithmetic(n, pairs, exact):
    z, l3, s3 = n, 0, 0
    while z:
        z, r = divmod(z, 3)
        l3 += 1
        s3 += r
    vals = []
    for p in (2, 3, 5, 7):
        z, e = n, 0
        while z % p == 0:
            z //= p
            e += 1
        vals.append(e)
    if pairs is None:
        fact = (None, "unknown", "unknown", None, None, None, None)
    else:
        big = sum(e for p, e in pairs)
        fact = ("*".join(f"{p}^{e}" for p, e in pairs) or "1", "complete",
                "unit" if n == 1 else "prime" if big == 1 else "composite",
                len(pairs), big, str(pairs[0][0]) if pairs else None,
                str(pairs[-1][0]) if pairs else None)
    delta = None if exact is None else round(exact - 3*log(n)/log(3), 9)
    return (*fact, *vals, n.bit_length(), n.bit_count(), l3, s3, delta)


def selfridge_floor(n):
    k, t = 1, 3
    cube = n**3
    while t < cube:
        t *= 3
        k += 1
    return k


def related(n, exact, c, extra):
    if exact is None:
        return (None,)*5

    def get(x):
        return c[x] if 0 < x < len(c) else extra.get(x)

    return tuple(get(x) for x in (n-1, n+1, 2*n, 3*n, n*n))
