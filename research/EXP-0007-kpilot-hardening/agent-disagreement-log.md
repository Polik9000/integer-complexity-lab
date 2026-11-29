# EXP-0007 — Agent disagreement log

## Process

- Five specialists (mathematical auditor, Lean specialist, generator specialist, adversarial auditor, performance and
  reproducibility specialist) got the same neutral brief ([agent-reports/COMMON_BRIEF.md](agent-reports/COMMON_BRIEF.md))
  plus a role-specific assignment. The brief said that the EXP-0006 conclusions must not be taken as true, and it did not
  reveal the primary agent's plans. Round 1 ran in parallel while the primary implemented the generator and linter.
- Round 2 ([agent-reports/ROUND2_BRIEF.md](agent-reports/ROUND2_BRIEF.md)): every agent read the other four reports and
  the primary's new code, and was asked to attack both. An API rate limit interrupted round 2 once; all five agents
  resumed and finished. In round 2 the heavy-job lock was mostly held by the primary's K40 audit, so most round-2 evidence
  is source reading and Python runs; this is stated in each report.
- **All agents are instances of the same model family as the primary agent.** Their agreement is correlated, and it is
  **not** independent external validation. The evidence is the kernel-checked proofs, the measurements and the negative
  controls. No human has reviewed any of this.
- The primary re-checked every finding it acted on (code read or reproduced) before accepting it; see the "primary check" column.

## 1. Findings accepted and fixed (primary check in brackets)

