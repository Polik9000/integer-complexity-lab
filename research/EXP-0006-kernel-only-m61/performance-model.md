# EXP-0006 — Performance model and measured pilot results

All runs: Lean 4.35.0, Mathlib v4.35.0 (binary cache), 4 vCPU, 15 GB RAM, no swap, Linux container, 2026-11-28.
Every Lean/heavy run went through a limiter (`runlimited.py`, wall cap and memory cap; reproduced in
[`tools/runlimited.py`](tools/runlimited.py)) and a global lock (one heavy job at a time).
**Memory accounting.** The first version of the limiter summed per-process RSS. That double-counts shared, mmapped
`.olean` pages: four parallel processes that each import `Lean` showed 9 GB before doing any work. Version 2 sums PSS
(proportional set size) over the process tree and also reports the largest single-process RSS. Numbers below say
which one they are.

Status labels: MEASURED (a run in this experiment), CONJECTURE (an extrapolation, with its basis).

## 1. Resource limits set before the experiments

| Limit | Value | Why |
|---|---|---|
| Wall time per run | ≤ 10 min (pilots), ≤ 30 min (k=40 build) | bounded, cheap-class experiments only |
| Memory per run | ≤ 6 GB (agents), ≤ 9 GB (primary) | 15 GB machine, no swap |
| Agents' CPU budget | 10 CPU-min each (round 1), 3 CPU-min (round 2) | |
| Primary pilot CPU | target ≤ 30 CPU-min (cheap class) | CLAUDE.md rule 11 |
| Never | the full k=61 kernel run; generating or loading the full k=61 Lean tables | lead's instruction |

**Budget outcome (honest accounting).** The primary agent's Lean pilots used ≈ 35 CPU-min in total, slightly over the
30-min cheap-class guideline. No single run was large; the overrun comes from three k=40 attempts that were killed by the
memory cap (≈ 6 CPU-min wasted) and two failed slice-assembly attempts (≈ 8 CPU-min). Regenerating the k=61 certificate for
the provenance check (§6) took a further 8.2 CPU-min (same cost as in EXP-0004). Agents reported ≈ 20 s – 5.4 CPU-min each.
Peak memory never exceeded the caps (runs that would have were killed by the limiter).

## 2. Baseline: the current streaming checker under `decide +kernel` (one declaration)

| k | records | kernel time | peak memory | source |
|---|---|---|---|---|
| 20 | 1,302 | 13.6 s | 4.8 GB (RSS, includes Mathlib env) | MEASURED here (`lake build ICLCert.CI`) and EXP-0004 |
| 24 | 1,962 | 34.6 s | 5.7 GB | EXP-0004 log |
| 30 | 6,542 | killed at 130 s | > 11.8 GB, still growing | EXP-0004 log |

The perf specialist measured that, inside one declaration, memory grows linearly with kernel time (≈ 0.12–0.14 GB per
kernel-second on top of the environment) and that **nothing is reused across declarations** (three identical theorems each
cost the full time; caches are freed between declarations). The Lean specialist confirmed both independently. This is
why one declaration cannot hold the k=61 check, and why checkpoint states would have to be literal terms (§5).

## 3. Kernel micro-measurements (MEASURED, k=20 data, Lean 4.35)

| Operation (in `decide +kernel`) | cost | note |
|---|---|---|
| `+ - * / % ^`, `Nat.land`, `>>>`, `Nat.beq/ble/blt` on literals | ≈ 0.03 ms per op on 500-bit numbers | GMP-accelerated (also found by perf and Lean specialists) |
| `Nat.log2` on a 500-bit number | **≈ 4.7 ms** | **not** accelerated: unfolded bit by bit. The first pilot used it for the Selfridge jump; removed. |
| BST lookup in the claims tree (1,224 entries) | ≈ 0.3 ms | |
| Iterating 306 tree entries with a trivial predicate | ≈ 10 ms total | |
| Full claim check over the same 306 entries: tree recursion `f k a b && allB l && allB r` | **12.9 s** | |
| … as `List.all` over a list built by an accumulator flattening of the same tree | **1.8 s** | 7× faster for identical work; adopted |
| … over a loader-built raw-literal list | 1.8 s | so the cost is the recursion shape, not the data |
| raw `Expr.lit` vs `OfNat` numerals in the loaded data | OfNat ≈ 1.5× slower | raw literals kept |

The perf specialist's gdb samples put about half of the kernel time in the `whnf_core` cache lookup, i.e. the cost is
bookkeeping per reduction step, not arithmetic (8–75 µs per source-level step).

