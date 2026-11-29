#!/usr/bin/env python3
"""runlimited.py (v2: memory = summed PSS of the process tree, so shared mmapped .olean pages count once)
runlimited.py WALL_S RSS_MB -- cmd...   Run cmd; kill the whole process group if wall time > WALL_S
or summed RSS of the process tree > RSS_MB. Prints one MEASURE line (wall, user+sys CPU, peak tree RSS)."""
import os, sys, time, signal, subprocess, resource
wall, cap = float(sys.argv[1]), int(sys.argv[2]); cmd = sys.argv[sys.argv.index("--")+1:]
def pss(pid):
    try:
        for ln in open(f"/proc/{pid}/smaps_rollup"):
            if ln.startswith("Pss:"): return int(ln.split()[1]) * 1024
    except Exception: pass
    return 0
def tree_rss(root):
    global maxproc
    kids = {}; rss = {}
    for p in os.listdir("/proc"):
        if not p.isdigit(): continue
        try:
            st = open(f"/proc/{p}/stat").read().rsplit(")",1)[1].split()
            kids.setdefault(int(st[1]), []).append(int(p)); rss[int(p)] = int(st[21]) * 4096
        except Exception: pass
    tot, stack = 0, [root]
    while stack:
        q = stack.pop(); tot += pss(q); maxproc = max(maxproc, rss.get(q, 0) >> 20); stack += kids.get(q, [])
    return tot // (1 << 20)
maxproc = 0
t0 = time.time(); pr = subprocess.Popen(cmd, start_new_session=True); peak = 0; why = "ok"
while pr.poll() is None:
    r = tree_rss(pr.pid); peak = max(peak, r)
    if r > cap: why = f"KILLED_RSS>{cap}MB"
    elif time.time() - t0 > wall: why = f"KILLED_WALL>{wall}s"
    if why != "ok":
        os.killpg(pr.pid, signal.SIGKILL); pr.wait(); break
    time.sleep(0.2)
u = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"MEASURE status={why} rc={pr.returncode} wall={time.time()-t0:.1f}s cpu={u.ru_utime+u.ru_stime:.1f}s peak_tree_pss={peak}MB max_single_proc_rss={maxproc}MB cmd={' '.join(cmd)!r}", file=sys.stderr)
sys.exit(pr.returncode if why == "ok" else 137)
