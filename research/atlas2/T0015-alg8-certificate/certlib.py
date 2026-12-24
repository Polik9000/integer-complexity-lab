"""Shared helpers for make_cert.py / check_cert.py: covering rebuild,
canonical serialisation and hash, strict certificate parsing, table data."""
import hashlib
import json
import os
import subprocess
import sys
import time

from ldp import ParseError, Table, fmt, parse_line

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIM_TEXT = 'C_*(n) >= v'
CERT_KEYS = {'n', 'v', 'K_covering', 'covering_sha256', 'claim'}


def sha256_file(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def parse_pairs(text, allow_progress=True):
    """Pairs 'EXPR : C' (one per line) -> list of (tree, C).  Lines starting
    with 'k=' (build.py progress output) are skipped if allow_progress;
    anything else that does not parse is an error."""
    pairs = []
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        if allow_progress and line.startswith('k='):
            continue
        try:
            pairs.append(parse_line(line.strip()))
        except ParseError as e:
            raise ValueError('line %d: %s' % (ln, e))
    return pairs


def canonical_text(pairs):
    """Sorted list of 'EXPR : C' lines (EXPR re-printed from the parsed
    tree), newline-terminated.  covering_sha256 is the SHA-256 of this."""
    lines = sorted('%s : %d' % (fmt(t), C) for t, C in pairs)
    return ''.join(l + '\n' for l in lines)


def covering_sha256(pairs):
    return hashlib.sha256(canonical_text(pairs).encode()).hexdigest()


def rebuild(K, log=sys.stdout):
    """Run `python3 build.py K` and return its pairs (the covering S_K)."""
    t0 = time.time()
    r = subprocess.run([sys.executable, os.path.join(HERE, 'build.py'), str(K)],
                       cwd=HERE, capture_output=True, text=True, check=True)
    pairs = parse_pairs(r.stdout)
    print('  rebuilt S_%d with build.py: %d pairs in %.1fs' % (K, len(pairs), time.time() - t0),
          file=log, flush=True)
    return pairs


def load_cert(path):
    """Strict parse: exactly the five keys, no duplicates, integer types."""
    def hook(kv):
        keys = [k for k, _ in kv]
        if len(keys) != len(set(keys)):
            raise ValueError('duplicate key in certificate')
        return dict(kv)
    with open(path) as fh:
        c = json.load(fh, object_pairs_hook=hook)
    if not isinstance(c, dict) or set(c) != CERT_KEYS:
        raise ValueError('certificate must have exactly the keys %s' % sorted(CERT_KEYS))
    for k in ('n', 'v', 'K_covering'):
        if type(c[k]) is not int:
            raise ValueError('%s must be an integer' % k)
    if c['n'] < 1 or c['K_covering'] < 2:
        raise ValueError('need n >= 1 and K_covering >= 2')
    if not (isinstance(c['covering_sha256'], str) and len(c['covering_sha256']) == 64
            and all(ch in '0123456789abcdef' for ch in c['covering_sha256'])):
        raise ValueError('covering_sha256 must be 64 lowercase hex digits')
    if c['claim'] != CLAIM_TEXT:
        raise ValueError('claim must be exactly %r' % CLAIM_TEXT)
    return c


def table_levels(n, tab):
    """L_j(n) = ||3^j n|| - 3j for all j with 3^j n inside the table."""
    L = []
    j = 0
    while tab.has(3 ** j * n):
        L.append(tab(3 ** j * n) - 3 * j)
        j += 1
    return L


def drop_pattern(L):
    return [(j, L[j - 1] - L[j]) for j in range(1, len(L)) if L[j] < L[j - 1]]