## 4. Pilot of Architecture D (order-free tables), all kernel-only

| Run | entries (claims + primes) | declarations / modules | CPU | wall | memory | result |
|---|---|---|---|---|---|---|
| k=20, first version (tree recursion, `log2`) | 1,224 + 194 | 5 / 1 | 82 s | 87 s | 3.5 GB RSS | `LowerBound (2^20-1) 42`, axioms [propext, Classical.choice, Quot.sound] |
| k=20, optimized | 1,224 + 194 | 5 / 1 | 16 s (module) | 21 s | 3.5 GB RSS | same theorem |
| **k=30** | 4,774 + 705 | 18 / 4 | **126.5 s** | 45.6 s | max process 3.9 GB; tree PSS 5.8 GB | `LowerBound (2^30-1) 63`, same three axioms. The single-declaration check was killed at > 11.8 GB. |
| **k=40** | 16,687 + 2,627 | 68 chunk + 55 slice declarations / 8 | ≈ 822 s (sum of module times) | ≈ 20 min incl. restarts | max process 4.4 GB after slicing | `LowerBound (2^40-1) 82`, same three axioms |

k=40 module times (s): 43, 41, 46, 58, 82, 135, 203, 214. Modules are in increasing key order; cost per claim rises from
≈ 18 ms to ≈ 165 ms because the large claims near m ≈ 2^40 in this certificate have many divisors (top chunk: 78 product
splits per claim on average, maximum 959). Declarations of ≈ 260 such claims reached 5.9 GB and 8.9 GB (killed);
24-claim slices stayed at 4.4 GB per process. Lesson: **chunk by estimated cost, not by count.**

Independent re-checks of the k=20 pilot (MEASURED): `leanchecker` replay of all six pilot modules 32.6 s (max process
7.4 GB: the replay loads the Mathlib environment); `leanexport … -- kp20_lb` → 576,038 lines / 30 MB;
`nanoda_bin` with axiom whitelist as hard error: "Checked 8057 declarations with no typechecker errors", 15.3 s, 0.6 GB;
`con-leche`: "accepted 7337 declarations (--verified)", 32 CPU-s, 2.4 GB.

Negative controls (MEASURED): a k=61 sampled claim with `j` raised by one (116 → 117) is rejected by the kernel
("`decide` proved that the proposition … is false"); the Python cross-checks (§6) reject the root raised to > 127.

## 5. Why not checkpoints (family A) — size argument

A checkpoint must be a *literal* state, because the kernel re-evaluates any definition it is given (no cross-declaration
reuse, §2). The math auditor measured that ≈ 0.39 M claims are live (still needed later) at every chunk boundary of the k=61
certificate, for any number of chunks from 4 to 1024; without pruning the state is the whole trie (up to 2.9 M entries).
With K checkpoints that is ≥ K × 0.39 M literal entries, plus a structural comparison of every produced state with the next
literal. Family D stores the table once (1.83 M entries) and needs no comparison. CONJECTURE: A costs at least K/5 times the
data of D and strictly more kernel work; nobody found a reason to prefer it.

## 6. Data size and provenance (MEASURED)

| Item | value |
|---|---|
| Certificate regenerated here from committed files (`run_tablefree.sh`, commit `44b35bf`) | 3,068,111 records; 493.6 s CPU, 192 MB; both Python checkers ACCEPT |
| Body SHA-256 (all lines after the header) | `ba70b22d…9f59` — identical to EXP-0004 §7.3 (third independent regeneration) |
| `gen_lean_data.py text … 32` | 98,141,241 bytes, SHA-256 `a562ff007fb281efcd09baf0e427cdf14b7950836eddc704d5d3b8d8b7f56ce2` — **identical**, all 32 per-chunk hashes identical to `lean-cert/logs/gen_k61.log` (also verified independently by the reproducibility reviewer) |
| Order-free tables, k=61 | 1,664,219 claims (one per m, largest j) + 161,681 Pratt records + small primes |
| `.olean` bytes per table entry (k=20/30/40/sample) | 283 / 292 / 299 / 298 |
| k=61 data `.olean`, CONJECTURE | ≈ 1.83 M × 300 B ≈ **550 MB** (current `List Rec` format: ≈ 4.6 KB/record ≈ 14 GB, perf specialist) |

## 7. Cost model and k=61 estimate

**Workload of the k=61 tables (MEASURED by script, `k61counts.py`):** 1,664,219 claims, 2,545,842 sum splits,
15,916,550 product splits, 161,681 Pratt records. (The streaming certificate's 27.8 M product splits include repeated
claims for the same m; a table keeps one entry per m.) The math auditor's independent statistics agree on the totals of
the streaming certificate (1,664,219 distinct m; 31.8 M pairs).

