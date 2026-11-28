#!/usr/bin/env python3
"""EXP-0006 timing sample (NOT a proof step): stratified random sample of k=61 claims.

Usage: sample_k61.py CERT.jsonl.gz OUTDIR PER_BAND SEED
For each bit-length band of m (bands of 4 bits), pick PER_BAND random distinct-m claims (largest j per m,
as in gen_kpilot.py). Writes
  OUTDIR/S_<band>.txt   the sampled entries  (m j packedfac)
  OUTDIR/Gsub.txt       every table entry any sampled claim's lookups touch (sum splits inside the
                        Selfridge cut-off, divisor pairs), so the kernel does the same work per claim
                        as against the full table (the tree is shallower: depth log2|Gsub|, not ~21)
  OUTDIR/Psub.txt       the factor primes of the sampled claims
  OUTDIR/bands.json     per band: number of distinct m in the full certificate and in the sample
A kernel check `S.allB (claimChk Gsub Psub) = true` is then a *timing* experiment only: it proves a true
Bool equation about these sub-tables, nothing about ||2^61-1||.
"""
import gzip, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_kpilot import pack

def lam_ok(v, j):  # 3^j < v^3 ?
    return 3 ** j < v ** 3

def divisors(f):
    ds = [1]
    for p, e in f:
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds

def main():
    cert, out, per, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    claims, primes = {}, {}
    with gzip.open(cert, "rt") as fh:
        for line in fh:
            r = json.loads(line)
            if r["type"] == "claim":
                m = int(r["m"]); f = [(int(p), int(e)) for p, e in r["f"]]
                if m not in claims or claims[m][0] < r["j"]:
                    claims[m] = (r["j"], f)
            elif r["type"] == "prime":
                primes[int(r["p"])] = (int(r["a"]), pack([int(q) for q in r["q"]]))
    rnd = random.Random(seed)
    bands = {}
    for m in claims:
        bands.setdefault((m.bit_length() - 1) // 4, []).append(m)
    os.makedirs(out, exist_ok=True)
    need, needp, info = set(), set(), {}
    for b in sorted(bands):
        ms = sorted(bands[b]); pick = sorted(rnd.sample(ms, min(per, len(ms))))
        info[b] = {"bits": [4 * b + 1, 4 * b + 4], "distinct_m": len(ms), "sampled": len(pick)}
        with open("%s/S_%02d.txt" % (out, b), "w") as fh:
            for m in pick:
                j, f = claims[m]
                fh.write("%d %d %d\n" % (m, j, pack([x for pe in f for x in pe])))
                needp.update(p for p, _ in f)
                if lam_ok(m, j):
                    continue
                t, x = 3 ** j, 1
                while 2 * x <= m and (x * (m - x)) ** 3 <= t:
                    need.update((x, m - x)); x += 1
                for d in divisors(f):
                    if 2 <= d and d * d <= m:
                        need.update((d, m // d))
    with open("%s/Gsub.txt" % out, "w") as fh:
        for v in sorted(need):
            if v in claims:
                j, f = claims[v]
                fh.write("%d %d %d\n" % (v, j, pack([x for pe in f for x in pe])))
    with open("%s/Psub.txt" % out, "w") as fh:
        for p in sorted(needp):
            a, q = primes.get(p, (0, 0))
            fh.write("%d %d %d\n" % (p, a, q))
    json.dump(info, open("%s/bands.json" % out, "w"), indent=1)
    print(json.dumps(info), "Gsub", sum(1 for v in need if v in claims), "Psub", len(needp), file=sys.stderr)

if __name__ == "__main__":
    main()
