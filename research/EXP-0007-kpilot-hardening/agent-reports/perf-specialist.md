# EXP-0007 round 1 — performance and reproducibility specialist

Role: performance and reproducibility. Repository read-only (only this file written). Work files in
`/tmp/claude-0/agents/perf-specialist/` (not kept). Lean CPU used: ≈ 4.0 CPU-min (6 runs under the heavy lock and
`runlimited.py`, max 2.5 GB summed PSS); Python ≈ 0.5 CPU-min. Nothing was run at k = 61. No k = 61 tables were generated.

Labels: MEASURED (I ran it, command + output given), SOURCE-READ (file:line), CONJECTURE, ENGINEERING ASSUMPTION.
"Primary log" means `/tmp/claude-0/logs/k40_baseline.log`, written today by the primary's K40 rebuild (P = 2). I only read it.

## 1. Summary

1. **The published fit cannot be reproduced from the repository.** `tools/fit_rows.json` has timings for only 8 of its 24 rows. All 16 k=61 sample-band times are `null`, and `data/kp/S61` is not committed. A fit on the 8 K40 rows alone gives a **negative** per-module constant (−17.7 s). The per-claim term changes 2× between model forms, and the Pratt coefficient is fixed by one module (M0, zero degrees of freedom). Only the product-split coefficient is well determined (3.38–3.72 ms in every model form). It carries ≈ 80 % of the k=61 total (MEASURED, §3.1).
2. **k = 61 is an extrapolation:** ×100 in claims, ×78 in product splits, ×131 in sum splits, ×4.8 in the heaviest claim, and +7 BST levels (mean lookup path 13 → ≈ 20). The "18–30 CPU-h" range is a judgement, not a statistical interval. Its lower end omits the depth term, which is certainly positive.
3. **Today's K40 rebuild is 1.33–1.50× slower than the EXP-0006 timings.** Sum of chunk modules: 1,162 CPU-s against 822 CPU-s (primary log). My single-process heavy-claim run shows the same factor: 4.6–5.1 ms per split against the model's 3.4 ms. So the factor is not only P = 2 contention. The CPU model of the EXP-0006 machine was never recorded, so the two runs cannot be compared.
4. **Optimisation 1 (skip the Selfridge search on a table hit) halves the heaviest K40 claims:** 8.77 s → 4.03 s, two repetitions each. **The lazy per-pair test is counter-productive once optimisation 1 is in:** 6.8 s, i.e. +69 % over V1. Measured on the table (one entry per m), the lazy test needs 1.05–1.09 lookups per pair, not 0.82–0.89 (that figure was for the streaming certificate). The "40–50 % from 1 + lazy" in performance-model §8 is not supported. Use V1 alone.
5. **Heaviest k = 61 claim** (m = 2^61 − 2, τ = 9216, 4,607 product splits), CONJECTURE: ≈ 26–30 kernel-s and ≈ 4.5–6.1 GB RSS as piloted, which is borderline for 6 GB. With V1: ≈ 13–18 s and ≈ 3.3–4.4 GB, which fits. About 14 k=61 claims have ≥ 2,000 splits and need their own declarations.
6. **D6 (cost of `import Lean`) resolved by measurement.** With 4 concurrent processes, `MemAvailable` drops by ≈ 145 MB per process for an Init-only import, ≈ 245 MB for `import Lean` and ≈ 310 MB for `Mathlib.NumberTheory.LucasPrimality`. Summed RSS shows 9.5 GB for 4 × `import Lean`, and the limiter's summed PSS shows 2.2 GB. Both overstate the physical cost (≈ 1.0 GB). The real cost of `import Lean` is ≈ 0.1 GB of memory and ≈ 0.8 s of start-up per process.
7. The sliced K40 module `M_0007` imports `ICLCert.KPilot.Sound`, which imports Mathlib (only for `all_of_take_drop`). Cost-balanced leaves remove that import.
8. **Full-depth measurement design (§5):** build exact *path-pruned replicas* of the planned k = 61 trees. I validated this at K40: the replica takes the same time as the full tree within noise, and the shallow sub-table used by EXP-0006 is ≈ 12 % faster. Estimated cost for the 50 heaviest claims: ≈ 15–25 CPU-min, cheap class.

