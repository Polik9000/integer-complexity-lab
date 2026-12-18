"""Batch replay in a fresh process. Only candidate rows come from the producer."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))
from algorithms.leading import leading_rows
from certificates.lower.check_cover import Cover, Invalid, verify
from run import CASES, clock, measure


def main(work, tags):
    revision = subprocess.check_output(["git","rev-parse","HEAD"], cwd=HERE, text=True).strip()
    t = clock()
    ranks = Cover(leading_rows(144, 16384), 16384)
    print(json.dumps({"commit":revision, "build":measure(t)}),flush=True)
    for tag in tags:
        n, v = CASES[tag]
        t = clock()
        result = verify(work/f"{tag}-rank.jsonl.gz", n, v-1, ranks, extra=(tag=="m67"))
        row = {"tag":tag, "commit":revision, "ok":measure(t), **result}
        t = clock()
        try:
            verify(work/f"{tag}-rank.bad.gz", n, v, ranks)
        except Invalid as exc:
            if not str(exc).startswith((f"open sum at {n},",f"open product at {n},")):
                raise
            row.update(rejection=str(exc),bad=measure(t))
        else:
            raise ValueError("accepted a raised root")
        print(json.dumps(row),flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]),sys.argv[2:])
