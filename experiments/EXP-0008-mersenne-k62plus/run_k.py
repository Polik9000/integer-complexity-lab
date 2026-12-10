#!/usr/bin/env python3
"""EXP-0008 parameterised driver (replaces the k=61-only run_tablefree.sh for this experiment; that file is unchanged).
Usage: python3 run_k.py WORK K [--no-cert] [--no-neg]
WORK must contain: table_1e8.bin, table_4e8.bin (sha-checked by the caller), he/he_driver_upstream.
Appends one JSON row to WORK/results_k<K>.json and prints it. CPU = user+sys from os.wait4 per child (+ in-process for tampering/hash).
Stops (exit 3) on ANY disagreement or rejection of a genuine certificate; nothing is patched or retried."""
import gzip, hashlib, json, os, resource, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
TOOLS = ROOT / "research/EXP-0004-independent-proof-audit/tools"
TRIV_SHA = "b413f47d13ee2fe6c845b2ee141af81de858df4ec549a58b7970bb96645bc8d2"
work = Path(sys.argv[1]); K = int(sys.argv[2]); NOCERT = "--no-cert" in sys.argv; NONEG = "--no-neg" in sys.argv
N = 2 ** K - 1
row = {"k": K, "n": str(N), "cpu_s": {}, "wall_s": {}, "rss_MB": {}}
commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
row["commit"] = commit

def start(name, cmd, out=None):
    f = open(out, "w") if out else subprocess.PIPE
    p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.PIPE, text=True)
    return {"name": name, "p": p, "t": time.time(), "out": out, "f": f if out else None}

def finish(h):
    _, st, ru = os.wait4(h["p"].pid, 0)
    h["p"].returncode = os.waitstatus_to_exitcode(st)
    wall = time.time() - h["t"]
    err = h["p"].stderr.read(); h["p"].stderr.close()
    if h["f"]: h["f"].close(); stdout = Path(h["out"]).read_text()
    else: stdout = h["p"].stdout.read(); h["p"].stdout.close()
    row["cpu_s"][h["name"]] = round(ru.ru_utime + ru.ru_stime, 2)
    row["wall_s"][h["name"]] = round(wall, 1)
    row["rss_MB"][h["name"]] = ru.ru_maxrss // 1024
    return h["p"].returncode, stdout.strip(), err.strip()

def stop(msg):
    row["STOP"] = msg; print(json.dumps(row)); (work / f"results_k{K}.json").write_text(json.dumps(row) + "\n"); sys.exit(3)

# (a) two implementations. He first (seconds), then exact_single in parallel with generation (which uses He's v as U).
he = start("he", [str(work / "he/he_driver_upstream"), str(K), str(K)])
rc, out, err = finish(he)
_hj = json.loads([l for l in out.splitlines() if l.startswith("{")][0]); hv = _hj["hqz"]; row["v_he"] = hv; row["he_solve_s"] = _hj["sec"]  # cpu_s.he also contains ~9 s of base-table init
ex = start("exact_single", [sys.executable, str(HERE / "exact_one.py"), str(work / "table_4e8.bin"), str(K), str(work / f"ub_k{K}.json")])
gen = None
cert = work / f"tablefree_k{K}.jsonl.gz"
if not NOCERT:
    gen = start("gen", [sys.executable, str(TOOLS / "gen_table_free_cert.py"), str(work / "table_1e8.bin"), str(K), str(hv), str(cert), commit])
rc, out, err = finish(ex)
if rc: stop(f"exact_one failed rc={rc}: {err[-500:]}")
e = json.loads(out); row["v_exact"] = e["exact"]; row["exact_info"] = e
row["A"] = hv - 2 * K
if e["exact"] != hv: 
    if gen: gen["p"].kill(); os.wait4(gen["p"].pid, 0)
    stop(f"DISAGREEMENT he={hv} exact_single={e['exact']}")
v = hv
# (d) upper bound expression
d = start("verify_ub", [sys.executable, str(ROOT / "certificates/verify.py"), str(work / f"ub_k{K}.json")])
rc, out, err = finish(d); row["ub_verify"] = {"rc": rc, "out": out[-200:]}
row["ub_expression_ones"] = v; row["ub_status"] = "verified" if rc == 0 else "FAILED"
row["ub_expression"] = json.loads((work / f"ub_k{K}.json").read_text())["expression"]
if gen is None:
    print(json.dumps(row)); (work / f"results_k{K}.json").write_text(json.dumps(row) + "\n"); sys.exit(0)
