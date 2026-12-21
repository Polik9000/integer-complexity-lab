# Atlas C • patterns in integer complexity

[Report in Czech](REPORT.md) · [Every drop pattern](PATTERNS.md) · [Proof of the root lemma](RIGIDITY.md) · [Main theorems](THEOREMS.md) · [Transfer to project questions](TRANSFER.md) · [Evidence ledger](CLAIMS.md) · [Next questions](NEXT.md)

[Initial questions](FIRST.md) · [Exposure and protocol](PROTOCOL.md) · [Discovery](DISCOVERY.md) · [Frozen predictions](HYPOTHESES-BEFORE-TEST.md) · [Measurements](MEASUREMENTS.md) · [Counterexamples](COUNTEREXAMPLES.md) · [Sources](SOURCES.md) · [Manifest](MANIFEST.json)

Only this directory belongs to C. No source branch integration, benchmark status change, manuscript change or exact Mersenne search. The analytic proofs use no price table except where the small examples or published computations are explicitly identified. The proposed proofs and priority assessment need independent review.

## Replay from the repository root

Use a fresh directory, a clean Git checkout containing C, a Linux CPU available to the process, GCC, G++, Bash, Python with SQLite and standard GNU utilities. The original measurements used Debian 13, x86-64 AMD EPYC 9V45, CPU 0, CPython 3.12.16, SQLite 3.55.0, GCC/G++ 14.2.0. SQLite serialization and some of A's display formatting can be platform sensitive. A mismatched binary is a hard stop, even if a locally generated checksum looks consistent.

```bash
set -euo pipefail
export W=$(mktemp -d)
pa=70d0c6226ec4da40e581334ff473f6e300f90d73
pb=c847aec7416d14e6d1ba49b5699003cedb3f62a4
git fetch --depth=1 origin "$pa" "$pb"
git worktree add --detach "$W/A" "$pa"
git worktree add --detach "$W/B" "$pb"
export A="$W/A/research/structure-atlas/A-data"
export B="$W/B/research/structure-atlas/B-audit"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cpu=$(python3 -c 'import os; print(min(os.sched_getaffinity(0)))')
taskset -pc "$cpu" "$$"
cd research/structure-atlas/C-patterns
ulimit -v 1950000
bash prepare.sh
python3 verify_gate.py
python3 -m unittest discover -s tests -v
time bash replay.sh
python3 validate.py
python3 manifest.py > "$W/replayed-manifest.json"
cmp MANIFEST.json "$W/replayed-manifest.json"
```

The two generator commands inside prepare.sh are exactly `python3 "$A/atlas.py" build "$W/1m" --limit 1000000` and `python3 "$A/compact.py" "$W/400m" 400000000`. They run sequentially. B's preflight checks A's fixed manifest, all listed source hashes, run-specific metadata and data hashes with closed SQLite. common.py pins the helpers as well. A's seed is 20261220. C uses no randomness. The read-only snapshot directories can be reused with the same pins by omitting preparation. The replay writes into a fresh temporary directory under W and compares every file against data/. Use `python3 -m pytest -q` at the repository root for the separate main suite (pytest 9.0.2 used here).

## Provenance and checks