## 2. Findings

| ID | Severity | Claim | Evidence | Location | Suggested fix |
|---|---|---|---|---|---|
| P1 | provenance | The 24-point fit is not reproducible. 16 of 24 rows have time `null`. The S61 sample data and its seed are not committed. | MEASURED (`fit.py`: "rows with time: 8 of 24"); SOURCE-READ | `research/EXP-0006-kernel-only-m61/tools/fit_rows.json`; `performance-model.md:107-110` | Commit the 16 band times, `bands.json` with the seed, `SHA256SUMS` of S61, and the fitting script. Otherwise label the coefficients "not reproducible". |
| P2 | resource-architecture | The model is not identifiable as stated. On K40 alone, intercept −17.7 s and claim 12.5 ms (published: +0.53 s and 6.6 ms). Claims are 2,349 in 6 of 8 modules. Pratt is fitted by M0 alone (leave-one-out without M0 gives coefficient 0). corr(claims, sums) = 0.92. Only prod ≈ 3.4–3.7 ms is stable. | MEASURED (`fit.py` output §3.1) | `performance-model.md:107-112` | Report prod-split cost with its spread. Fit on full-depth single-claim declarations (§5) where claims, sums and splits vary independently. |
| P3 | resource-architecture | "Reproduces all 24 modules within ≈ 5 %" is wrong for K40: M1 is +8.8 % and M2 is +9.5 % under the published coefficients. | MEASURED | `performance-model.md:110` | Correct the text. |
| P4 | provenance / resource | Timings drift 1.33–1.50× between sessions on the nominally same "4 vCPU / 15 GB" machine. The CPU model, governor, steal time and parallelism were not recorded in EXP-0006. | SOURCE-READ primary log (K40 modules 61/55.6/69/84/109/181/296/307 s vs 43/41/46/58/82/135/203/214 s); MEASURED heavy claim 4.6–5.1 ms/split (P=1) vs model 3.4 ms | `performance-model.md:3`, `:67` | Record §7 items. Run a fixed reference benchmark at the start of every timing session and normalise. |
| P5 | resource-architecture | Optimisation 1 (skip λ search on a hit) halves the heaviest K40 claims. The lazy per-pair test, combined with it, is 69 % slower than V1 alone. The claimed combined saving of 40–50 % rests on a lookup ratio from the wrong object (streaming certificate) and ignores that λ-first needs 2 Selfridge searches per pair. | MEASURED (`Var40.lean`, §3.3); MEASURED Python replay (§3.2) | `performance-model.md:141-144`, `README.md` §5.5 | Implement V1 only. Drop the lazy test, or make λ cheap first (§6), and re-measure. |
| P6 | resource-architecture | The heaviest k=61 claim is ≈ 26–30 kernel-s as piloted. That is ≈ 2× the recommended 10–15 s per declaration, and memory is borderline at 6 GB. About 14 claims exceed 2,000 splits, and ≈ 50 exceed 1,150. | CONJECTURE from MEASURED K40 per-split cost and SOURCE-READ histogram | `tools/k61counts.out.txt` (`"40": 14`, `"30": 23`, `"23": 52`) | Use V1 first, then one declaration per heavy claim. Design claim-internal splitting (divisor-range variant of `prodsK` plus a conjunction lemma) for claims > ≈ 2,500 splits. |
| P7 | resource-architecture | Sliced modules import Mathlib through `ICLCert.KPilot.Sound`, only for `all_of_take_drop`. Cost: ≈ +0.17 GB physical and ≈ +2 s start-up per process (vs Init), and +1.4 GB RSS on the limiter's books. | SOURCE-READ `gen_kpilot.py:121`, `Sound.lean:1-2,85-87`, `Gen/K40/M_0007.lean:2`; MEASURED D6 | generator | Make each slice its own tree leaf (`split` nodes), so chunk modules import only `Data`. Or move `all_of_take_drop` to a Mathlib-free file. |
| P8 | audit-integrity (of resource claims) | The README says "≤ 4.4 GB/process" for K40. Today's rebuild: `M_0006` max single-process RSS 5,422 MB and summed PSS 4,793 MB. M6 is not sliced (≈ 30 kernel-s declarations). | SOURCE-READ primary log; `README.md` table | `EXP-0006/README.md` §3 | Report per-module peak memory. Cap declarations by estimated cost for every module, not only from chunk 59 on. |
| P9 | resource-architecture | The memory limiter is wrong in both directions. Summed PSS charges a single process with all of its shared mappings (1 × `import Lean`: 1.69 GB PSS vs 0.24 GB `MemAvailable` drop), and overstates 4 processes 2.2×. Kernel work memory is anonymous, so it is counted correctly. | MEASURED D6 (§3.4) | `tools/runlimited.py` | Cap on Σ Anonymous (or Private_Dirty) + one copy of the shared mappings, or on the `MemAvailable` drop. Keep PSS as a secondary figure. |
| P10 | resource-architecture | The EXP-0006 micro-benchmark of the λ search (0.57 ms per call) undercounts on real data. Removing the search saves ≈ 1.4 ms per lb call on real distinct keys. A probable cause is whnf-cache hits when the same v is repeated 1000×. | MEASURED (§3.3); CONJECTURE for the cause | `EXP-0006/agent-reports/perf-specialist.md:258` | Benchmark on real claims (distinct keys), as in `Var40.lean`. |
| P11 | cosmetic | The "quadratic `.drop` chain" cost is small: re-flattening a ≈ 260-entry chunk costs ≈ 10 ms per slice, ≈ 0.1 s per chunk against ≈ 30 s of checking (< 1 %). At k=61 (1,000-entry chunks, 24-claim slices) it stays at ≈ 2–3 %. | CONJECTURE from SOURCE-READ unit cost (`performance-model.md:49`) | `gen_kpilot.py:127-134` | Cost-balanced leaves are worth doing for memory and imports (P7), not for CPU. |

