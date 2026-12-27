"""Fixed arithmetic instances of the PROVEN digit bound.

This checker assumes H-0010 for the lower direction. It verifies the upper
expression and the arithmetic implication, not the proof of the digit theorem.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from algorithms.expression import evaluate  # noqa: E402


RECORDS = {
    4: ("atlas2/ATLAS2-T0059-N4-122.json", 6746754873363660800, 122, 6),
    5: ("atlas3/ATLAS3-N5-243.json", 82024788684617382726280562119678361600, 243, 7),
}


def verify(k, entry):
    name, n, cost, m = RECORDS[k]
    if (entry["n"] != str(n) or type(entry["ones"]) is not int
            or entry["ones"] != cost or entry["id"] != Path(name).stem):
        raise ValueError("statement mismatch")
    expr = evaluate(entry["expression"])
    if (expr.value, expr.ones) != (n, cost):
        raise ValueError("upper witness mismatch")
    v, s = n, 0
    while v:
        v, digit = divmod(v, 3)
        s += digit
    # The strict bound W < 8 would fail at cost-1 if this comparison holds.
    if s != 2**m or n**3 <= 3**(cost+2-m):
        raise ValueError("digit or cube inequality failed")
    return n, cost, s, cost+2-m


if __name__ == "__main__":
    for index, (filename, *_) in RECORDS.items():
        doc = json.loads((ROOT / "certificates" / filename).read_text(encoding="utf-8"))
        print("N", index, "value, cost, digit sum, cube exponent", verify(index, doc))
        for bad in [dict(doc, ones=doc["ones"]-1), dict(doc, n=str(int(doc["n"])+1)),
                    dict(doc, expression="("+doc["expression"]+")+1")]:
            try:
                verify(index, bad)
            except ValueError:
                continue
            raise ArithmeticError("tampered witness accepted")
        print("Three mutations rejected")
