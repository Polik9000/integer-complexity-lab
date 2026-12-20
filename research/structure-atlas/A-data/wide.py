"""Read a compact release, derive selected roots or compare with the dense layer."""
import json
import mmap
from pathlib import Path
import sys

from archive import verified_factors
from atlas import connection, metadata
from core import arithmetic, encode, natural, parse, require, root_info, splits


def near_lower(top):
    """Altman-Zelinsky Theorem 1.6. Generate the predicted finite restriction."""
    starts = [(2**a, 2*a) for a in range(1, 10)]
    starts += [(5*2**a, 5+2*a) for a in range(4)]
    starts += [(7*2**a, 6+2*a) for a in range(3)]
    starts += [(19, 9), (13, 8), (3, 3)]
    power, j = 3, 1
    while power < top:
        starts.append((power+1, 1+3*j))
        power, j = 3*power, j+1
    expected = {}
    for n, k in starts:
        while n <= top:
            require(expected.setdefault(n, k) == k and 3**(k-1) < n**3 <= 3**k, n)
            n, k = 3*n, k+3
    return expected


def flags_of(summary):
    _, a, b, _, _, one, required = summary
    return a + 2*b + 4*one + 8*required


def single(c, flags, n):
    require(1 <= n < len(c), "outside compact layer")
    pairs = verified_factors(n)
    roots = list(splits(n, c, pairs))
    scope = "LEAF" if n == 1 else "ALL"
    summary = root_info(scope, roots)
    require(flags[n] == flags_of(summary), ("flags", n))

    def tree(x):
        if x == 1:
            return "1"
        op, a, b, _, _ = next(splits(x, c, verified_factors(x)))
        return "(" + tree(a) + op + tree(b) + ")"

    expr = tree(n)
    parse(expr, n, c[n])
    return {"n": str(n), "c_exact": c[n], "scope_on_demand": scope, "flags": flags[n],
            "category": summary[0], "factorization": arithmetic(n, pairs, c[n])[0],
            "roots": [[op, str(a), str(b), x, y] for op, a, b, x, y in roots],
            "expression": expr}


def compare(c, flags, run, dense):
    require(flags[0:2] == bytes(2), "flag seed")
    expected = near_lower(len(c)-1)
    require(len(expected) == run["statistics"]["defect_lt_one"]
            and all(c[n] == v for n, v in expected.items()), "defect family")
    j = 1
    while (1 << j)+1 < len(c):
        require(c[(1 << j)+1] == 2*j + (j not in (3, 9)), ("plus", j))
        j += 1
    db = connection(dense)
    try:
        top = int(dict(db.execute("SELECT * FROM metadata"))["limit"])
        require(top < len(c) and c[:top+1] == (dense/"cost.bin").read_bytes(), "prefix")
        cur = db.execute("SELECT n,root_add_possible,root_mul_possible,plus_one,"
                         "plus_one_required FROM features JOIN numbers USING(n) WHERE evidence_id='dp'")
        checked = 0
        for key, a, b, u, r in cur:
            require(flags[int(key)] == a+2*b+4*u+8*r, ("dense flag", key))
            checked += 1
        require(checked == top, "dense size")
    finally:
        db.close()
    return dict(compact_end=len(c)-1, matching_dense=checked, defect_lt_one=len(expected),
                powers_plus_one_through=j-1)


def inspect(out, arg):
    run = json.loads((out/"run.json").read_text())
    for name in ("cost.bin", "flags.bin", "controls.json"):
        require(metadata(out/name) == run["files"][name], ("digest", name))
    with (out/"cost.bin").open("rb") as a, (out/"flags.bin").open("rb") as b, \
            mmap.mmap(a.fileno(), 0, access=mmap.ACCESS_READ) as c, \
            mmap.mmap(b.fileno(), 0, access=mmap.ACCESS_READ) as flags:
        require(run["N"]+1 == len(c) == len(flags), "size")
        answer = single(c, flags, natural(arg)) if arg.isdecimal() else compare(c, flags, run, Path(arg))
    answer["cost_sha256"] = run["files"]["cost.bin"]["sha256"]
    return answer


if __name__ == "__main__":
    print(encode(inspect(Path(sys.argv[1]), sys.argv[2])))
