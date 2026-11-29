# EXP-0007 — K40 audit rehearsal report

**Target.** `ICLCert.Audit.finalK40 : ICLCert.Audit.TargetK40`, where `TargetK40 := IntegerComplexity.LowerBound
1099511627775 82` (‖2^40 − 1‖ ≥ 82), proved via `kp40_lb` and `ICLCert.K.kcert_sound` (original checker, legacy layout,
K40 data regenerated with the stale-data guard). The aim was to show that the audit procedure proposed for k = 61 works
end to end on a real example. Plan and caps were written before the run: [k40-audit-plan.md](k40-audit-plan.md).
Logs: [logs/audit-k40/](logs/audit-k40/) (summary, environment, per-step logs; the 37 MB export is not committed and can
be regenerated with step 6).

## 0. Environment (MEASURED)

| Item | Value |
|---|---|
| Commit audited | `43d5c6f` (tracked files clean), then the re-run of steps 4/5/7b on the same build (§ "Run history") |
| Machine | Intel Xeon @ 2.10 GHz (model string only), 4 vCPU, 15.7 GiB RAM, no swap, Linux 6.18 container, Ubuntu 24.04 |
| Lean | 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`; Lake 5.0.0-src+eb6cafb |
| Mathlib | v4.35.0, rev `56a005855ea17e0b0958f73ec801ae140b0a1679`, `.olean`s from the binary cache (`lake exe cache get`) |
| Toolchain binaries (SHA-256) | `lean` `bf8d54e4…`, `leanchecker` `12c38901…`, `leanexport` `f6a6483d…`, `nanoda_bin` `cbf13950…`, `con-leche` `23a32522…` (full values: `logs/audit-k40/toolchain_sha256.txt`) |
| Python | 3.13.18 |
| Limiter | `tools/runlimited.py` (wall cap; memory cap on *summed PSS*, which overstates shared pages — perf P9) |

## 1. Results by step

| # | Step | Command (from `lean-cert/`) | Result | Wall / CPU / peak |
|---|---|---|---|---|
| 1 | provenance | `sha256sum -c data/kp/K40/SHA256SUMS`; `sha256sum -c TRUSTED.sha256`; `cmp` of the four `IntegerComplexity` copies with `lean/`; `lint_kpilot.py K40 --regen --statement ICLCert/KPilot/K40.lean`; lakefile option scan | **all PASS** | seconds |
| 2 | clean state | `rm -rf .lake/build` (Mathlib cache kept) | done | — |
| 3a | core build | `lake build ICLCert.KPilot.Sound ICLCert.KPilot.FastSound ICLCert.Audit.Target` | PASS | 9.8 s / 14.7 s |
| 3b | K40 build, P = 2 | `tools/build_measured.sh K40 2` | **PASS** | chunk modules 56.8 + 60.6 + 66.4 + 78.2 + 111.0 + 188.6 + 279.0 + 264.4 = **1,105 CPU-s**; Data 5.5 s; Assembly 4.8 s; `K40` 4.1 s; max single-process RSS **5.36 GB** (`M_0006`) |
| 3c | pinned audit module | `lake build ICLCert.Audit.Pilot` (also builds K30) | PASS | 84 s / 207 s / 5.4 GB PSS |
| 4 | exact axioms, pinned type, pinned target | `lake env lean --run scripts/AxiomCheck.lean ICLCert.Audit.Pilot ICLCert.KPilot.FastSound -- …` | **11/11 OK** (re-run; see history) | 369 s wall (cold cache) / 13.8 s CPU / 4.4 GB |
| 5 | kernel replay | `lake env leanchecker M` for each of the **32** project modules of the closure of `ICLCert.Audit.Pilot` | **32/32 rc 0** | **1,445 s / 1,415 CPU-s**; max 5.2 GB (`M_0006`, 280 s) |
| 6 | export | `lake env leanexport ICLCert.Audit.Pilot -- ICLCert.Audit.finalK40 ICLCert.Audit.TargetK40` | PASS | 16 s / 11 s; **37,307,549 bytes**, 702,108 lines, SHA-256 `0149edb670fff2062ca4c5ff8066c92993a3ff80c43f3e3904b350e12b6370fa` |
| 6b | independent export scan | `scripts/scan_export.py export.ndjson --expect-axioms … --target-def ICLCert.Audit.TargetK40 1099511627775 82` | **OK**: axioms exactly `{Classical.choice, Quot.sound, propext}`; no unsafe declaration; `TargetK40 := LowerBound 1099511627775 82` read from the export | < 10 s |
| 7a | nanoda | `lake env nanoda_bin nanoda.json` (whitelist, `unpermitted_axiom_hard_error: true`) | **rc 0**: "Checked 8490 declarations with no typechecker errors, 1 pretty printer errors: [Unable to print axioms]" | **902 s / 895 CPU-s / 3.3 GB PSS** |
| 7b | con-leche | first `con-leche export.ndjson` (default jobs), then `con-leche --jobs=1 export.ndjson` | default jobs: **killed by the 9 GB cap after 200 s** (run 1). `--jobs=1`: **rc 0, "con-leche: accepted 7770 declarations (--verified)"** | `--jobs=1`: 1,841 s / **1,825 CPU-s** / 5.9 GB PSS, 5.1 GB max RSS |
| 8 | negative controls | see §2 | **all rejected for the expected reason** | seconds each |

**Axiom sets (exact, MEASURED by `AxiomCheck`):** `ICLCert.K.kcert_sound`, `ICLCert.K.kcertF_sound`, `kp20_lb`,
`kp30_lb`, `kp40_lb`, `ICLCert.Audit.finalK20`, `finalK30`, `finalK40`: each `[Classical.choice, Quot.sound, propext]`.
Pinned types: `finalK20 : TargetK20`, `finalK30 : TargetK30`, `finalK40 : TargetK40` (literally the constant). Pinned
target definitions: `TargetK20 := LowerBound 1048575 42`, `TargetK30 := LowerBound 1073741823 63`,
`TargetK40 := LowerBound 1099511627775 82`, declared in `ICLCert.Audit.Target`, which imports exactly `Init` and
`IntegerComplexity.Basic`. In the CI environment additionally `TargetM61 := LowerBound 2305843009213693951 127` and the
fingerprints of `LowerBound`, `Expr`, `Expr.eval`, `Expr.ones`, `UpperBound`.

**nanoda's printer error.** nanoda's axiom report was not printed, so its run alone does not show *which* axioms it
saw. Two independent facts cover it: the Python scan lists exactly the three axioms in the export, and the Lean specialist's
round-2 scan found the same. Whether nanoda actually aborts on an unpermitted axiom was tested by the nanoda negative control in the single-pass
K20 run (§3 item 4): it rejects an export that uses the planted axiom.

## 2. Negative controls (MEASURED, K40 environment)

| Control | Expected | Observed message |
|---|---|---|
| Statement swap: `instance (priority := high) : OfNat Nat 82 := ⟨1⟩`, `fake : LowerBound (2 ^ 40 - 1) 82 := lowerBound_one _`, `pinned : TargetK40 := fake` | rejected | `error: Type mismatch` |
| Root claim raised by one: `1099511627775 82 …` (‖2^40 − 1‖ > 82) as a one-entry tree, checked with `claimChk K40.G K40.P` | rejected | `Tactic decide proved that the proposition … is false` |
| Positive control: the genuine root entry `1099511627775 81 …` | accepted | (no error) |
| Stale data: copy of `G_0000.txt` with one byte changed, `kdata_tree` with the original size + FNV | refused | `stale or modified data file data/kp/NEGK40/G_0002.txt: 16247 bytes, fnv 17872658562936623521; expected 16247 bytes, fnv 13852919758255827186` |
| `AxiomCheck` on `NegAxiom.bad_lb` (planted axiom) | FAIL | `axioms #[ICLCert.Test.NegAxiom.planted]` |
| … `sorry_lb` | FAIL | `axioms #[sorryAx]` |
| … `too_few` (no axioms at all) | FAIL | `axioms #[]` |
| … `pinned_wrong` (`sorry` behind the right pinned type) | FAIL | `axioms #[sorryAx]` |
| … `too_few:=TargetK40` (wrong pinned type) | FAIL | `type is True, expected the pinned constant ICLCert.Audit.TargetK40` |
| … `kp40_lb:=TargetK40` (unpinned statement) | FAIL | type is the elaborated `LowerBound (HSub.hSub … (HPow.hPow … 2 40) 1) 82`, not the constant |
| … `TargetK40=1099511627775/83` (wrong bound) | FAIL | value is `LowerBound … 82`, expected `… 83` |
| Restore | — | disposable directory `data/kp/NEGK40` removed; `sha256sum -c data/kp/K40/SHA256SUMS` passes again |

