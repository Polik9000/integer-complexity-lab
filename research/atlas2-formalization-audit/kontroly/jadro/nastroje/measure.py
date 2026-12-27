#!/usr/bin/env python3
"""Run a command, report wall time, user+sys CPU and max RSS of children to stderr.
Usage: measure.py <label> -- cmd args...  (stdout/stderr of cmd are inherited)."""
import os, resource, subprocess, sys, time
label = sys.argv[1]
assert sys.argv[2] == "--"
cmd = sys.argv[3:]
t0 = time.time()
rc = subprocess.call(cmd)
wall = time.time() - t0
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
sys.stderr.write(f"[measure] {label}: exit={rc} wall={wall:.1f}s user={ru.ru_utime:.1f}s sys={ru.ru_stime:.1f}s maxrss={ru.ru_maxrss/1024:.0f}MiB\n")
sys.exit(rc)