## 3. Measurements and exact commands

### 3.1 Re-fit of the cost model (MEASURED, `python3 fit.py`)

```
rows with time: 8 of 24 ; rank 5 ; corr claims,sums 0.922
published model on K40: M0 +3.0% M1 +8.8% M2 +9.5% M3 +2.9% M4 0.0% M5 +0.4% M6 -1.5% M7 +1.1%
[const,claim,prod,pratt]      const=-17.73 claim=0.01252 prod=0.003536 pratt=0.01265   maxrel 3.0%
[const,claim,sum,prod,pratt]  const=-21.95 claim=0.007695 sum=0.00591 prod=0.003524 pratt=0.0135  maxrel 2.0% (3 dof)
[claim,prod,pratt]            claim=0.005805 prod=0.00344 pratt=0.009357               maxrel 5.2%
[const,prod,pratt]            const=14.15 prod=0.003384 pratt=0.006923                 maxrel 5.0%
LOO drop M0 -> pratt coefficient 0 (pratt fitted by one module); drop M7 -> const 0, claim 0.0050
k61 totals (1000 modules assumed): 17.1 / 18.3 / 19.2 / 18.2 / 17.9 CPU-h ; published 18.5 h
K40 totals: claims 16,687  sums 19,381  prods 204,068  pratt 2,627  time 822 s
extrapolation factors to k=61: claims ×100, sums ×131, prods ×78
```
Interpretation (CONJECTURE). The *model form* hardly changes the k=61 total (17–19 h), because 15.9 M × 3.4–3.5 ms ≈ 15–15.5 h is fixed by the one well-determined coefficient. All the real uncertainty sits in what the fit cannot see:
(a) machine speed (×1.33–1.50, P4);
(b) depth: +7 levels × 2 lookups × 40–100 µs ≈ +0.6–1.4 ms per split, i.e. +11–30 %;
(c) superlinear growth with declaration size (EXP-0006 round 1: 2.5 → 3.3 ms per split from 13 to 35 s declarations);
(d) per-module start-up × 1,000–2,000 modules: ≈ 1.4–3.5 s each by D6, so 0.4–2 CPU-h.

My range as piloted is **≈ 21–37 CPU-h** at today's machine speed (≈ 18–30 h with EXP-0006's speed and no depth term), and **≈ 11–20 CPU-h with V1**. Both are CONJECTURE.
The 24 points do not justify a range. They justify one coefficient (prod), with ≈ ±5 % spread over model forms on the same machine and depth.

