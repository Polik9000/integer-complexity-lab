"""Reconcile auxiliary artifacts after the actual B2 passes have succeeded."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

from audit_common import A_SHA, digest, lines, manifest, need, obj
from check_lower_b import ident
from check_sparse import parse
from preflight import fixed

HERE = Path(__file__).resolve().parent


def run(a, w):
    m = manifest(a)
    for name in m["runs"]:
        fixed(a, w/name)
        spec = m["runs"][name]
        if "compare_file" in spec:
            p = w/(name+"-cross.json")
            need(digest(p) == spec["compare_file"]["sha256"] and
                 obj(p) == spec["compare_to_dense"], name)
        if "controls" in spec:
            controls = obj(w/name/"controls.json")
            need(len(controls) == spec["controls"], name)
            with (w/"independent/cost.bin").open("rb") as f:
                for n, (k, tree) in controls.items():
                    f.seek(int(n))
                    need(parse(tree)[0] == (int(n), k) and f.read(1) == bytes([k]), n)
    v = m["verification"]
    prime = obj(w/"prime-check.json")
    for field in ("result", "cost_sha256"):
        need(prime[field] == v["R-0101"][field], field)
    need(obj(w/"sparse-cross.json") == v["sparse_overlap"] and
         digest(w/"sparse-cross.json") == v["sparse_overlap_json"]["sha256"], "sparse")
    for name in ("sample.csv", "sparse.csv", "wide-sample.jsonl"):
        need((a/name).read_bytes() == (w/name).read_bytes(), name)
    index = w/"sparse-status.csv"
    need(index.read_bytes() == (HERE/index.name).read_bytes(), "status changed")
    with index.open() as f:
        rows = list(csv.DictReader(f))
    exact = {int(r["n"]): int(r["independent_exact"]) for r in rows if r["independent_exact"]}
    need(len(exact) == 606 and sum(n > 400000000 for n in exact) == 282, "admitted")
    need({ident(f"m{k}") for k in range(41, 70)} <=
         {int(r["n"]) for r in rows if r["basis"] == "protocol"}, "M scope")
    need([m for m in range(1, 70) if ident(f"f{m}") not in exact] == [60, 61, 62, 63], "masks")
    # Table 3, §5.3 of arXiv:1203.6462, transcribed as k SPACE excess LF.
    c = (w/"1m/cost.bin").read_bytes()
    excess = []
    for k in range(1, 40):
        n = ident(f"m{k}")
        price = c[n] if n < len(c) else exact[n]
        excess.append(f"{k} {price-2*k}\n")
    need(sha256("".join(excess).encode()).hexdigest() ==
         "0d7c2b49897074bb4ceb8ee4d5d9dfe23a15b0a69b30705b06c783c240310a49", "Table 3")
    old, standard = 1469598103934665603, 14695981039346656037
    for byte in c[1:10001]:
        old, standard = [((basis ^ byte) * 1099511628211) % (1 << 64) for basis in (old, standard)]
    need(m["runs"]["p1"]["cost"].endswith(f"fnv1a={old:016x}") and old != standard, "basis")
    proof = w/"additional.jsonl"
    need(digest(proof) == "e56d12fd6326b08ef195dde50a58c0dc115d8f45f82148b0f9bda4567cc414f3",
         "proof identity")
    need(digest(w/"bounds.tsv") == "f51a916866c2ed1b1c1d0c0e391f3c024b6a973bdf3ce5fab8e0523d666fd05a",
         "cover")
    need(digest(w/"independent/stats") == "f4da8b9804521b18b5b040d02b40aa86a3b09fd950e205564893b0fdc68121ec",
         "wide totals")
    return dict(atlas=A_SHA, release_files=len(m["files"]),
                rebuilt=sum(len(t["files"]) for t in m["runs"].values()),
                sparse_admission=Counter(r["basis"].split("/")[0] for r in rows),
                sparse_index_sha256=digest(index), new_proof_sha256=digest(proof),
                proof_steps=sum(len(p["steps"]) for p in lines(proof)),
                table3_matches=len(excess), checksum_p1_legacy=f"{old:016x}",
                checksum_p1_standard=f"{standard:016x}")


if __name__ == "__main__":
    print(json.dumps(run(*(Path(x).resolve() for x in sys.argv[1:])), indent=2, sort_keys=True))