rc, out, err = finish(gen)
if rc: stop(f"generator failed rc={rc}: {err[-500:]}")
g = json.loads(out.splitlines()[-1]); row["gen_info"] = g
if g["value"] != v: stop(f"DISAGREEMENT generator value {g['value']} != {v}")
row["cert_bytes"] = cert.stat().st_size

def body_sha(path):
    h = hashlib.sha256(); first = True
    with gzip.open(path, "rb") as f:
        for line in f:
            if first: first = False; continue
            h.update(line)
    return h.hexdigest()
t = time.process_time(); row["body_sha256"] = body_sha(cert); row["cpu_s"]["body_sha"] = round(time.process_time() - t, 2)
triv = work / "trivial_table.bin"; triv.write_bytes(bytes([0, 1]))
assert hashlib.sha256(triv.read_bytes()).hexdigest() == TRIV_SHA

def strict_cmd(c, claim): return [sys.executable, "-I", str(TOOLS / "check_lower_strict.py"), str(c), str(triv), str(N), str(claim), TRIV_SHA]
def v2_cmd(c, claim): return [sys.executable, "-I", str(ROOT / "certificates/lower/check_lower.py"), str(c), str(triv), "--target", str(N), "--claim-gt", str(claim), "--table-sha256", TRIV_SHA]

# real certificate: both checkers in parallel
hs = start("check_strict", strict_cmd(cert, v - 1)); h2 = start("check_v2", v2_cmd(cert, v - 1))
# tampered certificate (root raised to > v): header claim_gt and the last claim's j set to v
bad = work / f"tampered_k{K}.jsonl.gz"
if not NONEG:
    t = time.process_time()
    with gzip.open(cert, "rt") as fi, gzip.open(bad, "wt", compresslevel=1) as fo:
        lines = fi.readlines() if False else None
        prev = []
        for no, line in enumerate(fi, 1):
            if no == 1:
                hdr = json.loads(line); assert hdr["claim_gt"] == v - 1; hdr["claim_gt"] = v
                fo.write(json.dumps(hdr, separators=(",", ":")) + "\n"); continue
            prev.append(line)
            if len(prev) > 2: fo.write(prev.pop(0))
        assert json.loads(prev[1])["type"] == "end"
        lc = json.loads(prev[0]); assert lc["type"] == "claim" and lc["m"] == N and lc["j"] == v - 1; lc["j"] = v
        fo.write(json.dumps(lc, separators=(",", ":")) + "\n"); fo.write(prev[1])
    row["cpu_s"]["tamper"] = round(time.process_time() - t, 2)
    bs = start("neg_strict", strict_cmd(bad, v)); b2 = start("neg_v2", v2_cmd(bad, v))
rc, out, _ = finish(hs); row["strict"] = {"rc": rc, "out": out[:200]}
ok_s = rc == 0 and out.startswith(f"ACCEPTED: ||{N}|| > {v-1}")
rc, out, _ = finish(h2); row["v2"] = {"rc": rc, "out": out[:200]}
ok_2 = rc == 0 and out == f"ACCEPTED: ||{N}|| > {v-1}  (table sha256 {TRIV_SHA})"
if not NONEG:
    rc, out, _ = finish(bs); row["neg_strict"] = {"rc": rc, "out": out[:300]}; rej_s = rc != 0 and out.startswith("REJECTED")
    rc, out, _ = finish(b2); row["neg_v2"] = {"rc": rc, "out": out[:300]}; rej_2 = rc != 0 and out.startswith("REJECTED")
else: rej_s = rej_2 = None
row["verdicts"] = {"strict_accepts": ok_s, "v2_accepts": ok_2, "neg_strict_rejects": rej_s, "neg_v2_rejects": rej_2}
row["cpu_total_s"] = round(sum(row["cpu_s"].values()), 1)
(work / f"results_k{K}.json").write_text(json.dumps(row) + "\n")
print(json.dumps(row))
if not (ok_s and ok_2): stop("GENUINE CERTIFICATE REJECTED")
if rej_s is False or rej_2 is False: stop("NEGATIVE CONTROL NOT REJECTED")
