#!/usr/bin/env python3
"""closure.py MOD...: print the project modules (files under lean-cert/) in the import closure of MOD..., one per
line, sorted. Used to give `leanchecker` the complete list of project modules to replay (EXP-0007, Lean specialist F7:
`leanchecker` with a library name skips ICLCertCore and IntegerComplexity.*). Mathlib/Lean modules are not listed;
they are covered by the external checkers on an export, not by this replay."""
import re, sys
from pathlib import Path


def path(mod):
    p = Path(*mod.split(".")).with_suffix(".lean")
    return p if p.is_file() else None


def main(mods):
    seen, todo = set(), list(mods)
    while todo:
        m = todo.pop()
        if m in seen or path(m) is None:
            continue
        seen.add(m)
        for ln in path(m).read_text().splitlines():
            mm = re.match(r"\s*import\s+(\S+)\s*$", ln)
            if mm:
                todo.append(mm.group(1))
    print("\n".join(sorted(seen)))


if __name__ == "__main__":
    main(sys.argv[1:])
