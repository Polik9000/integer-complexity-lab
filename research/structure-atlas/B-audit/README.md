# Atlas B · Independent audit of EXP-0010

**ACCEPT MINOR CORRECTIONS** for [Atlas A at the supplied revision](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data).
The [report](REPORT.md) explains the independent recomputation through
400 million and the complete root check through one million.

- Start phase C with [AUDITED-RANGES.md](AUDITED-RANGES.md) and
  [sparse-status.csv](sparse-status.csv). Keep the key `n` as text.
- See [EVIDENCE.md](EVIDENCE.md) for lower certificate coverage and
  [CORRECTIONS.md](CORRECTIONS.md) for reproducible failures of local checks.
- Use [REPLAY.md](REPLAY.md) for the combined run and
  [SOURCES.md](SOURCES.md) for sources and version limits.

## Frozen B1 calculation

The following instructions concern the
[B1 commit](https://github.com/Polik9000/integer-complexity-lab/tree/668ec4a171a84759e2afca6ad3adf82d15a5cb82/research/structure-atlas/B-audit).
The current branch includes the subsequent audit.

[Mathematical report](BLIND.md) · [Sources](SOURCES.md) · [Protocol](PROTOCOL.md)
· [Expected summary](expected.json)

B1 is self-contained. Python 3.10+ and the standard library suffice.
Run from the root of a checkout of the **B1 commit**. The named branch
may later advance. The commands below keep the bulky output outside Git.

```sh
set -eu
cd research/structure-atlas/B-audit
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
python3 -m unittest -v
python3 replay.py --rows "$work/rows.jsonl" > "$work/summary.json"
cmp expected.json "$work/summary.json"
python3 check_rows.py 20000 "$work/rows.jsonl"
sha256sum "$work/rows.jsonl" "$work/summary.json"
```

The expected outcome is 23 passing tests, byte equality of the JSON
summaries and `20000 rows, 71467 tight roots`. On Linux the runs here used
CPU affinity to one allowed CPU and a virtual-memory cap of 2 GiB
(`ulimit -v 2097152`, `taskset -pc 0 $$` on this host). They require no
network. To compute only the small value-ordered reference, use for example
`python3 reference.py 10`. The fixed replay does the leaf-budget comparison,
checks the external fingerprints and evaluates witnesses. Without `--rows`
it hashes a temporary stream and keeps only the printed summary.

Each line has a consecutive integer `n`, `cost`, all `roots` in deterministic
order, `n_add`, `n_mul`, `n_roots`, `category`, Boolean flags `can_add`,
`can_multiply`, `can_add_one`, `must_add_one`, a literal `expression` and
`ordered_trees`. The only operators are `+` and `*`. Each triple lists
the operator and the two **values** in nondecreasing order. This file is
a dense reference in B's format. Partial observations are handled separately
by `check_observation`. No external schema was assumed.

### Optional direct external comparison

The normal offline replay compares to frozen, normalized **external** hashes.
For a fresh term-by-term comparison supply a directory containing seven
OEIS entry files and the first Rutgers webbook. Keep the third-party
material outside the repository. The webbook can be truncated immediately
after the closing bracket of its 8,000-entry minimal-length list. That is
the part used here. The following example retrieves only the small inputs
from the public providers on a machine with access. It does not retrieve
the large Latvian files or run downloaded software.

```sh
mkdir -p "$work/ext"
base="https://raw.githubusercontent.com/oeis/oeisdata/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq"
for id in A005245 A195101 A210659 A213923 A005520 A005421 A244743
do
    prefix=$(printf '%.4s' "$id")
    curl -fsSL "$base/$prefix/$id.seq" -o "$work/ext/$id.seq"
done
curl -fsSL 'https://sites.math.rutgers.edu/~zeilberg/tokhniot/oArithFormulas1' -o "$work/ext/oArithFormulas1"
python3 sources.py "$work/ext" > "$work/ext-digests.json"
cmp sources.json "$work/ext-digests.json"
python3 replay.py --external "$work/ext" > "$work/direct.json"
cmp expected.json "$work/direct.json"
```

The acquisition here used the pinned OEIS export via GitHub and the Rutgers
text via the web reader. The download example is an alternative retrieval
route. The first `cmp` identifies changes in parsed values before a solver
is run. For Git LFS, compare the pinned pointer values in [SOURCES.md](SOURCES.md)
with `B_FILES` in [sources.py](sources.py). These four tests use the byte
size and digest. No local copy of the four supporting files was obtained.
Different whitespace can affect a b-file fingerprint. Investigate drift
separately instead of silently refreshing the expected files.

### Experiment record

20 December 2026 · Debian 13 x86-64, Intel Xeon Platinum 8370C at
2.80 GHz as reported by the host, Python 3.12.16, one CPU, 2 GiB limit.
The value and layer programs were committed in
[`b36bbc5`](https://github.com/Polik9000/integer-complexity-lab/commit/b36bbc5397cfb99c64590357082fd61c78aa7599).
The exact solver/replay source used for both full runs is
[`323e545e39e9761f347422934bccfb855eb8f97f`](https://github.com/Polik9000/integer-complexity-lab/commit/323e545e39e9761f347422934bccfb855eb8f97f).
The B1 closing commit adds the independent stream checker, its tests,
this report package and the expected summary. It leaves the solver and
external targets unchanged.

| Run | CPU s | Wall s | Max RSS KiB | Outcome |
|---|---:|---:|---:|---|
| Full replay with raw external terms, `--external` and `--rows` | 66.35 | 66.72 | 92,856 | All checks passed |
| First stream check | 3.25 | 2.56 | 13,184 | All rows accepted |
| Clean directory, 23 local tests | 2.30 | 2.31 | 25,052 | All passed |
| Clean directory, offline full replay from reread GitHub code, `--rows` | 59.88 | 59.96 | 93,356 | Identical rows and summary |
| Second stream check | 2.45 | 2.48 | 13,312 | All rows accepted |

The measurements use the child process's user plus system CPU and
`ru_maxrss`, with a monotonic wall clock. The host can report more CPU
than wall time for short commands. The following fingerprints agree between
the direct and offline runs.

| Output | SHA-256 |
|---|---|
| Generated rows, 7,045,189 bytes | `efa3fb56d43b4df43ffc9c9503ec3d7697c753970d94ad691993f4ae445b8fa1` |
| [expected.json](expected.json) | `523fb27a8417f5284719bab921762c5682881cb8c0f42899a268541e291d49bd` |

The initial 10,000-row run exposed the failure of the smaller exponent.
The size of the solid-number reference motivated extending both methods
to 20,000, enough to reach the 10,000th solid. The 33-leaf calculation
then covered every value in this interval. Trial runs, source extraction,
the full runs and the checks above used about 273.25 metered CPU seconds
before final packaging. Charge **360 CPU seconds** to B1 to include the
small unmetered checks and packaging. Reserve at most **2,340 CPU seconds
(39 minutes)** for B2 out of the combined 2,700. No large Mersenne search
was run.

**Limits and deviations.** A direct Git checkout was unavailable via the
local transport. GitHub operations used the repository connector. The
environment lacked `pytest`, so the repository-wide pytest suite was not
run. The self-contained B1 tests ran via `unittest`. No central log, status,
paper, older branch or production source was changed. The [protocol](PROTOCOL.md)
and [source ledger](SOURCES.md) are the local audit trail for this phase.
