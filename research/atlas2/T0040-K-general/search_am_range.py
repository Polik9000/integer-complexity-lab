"""T0040: like search_am.py but for a range mlo..mhi.  Usage: python3 search_am_range.py mlo mhi"""
import sys
lo, hi = int(sys.argv[1]), int(sys.argv[2]); sys.argv = sys.argv[:1]
from lucas_prove import a_of, prove
for m in range(lo, hi + 1):
    N, h = a_of(m)
    if pow(2, N - 1, N) != 1: continue
    ok, info = prove(N, h)
    print(f"m={m} h={h} digits={len(str(N))} {'PRIME (proved)' if ok else 'not proved'} {info}", flush=True)
print(f"done {lo}..{hi}", flush=True)