**Model.** Least squares over 24 measured modules (8 k=40 modules, 16 k=61 sample bands):
`time ≈ 0.53 s per module + 6.6 ms per claim + 3.4 ms per product split + 9.3 ms per Pratt record`
(the sum-split coefficient is not identifiable: there are few sum splits and they correlate with claims). The fit
reproduces all 24 modules within ≈ 5 % (k=40) or ≈ 0.2 s (sample bands).

**k=61, CONJECTURE:** 1,664,219 × 6.6 ms + 15,916,550 × 3.4 ms + 168,223 × 9.3 ms ≈ **65,000 s ≈ 18 CPU-hours** of kernel
time. Corrections and uncertainties:
- the k=61 sample used a sub-table of depth ≈ 11; the full claims tree has depth ≈ 21. Lookups are ≈ 25–45 % of claim time
  (perf and Lean specialists), so deeper lookups may add ≈ 10–40 %;
- only 8 claims per 4-bit band were sampled; the cost is dominated by the divisor-count tail, which the model handles
  through the exact product-split count, but per-split cost at 61 bits rests on 128 sampled claims;
- per-module start-up (≈ 0.5 s plus loading the 550 MB data olean) times the number of modules (≈ 500–2,000);
- **range: 18–30 CPU-hours** for the build as piloted. Round-2 challenges (independent derivations, not proof):
  perf specialist 21–24 h as written (adds ≈ 3 h for full tree depth, ≈ 2 h for sum splits, and MEASURED 0.57 ms of λ
  search per `lb` call ≈ 6 h), 8–12 h optimised; Lean specialist ≈ 25 h as written, 13–15 h with a lazy per-pair test
  (Selfridge first, then one lookup: 0.82–0.89 lookups per check instead of 2.00, Python replay of k=30/40);
  math auditor: the exact counts reproduce, but coefficients rest on 128 sampled claims that miss the divisor tail
  (top 1 % of claims carry 17.5 % of product splits; max 4,607 for one claim).
- **Best current estimate: 18–30 CPU-h as piloted; ≈ 8–15 CPU-h with optimisations 1 + lazy test (§8).** To be replaced
  by a full-depth measurement before any k=61 plan is approved.

**Memory, CONJECTURE.** Per process: ≈ 2.3 GB for an environment that imports `Lean` (needed by the loader; ≈ 0.5 GB without
it) + the shared data olean + ≈ 0.13 GB per kernel-second of the largest declaration. With declarations capped at ≈ 10–15
kernel-seconds (by estimated cost), a process stays ≈ 4–4.5 GB, so **2–3 modules in parallel on 15 GB**; ≈ 4 in parallel
if the chunk modules no longer import `Lean`. Wall time on this machine: **≈ 6–12 hours**.

**Independent re-check, CONJECTURE.** A kernel replay costs about as much as the build again: `leanchecker` (same C++ kernel)
≈ 18 h; `nanoda` was as fast as Lean's kernel on k=20 (15 s vs 16 s) but needs an export file of the whole closure
(k=20: 30 MB; k=61 with 1.83 M data entries perhaps 1–3 GB, unmeasured). A full audited run (build + one independent
re-check) is therefore **≈ 35–60 CPU-hours**, i.e. the "large" or at least "medium" cost class — it needs the lead's
explicit approval.

## 8. Optimisations not yet applied (ranked by expected payoff; each needs a measurement)

1. Skip the Selfridge search when the table lookup hits (the stored `j+1` is already ≥ λ for almost all hits): saves the
   9-step `guessK` on most of the ≈ 32 M `lb` evaluations. Perf specialist MEASURED 0.57 → 0.06 ms per hit (≈ 2 CPU-h);
   together with a lazy per-pair test (Lean specialist: compare `j` with `λ(a) + λ(b)` first and look up only when needed)
   the expected saving is ≈ 40–50 %.
2. Remove `import Lean` from the chunk modules' import closure: Lean specialist MEASURED 295 MB vs 1,543 MB peak for a
   consumer with the 4.35 module system (`meta import` of the loader, `addDecl (forceExpose := true)`). The perf
   specialist measured most of `import Lean` as shared pages and ranks this low — disagreement D6, to be measured with
   4 concurrent processes.
3. Raw-recursor or hint-based variants (perf specialist: 2.9× on `selfFrom`; Lean specialist: index hints instead of
   lookups). Larger code and proof changes; measure on k=40 first.