### 3.2 Python replay of `claimChk` on the order-free tables (MEASURED, `python3 replay.py 20 30 40`, 1.6 CPU-s)

`replay.py` rebuilds the tables as `gen_kpilot.py:38-56` does (largest j per m). It enumerates exactly the pairs of `Core.lean:113-122` and `PoC/Checker.lean:110-115`. It asserts `j < LB(a)+LB(b)` for every pair, with `LB = max(λ, j_v+1)`. Its totals equal `fit_rows.json` for K40 (16,687 claims / 19,381 sums / 204,068 prods), which checks the replay.

| k | claims | sums | prods | lb calls (=2×pairs) | table hits | hits with j+1 ≥ λ (V1 skips) | lazy λ-first, larger side first: lookups/pair | 0 / 1 / 2 lookups | oracle min |
|---|---|---|---|---|---|---|---|---|---|
| 20 | 1,224 | 1,353 | 3,417 | 9,540 | 85.9 % | 100 % of hits | 1.059 | 13.5 / 67.2 / 19.4 % | 1.034 |
| 30 | 4,774 | 5,645 | 28,736 | 68,762 | 85.3 % | 100 % | 1.051 | 19.9 / 55.1 / 25.0 % | 0.987 |
| 40 | 16,687 | 19,381 | 204,068 | 446,898 | 89.9 % | 100 % | 1.086 | 15.4 / 60.6 / 24.0 % | 1.017 |

Every hit satisfies `3^(j+1) ≥ v^3`, so V1 skips the λ search on 86–90 % of all lb calls. The lazy test needs ≈ 1.07 lookups per pair *plus 2 λ searches per pair*. The Lean specialist's 0.82/0.89 counted streaming-certificate checks (381,799 at k=40, not the 223,449 table pairs).

Per-claim distributions (MEASURED, same script):

