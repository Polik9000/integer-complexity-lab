# EXP-0007 — Implementation report

Branch `research/exp-0007-hardening-k40`, based on main `a6c6c19` (PR #7 merged; verified with `git rev-parse`).
Everything below was implemented and tested in this session; measurements are in
[k40-audit-report.md](k40-audit-report.md) and [performance-comparison.md](performance-comparison.md).

## 1. K40 stale-data guard gap (fixed)

| Item | Result (MEASURED) |
|---|---|
| Command | `cd lean-cert && python3 -I scripts/gen_kpilot.py data/certs/k40.jsonl.gz K40 64 4 9 24 59` (no `--no-guard`; the option was then removed) |
| Input | `data/certs/k40.jsonl.gz`, SHA-256 `4d6d2c0c…72d3c` (= EXP-0006 `tools/INPUTS.sha256`) |
| Data files | all 68 `data/kp/K40/{G,P}_*.txt` **byte-identical** to the committed ones (`diff -r` empty; `sha256sum -c` passes) |
| Regenerated Lean | only `ICLCert/KPilot/Gen/K40/Data.lean` changed: 68 `kdata_tree` lines gained `BYTES FNV` (commit `26586de`); `M_0000..M_0007.lean`, `Assembly.lean` byte-identical |
| Guard values | re-computed by an independent Python FNV for all 5 + 18 + 68 guarded lines of K20/K30/K40: all equal |
| Lean artifacts recreated | `.lake/build` did not exist in this fresh container: every project `.olean` (ICLCertCore, IntegerComplexity.*, ICLCert.*) was built from scratch twice: once for the baseline (before the loader hardening) and once in the audit rehearsal from `rm -rf .lake/build` (after it). Mathlib `.olean`s come from the binary cache (`lake exe cache get`, rev `56a00585`). |
| Pinned target | `ICLCert.Audit.finalK40 : TargetK40` accepted (kernel), and `AxiomCheck` confirms its type is literally `ICLCert.Audit.TargetK40` |

FNV-1a-64 is a stale-build guard, not a security guarantee; SHA-256 (`SHA256SUMS`) stays the content-integrity mechanism.

## 2. Generator `gen_kpilot.py` 2.0.0

- Strict validation before any output, rules derived from the producer (`algorithms/certificate_emit.py`), the spec
  (§4) and `check_lower_strict.py`; see [generator-security.md §1](generator-security.md). Rejections exit 2 and
  write nothing.
- Deterministic `MANIFEST.json` + `SHA256SUMS` over data, Lean files and the manifest.
- Legacy (`count`) layout: Lean output byte-identical for K20, K30, K40.
- New `cost` layout: leaves cut greedily by estimated kernel cost (`--leaf-ms`, default 3000), modules by cost
  (`--module-ms`, default 60000), `Checked` piece statements, no slices (so no chunk module imports Mathlib), heartbeat
  cap on joins; `--checker fast` uses `claimChkF` and raises table `j` to `jcube(m)`.
- Output directories may contain only generator-produced files; stale generated files are removed.
- Round-1 findings fixed: F-5 (`j` bound), F-6 (exponent bound), F-7 (`m ≤ target`), F-8 (canonical paths), F-9 (NaN
  budgets), ADV-8 (floats/bools/unknown records), ADV-9 (`NAME` traversal: `NAME` must match `[A-Z][A-Za-z0-9]{0,15}`).

## 3. Linter `lint_kpilot.py`

Provenance, data, allow-list grammar, structural assembly completeness, `--regen`, `--statement`
([generator-security.md §4](generator-security.md)). F-15 fixed (`--regen` validates the manifest's input path).
All of K20, K30, K40, K30F, K40F pass with `--regen --statement`.

## 4. Loader `Load.lean`

Mandatory guard; path whitelist `data/kp/<NAME>/{G,P}_dddd.txt`; exact `k a b` canonical-decimal lines; sorted keys;
`kdata_list` removed. The produced term is unchanged.

## 5. New Lean code (kernel-checked, three standard axioms)

| File | Content |
|---|---|
| `ICLCert/KPilot/Fast.lean` (core only) | `structure Checked f t : Prop` (one field `t.allB f = true`); `lbF` (table value on a hit, Selfridge only on a miss); `claimChkF` |
| `ICLCert/KPilot/FastSound.lean` | `Checked.split`, `lbF_sound`, `claims_validF`, **`kcertF_sound`** (`Checked (primeChk P) P → Checked (claimChkF G P) G → finalOK G N B = true → LowerBound N B`, for all trees) |
| `ICLCert/KPilot/K30F.lean`, `K40F.lean` | benchmark statements through `kcertF_sound` (see performance-comparison) |
| `ICLCert/Test/NegAxiom.lean` | negative controls for `AxiomCheck` (planted axiom, `sorry`, empty axiom set, wrong pinned type) |
| `ICLCert/CI.lean` | adds K30, `kcertF_sound`, `ciFinalK30` |

`kcert_sound` and the original `Core.lean`/`Sound.lean` are unchanged.

## 6. Axiom whitelist `scripts/AxiomCheck.lean`

`lake env lean --run scripts/AxiomCheck.lean MOD… -- CONST… [C:=T] [T=N/B]`. Out of process: `importModules` (no
imported `initialize`/elaborators run), own worklist over types and values (does not use the per-module axiom caches
that `#print axioms`/`collectAxioms` trust in 4.35, Lean specialist F4/F5). Exact set equality with
`{propext, Classical.choice, Quot.sound}`; rejects unsafe dependencies; `C:=T` requires `type(C) == const T`;
`T=N/B` requires `T := LowerBound N B` literally, declared in `ICLCert.Audit.Target`, which must import exactly
`Init` + `IntegerComplexity.Basic`, with `LowerBound` from `IntegerComplexity.Basic`.
Negative controls (all rejected, MEASURED): planted axiom, `sorry`, empty axiom set, `sorry` with the right pinned
type, wrong pinned type (`too_few`, and the unpinned `kp20_lb`/`kp40_lb` whose type is the elaborated expression),
wrong bound in the target definition (`TargetK20=1048575/43`, `TargetK40=…/83`).

Later additions (round 2): `C#H` definition fingerprints of `LowerBound`, `Expr`, `Expr.eval`, `Expr.ones`,
`UpperBound` (pinned in `scripts/axioms-ci.txt`); `scripts/ModClosure.lean` (project closure from `.olean` headers);
`scripts/scan_export.py` (independent export scan); a nanoda negative control in the audit script.

## 7. CI

`.github/workflows/ci.yml`:
- `python`: unchanged steps + `TRUSTED.sha256`, `SHA256SUMS` and `lint --regen --statement` for K20/K30/K40, `git diff --exit-code`;
- `lean-core`: the former `lean` job (renamed);
- `lean-cert`: definitions copy check; `lake build ICLCert.CI` (now K20 **and K30**, `kcertF_sound`); exact axiom
  whitelist from `scripts/axioms-ci.txt` (incl. pinned types and the four target definitions); negative controls
  (each must fail); `leanchecker` on every project module of the CI closure (`scripts/closure.py`);
- `lean` (**required context, unchanged name**): an aggregate gate `needs: [lean-core, lean-cert]`, `if: always()`,
  fails unless both succeeded. A failing kernel-only certificate check can no longer hide behind a passing required check.
  **Branch-protection settings were not changed.**
- `.github/workflows/k40-audit.yml`: manual `workflow_dispatch` only; runs `scripts/audit_pilot.sh K40 …`, uploads logs.

CI has not run on GitHub at the time of writing; see the PR checks.

## 8. Audit tooling

`scripts/audit_pilot.sh NAME AUDITMOD P LOGDIR` (steps 0–8), `scripts/closure.py`, `TRUSTED.sha256` +
`scripts/trusted-files.txt`, `research/EXP-0007-kpilot-hardening/tools/{runlimited.py, build_measured.sh}`,
negative-control and assembly-guard files in `tools/neg/`.

## 9. Not implemented (deliberately)

- Lazy per-pair test: MEASURED counter-productive once skip-on-hit is in (perf specialist P5: +69 %).
- Removing `import Lean` from chunk modules via the module system: MEASURED payoff ≈ 0.1 GB / 0.8 s per process
  (perf specialist D6), not worth new trust-relevant loader code now.
- Claim-internal splitting for the ≈ 14 k = 61 claims with ≥ 2,000 product splits: design needed (k61-readiness).
- Streaming generator input (memory ≈ 2–3 GB at k = 61, CONJECTURE).
