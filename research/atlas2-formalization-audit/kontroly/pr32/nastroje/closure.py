#!/usr/bin/env python3
"""Compute the transitive import closure (within lean/ and lean-real/) from import lines.
Usage: closure.py <root-dir-containing-lean-and-lean-real> <changed-file>... -- <root-module>...
Prints the closure and which of the given changed files lie in it."""
import re, sys, os
base = sys.argv[1]
args = sys.argv[2:]
sep = args.index('--')
changed, roots = args[:sep], args[sep+1:]
srcdirs = [os.path.join(base, 'lean'), os.path.join(base, 'lean-real')]
imp = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([A-Za-z0-9_.]+)')
def path_of(mod):
    rel = mod.replace('.', '/') + '.lean'
    for d in srcdirs:
        p = os.path.join(d, rel)
        if os.path.exists(p):
            return p
    return None
seen, ext, stack = {}, set(), list(roots)
while stack:
    m = stack.pop()
    if m in seen or m in ext:
        continue
    p = path_of(m)
    if p is None:
        ext.add(m); continue
    seen[m] = os.path.relpath(p, base)
    with open(p, encoding='utf-8') as fh:
        for line in fh:
            mm = imp.match(line)
            if mm:
                stack.append(mm.group(1))
print(f"internal modules in closure: {len(seen)}")
for m in sorted(seen):
    print("  ", m, "->", seen[m])
print(f"external imports (not resolved inside lean/ or lean-real/): {sorted(ext)}")
files = set(seen.values())
for c in changed:
    print(("IN CLOSURE    " if c in files else "not in closure"), c)
