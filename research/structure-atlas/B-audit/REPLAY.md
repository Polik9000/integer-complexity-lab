# Reproducing Atlas B2

[Verdict](REPORT.md) · [Decision matrix](AUDITED-RANGES.md) · [Evidence](EVIDENCE.md) · [B1 instructions](README.md)

The [driver](run_b2.sh) checks a fixed release. It compiles and executes
code from the listed revisions, so use clean trusted copies. No network
access is needed for the computation. Generated tables and proofs are
temporary outputs. All commands below assume a Linux host, Bash, GNU
coreutils and util-linux with `taskset`, GCC and G++ with 128-bit integer
support, and Python with SQLite and SymPy. Keep Python assertions enabled.
Allow about 3 GiB of free scratch space in addition to the checkouts.
The fresh run used 2.1 GiB on disk.

## One clean run

Start at the root of the B2 checkout. For an existing clone, the fetch
line is only needed if the three PR objects are missing. Newer PR tips
do not replace the exact worktree revisions below. A includes the
unchanged baseline files needed by B. The B1 worktree separates the
original blind reference from the post-handoff code.

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C.UTF-8
ulimit -v 1950000
cpu=$(awk '/^Cpus_allowed_list:/{split($2,a,/[-,]/);print a[1]}' /proc/self/status)
taskset -pc "$cpu" "$$"
B="$PWD/research/structure-atlas/B-audit"
tmp=$(mktemp -d)
git fetch --no-tags origin refs/pull/21/head refs/pull/13/head refs/pull/15/head
git worktree add --detach "$tmp/a" 70d0c6226ec4da40e581334ff473f6e300f90d73
git worktree add --detach "$tmp/pr13" 536c5ddab793c271b338a2e0a3aad023664e9319
git worktree add --detach "$tmp/pr15" 8bdfa203a14f51c1e2320ca29714ac12f4453423
git worktree add --detach "$tmp/blind" 668ec4a171a84759e2afca6ad3adf82d15a5cb82
(
    cd "$tmp/blind/research/structure-atlas/B-audit"
    python3 -m unittest -q
    python3 replay.py --rows "$tmp/rows.jsonl" >"$tmp/b1.json"
    cmp expected.json "$tmp/b1.json"
)
bash "$B/run_b2.sh" "$tmp/a" "$tmp/pr13" "$tmp/pr15" \
    "$tmp/rows.jsonl" "$tmp/recheck" 2>&1 | tee "$tmp/replay.log"
```

The fifth argument must be a **new directory**. The first three arguments
are repository roots. The fourth is a regular file. A previously verified
B1 stream can be reused. Its 7,045,189 bytes have SHA-256
`efa3fb56d43b4df43ffc9c9503ec3d7697c753970d94ad691993f4ae445b8fa1`.
The driver checks all rows and compares the dense prefix with them.
It checks the A manifest against
`73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb`.
It checks the 71 source pins against the three roots, then rebuilds all
nine A runs. Strict file equality includes SQLite serialization. On a
different SQLite build, investigate any byte drift separately before
drawing a conclusion about numeric equality. Keep all original digests.

### Optional sixth argument

With full checkouts, omit this argument. [check_history.py](check_history.py)
then compares every regenerated Lean input to the checkout bytes. Here
GitHub file and tree reads supplied the source snapshots, including the
relevant historical inputs, generators and corpus. Local Git transport
was unavailable. We used the complete, non-truncated recursive Git tree
of the common base to compare 522 regenerated inputs to their Git blob IDs.
The independent aggregate SHA-256 check also runs in this mode. To prepare
the equivalent sixth argument from a clone, run the following at its root.
Each line contains the blob ID, a tab and the path relative to `lean-cert`.

```bash
git ls-tree -r --full-tree 3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8 -- lean-cert |
    awk -F '\t' '{split($1,a," "); sub(/^lean-cert\//,"",$2); print a[3] "\t" $2}' \
    > "$tmp/blobs.tsv"
```

Append `"$tmp/blobs.tsv"` to the driver arguments in place of using the
full-checkout comparison. This concerns only the Lean input comparison.
Neither mode builds Lean.

## Results and checks

Success ends with `Atlas B2 reproduction passed` and exact equality of
`reconciled.json` and [expected-b2.json](expected-b2.json). A missing or
altered expected output is a failure. The following files are relative
to the new work directory.

| Files | Interpretation |
|---|---|
| `independent/stats`, `wide-check.log` | Independent C++ prices, flags, counts and sieve, checks of all prefixes and the point-query sample |
| `db-integer.log` | Per-build SQL, roots, witnesses, features and rounding results |
| `history.log`, `lower.log`, `panel/panel.json`, `bounds.tsv` | Historical checks, 35 certificate pairs and independent cover checks |
| `stage1.csv` | Intermediate inclusion decisions for 419 independent prices |
| `additional.jsonl` | 187 further finite lower proofs, 4,166,597 bytes, SHA-256 `e56d12fd6326b08ef195dde50a58c0dc115d8f45f82148b0f9bda4567cc414f3` |
| `sparse-status.csv` | Byte-equal to [the final index](sparse-status.csv), 606 admitted prices among 739 keys above 1. Read the keys as decimal strings. |
| `mutations.log` | Both rejections and the specific permissive outcomes in [CORRECTIONS.md](CORRECTIONS.md) are expected on the pinned version. |

The driver ran **31** local unittest cases, including all 23 B1 cases.
The environment lacked pytest. [replay_cases.py](replay_cases.py) ran the
**27** pinned A test cases by adapting their AST in memory. It dispatches
fixtures and parameter values explicitly and uses unittest exception contexts.
GCC and enabled assertions are required. No test source was edited.
This does not test pytest integration or exercise the full project suite.
Where pytest is available the original A file can be run separately with
`(cd "$tmp/a" && python3 -m pytest -q tests/test_structure_atlas.py)`.

## Before using A in phase C

For named runs in a closed snapshot, the following performs only the
release and metadata checks. The snapshot must remain immutable through
use. This step does not extend any sparse proof or root scope.

```bash
python3 "$B/preflight.py" "$tmp/a/research/structure-atlas/A-data" \
    "$tmp/recheck/1m" "$tmp/recheck/400m" "$tmp/recheck/combined"
```

## Resource record

20 December 2026. B2 clean replay on Debian 13 x86-64, host-reported AMD
EPYC 9V45, GCC/G++ 14.2.0, CPython 3.12.16, SQLite 3.55.0, SymPy 1.14.0.
SymPy supplies proposed factors. The checker verifies them. B1's machine
and original timing record are in the [README](README.md).

The final B2 replay reused the frozen B1 rows, ran on one logical CPU and
took **369.54 CPU seconds**, **371.32 wall seconds**. The Linux child usage
record gave **835,840 KiB** maximum RSS. This is a process high-water mark.
The driver sets a per-process virtual memory cap of 1,950,000 KiB.
The database and wide logs, mutation log, additional proof bytes, final
index and reconciliation output were identical to the earlier staged run.

B2 metered child user plus system time was **1,516.32 seconds** in all,
including development trials, unsuccessful runs and the clean replay.
Charging the B1 allowance of 360 seconds and reserving another 480 seconds
for unmetered orchestration, file checks and packaging gives about
**2,357 seconds** against the shared 2,700-second budget. The reserve is
a conservative allowance for work outside the recorded child processes. No large exact Mersenne search
or bulk external table download was used.