- Base `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. Initial note [a429f72](https://github.com/Polik9000/integer-complexity-lab/commit/a429f7243caa02ec9a89611f56c5cb917c60a949). [Protocol](https://github.com/Polik9000/integer-complexity-lab/commit/4227e4bba9b1b4bf0f8cb2337403cecd9825f1df). [Discovery and lock](https://github.com/Polik9000/integer-complexity-lab/commit/7e7f6e03a083743d9b3bb4122437b2b2280c2c0e). [First held-out runs](https://github.com/Polik9000/integer-complexity-lab/commit/a9f3952d4af706ac526c3d8a1f002f3bf33c470b). [Formatted, replayed scripts and supplementary checks](https://github.com/Polik9000/integer-complexity-lab/commit/cca98d36b44ea06a7b3804b69e649f0d36459fd0). The [first report](https://github.com/Polik9000/integer-complexity-lab/commit/5b1aa2a54661a3bea475b8d8a735b13846f4a310) adds the separately labelled joint histogram and validation. MANIFEST.json commits to all analysis scripts, documents and data by content, excluding itself.
- Single-core resource log. A's 1m and 400m builds used 58.414 and 55.436 CPU seconds, with a largest reported child RSS of 781,824 KiB. The dense passes consumed about 39 CPU seconds combined, calibration about 4, wide passes about 16, other panels about 16. The first 16-file replay used 72.18 CPU seconds. The initial report’s replay including the 17th file used 71.10 CPU seconds. All 17 files matched byte for byte. Preparation plus analyses, two replays and regression runs stayed well below 2,700 CPU seconds. These are measured components, not an instrumented total of every shell command. The virtual-memory limit was 1,950,000 KiB per process. Large arrays were processed serially with one active computational worker.
- Five local tests cover all unpruned roots through 2,000, ties, flags, restricted costs, ternary lower bounds, offset and mask regressions. verify_gate.py rejects five mutations including renewed local checksums. stress.py compares two DP directions at 15,900 states and exercises the carry implication. The small product grid yielded only 1 separated case in 2,460,936 nonzero-remainder trials. The constructed grid added 2,594 applicable instances within 90,720 candidate quadruples. These are checks on the argument and implementation, not evidence that the finite sample reaches the proof thresholds.
- All 222 main tests passed. The main suite was first run after the early commits. Those snapshots were subsequently tested individually, with 222 passes at each. The main tests and local regressions also ran before the later commits. The research log and evidence register are kept here to preserve the requested isolation from central records.

## Analytic extension on 21 December

The first report left single drops with arbitrary parameters conjectural. [E](PATTERNS.md) addresses the stronger question for every drop pattern, after the holdout was open. Two additional local tests (seven at that revision) exercise digit arithmetic on 12 construction settings and ordinary running minima on 7,380 nonempty lists of up to four pairs. No list is used as a certificate at an asymptotic threshold. The same pinned inputs were rebuilt in a fresh checkout in about 52.2 and 47.2 CPU seconds. Five mutations were rejected, the 17 outputs agreed again (66.3 CPU seconds), and validate.py passed. Comparing the [two later A commits](https://github.com/Polik9000/integer-complexity-lab/compare/70d0c6226ec4da40e581334ff473f6e300f90d73...be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab) shows no changes to published data or the manifest. The A manifest blob at both revisions is 177b0556886c7d92cec3f4e7c0928ac95242f6a7. C retains the original inputs and B verification.

The [pattern theorem revision](https://github.com/Polik9000/integer-complexity-lab/commit/986213cf5f26547a5b5e5577bf083acfd6c19208) precedes a supplementary prime-prefix scan. The scan used 2.1 CPU seconds. A full replay including this 18th output matched byte for byte in 68.6 CPU seconds. An eighth local test records a [failed extension of (4) to small coefficients](COUNTEREXAMPLES.md). All these supplementary tests are exploratory. The total including the additional rebuild and replays remains below the original single-core budget.

## Reading the files

- dense-*.json contains exact group and operand counts, root-count histograms, maxima [value, first n], event rows [hits, eligible, first witness], and the affine panel. In a witness [n, price, additions, products] the two lists give smaller operands. For the upper-only graph pass heights and factor lengths may depend on already observed smaller children.
- calibration.json and grid-*.json store prime-grid totals, first and largest-k failures and explicit positive-prediction traces. In case rows the seven fields are p,h,k,n,predicted gain,predicted initial cost,normalized observations. The separate string tag 73 records the literature family. A null increment price in a grid means it was not evaluated by that routine. See selected-*.json for the induction-based comparison. The four lines of baselines.jsonl follow the four intervals in the measurements table.
- wide-*.txt records one integer row per aggregate. Flag rows use composite indicator, bit mask, count. Run rows use type (0 add only, 1 product only, 2 both, 3 forced unit, 4 possible unit), total, longest length and first start. Difference rows give predecessor minus current, count, first target. Gain rows give p, saving, count, first input. Depth rows give first and last observed drop, count, first seed. Match rows give base, coprime-to-210 indicator, later-has-higher-weight indicator, count, signed sum, positive cases, ties and total weight distance. Predictor rows are described in [measurements](MEASUREMENTS.md).
- selected-*.json stores exceptional roots, square histograms, and family rows [a,b,k,n,price,flags,sums,products,normalized observations,cut prices,increment price]. Individual lists are reconstructed from verified prices. near-*.json holds windows [base,exponent,center,prices,flags] and mixed powers [power of 2,power of 3,n,saving,flags].
- stress.json includes special [p,b,h,g,matching k,failing k] rows, requiring two observable steps after h. This extra scan matched 10/76 trials on seven parameter pairs, all with g=2. strata.json uses phase 0 for discovery, 1 for test, then prime. Valuation v3 in that file's keys means the bucket ≥3 for the prime in question. sparse.json records exact-key pairs and mask witnesses. bounds.json records [N, improved, newly exact, first example]. The separate [joint table](data/joint.txt) is a post-test discovery.
- [prime-prefix.csv](data/prime-prefix.csv) stores post-test finite prefixes ending in a positive drop. Read the first field as text to preserve zeros. The denominators and extra-window counts are defined in [measurements](MEASUREMENTS.md). Run python3 prefixes.py after joint.py with the environment above. It is also included in replay.sh.
