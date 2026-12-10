# EXP-0007 — k = 61 readiness assessment (no k = 61 run)

**Nothing at k = 61 was run in EXP-0007.** No k = 61 Lean tables were generated or loaded, no k = 61 certificate was
regenerated, no k = 61 kernel check was started. Everything below about k = 61 is either an exact count taken from
EXP-0006 records (`research/EXP-0006-kernel-only-m61/tools/k61counts.out.txt`) or a CONJECTURE (extrapolation), labelled
as such. Labels: MEASURED (this session), RECORD (EXP-0006 file, not re-measured), CONJECTURE.

## 1. Workload (RECORD, exact counts by script in EXP-0006)

| Quantity | K40 (MEASURED here) | k = 61 (RECORD) | Factor |
|---|---|---|---|
| table claims (one per m) | 16,687 | 1,664,219 | ×100 |
| product splits | 204,068 | 15,916,550 | ×78 |
| sum splits | 19,381 | 2,545,842 | ×131 |
| Pratt records | 1,123 | 161,681 | ×144 |
| heaviest claim (product splits) | 959 | 4,607 (m = 2^61 − 2, 9,216 divisors) | ×4.8 |
| claims with ≥ 2,000 product splits | 0 | 14 | — |
| BST depth of the claims table | ≈ 14 | ≈ 21 | +7 levels |

## 2. What K40 now tells us (MEASURED)

| Item | Value |
|---|---|
| clean K40 build, chunk modules, original checker, P = 2 | 1,105–1,162 CPU-s (two builds today); EXP-0006 recorded 822 s on an unrecorded CPU — **sessions differ by 1.33–1.50×** (perf P4), so absolute seconds do not transfer between sessions |
| max single-process RSS | 5.36–5.42 GB (`M_0006`, unsliced ≈ 30 kernel-s declarations); EXP-0006's "≤ 4.4 GB" was wrong (perf P8) |
| `leanchecker` replay, one process per module | see [k40-audit-report.md](k40-audit-report.md) §5 (≈ build cost) |
| export of `finalK40` + `TargetK40` | 37,307,549 bytes, 702,108 lines |
| nanoda on that export | 895 CPU-s, 3.3 GB peak PSS — **0.8× the build** |
| con-leche on that export | default jobs: > 9 GB in 200 s (killed); `--jobs=1`: accepted, 1,825 CPU-s (**1.65× the build**), 5.1 GB |
| optimised checker + cost layout (K40F) | see [performance-comparison.md](performance-comparison.md) |

## 3. Cost model status

- The EXP-0006 24-point fit is **not reproducible** from the repository: 16 of 24 rows have `null` times and the S61
  sample data is not committed (perf P1, MEASURED). Only the product-split coefficient is identifiable (≈ 3.4–3.7 ms
  per split in the EXP-0006 session; ≈ 4.6–5.1 ms in this session, perf P4). It carries ≈ 80 % of the k = 61 total.
- **CONJECTURE (perf specialist, primary agrees):** ≈ 21–37 CPU-h for the build as piloted at today's machine speed;
  ≈ 11–20 CPU-h with skip-on-hit (`lbF`), whose K40 effect is measured in performance-comparison.md. The range is a
  judgement, not a statistical interval. Its components: machine speed (×1.33–1.5), BST depth (+11–30 %), growth with
  declaration size, ≈ 1,000–2,000 module start-ups (0.4–2 CPU-h).
- **Replay (CONJECTURE):** `leanchecker` ≈ build cost; nanoda ≈ 0.8× build at K40, i.e. perhaps 10–30 CPU-h at k = 61,
  provided the export scales linearly (k = 61 export perhaps 1–4 GB — **unmeasured**). One full audited run (build + one
  independent replay + cheap checks) is therefore **≈ 25–70 CPU-h**: the *medium/large* cost class.

## 4. The heaviest claims

- `m = 2^61 − 2 = 2·3²·5²·7·11·13·31·41·61·151·331·1321` (math auditor, MEASURED factorization): 9,216 divisors,
  4,607 product splits.
- **CONJECTURE (perf):** ≈ 26–30 kernel-s and ≈ 4.5–6.1 GB RSS as piloted (borderline at a 6 GB per-process cap);
  ≈ 13–18 s and ≈ 3.3–4.4 GB with `lbF`. A 9,216-element divisor list has never been evaluated by the kernel.
- About 14 claims have ≥ 2,000 splits; each needs its own declaration. If one exceeds the cap even alone, a
  **claim-internal split** is needed: a variant of `prodsK` over a divisor range, plus a conjunction lemma. It is
  not designed yet. Proposed decision rule (perf r2): design it first if any claim takes > 30 s, > 5 GB, or > 50 % of
  the default heartbeats.

