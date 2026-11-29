# EXP-0007 — Architecture D hardening, reproducibility and independent K40 audit

| | |
|---|---|
| ID | EXP-0007 |
| Date | 2026-11-29 |
| Question | Is Architecture D (EXP-0006) production-ready for an eventual kernel-only `LowerBound (2^61 - 1) 127`: generator and provenance, Lean audit, performance, review? (RQ-5; R-0011) |
| Type | implementation + K40 audit rehearsal + K40/K30 benchmarks. **No k = 61 computation of any kind.** |
| Cost class | medium, under a written plan with caps ([k40-audit-plan.md](k40-audit-plan.md)); see "Budget" below |
| Base commit | `a6c6c19` (main, PR #7 merged; verified) · branch `research/exp-0007-hardening-k40` |
| Code | `lean-cert/scripts/{gen_kpilot.py, lint_kpilot.py, AxiomCheck.lean, ModClosure.lean, closure.py, scan_export.py, audit_pilot.sh}`, `lean-cert/ICLCert/KPilot/{Load,Fast,FastSound,K30F,K40F}.lean`, `lean-cert/ICLCert/Audit/PilotF.lean`, `lean-cert/ICLCert/Test/NegAxiom.lean`, `lean-cert/TRUSTED.sha256`, `.github/workflows/{ci,k40-audit}.yml`, `tests/test_kpilot_generator.py`, `tools/` here |
| Agents | primary + five independent specialists (math, Lean, generator, adversarial, performance), two rounds ([agent-reports/](agent-reports/)) — one model family; **not** external validation |

Documents: [implementation-report.md](implementation-report.md) · [k40-audit-report.md](k40-audit-report.md) ·
[generator-security.md](generator-security.md) · [performance-comparison.md](performance-comparison.md) ·
[adversarial-review.md](adversarial-review.md) · [agent-disagreement-log.md](agent-disagreement-log.md) ·
[k61-readiness-assessment.md](k61-readiness-assessment.md) · [external-review-package.md](external-review-package.md) ·
[k40-audit-plan.md](k40-audit-plan.md) · logs in [logs/](logs/).

## 1. Baseline (verified, not assumed)

`main` = `a6c6c19f336c66e0748a77ba5c1d610e64c9b79a` (PR #7 merge); clean working tree; all EXP-0006 input hashes
(`tools/INPUTS.sha256` of EXP-0006) and `SHA256SUMS` of K20/K30/K40 verified. The container had no Lean: elan + Lean 4.35.0
installed, Mathlib v4.35.0 from the binary cache. Branch protection was **not** inspected or changed (the brief reports
it requires `lean` and `python`; the CI change keeps both context names).

## 2. What was done

1. **K40 stale-data guard gap fixed.** Regenerated with the documented command and no `--no-guard`. All 68 data files
   are byte-identical, and only `Data.lean` changed. Every guard value was checked by an independent implementation.
2. **Generator hardened** (2.0.0): strict validation derived from the producer, a deterministic provenance manifest,
   and `SHA256SUMS` over everything. Legacy output is byte-identical.
3. **Generated-output linter**: an allow-list grammar plus structural assembly completeness, cost budgets and byte-exact
   regeneration. 80 tests, most of them negative.
4. **Loader hardened**: mandatory guard, a path whitelist and canonical decimals.
5. **Exact axiom whitelist, out of process** (`AxiomCheck.lean`): pinned types, pinned target definitions and
   definition fingerprints, with negative controls.
6. **CI**: K30 is now required. CI runs the enforced axiom check, its negative controls, a `leanchecker` replay of the
   CI closure, lint and regeneration. The required `lean` context is now an aggregate of `lean-core` and `lean-cert`.
   A manual `k40-audit` workflow was added.
7. **K40 audit rehearsal**: clean build, exact axioms and pins, a `leanchecker` replay of all 32 modules, the export,
   nanoda, con-leche and negative controls ([k40-audit-report.md](k40-audit-report.md)).
8. **Optimisation**: skip-on-hit (`lbF`, `kcertF_sound`) plus cost-balanced leaves and `Checked` pieces, benchmarked
   on K40 and K30 ([performance-comparison.md](performance-comparison.md)). The lazy per-pair test was **not**
   implemented, because it measured slower.
9. **Two review rounds**: about 45 findings, most fixed; the rest are documented as open.

## 3. Results with evidence status

| Conclusion | Status |
|---|---|
| `kcert_sound` (unchanged) and the new `kcertF_sound` (optimised checker, `Checked` pieces): sound for all trees, N, B | `FORMALLY VERIFIED` (kernel; exactly `[propext, Classical.choice, Quot.sound]` by the out-of-process check) — not externally reviewed |
| ‖2^40 − 1‖ ≥ 82 by kernel only, against the pinned target, re-checked by `leanchecker` (32/32 modules) and nanoda | `FORMALLY VERIFIED` (R-0011 scope unchanged, evidence extended) |
| ‖2^40 − 1‖ ≥ 82 via the optimised checker (`finalK40F : TargetK40`) | `FORMALLY VERIFIED` (kernel; exact axioms and pinned type by `AxiomCheck`); **not** replayed by leanchecker/nanoda/con-leche (R-0012) |
| ‖2^20 − 1‖ ≥ 42, ‖2^30 − 1‖ ≥ 63 (pinned) | `FORMALLY VERIFIED` (unchanged; now also in required CI with the exact whitelist) |
| The audit procedure catches the known attacks (statement swap, raised claim, stale data, planted axiom/`sorry`, wrong pins, kernel skip via replay, elaborator rewrite via pinned types) | `COMPUTATIONALLY VERIFIED` on K40/K20 negative controls; not a proof of completeness |
| Cost layout + skip-on-hit (K40F) vs the legacy K40 pipeline, same session: chunk-module CPU 703 s vs 1,105 s (−36 %), max process RSS 2.19 vs 5.36 GB (−59 %); the two effects were not separated | MEASURED (one machine, one session) |
| k = 61 build ≈ 11–20 CPU-h with skip-on-hit (≈ 21–37 as piloted); audited run ≈ 25–70 CPU-h | `CONJECTURE` (extrapolation ×78–144; not a measurement) |
| ‖2^61 − 1‖ > 126 | **unchanged**: R-0007 and R-0010 `COMPUTATIONALLY VERIFIED`. No kernel-only k = 61 proof exists. |

## 4. Decision gates

| Gate | Criterion | Verdict | Evidence / caveats |
|---|---|---|---|
| **A — Generator and provenance** | deterministic output; complete validation; complete manifests; stale-data protection; negative tests | **passed, with caveats** | byte-identical across Python 3.11–3.13, hash seeds and locales (generator specialist, MEASURED); about 45 rejecting mutations; manifest with input, generator, arguments, toolchain, Mathlib rev and every file; mandatory guard + SHA-256 + clean-build audits; 80 generator/linter tests. Caveats: `TRUSTED.sha256` and the manifests are self-certifying without branch protection (E7, the lead's decision); at k = 61 `--regen` needs the certificate in the audit environment (it is not committed) |
| **B — Lean soundness and audit** | correct proof terms; pinned targets; exact axiom whitelist; complete K40 kernel build; independent replay or a documented blocker; negative controls | **passed, with caveats** | `kcert_sound`/`kcertF_sound` kernel-checked; `finalK40 : TargetK40` with the target value checked out of process; exactly three axioms (enforced in CI); clean K40 build; `leanchecker` 32/32; **nanoda and con-leche both accept** the export; all negative controls rejected for the expected reason. Caveats: the K40 audit is spread over run 1 plus a diagnosed re-run of steps 4/5/7b; the final script passed single-pass on K20 apart from a false positive in the shadow scan (fixed, not re-run in full); forged same-name `.olean` in in-process tools not excluded (E8); Mathlib from the binary cache |
| **C — Performance** | updated K40 measurements; full-depth heavy-claim design; realistic CPU and memory estimates; no unsupported extrapolation | **partially passed** | K40 and K40F measured in one session with a reference workload; full-depth path-pruned design written (not run, needs approval); k = 61 numbers labelled `CONJECTURE` with their basis. Not yet known: the heaviest claims' memory at full depth, the coefficients for `claimChkF`, export/replay scaling |
| **D — Independent review** | package ready; AI-agent disagreements documented; human review marked pending | **passed as preparation** | [external-review-package.md](external-review-package.md); [agent-disagreement-log.md](agent-disagreement-log.md) (15 entries, 5 open); **no human or external review has occurred** |

**Recommendation: option 1 — ready for independent external review.** Not option 3 or 4: gate C is incomplete, and
gate D's substance (an actual human review) has not happened. Suggested next milestone: send the review package (the
lead's decision; nobody has been contacted), and in parallel, with the lead's go-ahead, run the full-depth heavy-claim
measurement of [k61-readiness-assessment.md §5](k61-readiness-assessment.md) (≈ 20–28 CPU-min, ≤ 6 GB). Only then write
the separate k = 61 execution plan. **Passing the K40 audit does not authorise k = 61.**

## 5. Budget (honest accounting)

Primary agent, Lean and heavy work (MEASURED with `runlimited.py`): K40 baseline before hardening ≈ 21 CPU-min;
K40 audit (run 1, the diagnosed re-run, killed attempts) ≈ 1.6 CPU-h, within the plan's 2.5 CPU-h cap; assembly-guard
experiments ≈ 2 CPU-min; K40F/K30F benchmark incl. reference runs ≈ 18 CPU-min; K20 single-pass audit ≈ 13 CPU-min.
**Total ≈ 2.5 CPU-h.** Specialist agents: ≈ 14 CPU-min of Lean in total, under the shared lock. That is above the 30-min
cheap-class guideline: a medium-class experiment, run under the written plan ([k40-audit-plan.md](k40-audit-plan.md)),
which the lead's brief requested. Peak memory stayed below the caps; the two runs that would have exceeded them were
killed by the limiter (§3 of the audit report). **No k = 61 computation of any kind was run.**

## 6. Reproduce

```
export PATH=$HOME/.elan/bin:$PATH; cd lean-cert
lake exe cache get
for n in K20 K30 K40 K30F K40F; do sha256sum -c data/kp/$n/SHA256SUMS
  python3 -I scripts/lint_kpilot.py $n --regen --statement ICLCert/KPilot/$n.lean; done
sha256sum -c TRUSTED.sha256; python3 -m pytest -q ../tests/test_kpilot_generator.py
lake build ICLCert.CI && lake env lean --run scripts/AxiomCheck.lean ICLCert.CI -- $(cat scripts/axioms-ci.txt)
scripts/audit_pilot.sh K40 ICLCert.Audit.Pilot ICLCert.Audit.finalK40 ICLCert.Audit.TargetK40 2 /tmp/audit-k40
scripts/audit_pilot.sh K20 ICLCert.CI ICLCert.Audit.ciFinalK20 ICLCert.Audit.TargetK20 1 /tmp/audit-k20   # ≈ 15 CPU-min
```

## 7. Not shown

Anything at k = 61. Human or external review. Mathlib from source. Resistance to a forged `.olean` of the same module name
in in-process tools (open risk E8). Branch protection for the pins (open risk E7, a repository-settings decision).