## 3. Run history (honest account)

1. **Audit run 1** (`scripts/audit_pilot.sh` at commit `43d5c6f`, clean `.lake/build`): steps 1–3, 6, 7a and 8 passed.
   Three steps failed:
   - **Step 4 (AxiomCheck)**: a bug in the script. It asked for `kcertF_sound`, which is not in `ICLCert.Audit.Pilot`'s
     imports. All K40 checks it did run passed.
   - **Step 5 (`leanchecker`)**: all 32 modules in one process was **killed by the 9.5 GB cap after 96 s**
     (RSS 9.4 GB). Diagnosis: the replay loads the imports of all modules in one process.
   - **Step 7b (con-leche, default jobs)**: **killed by the 9 GB cap after 200 s** (RSS 8.3 GB).
2. **Re-run of steps 4, 5, 7b** against the same build, after diagnosis: AxiomCheck with `FastSound` added (11/11 OK);
   `leanchecker` one process per module (32/32 rc 0); con-leche with `--jobs=1` (accepted, 1,825 CPU-s). `audit_pilot.sh` was
   then corrected (and further hardened after round 2).
3. No step was retried more than once.
4. **Single pass of the final script** (`audit_pilot.sh K20 ICLCert.CI ICLCert.Audit.ciFinalK20 ICLCert.Audit.TargetK20 1`,
   commit `860b68f`, clean build; logs `logs/audit-k20-singlepass/`). A second full K40 pass did not fit the budget, so
   the final script was validated end to end on K20, where every step is cheap. Everything passed: provenance,
   build, AxiomCheck (exact axioms, pinned type, pinned target, five definition fingerprints), the closure from olean
   headers equal to the one from sources (25 modules), `leanchecker` 25/25, the export (30 MB) and its scan, nanoda
   (8,059 declarations), the **nanoda negative control** (an export using the planted axiom is rejected), con-leche
   (7,339 declarations, `--verified`), all negative controls for the expected reason, and the oleans unchanged.
   **One check failed: the shadow-olean scan**, a false positive in the scan itself (`*/lib/lean/Lean*` matched the
   legitimate Mathlib dependency `LeanSearchClient`). The pattern was corrected to exact module roots. The corrected
   check, run on its own, finds nothing in `.lake/packages` and does find a planted `IntegerComplexity.olean` in a test
   directory. The full script has **not** been re-run after this fix.

