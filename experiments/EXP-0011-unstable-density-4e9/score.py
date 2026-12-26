"""Score the pre-registered predictions P1-P6 of EXP-0011 (written before the run).
Usage: python3 score.py WORKDIR   (reads density.jsonl and inherit.jsonl)."""
import json, sys
from collections import defaultdict
W = sys.argv[1]
rows = [json.loads(l) for l in open(f"{W}/density.jsonl")]
N = rows[0]["N"]; R = {(r["H"], r["block"], r["coprime3"]): r for r in rows[1:]}
def full(H, b): return (1 << (b + 1)) - 1 <= N // 3**H
def p(H, b): r = R[(H, b, 1)]; assert full(H, b); return 100 * r["unstable"] / r["n"]
def h(j, b): r = R[(j, b, 1)]; assert full(j, b); return 100 * r["first"] / r["atrisk"]
def cs(H, b): r = R[(H, b, 1)]; return 100 * r["stable_certified"] / r["n"]
inh = defaultdict(lambda: [0, 0])
for l in open(f"{W}/inherit.jsonl"):
    r = json.loads(l)
    if "block" in r and r["f"] == 1: inh[r["block"]] = [r["first"], r["inherited"]]
def share(b): t, i = inh[b]; return 100 * i / t
out = {}
v1 = [p(1, b) for b in range(25, 30)]
out["P1"] = (all(x < y for x, y in zip(v1, v1[1:])), [round(x, 4) for x in v1])
out["P2"] = (6.05 <= v1[-1] <= 6.45, round(v1[-1], 4))
v2 = [p(2, b) for b in range(24, 28)]
out["P3"] = (all(x < y for x, y in zip(v2, v2[1:])) and 7.30 <= v2[-1] <= 7.75, [round(x, 4) for x in v2])
v4 = [h(2, b) for b in range(24, 28)]
out["P4"] = (all(x < y for x, y in zip(v4, v4[1:])) and v4[-1] >= 1.50, [round(x, 4) for x in v4])
v5 = [share(b) for b in range(26, 30)]
out["P5"] = (v5[-1] > v5[0] and 52.3 <= v5[-1] <= 54.0, [round(x, 3) for x in v5])
v6 = [cs(1, b) for b in range(26, 30)]
out["P6"] = (all(x < 0.05 for x in v6), [round(x, 5) for x in v6])
for k, (ok, val) in out.items(): print(k, "PASS" if ok else "FAIL", val)
