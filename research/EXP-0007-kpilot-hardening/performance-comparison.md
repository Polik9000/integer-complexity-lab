# EXP-0007 — Performance: K40 baseline vs optimised layout and checker

All numbers MEASURED in this session on one machine (Intel Xeon @ 2.10 GHz, 4 vCPU, 15.7 GiB, Lean 4.35.0, Mathlib
v4.35.0 binary cache) with `tools/runlimited.py` (CPU = user+sys of the process tree; memory = largest single-process RSS;
summed PSS overstates shared pages, perf P9). Logs: [logs/baseline/](logs/baseline/), [logs/audit-k40/](logs/audit-k40/),
[logs/bench-k40f/](logs/bench-k40f/). **Session variance:** the same K40 modules took 1.33–1.50× longer than in EXP-0006
(perf P4), so only same-session numbers are compared here.

## 1. Variants

| Variant | Layout | Checker | Pieces | Soundness theorem |
|---|---|---|---|---|
| **K40** (baseline) | legacy: 64 G + 4 P leaves by count, 8 modules, leaves 59–63 sliced in 24-claim slices | `claimChk` (`lbK`: Selfridge search on every lookup) | `allB … = true` | `kcert_sound` |
| **K40F** | cost: 309 G + 9 P leaves by estimated cost (≤ 3,000 ms each), 16 modules by cost (≤ 60,000 ms), no slices, no Mathlib in chunk modules, `maxHeartbeats 400` on joins | `claimChkF` (`lbF`: table value on a hit, Selfridge only on a miss; generator raises `j` to `jcube(m)`, which changed 0 entries here) | `Checked f t` | `kcertF_sound` |

Why `lbF` is sound: every value it returns is a valid lower bound. A hit is a table claim, which is itself checked by
the strong induction; a miss uses Selfridge. Soundness therefore does not depend on the table (`lbF_sound`,
kernel-checked). Mathematical review: the math auditor (round 2) re-derived it and measured that on the real tables
`lbF = lbK` for every `v` (m ≤ 3000), so no completeness is lost. Proofs changed: only `lbF_sound` and `claims_validF`
are new (copies of `lbK_sound`/`claims_valid` with `lbF`); `kcert_sound` is unchanged.

## 2. Results (same session; P = 2; reference workload before and after)

| Item | K40 baseline (audit build) | K40F | Change |
|---|---|---|---|
| Sum of chunk-module CPU | **1,105 s** (56.8, 60.6, 66.4, 78.2, 111.0, 188.6, 279.0, 264.4) | **703 s** (16 modules: 42–55 s each, last 13 s) | **−36 %** |
| Largest module CPU | 279 s (`M_0006`) | 54.8 s | −80 % |
| Max single-process RSS | **5.36 GB** (`M_0006`) | **2.19 GB** | −59 % |
| Data module | 5.5 s | 4.9 s | ≈ |
| Assembly | 4.8 s (66 joins; the 5 slice chains are in the chunk modules) | 7.5 s (316 joins, all under `maxHeartbeats 400`) | +2.7 s |
| Statement module | 4.1 s | 4.6 s | ≈ |
| Pinned-target restatement + exact axioms | `finalK40 : TargetK40`, 3 axioms | `finalK40F : TargetK40`, 3 axioms | both pass |
| Reference workload (`lake env lean Gen/K40/M_0004.lean`) | 111.0 s (audit build) | 114.2 s before / 116.3 s after the K40F build | +1.8 % drift within the K40F session |

Earlier in the day the same K40 build took 1,162 CPU-s, with agents active. The EXP-0006 record is 822 s on an unrecorded
CPU. Neither is used for the comparison.

K30F (cost layout + `lbF`): chunk modules 44.7 + 47.0 + 29.4 = 121 CPU-s; Assembly 4.7 s. K30 with the original checker
was not timed separately in this session, so no K30 speed-up is claimed.

## 3. Interpretation

- **The 36 % CPU saving is the combined effect** of skip-on-hit and the cost layout. The two were not separated: a
  cost-layout + old-checker arm was not built, to stay within the budget. Evidence about the split: the perf specialist
  measured skip-on-hit alone halving the heaviest K40 claims (8.77 s → 4.03 s, MEASURED in round 1). The perf
  specialist estimates the slicing overhead removed by the layout at < 1–3 % CPU (P11, CONJECTURE). So most of the CPU
  saving is plausibly the checker (CONJECTURE).
- **The 59 % memory saving is mainly the layout**: no ≈ 30-kernel-second declarations, and no Mathlib import in chunk
  modules. Kernel memory grows with kernel time inside a declaration (EXP-0006), so this matters most for k = 61, where
  the per-process cap decides the parallelism (3 GB processes would allow P = 4 on 15 GB; CONJECTURE).
- **Module count doubled** (8 → 16). Start-up costs ≈ 2–4 s per module; at k = 61 the module budget should rise
  (perf r2: ≈ 300 s per module) to keep start-up below a few % (CONJECTURE).
- **Join cap:** all 316 K40F joins passed under 400 heartbeats. Size-independence at k = 61 is a CONJECTURE (open, E10).

## 4. Optimisations: decisions

| # | Optimisation (EXP-0006 performance-model §8) | Soundness argument | Measured | Decision |
|---|---|---|---|---|
| 1 | Skip the Selfridge search on a table hit (`lbF`) | values are lower bounds either way (`lbF_sound`) | part of −36 % CPU; heaviest claims −54 % (perf r1) | **adopted** for the cost layout; the legacy K40 stays as audited |
| 2 | Lazy per-pair test | would need a new `prodsK` case | +69 % over #1 (perf r1, MEASURED) | **rejected** |
| 3 | Remove `import Lean` from consumer modules | — | ≈ 0.1 GB, 0.8 s per process (perf D6, MEASURED) | **not done** (new trust-relevant loader code for ≈ 1 %) |
| 4 | Cost-balanced leaves instead of quadratic slicing | generator only; pieces are still checked (`Checked.split`) | part of −59 % memory; slicing CPU < 1–3 % (CONJECTURE) | **adopted** (cost layout) |
| 5 | Batch declarations by estimated cost | generator only | modules 42–55 s each (target 60 s by the old coefficients; they over-estimate `claimChkF`) | **adopted**; recalibrate the coefficients for `claimChkF` before k = 61 |

The original implementation (legacy layout, `claimChk`, `kcert_sound`) is kept, and it is the audited K40 pipeline.
K40F is committed as the candidate layout for k = 61.