## 5. Sampling strategy: the EXP-0006 plan needs adjustment

EXP-0006 sampled 8 claims per 4-bit band against a **shallow** sub-table (depth ≈ 11 instead of ≈ 21) and missed the
divisor tail (top 1 % of claims carry 17.5 % of product splits). At K40 the perf specialist measured the shallow table to
be ≈ 12 % *faster* than the full tree, and an exact *path-pruned replica* to be within noise of the full tree.

**Proposed measurement (for the lead's approval; not run).** Full-depth, path-pruned replicas, no full table loaded:

1. Regenerate `WORK/tablefree_k61.jsonl.gz` with `research/EXP-0004-independent-proof-audit/tools/run_tablefree.sh`
   (RECORD: 8.2 CPU-min, 192 MB) and check the body SHA-256 `ba70b22d…9f59`; validate it with `gen_kpilot.py`'s parser.
2. In Python, compute the exact production tree shape (the leaf boundaries and pivots that `gen_kpilot.py --layout cost`
   would produce, and `mid = (lo+hi)/2` inside each leaf as in `Load.build`). For each selected claim, enumerate exactly
   the lookups `claimChkF` makes: sum and product parts, and the factor primes in `P`. Emit the union of root-to-node
   paths, with every unvisited child replaced by `leaf`. Every visited node keeps its true key and data.
3. Selection: the 50 heaviest claims by product + sum splits (including `2^61 − 2`), plus ≈ 200 stratified light claims
   (≈ 10 per 4-bit band plus the top 1 %), plus the heaviest Pratt records.
4. Check each heavy claim in its own declaration and module (`claimChkF` and, for comparison, `claimChk`), under the
   heavy lock, one process at a time, cap 6 GB / 10 min per run. Record kernel time, RSS and the anonymous-memory peak per
   declaration, and bisect heartbeats on the 3 heaviest. Run a fixed reference benchmark at the start, middle and end of
   the session, and discard the session if it drifts by > 10 %.
5. Output: a per-split cost at full depth with its spread, the heaviest-claim time and memory, the decision on
   claim-internal splitting, and the budgets (`--leaf-ms`, `--module-ms`) for the k = 61 layout.

Expected cost (CONJECTURE): ≈ 20–28 CPU-min including the certificate regeneration, ≤ 6 GB: cheap class, but it touches
k = 61 data, so it needs the lead's go-ahead under the standing instruction. What it does not show: loading the
≈ 550 MB data `.olean` (CONJECTURE size), whnf-cache effects of a larger environment, module start-up × count, Assembly
cost for ≈ 20 k joins, the export size and external-checker cost, machine variance.

## 6. Other k = 61 risks

| Risk | Status |
|---|---|
| Data module with 1.83 M entries: build time, `.olean` size (≈ 550 MB CONJECTURE), memory of every importer | unmeasured; a "load only, no checks" step is EXP-0006 plan step 4 (needs approval) |
| Per-module start-up × ≈ 1,000+ modules | MEASURED per process ≈ 0.8 s for `import Lean`, 1.4–3.5 s overall (perf D6); module budget should rise to ≈ 300 s (perf r2) |
| `maxHeartbeats 400` on ≈ 20 k joins | holds for K40F's joins (performance-comparison); size-independence is a CONJECTURE |
| Failed pieces re-run in the slower elaborator (Lean F10) | cost of a failure at k = 61 unmeasured; no per-piece heartbeat caps |
| Export size / nanoda / con-leche at k = 61 | unmeasured; at K40 con-leche needs `--jobs=1` to stay within 9 GB and costs 1.65× the build |
| Generator memory ≈ 2–3 GB on the k = 61 certificate | CONJECTURE (generator F-22); acceptable on 15 GB |
| Shadow-olean / pin self-certification (E7, E8) | partly open; needs repository settings and a fresh-checkout audit |

## 7. Readiness verdict

Architecture D's *soundness* and the *audit procedure* are in place and rehearsed on K40. The *cost* of k = 61 is not
known well enough to approve a full run: the remaining uncertainty (≈ 2–3× in CPU, borderline memory for the heaviest
claims, unknown export/replay scaling) can be reduced cheaply by §5. **Recommendation: do not request approval for the
full k = 61 run yet.** First get external review, then run the §5 full-depth measurement (lead's go-ahead), then write the
separate k = 61 execution plan with budgets derived from it.