| ID (report) | Finding | Fix | Primary check |
|---|---|---|---|
| F-1..F-4, F-20 (generator) | v1 generator validated nothing (truncation, unknown types, floats → ints, bools, last-wins duplicates) | v2 strict validation | reproduced on v1 logic in tests |
| F-5, F-6, F-7, F-9 (generator) | v2 gaps: no `j` bound, `q**e` DoS, `m > target`, NaN budgets | fixed; tests | tests added and pass |
| F-8, F-15 (generator) | non-canonical paths; `lint --regen` could write outside its temp dir via `manifest.input.path` | canonical `data/certs/…` only; lint validates before regenerating | test `test_lint_regen_refuses_manifest_path_escape` |
| F-19 (generator) | loader accepted `1_0`, `007` | canonical-decimal parser in `Load.lean` | source read |
| ADV-6, ADV-9 (adversarial) | `kdata_tree` read any path, guard optional; `NAME` traversal injected `axiom evil` | mandatory guard + path whitelist; `NAME` regex | adversarial round 2 re-ran ADV-9: rejected |
| ADV-1 (adversarial, MEASURED) | an elaborator hook in a generated module rewrites `kp20_lb`/`finalK20` into theorems of `True`; build, `#print axioms` and `leanchecker` all pass | grammar linter forbids it in `Gen/**`; out-of-process `AxiomCheck` with pinned types (`final…:=Target…`) | negative control `kp40_lb:=TargetK40` rejected; adversarial round 2: blocked for pinned theorems |
| ADV-2 (adversarial, MEASURED) | `-Ddebug.skipKernelTC=true` proves a false bound; only `leanchecker` catches it, which CI did not run | `leanchecker` on the whole closure in CI and in the audit | K40 replay: 32/32 modules |
| ADV-3 (adversarial) | CI only printed axioms; `lean-cert` not required | exact whitelist check + aggregate required `lean` gate | CI file read |
| F4/F5 (Lean) | in 4.35 `#print axioms`/`collectAxioms` trust per-module axiom caches | `AxiomCheck` walks values itself | negative controls `planted`, `sorryAx` found through theorem bodies |
| F4 (Lean) | `AxiomCheck` did not check the `Target` value, module or imports | `T=N/B` check | `TargetK20=…/43` rejected |
| F7 (Lean) | `leanchecker` with a library name skips `ICLCertCore`, `IntegerComplexity.*` | explicit module list from the closure | lists agree (sources vs olean headers) |
| F8/F9 (Lean) | EXP-0006 exported the unpinned `kp20_lb` | export `finalK40` + `TargetK40` | export scan reads `TargetK40 := LowerBound 1099511627775 82` from the export |
| F1/F2 (Lean), ADV-7 (adversarial), primary's own experiment | a wrong assembly piece is re-evaluated (old form: 13 s recDepth error, 26 s heartbeat error, or > 7 GB with limits off); the kernel honours `maxHeartbeats` | `Checked` pieces + `maxHeartbeats 400` on joins (cost layout); linter | `Checked` form: immediate type mismatch (MEASURED) |
| R2-A1, R2-A2 (generator r2) | audit read N/B from the audited dataset's own manifest; script broke on `K40F` and counted any failure as "rejected" | N/B from the pinned `axioms-ci.txt`; names from the statement file; negative controls must match the expected message | reproduced by reading the script |
| R2-G1 (generator r2) | `claim_cost` loop ≈ 2^(0.585 b) steps on a false huge-j claim | sum-split cap, tighter `j ≤ 3·bitlen(m) − 3` | test `test_claim_cost_caps_sum_splits` |
| R2-L1 (generator r2) | lint without `--regen` accepted all K40F pieces moved into one module | linter checks cost budgets | test `test_linter_rejects_all_pieces_in_one_module` |
| R2-3 (Lean r2), bypass A (adversarial r2) | `closure.py` skipped `import X -- comment` | `ModClosure.lean` reads olean headers; `closure.py` now fails on unparsed import lines; both must agree | regex re-read; lists agree |
| R2-1 (Lean r2) | a shadowed `Basic.olean` could weaken `LowerBound` unnoticed by every check | structural fingerprints of `LowerBound`, `Expr`, `eval`, `ones`, `UpperBound`; shadow-olean scan in the audit | `LowerBound#1` control rejected |
| Lean r2 | nanoda's "Unable to print axioms" leaves its axiom report empty | independent Python export scan; nanoda negative control | scan run on the K40 export |
| P5 (perf, MEASURED) | lazy per-pair test is +69 % over skip-on-hit; "40–50 % from both" unsupported | only skip-on-hit (`lbF`) implemented | measurement not repeated by the primary (accepted on the agent's commands and data) |
| P8 (perf) | "≤ 4.4 GB per process" for K40 is wrong (`M_0006` 5.4 GB) | corrected in EXP-0007 docs | reproduced (both K40 builds today: 5.42 GB and 5.36 GB) |
| math r2 | justification of the `j` bound should be the elementary `‖m‖ ≤ 3·bitlen(m) − 2` | comment and rule changed | source read |

## 2. Disagreements

| # | Topic | Positions | Resolution | Status |
|---|---|---|---|---|
| E1 | Lazy per-pair test (EXP-0006 D1) | EXP-0006 Lean specialist: 0.82–0.89 lookups/pair, worth implementing. EXP-0007 perf specialist (MEASURED on the tables, not the streaming certificate): 1.05–1.09 lookups/pair and +69 % time over skip-on-hit. | Measurement wins; not implemented. | resolved |
| E2 | Is `lbF` complete only because of the jcube raise? | Lean specialist: yes. Math auditor r2 (MEASURED m ≤ 3000): on the real tables `lbF = lbK` already; the raise matters only for certificates with weak entries. | Both stated together in generator-security §1. | resolved |
| E3 | Severity of ADV-8 (generator accepted floats/bools) | adversarial: completeness only. Generator specialist: audit-integrity (the proof would not be about the certificate claimed). | Fixed in code either way; the primary agrees with "audit-integrity". | severity disputed, no action needed |
| E4 | `import Lean` memory per process (EXP-0006 D6) | EXP-0006 primary: ≈ 2.3 GB. EXP-0006 Lean specialist: 295 vs 1,543 MB. EXP-0007 perf specialist (MEASURED, `MemAvailable` drop, 4 concurrent): ≈ 245 MB vs 145 MB for `Init` only; summed RSS and summed PSS both misstate it. Lean specialist r2 accepts. | Measurement accepted; module-system rework not worth it now. | resolved (and `runlimited.py`'s PSS figure is known to overstate shared pages, P9) |
| E5 | Lean specialist's round-1 "4 GB in 19 s" for a substituted piece | perf P9: inflated by shared mappings; Lean specialist r2: real growth ≈ 1.3 GB in 19 s and rising | agreed | resolved |
| E6 | Is per-module `leanchecker` equivalent to one process? | Lean specialist r2: yes (same `replayFromImports` per module), if the list is complete and the oleans do not change between runs | the audit now hashes oleans before/after and cross-checks the list | resolved |
| E7 | `TRUSTED.sha256` as integrity | generator and adversarial r2: self-certifying — a PR can change a file and its hash together | agreed: it gives visibility, not integrity; branch protection / CODEOWNERS is a repository-settings decision for the lead | **open** (needs the lead) |
| E8 | Shadow `.olean` / hijacked `AxiomCheck` under `lake env` (ADV-4, adversarial r2 bypass B) | adversarial and Lean r2: partly open | audit scans `.lake/packages` for project/`Lean`/`Init`/`Std`/`Lake` oleans and fingerprints `Basic`; a fully separate checker process that reads only the export (nanoda) is immune | **partly open** |
| E9 | Non-headline theorems have no type pin (`k20_lb`, `kp20_lb`, `kp30_lb`) | adversarial r2 | only `final…:=Target…` theorems count as headline evidence; the others are recorded with axioms only | open by design (documented) |
| E10 | Is 400 heartbeats safe for every honest k = 61 join? | Lean r2: heartbeats count allocations, so size-independent (CONJECTURE); per-declaration vs cumulative counting not shown. Perf r2: unmeasured for ≈ 22 k joins. | K40F Assembly (≈ 320 joins) builds under the cap (see performance-comparison) | **open** at k = 61 scale |
| E11 | Decide-twice-on-failure | Lean F10: a failed `decide +kernel` re-runs in the slower elaborator. Perf r2: a kernel heartbeat timeout counts as a failure, so tight per-piece caps would trigger it. | no per-piece caps used | open (cost of failures at k = 61 unmeasured) |
| E12 | Cost layout budgets | perf r2: 60 s modules → ≈ 1,100 modules at k = 61, 0.7–1.5 CPU-h start-up; propose ≈ 300 s; the cost coefficients are the old checker's | defaults kept for K40; to be chosen in the k = 61 plan from the full-depth measurement | open |
| E13 | Attribution | math auditor r2: the perf report credits "max 4,607 splits" to the math auditor, who only confirmed it; "every hit satisfies 3^(j+1) ≥ v³" is a property of the producer, not structural | noted | open wording issue, no technical effect |
| E14 | "leanchecker covers every project module" | adversarial r2 and Lean r2: depended on the fragile `closure.py` | fixed (olean headers + cross-check); the claim now holds for the K40 closure | resolved |
| E15 | Two independent external checkers at K40? | Lean r2: con-leche was killed (default jobs, > 9 GB in 200 s), so only nanoda | after round 2 the primary re-ran con-leche with `--jobs=1`: accepted 7,770 declarations, 1,825 CPU-s, 5.1 GB (MEASURED) | resolved: two independent kernels accept the K40 export |

## 3. Remaining uncertainties

1. Cost and memory of the heaviest k = 61 claims at full depth (perf: borderline at 6 GB as piloted, fits with `lbF`; CONJECTURE).
2. Export size and external-checker cost at k = 61 (K40: 37 MB export, nanoda 895 CPU-s; scaling unmeasured).
3. Branch protection for the pins (E7) and the shadow-olean residue (E8).
4. Nobody outside the Claude model family has reviewed the soundness argument, the code or the audit procedure.