| k | prod p50/p90/p99/p99.9/max | mean | top-1 % share | sum p50/p99/max | max/mean | max share of total | top-50 claims' splits | G depth (log2) |
|---|---|---|---|---|---|---|---|---|
| 20 | 2/7/15/35/**47** | 2.79 | 8.7 % | 1/3/4 | 17 | 1.38 % | 765 | 10.3 |
| 24 | –/–/–/–/**63** | 3.87 | – | – | 16 | 0.94 % | 1,484 | – |
| 30 | 3/15/47/119/**159** | 6.02 | 12.5 % | 1/3/6 | 26 | 0.55 % | 3,734 | 12.2 |
| 40 | 3/23/159/479/**959** | 12.23 | 23.6 % | 1/3/6 | 78 | 0.47 % | 21,934 | 14.0 |
| 61 | p50 5, p99 79, max **4,607** (math auditor, SOURCE-READ) | 9.56 | 17.5 % | – | 482 | 0.029 % | ≈ 81–116 k (from histogram) | 20.7 |

Heaviest K40 claims (m, bits, j, prod, sum, τ): (366503875920, 39, 74, 959, 1, 1920), (183251937960, 38, 74, 767, 3, 1536), (274877906940, 38, 73, 767, 1, 1536), …
The tail grows much faster than the mean: max/mean goes 17 → 26 → 78 → 482. **The heaviest claim does not matter for total CPU (0.03 %). It decides the per-declaration memory.**
m = 2^61 − 2 = 2·3²·5²·7·11·13·31·41·61·151·331·1321 gives τ = 9216 and 9216/2 − 1 = 4,607 splits (MEASURED, Python). The k=61 histogram (SOURCE-READ `k61counts.out.txt`) shows plateaus at τ = 3072 (23 claims with 1,500–1,549 splits) and τ = 2304 (52 claims with 1,150–1,199 splits).

### 3.3 Kernel measurements at K40 (MEASURED)

Command, for both files:
`export PATH=$HOME/.elan/bin:$PATH; cd lean-cert; flock /tmp/claude-0/agents/heavy.lock python3 /tmp/claude-0/agents/runlimited.py 600 6000 -- lake env lean /tmp/claude-0/agents/perf-specialist/{Prune40,Var40}.lean`
Both import the K40 Data module that the primary's guarded build produced today. The claim tree `CL` holds the two heaviest K40 claims (959 + 767 splits, 4 sums, 3,456 G lookups). Times are increments of the cumulative `set_option profiler true` "type checking took" lines. The whole-file wall time matches their sum.

`Prune40.lean` checks whether depth matters and whether a pruned replica is faithful. G variants:
- (a) the real `K40.G`;
- (b) `PG`: an exact path-pruned replica built by `mkprune.py`. It has the same split, node shape and entries as the full tree, every subtree not visited by these lookups is replaced by `leaf`, it has 5,979 nodes, and the mean path is 13.05 node visits;
- (c) `SG`: an EXP-0006-style balanced sub-table of the 2,194 touched entries, depth 12, mean path 10.17.

| run | (a) full | (b) pruned replica | (c) shallow sub-table |
|---|---|---|---|
| order a1 b1 c1 a2 b2 c2 | 8.13, 7.80 s | 7.27, 7.60 s | 7.40, 6.60 s |
| mean | 7.97 s | 7.43 s | 7.00 s |

Run-to-run noise is ≈ ±0.4 s. (b) is within noise of (a). Its 0.5 s lower mean may come from the 6 delta-unfoldings of named split constants in (a); the replica does not reproduce them. (c) is ≈ 12 % faster with 2.9 fewer node visits per lookup, i.e. ≈ 40–100 µs per node visit (noisy). Full-depth K40 per split: **4.6 ms** (7.97 s / 1,730 pairs) against the model's 3.4 ms.
MEASURE line: `status=ok rc=0 wall=47.9s cpu=47.5s peak_tree_pss=2504MB max_single_proc_rss=2376MB`.

`Var40.lean` compares variants. V1 = `lbK` with `match Nat.ble (v^3) (3^baseK …) | true => baseK … | false => <pilot>`. L = λ-first lazy pair test `j<λa+λb || j<λa+LB1(b) || j<LB1(a)+LB1(b)` (larger side b = m/d first).

| order | V0 (pilot `claimChk`) | V1 | L (lazy + V1 lookups) |
|---|---|---|---|
| v0a v1a vla v1b vlb v0b | 9.24, 8.30 s | 4.16, 3.90 s | 7.20, 6.40 s |
| mean | 8.77 s | **4.03 s (−54 %)** | 6.80 s (−22 % vs V0, **+69 % vs V1**) |

MEASURE: `status=ok rc=0 wall=41.7s cpu=41.0s peak_tree_pss=2492MB max_single_proc_rss=2365MB`.
Saved per removed λ search: (8.77 − 4.03) s / (0.9 × 3,456) ≈ 1.5 ms. Memory: the process importing `K40.Data` is at 1.58 GB RSS (primary log, Data build), and the 8–9 s declarations raise it to 2.37 GB, i.e. ≈ 0.09 GB per kernel-second (consistent with 0.13).
Not shown: the effect on average (light) claims, where the fixed per-claim cost dilutes the saving. Expect a smaller saving than −54 % on whole modules (CONJECTURE: −35–50 %).

### 3.4 D6: memory of the import closure, N = 1 vs 4 concurrent (MEASURED)

Command: `flock … runlimited.py 300 6000 -- bash d6.sh`. `d6.sh` runs `memprobe.py N F` for F ∈ {I: no import (Init), L: `import Lean`, C: `import ICLCert.KPilot.Core`, M: `import Mathlib.NumberTheory.LucasPrimality`}, each followed by `#eval IO.sleep 5000`. `memprobe.py` samples `/proc/PID/smaps_rollup` of all `lake env lean` process trees and `/proc/meminfo` every 0.1 s. Page cache was warm (`Cached` rise 0). CPU for all 8 runs: 64.5 s.

| file | N | Σ RSS | Σ PSS | Σ Anonymous (= Private_Dirty) | Σ Shared_Clean | max proc RSS | **MemAvailable drop** | per process |
|---|---|---|---|---|---|---|---|---|
| Init | 1 | 1,277 | 860 | 110 | 829 | 815 | 145 | 145 |
| Init | 4 | 5,108 | 1,192 | 444 | 4,660 | 812 | 581 | 145 |
| Core | 1 / 4 | 1,279 / 5,120 | 862 / 1,200 | 110 / 446 | | 815 | 154 / 591 | 148 |
| Lean | 1 | 2,371 | 1,686 | 172 | 1,366 | 1,559 | 237 | 237 |
| Lean | 4 | **9,484** | **2,205** | 689 | 8,792 | 1,559 | **984** | 246 |
| Mathlib (Lucas) | 1 | 3,086 | 2,398 | 216 | 1,372 | 2,274 | 251 | 251 |
| Mathlib (Lucas) | 4 | 12,344 | 3,048 | 863 | 11,478 | 2,274 | 1,250 | 312 |

(MB.) `ICLCert.KPilot.Core` costs the same as plain Init. **`import Lean` costs ≈ +100 MB physical and ≈ +60 MB anonymous per process.** It does not cost 2.3 GB, which was an RSS/PSS accounting artefact. The perf specialist's R2 position is confirmed. The Lean specialist's 295 vs 1,543 MB were RSS peaks, which agrees with my max-proc RSS of 815 vs 1,559.
Start-up (wall minus 5 s sleep, N = 1): Init 1.4 s, Lean 2.2 s, Mathlib 3.5 s. With 1,000–2,000 chunk modules that is 0.2–0.45 CPU-h of avoidable start-up for `import Lean` and 0.6–1.2 CPU-h for Mathlib (CONJECTURE).
**Conclusion:** remove Mathlib from chunk modules (P7). Removing `import Lean` is low priority for memory, worth ≈ 1 % of CPU, and mainly useful for honest limiter accounting.

## 4. The heaviest k = 61 claim (CONJECTURE throughout)

Inputs:
- 4,607 product splits plus a few sum splits;
- per split 4.6–5.1 ms at K40 depth on today's machine (MEASURED §3.3);
- depth term +7 levels (mean path ≈ 13 → ≈ 20; full G depth ≈ 21) × 2 lookups × 40–100 µs = +0.6–1.4 ms;
- 0.09–0.13 GB per kernel-second (MEASURED here and EXP-0006);
- baseline RSS ≈ 1.6 GB for a module that imports `Lean` and Data, plus up to ≈ 0.55 GB of touched data-olean pages.

| variant | kernel time | RSS estimate | fits 6 GB? |
|---|---|---|---|
| as piloted (V0) | 4,607 × 5.2–6.5 ms ≈ **24–30 s** | 1.6 + ≤ 0.55 + 2.2–3.9 ≈ **4.4–6.1 GB** | borderline; no, if the module also imports Mathlib (+0.7 GB RSS) or the limiter counts PSS/RSS |
| V1 | 4,607 × 2.9–3.7 ms ≈ **13–17 s** | ≈ 3.3–4.4 GB | yes, as its own declaration |

`divisorsOf` builds a 9,216-element list via nested `flatMap`, and `List.all` runs over all 9,216 elements, half of which fail `d*d ≤ m`. The largest tested so far is τ = 1,920 (K40), i.e. 4.8× less. Deep-recursion or stack behaviour in the kernel at τ = 9,216 has **not** been tested (ENGINEERING ASSUMPTION that it is fine). It is part of the §5 measurement.

## 5. Full-depth measurement of the ≈ 50 heaviest k = 61 claims (design; not run)

**Method: exact path-pruned replicas.**
1. Reproduce in Python the exact shape that `gen_kpilot.py` and `Load.build` would produce for the full k = 61 G and P tables, with the chunk counts intended for production. That is the `split_even` chunks, the split tree with first-key pivots (`gen_kpilot.py:99-108`), and `mid = (lo+hi)/2` inside each chunk (`Load.lean:30-36`). Leaf positions are pure index arithmetic, so no tree has to be materialised.
2. For each selected claim, enumerate exactly the lookups `claimChk` makes: G lookups of x, m−x for sum splits and of d, m/d for every divisor pair, and P lookups of every factor. Do this with `replay.py`, extended to the variant under test.
3. Emit the union of root-to-endpoint paths. Every visited `node`/`split` carries its true key and entry, and every unvisited child becomes `leaf`. Build it with raw literals by a meta command (the `mkShape` in `Prune40.lean`). Optionally keep the chunk roots as named constants to reproduce the delta-unfoldings.
4. Check each heavy claim in its own declaration (`CL_i.allB (claimChk PG_i PP_i) = true`), V0 and V1, two repetitions, interleaved. Record kernel time (profiler increments), the anonymous-memory peak and RSS per declaration (one module per claim gives a clean memory figure), and the τ = 9,216 recursion behaviour.

**Why it is representative.** `find?` (`Core.lean:38-50`) only ever evaluates the nodes on the path to the key. In the replica those nodes are the same terms (same keys, same `a b`, same left/right decision), and a miss ends at a `leaf` at the same depth as in the full tree. The remaining work of `claimChk` (factor list, divisors, λ, arithmetic) depends only on the claim. Validated at K40 (§3.3): replica 7.43 s vs full tree 7.97 s, within noise; the shallow sub-table was faster.

**What it does not show:**
- the cost of mapping and loading a ≈ 550 MB data `.olean` per module, including cold page cache;
- whnf-cache effects of a larger environment;
- average or light claims, so the total k = 61 CPU still needs a stratified full-depth sample built the same way, with ≈ 10 claims per band plus the top 1 %;
- module start-up × module count;
- Assembly cost (thousands of `allB_split` steps);
- declarations that pack many claims (memory superlinearity);
- the external checkers' cost on a k = 61 export;
- variance across machines.

**Sizes (CONJECTURE from a simulation over 1.66 M uniformly placed indices):** 9,216 keys need ≈ 62 k nodes (≈ 19 MB `.olean` at 300 B/node). 3,072 keys need ≈ 25 k nodes. The union for all 50 claims (≈ 100–180 k keys) needs ≈ 0.36–0.6 M nodes, so use one replica per claim or per group of ≈ 10 claims.

**Expected cost (CONJECTURE).**
- The top 50 claims have ≈ 81–116 k splits (bounds from the histogram).
- Kernel time at 5.2–6.5 ms (V0) is 7–12 CPU-min; at 2.9–3.7 ms (V1) it is 4–7 CPU-min.
- 50–100 module start-ups (≈ 2–4 s each) add 3–6 min, and Python extraction ≈ 1–2 min.
- Total: **≈ 15–25 CPU-min for V0 + V1** with peak ≤ ≈ 6 GB, one process at a time. That is the cheap class.
- It needs `WORK/tablefree_k61.jsonl.gz`: 8.2 CPU-min to regenerate (`performance-model.md:93`), or reuse an existing copy after checking its body hash `ba70b22d…9f59`.
- It loads no full k = 61 table into Lean.

## 6. Optimisations (§8 of the performance model), each with payoff, risk and a cheap benchmark

| # | Optimisation | Payoff (evidence) | Risk | Cheap benchmark |
|---|---|---|---|---|
| 1 | Skip λ search on a hit (`Nat.ble (v^3) (3^base)`) | **−54 % on the heaviest K40 claims (MEASURED)**. 86–90 % of lb calls are hits (MEASURED replay). Whole build CONJECTURE −35–50 %. | Very low: the shortcut returns `base` only when `selfFrom` would return it anyway. It needs a small lemma, or a proof that `lbK` is unchanged extensionally (`kcert_sound` only uses the bound). | `Var40.lean`-style file on the 100 heaviest plus 100 random K40 claims (≈ 1–2 CPU-min); then rebuild K30 (≈ 2 CPU-min) |
| 2 | Lazy per-pair test | **Negative with 1 (MEASURED +69 %)**. 1.05–1.09 lookups/pair on tables (MEASURED), not 0.82–0.89. It needs 2 λ searches per pair. | Code complexity plus a new soundness case | Only worth retrying with cheap λ: λ(m/d) ∈ {λm−λd, λm−λd+1}, because 3^(λd+λe−2) < m³ ≤ 3^(λd+λe). That needs one guarded comparison instead of a 9-step search (CONJECTURE: λ cost ÷2). Benchmark as in row 1. |
| 3 | Remove `import Lean` from chunk modules | ≈ 0.1 GB physical and 0.8 s start-up per process (MEASURED D6). ≈ 1 % of CPU. | Module-system `meta import`, which is new code in the trust-relevant loader path | D6 protocol with 4 concurrent K40 chunk modules, each layout |
| 3b | Remove Mathlib from sliced modules (P7) | ≈ 0.17 GB physical and ≈ 2 s per process (MEASURED D6), plus limiter headroom | none (generator only) | Rebuild K40 `M_0007` with slices as tree leaves; compare max RSS and CPU |
| 4 | Cost-balanced leaves instead of `.drop` chains | CPU < 1–3 % (CONJECTURE, P11). The real payoff is memory (no 30 s declarations: `M_0006` reached 5.4 GB today) and P7. | Generator only; Assembly gets more `allB_split` steps (cheap: 5 s for K40 today) | Regenerate K40 with leaves capped at an estimated 8 s; record per-module peak and CPU against today's 1,162 s / 5.4 GB |
| 5 | Batching by estimated cost | Enables P = 3–4 on 15 GB (each process ≤ 3 GB) and avoids killed runs (EXP-0006 lost ≈ 6 CPU-min that way). Wall-time gain ≈ 1.5–2× (CONJECTURE). | Needs the estimator to be calibrated. Under-estimation means a kill and a re-run, not unsoundness. | Same K40 rebuild at P = 1, 2, 3, 4. This also measures contention (P4). |

Recommended order: 1, 3b/4 together, 5, then the §5 measurement. Skip 2 unless cheap λ is in.

## 7. What a K40 timing must record to be reproducible

- **Hardware/host:** `lscpu` model name (today: "Intel(R) Xeon(R) Processor @ 2.10GHz", KVM, 4 cores, 1 thread per core, 260 MiB L3; MEASURED), microcode, hypervisor, `/proc/stat` steal time before and after (today the cpufreq governor is not exposed in this guest; MEASURED), RAM, swap.
- **Load:** parallelism P of `lake build`, other processes (heavy-lock holder), load average, and a reference benchmark run at the start. Proposal: `Var40.lean` V0 on the two heaviest K40 claims (≈ 9 s). Normalise by it.
- **Cache state:** whether the page cache was warm (`Cached` rise, first-run vs repeat). Mathlib alone is 6.1 GB of oleans (MEASURED `du`).
- **Software:** Lean toolchain (4.35.0 plus binary hash), Mathlib rev and cache hash, `lake-manifest.json`, Python version, repo commit, generator arguments (including `--no-guard`), `SHA256SUMS` of the data, and whether upstream oleans were rebuilt.
- **Metric:** which time it is. Lake "Built (Xs)" is wall per job. `runlimited` CPU is rusage. Profiler "type checking" is cumulative within a file. Report CPU and wall per module, and kernel time per declaration.
- **Memory:** limiter version and metric (v1 RSS vs v2 PSS), and the Anonymous peak per process.
- **Repetitions:** at least 2 interleaved repetitions. Noise here is ±5–8 % (MEASURED §3.3), and drift between sessions is up to 1.5× (P4).

## 8. Checked, no problem found

- `k61counts.py` / `model_lib.work` match the checker's pair enumeration. My independent replay reproduces the K40 totals in `fit_rows.json` exactly, and every pair satisfies `j < LB(a)+LB(b)` at k = 20/30/40 (MEASURED).
- `INPUTS.sha256` hashes for k20/k30/k40 certificates match the files (MEASURED `sha256sum`).
- Every table hit has `j+1 ≥ λ(v)` at k = 20/30/40, so V1 never falls back on a hit (MEASURED).
- The kernel does not reuse work across declarations: interleaved repetitions cost the same, within noise (MEASURED, consistent with EXP-0006).
- The duplicate `guessK` in `startK` is not a cost issue (EXP-0006 R2 M2). Not re-measured.

## 9. Open questions

1. Is the 1.33–1.5× slowdown versus EXP-0006 a host difference or measurement-metric drift? EXP-0006 recorded no CPU model or P for the 43/41/… s figures. It cannot be resolved retroactively.
2. Hit fraction and lazy statistics at k = 61. They need the k = 61 certificate (Python, ≈ 30 s once it exists).
3. Kernel behaviour (time, stack) for τ = 9,216 in one `List.all`.
4. Per-split cost for light claims under V1, i.e. the whole-module saving.
5. Cost of `nanoda`/`leanchecker` on a k = 61 export. Not addressed here.
