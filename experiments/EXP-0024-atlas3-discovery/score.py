"""Score the frozen comparisons on the committed CSV data, using exact ratios."""
import csv
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).parent


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


def slope(block, feature):
    rows = [(int(r["value"]), int(r["count"]), int(r["sum_C"]))
            for r in block if r["feature"] == feature]
    n = sum(c for x, c, y in rows)
    a = sum(x*c for x, c, y in rows)
    b = sum(y for x, c, y in rows)
    return Fraction(n*sum(x*y for x, c, y in rows)-a*b,
                    n*sum(x*x*c for x, c, y in rows)-a*a)


def decreasing(x):
    return all(a > b for a, b in zip(x, x[1:]))


def score():
    data = read("high.csv")
    pairs = sum(int(r["count"]) for r in data if r["type"] == "pair"
                and r["a"] == "2" and r["b"] == "3")
    peak = max(int(r["b"])-2 for r in data if r["type"] == "saving" and r["a"] == "2")
    run = max(int(r["a"]) for r in data if r["type"] == "run")
    jump = max(int(r["b"]) for r in data if r["type"] == "collatz" and r["a"] == "1")
    block = read("block-high.csv")
    rows = {int(r["value"]): r for r in block if r["feature"] == "Omega"}
    means, rates = [[Fraction(int(rows[i][col]), int(rows[i]["count"])) for i in range(1,6)]
                    for col in ("sum_C", "strict_drop")]
    z, b, t = [slope(block, f) for f in ("Zeckendorf", "binary", "ternary")]
    return [(pairs == 0, pairs), (peak == 5, peak), (run >= 22, run), (jump >= 9, jump),
            (decreasing(means) and decreasing(rates), (means, rates)),
            (abs(z) < Fraction(2,100) and min(b,t) > Fraction(3,100), (z,b,t))]


if __name__ == "__main__":
    for i, (ok, val) in enumerate(score(),1):
        print(f"P{i}", "PASS" if ok else "FAIL", val)
