"""Cross-check released analysis panels, including reference aggregates."""

import json
from collections import Counter
from pathlib import Path

from common import W, gate, need


def data(name):
    return json.loads(Path(f"data/{name}.json").read_text())


def main():
    gate("1m", "400m")
    train, test = data("dense-train"), data("dense-test")
    roots = 0
    for ds in (train, test):
        total = ds["groups"]["all"]
        need(total["N"] == sum(total[t] for t in ("add", "mul", "both")), "classes")
        for label in ("+", "*"):
            values = [(int(k[1:]), v) for k, v in ds["hist"].items() if k.startswith(label)]
            need(sum(v for _, v in values) == total["N"], "histogram")
            n = sum(i * v for i, v in values)
            need(n == ds["groups"]["roots" + label]["N"], "pairs")
            roots += n
    need(roots == 4_275_220, "all roots")
    need(test["panel"]["rows"]["small"] == dict(N=64, exact=62, price=64, over=0), "small")
    need(
        train["events"]["gcdHole"][2][0] == 230 and train["events"]["freshTriple"][2][0] == 299,
        "first",
    )
    agg = Counter()
    for part, size, left, right in [
        ("low", 9_999_999, 2, 10_000_000),
        ("high", 390_000_000, 10_000_001, 400_000_000),
    ]:
        rows = [row.split() for row in Path(f"data/wide-{part}.txt").read_text().splitlines()]
        flags = [r for r in rows if r[0] == "flag"]
        need(sum(int(r[3]) for r in flags) == size, "total")
        for _, composite, flag, v in flags:
            if composite == "0":
                agg["primes"] += int(v)
            for bit in (1, 2, 4, 8):
                if bit & int(flag):
                    agg[bit] += int(v)
        for r in rows:
            if r[0] == "predict":
                need(sum(map(int, r[2:])) == size, "confusion")
        for p in (2, 3, 5, 7, 11, 13):
            seen = sum(int(r[3]) for r in rows if r[:2] == ["gain", str(p)])
            need(seen == right // p - max(1, (left - 1) // p), "transform")
        for base in (2, 3):
            matches = [r for r in rows if r[:2] == ["match", str(base)]]
            need(len(matches) == 4 and all(int(r[5]) > 0 for r in matches), "positivity")
        sel = data("selected-" + part)
        for a, b, k, n, price, flag, add, mul, chain, cuts, inc in sel["families"]:
            if a == 230:
                need(
                    cuts == [price, price, price + 1] == [17 + 3 * k, 17 + 3 * k, 18 + 3 * k],
                    "closure",
                )
            if a == 73:
                need(inc == price < 3 * k + 19, "premature")
        grid = data("grid-" + part)
        for key in ("prime", "pure"):
            tab = grid["rows"]
            for dim in ("k", "s"):
                groups = [v for t, v in tab.items() if t.startswith(key + "-" + dim)]
                need(sum(i["N"] for i in groups) == tab[key]["N"], "coverage")
                need(sum(i["hits"] for i in groups) == tab[key]["hits"], "hits")
    need(
        agg == {1: 147015957, 2: 328255231, 4: 147015951, 8: 62899509, "primes": 21336326},
        "B controls",
    )
    sp = data("sparse")
    need(
        (sp["admitted"], sp["cuts"], sum(v[-1] == 0 for v in sp["mersenne"])) == (606, 242, 12),
        "sparse",
    )
    need(not any(sp[k] for k in ("cut_misses", "misses", "mask_deviations")), "cuts")
    need(len(sp["full"]) == 28 and all(not row[-1] for row in sp["full"]), "extra cuts")
    need(sum(int(a != b) for _, a, b in data("bounds")["mersenne"]) == 15, "bounds")
    # Local price cliffs, with the smaller one witnessed by the prime powers.
    with (W / "400m/cost.bin").open("rb") as f:
        c = f.read(2_041_201)
        f.seek(353942782)
        need(list(f.read(2)) == [63, 63], "Fuller")
    need(c[-2:] == bytes([49, 42]) and sum(c[n] for n in (16, 729, 25, 7)) == 42, "cliff")
    raw = [json.loads(r) for r in Path("data/baselines.jsonl").read_text().splitlines()]
    for row, ds in zip(raw, (train, test)):
        need(row["offset"] == ds["panel"]["rows"]["all"]["price"], "overlap")
    print(
        "OK", roots, "roots, prices and 4 flags through 400M, dense/wide panels and sparse checks"
    )


if __name__ == "__main__":
    main()
