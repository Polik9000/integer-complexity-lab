"""Validate the pinned Lean export and prepare a negative control for the kernels."""

import json
import sys
from pathlib import Path

PREFIX = "IntegerComplexity.Atlas.BaseTwo."
REQUIRED = {PREFIX + "rate", PREFIX + "dyadic_lower",
            "IntegerComplexity.Atlas.Exponential.upper_integer"}
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def prepare(source, target):
    names = {0: ""}
    found, axioms = set(), set()
    swapped = 0
    with source.open(encoding="utf-8") as src, target.open("x", encoding="utf-8") as dst:
        for line in src:
            record = json.loads(line)
            if "in" in record:
                item = record.get("str") or record["num"]
                last = item["str"] if "str" in item else str(item["i"])
                names[record["in"]] = (names[item["pre"]] + "." + last).lstrip(".")
            if "axiom" in record:
                axioms.add(names[record["axiom"]["name"]])
            if "thm" in record:
                thm = record["thm"]
                name = names[thm["name"]]
                if name in REQUIRED:
                    found.add(name)
                if name == PREFIX + "rate":
                    # Retain the claimed type. Replace only its proof by the type itself.
                    thm["value"] = thm["type"]
                    line = json.dumps(record, separators=(",", ":")) + "\n"
                    swapped += 1
            dst.write(line)
    if found != REQUIRED or axioms != ALLOWED or swapped != 1:
        raise ValueError(f"Unexpected export: {found=}, {axioms=}, {swapped=}")
    print("Targets:", sorted(found))
    print("Axioms:", sorted(axioms))


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), Path(sys.argv[2]))
