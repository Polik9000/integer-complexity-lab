#!/usr/bin/env python3
"""Verify every upper-bound certificate under certificates/.

A certificate is a JSON file with at least: id, n (decimal string), ones, expression.
Verification = the expression is in the strict grammar {1, +, *, (, )}, evaluates
exactly to n, and contains exactly `ones` ones. This proves ||n|| <= ones and
nothing more.

Usage:  python3 certificates/verify.py [FILE ...]     (default: all *.json here)
Exit code 0 iff every certificate verifies.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from algorithms.expression import evaluate  # noqa: E402

REQUIRED = ("id", "n", "ones", "expression")


def _unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key {key!r}")
        obj[key] = value
    return obj


def _invalid_constant(token):
    raise ValueError(f"invalid JSON number {token}")


def verify(path: Path) -> tuple[bool, str]:
    try:
        c = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique,
                       parse_constant=_invalid_constant)
    except (OSError, ValueError, RecursionError) as e:
        return False, f"unreadable JSON: {e}"
    if not isinstance(c, dict):
        return False, "expected a JSON object"
    missing = [k for k in REQUIRED if k not in c]
    if missing:
        return False, f"missing keys {missing}"
    if not isinstance(c["n"], str) or not re.fullmatch(r"[1-9][0-9]*", c["n"]):
        return False, "n must be a canonical positive decimal string"
    if type(c["ones"]) is not int or c["ones"] <= 0:
        return False, "ones must be a positive JSON integer"
    if not isinstance(c["expression"], str):
        return False, "expression must be a string"
    try:
        n = int(c["n"])
        ev = evaluate(c["expression"])
    except (ValueError, RecursionError) as e:
        return False, f"bad value or expression: {e}"
    if ev.value != n:
        return False, f"evaluates to {ev.value}, not {n}"
    if ev.ones != c["ones"]:
        return False, f"has {ev.ones} ones, certificate says {c['ones']}"
    return True, f"||{c.get('n_form', n)}|| <= {ev.ones}"


def main(argv: list[str]) -> int:
    files = [Path(a).resolve() for a in argv] or sorted(Path(__file__).parent.rglob("*.json"))
    ok_all = True
    for f in files:
        ok, msg = verify(f)
        ok_all &= ok
        shown = f.relative_to(ROOT) if f.resolve().is_relative_to(ROOT) else f
        print(f"{'OK  ' if ok else 'FAIL'} {shown}: {msg}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