## 4. Resource accounting

CPU for the K40 audit (build + replays + checks, both runs): ≈ 1,105 + 207 + 15 (builds) + 1,415 (`leanchecker`) + 895
(nanoda) + 1,825 (con-leche) + ≈ 200 (killed attempts) + ≈ 60 (axioms, export, scans, controls, killed attempts) ≈ 5,700 CPU-s ≈ **1.6 CPU-h**. Budget was
2.5 CPU-h. Peak memory stayed below the caps; the runs that would have exceeded them were killed by the limiter.

## 5. What this does and does not show

**Shows (MEASURED):**
- The audit procedure intended for k = 61 runs end to end on a real 16,687-claim / 2,627-prime certificate, from
  regenerated, hash-verified data to a pinned-target theorem.
- The theorem uses exactly the three standard axioms, its statement is the pinned target, and the target's value is
  exactly `LowerBound 1099511627775 82`.
- Every project module is accepted by a kernel replay (`leanchecker`), and the export is accepted by **two independent kernels** (nanoda; con-leche in its `--verified` mode).
- The negative controls fail where they should, for the expected reason.

**Does not show:**
- Anything at k = 61.
- That nanoda would reject an unpermitted axiom in *this* export (its negative control ran on a separate export).
- Protection against a forged `.olean` with the same module name inside an in-process tool (risk E8).
- Mathlib from source (binary cache trusted).
- Human review.

**Evidence status:** `‖2^40 − 1‖ ≥ 82` by kernel only, re-checked by `leanchecker` and nanoda: `FORMALLY VERIFIED`
(R-0011, unchanged in scope; its evidence is extended).
