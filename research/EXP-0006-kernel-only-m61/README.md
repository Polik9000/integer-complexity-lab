# EXP-0006 — Design of a kernel-only Lean proof of ‖2^61 − 1‖ ≥ 127

| | |
|---|---|
| ID | EXP-0006 |
| Date | 2026-11-28 |
| Question | Is there a feasible architecture for a proof of `IntegerComplexity.LowerBound (2 ^ 61 - 1) 127` that depends only on the Lean kernel and `propext`, `Classical.choice`, `Quot.sound` (no `native_decide`)? (RQ-5; R-0010) |
| Type | design + bounded feasibility pilots. **The full k = 61 kernel run was not started.** |
| Cost class | cheap (pilots ≈ 35 CPU-min, slightly above the 30-min guideline; see performance-model §1) |
| Base commit | `44b35bf` (main, PRs #5 and #6 merged) |
| Code | `lean-cert/ICLCert/KPilot/`, `lean-cert/ICLCert/Audit/`, `lean-cert/scripts/gen_kpilot.py`, `lean-cert/scripts/sample_k61.py`, `tools/` here |
| Agents | primary + six independent specialists, two rounds ([agent-reports/](agent-reports/)) |

Deliverables: [architecture-comparison.md](architecture-comparison.md) ·
[formal-proof-plan.md](formal-proof-plan.md) · [performance-model.md](performance-model.md) ·
[adversarial-review.md](adversarial-review.md) · [agent-disagreement-log.md](agent-disagreement-log.md) ·
[external-review-package.md](external-review-package.md).

## 1. Starting state (verified, not assumed)

- PRs #5 (EXP-0004) and #6 (EXP-0005) are **merged** (GitHub API: merged 2026-11-26); `main` = `44b35bf`.
- R-0007 (‖N‖ = 127) `COMPUTATIONALLY VERIFIED`; R-0010 (`LowerBound (2^61-1) 127` via `native_decide`)
  `COMPUTATIONALLY VERIFIED`. Neither is changed by this experiment.
- Provenance re-verified from committed files (MEASURED, this session): `run_tablefree.sh` → 3,068,111 records, both
  Python checkers ACCEPT, body SHA-256 `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59` (= EXP-0004 §7.3);
  `gen_lean_data.py text … 32` → concatenated SHA-256
  **`a562ff007fb281efcd09baf0e427cdf14b7950836eddc704d5d3b8d8b7f56ce2`**, 98,141,241 bytes, all 32 per-chunk hashes equal to
  `lean-cert/logs/gen_k61.log`. Independently re-verified by the reproducibility reviewer.
- Existing kernel checks reproduced: `lake build ICLCert.CI` (soundness + `k20_lb`, 13.6 s kernel, 4.8 GB).

## 2. Method

1. Six specialists got a neutral brief (families A, B, C named; the primary's preference not disclosed) and wrote
   independent proposals (round 1). The primary built its own pilot in parallel.
2. Round 2: each specialist attacked the others' proposals and the primary's pilot.
3. Bounded pilots under hard limits (wall cap, memory cap via a PSS-summing limiter, one heavy job at a time).

## 3. Results

**Architecture.** Families evaluated: A (checkpointed state), B (per-claim/batch theorems with a DAG), C (alternative
representations), and D — *order-free global tables with strong induction on the value* — proposed independently by
four of six agents and by the primary. D was chosen (comparison: [architecture-comparison.md](architecture-comparison.md)).

**Proved in Lean, kernel only (MEASURED; `#print axioms` = `[propext, Classical.choice, Quot.sound]`):**

| Theorem | File | Kernel cost |
|---|---|---|
| `ICLCert.K.kcert_sound` (soundness of D for all tables, all N, B) | `lean-cert/ICLCert/KPilot/Sound.lean` | proof |
| `kp20_lb : LowerBound (2 ^ 20 - 1) 42` | `KPilot/K20.lean` | 16 s; re-checked by `leanchecker`, nanoda, con-leche |
| `kp30_lb : LowerBound (2 ^ 30 - 1) 63` | `KPilot/K30.lean` | 124–127 CPU-s, ≤ 3.9 GB/process (single declaration: killed > 11.8 GB) |
| `kp40_lb : LowerBound (2 ^ 40 - 1) 82` | `KPilot/K40.lean` | ≈ 822 CPU-s, 8 modules, ≤ 4.4 GB/process |
| the three above restated against pinned targets | `lean-cert/ICLCert/Audit/{Target,Pilot}.lean` | — |

Note on k = 40: its `.olean`s were built with the loader version *before* the stale-data guard was added; the data
files are byte-identical to the generator's output (`sha256sum -c data/kp/K40/SHA256SUMS`), but a rebuild under the
current loader (≈ 14 CPU-min) was not done. k = 20 and 30 were rebuilt cleanly under the current code.

**Key measurements** ([performance-model.md](performance-model.md)): the kernel reuses nothing across declarations and its
memory grows ≈ 0.13 GB per kernel-second inside one; `Nat.log2` is not kernel-accelerated; tree recursion is 7× slower
than `List.all` over a flattened list; ≈ 300 B of `.olean` per table entry. Exact k = 61 table workload: 1,664,219 claims,
2,545,842 sum splits, 15,916,550 product splits, 161,681 Pratt records. Cost model fitted on 24 modules.

**Security findings** ([adversarial-review.md](adversarial-review.md)): `#print axioms` alone can be bypassed or forged;
a statement swap through an `OfNat` instance passes every checker except a pinned target (now implemented and tested);
Lake does not rebuild when data files read at elaboration time change (stale-data guard implemented and tested); a
skipped assembly piece is silently re-evaluated, not rejected (sound; needs a linter).

## 4. Conclusions with evidence status

| Conclusion | Status |
|---|---|
| Soundness of the order-free table checker (`kcert_sound`) | `FORMALLY VERIFIED` (kernel-checked, three standard axioms) — not yet externally reviewed |
| ‖2^20 − 1‖ ≥ 42, ‖2^30 − 1‖ ≥ 63, ‖2^40 − 1‖ ≥ 82 by kernel only | `FORMALLY VERIFIED` (pilot; k = 20 also re-checked by three independent tools; k = 30, 40 by the Lean kernel only) |
| Architecture D scales to k = 61 within ≈ 18–30 CPU-h as piloted (≈ 8–15 h optimised), ≤ ≈ 4–5 GB per process | `CONJECTURE` (extrapolation ×100 in entries from k = 40; three independent estimates; would be refuted by a full-depth k = 61 sample far above the model) |
| Checkpointed state (A) is materially worse than D | `CONJECTURE` (size argument from MEASURED live-claim counts; not built) |
| ‖2^61 − 1‖ > 126 | **unchanged**: `COMPUTATIONALLY VERIFIED` (R-0007, R-0010). Not `PROVEN`, not `FORMALLY VERIFIED`. |

**Not shown:** anything at k = 61 by kernel only; the behaviour of the external checkers on a k = 61 export; that the
cost model holds at full table depth and for the heaviest claims; that the meta loader is safe without a replay.

## 5. Decision gate (recommendation to the project lead)

1. **Architecture to implement:** D — fixed claim and prime tables (key BST, raw literals, packed numbers), lookups
   guarded below the value, soundness by strong induction (`kcert_sound`), thousands of independent `decide +kernel`
   pieces joined structurally, pinned target, replay audit.
2. **Evidence:** a complete kernel-checked soundness proof; kernel-only theorems at k = 20, 30, 40 (k = 30 is where the
   single declaration failed); independent re-check of k = 20 by three tools; exact k = 61 workload; a cost model that
   fits 24 measured modules; two rounds of independent attack that found no soundness hole in D (but found and fixed
   three audit/provenance gaps and one false claim of ours).
3. **Remaining risks.** *Mathematical:* low — Theorem C and Selfridge are kernel-checked; the residual risk is in the
   definitions (`Basic.lean`) and has not been externally reviewed. *Engineering:* the cost estimate (factor ≈ 2
   uncertainty), memory of the heaviest single claims (up to 4,607 product splits), the meta-code data path (needs a
   replay), size/time of an external-checker export, Mathlib binary-cache trust, and Lean-kernel arithmetic trust.
4. **Realistic estimate:** build **≈ 18–30 CPU-h as piloted, ≈ 8–15 CPU-h after the planned optimisations**; RAM ≤ ≈ 5 GB
   per process, 2–3 processes in parallel on 15 GB (≈ 6–12 h wall on this 4-core machine); ≈ 550 MB data `.olean`.
   **Plus one independent re-check of about the same cost.** Total ≈ 20–60 CPU-h: medium/large cost class.
5. **Smallest next step:** implement the cheap optimisations (skip the Selfridge search on hits, lazy per-pair test,
   `Nat.ble`/`cond` in inner loops), cost-balanced leaves and the generator linters; re-run **k = 40** end to end against
   the pinned target with the full audit pipeline (replay + one external checker), measuring cost. All cheap class.
   Then, with a written plan and the lead's approval, load the full k = 61 tables (no checks) and time a 1 % sample at
   full depth including the heaviest claims.
6. **Must be independently reviewed before the full k = 61 computation:** `Basic.lean` definitions and the pinned
   target; `KPilot/Sound.lean` (the soundness argument) and `Core.lean`; the loader and the audit procedure (formal
   plan §6); the cost/memory plan. The package for that is [external-review-package.md](external-review-package.md).
   **No external review has occurred yet.**

## 6. Reproduce

```
export PATH=$HOME/.elan/bin:$PATH          # Lean 4.35.0 via elan; Mathlib v4.35.0 from `lake exe cache get`
cd lean-cert
# pilot data + modules (deterministic; committed). K40 uses --no-guard to reproduce the committed pre-guard files.
python3 -I scripts/gen_kpilot.py data/certs/k20.jsonl.gz K20 4 1 8
python3 -I scripts/gen_kpilot.py data/certs/k30.jsonl.gz K30 16 2 5
python3 -I scripts/gen_kpilot.py --no-guard data/certs/k40.jsonl.gz K40 64 4 9 24 59
for n in K20 K30 K40; do sha256sum -c data/kp/$n/SHA256SUMS; done
lake build ICLCert.CI                        # soundness, k20 (old and new checker), pinned k20 target
../research/EXP-0006-kernel-only-m61/tools/buildpar.sh K30 2     # ≈ 2 CPU-min
../research/EXP-0006-kernel-only-m61/tools/buildpar.sh K40 1     # ≈ 14 CPU-min, ≤ 4.5 GB per process
lake build ICLCert.Audit.Pilot              # pinned targets k20/30/40
# independent re-checks (k20)
lake env leanchecker ICLCert.KPilot.Core ICLCert.KPilot.Sound ICLCert.KPilot.Gen.K20.Data \
  ICLCert.KPilot.Gen.K20.M_0000 ICLCert.KPilot.Gen.K20.Assembly ICLCert.KPilot.K20
lake env leanexport ICLCert.KPilot.K20 -- kp20_lb > k20.ndjson
nanoda_bin CONFIG.json    # {"export_file_path":"k20.ndjson","permitted_axioms":["propext","Classical.choice","Quot.sound"],"unpermitted_axiom_hard_error":true,"nat_extension":true,"string_extension":true,"print_success_message":true}
con-leche k20.ndjson
# k=61 timing sample (not a proof; not committed): needs WORK/tablefree_k61.jsonl.gz from
# research/EXP-0004-independent-proof-audit/tools/run_tablefree.sh WORK
python3 -I scripts/sample_k61.py WORK/tablefree_k61.jsonl.gz data/kp/S61 8 20261128
python3 ../research/EXP-0006-kernel-only-m61/tools/k61counts.py WORK/tablefree_k61.jsonl.gz
```
Input hashes: `k20.jsonl.gz` `0a1e1b80…4d50e`, `k30.jsonl.gz` `f30ecb4c…05c84`, `k40.jsonl.gz` `4d6d2c0c…72d3c` (full
values in `tools/INPUTS.sha256`). Environment: 4 vCPU, 15 GB RAM, no swap, Linux container; Lean 4.35.0, Mathlib v4.35.0
(binary cache), Python 3. The agent reports refer to scratch files (`SCRATCH/…`) that are not kept; their commands are in
the reports.

## 7. Follow-ups

See the decision gate. Recorded in `RESEARCH_QUESTIONS.md` (RQ-5) and `RESEARCH_LOG.md` (2026-11-28).

## Errata (added 2026-11-29 by EXP-0007; the text above is kept as recorded)

- The K40 reproduce command with `--no-guard` no longer applies: K40 was regenerated with the guard (data byte-identical)
  and `gen_kpilot.py` 2.0.0 has no `--no-guard` option; `tools/INPUTS.sha256` lists the *old* generator hash. Current
  commands: `research/EXP-0007-kpilot-hardening/README.md` §6.
- "≤ 4.4 GB/process" for K40 is wrong: `M_0006` reaches ≈ 5.4 GB (measured twice in EXP-0007).
- The 24-point cost fit is not reproducible from committed files (16 of 24 rows have no time; S61 data not committed),
  and "within ≈ 5 %" is +8.8–9.5 % for two K40 modules (EXP-0007 perf specialist P1–P3).
- The lazy per-pair test is slower than skip-on-hit alone on the tables (+69 %, EXP-0007 perf specialist P5).
- The EXP-0006 k = 20 external-checker runs exported the unpinned `kp20_lb`; EXP-0007 exports the pinned theorem and target.
- Superseding review package: `research/EXP-0007-kpilot-hardening/external-review-package.md`.
