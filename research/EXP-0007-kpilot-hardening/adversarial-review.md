# EXP-0007 — Adversarial review: attacks, outcomes, fixes

Attackers: the adversarial auditor (two rounds), the generator specialist, the Lean specialist, the primary agent
(negative controls and the assembly-guard experiment). Full write-ups in [agent-reports/](agent-reports/). Attack files are
in the agents' scratch directories (not committed); their commands are in the reports. Labels: MEASURED (run),
SOURCE-READ, UNTESTED.

**No attack produced an accepted false bound against the Lean soundness theorems.** Every successful attack defeated an
*audit* or *provenance* check, or the *resource architecture*: a theorem looked right but was about something else, a
kernel check was skipped, or work moved into the wrong declaration.

## 1. Attacks that succeeded against the EXP-0006 pipeline, and their status now

| ID | Attack | Evidence | What stops it now | Status |
|---|---|---|---|---|
| ADV-1 | A generated module registers a `command_elab` that rewrites `kp20_lb`, `finalK20`, `ciFinalK20` into theorems of `True` and swallows `example`s. The build exits 0, `#print axioms` is honest ("no axioms"), `leanchecker` exits 0. The pinned `Target` does not help, because the restatement is elaborated with the attacker's syntax loaded. | MEASURED (adversarial r1) | (a) The grammar linter rejects any non-generated statement in `Gen/**`. (b) `AxiomCheck` runs out of process and requires `type(final…) == const Target…` and exactly three axioms. A theorem of `True` fails both checks; MEASURED control `too_few:=TargetK40` was rejected. | **blocked** for pinned headline theorems. Unpinned theorems (`k20_lb`, `kp20_lb`, `kp30_lb`) carry only an axiom check (documented; E9) |
| ADV-2 | `-Ddebug.skipKernelTC=true` (or a lakefile option) on a KPilot file with one false claim proves `LowerBound (2^20-1) 100`; build exits 0 and shows three axioms | MEASURED | `leanchecker` on every project module (CI closure; the K40 audit replays all 32); lakefile pinned in `TRUSTED.sha256` and scanned for options | **blocked** where the replay runs; CI's replay now uses the olean-header closure (bypass A fixed) |
| ADV-3 | CI only printed axioms; `lean-cert` not a required check; `ci.yml` editable by a PR | SOURCE-READ | Exact whitelist check that fails the job; aggregate required `lean` gate | fixed. A PR can still edit `ci.yml` (needs branch protection: lead) |
| ADV-4 | A planted `Target.olean` in a dependency lib dir shadows the project's under `lake env` (`TargetK20 := True`) | MEASURED | Audit: shadow scan of `.lake/packages` for project/`Lean`/`Init`/`Std`/`Lake` oleans; `T=N/B` checks the target's value, module and imports; fingerprints of `Basic`; nanoda reads only the export | **partly open** (a forged olean of the *same* module name that passes the fingerprints is not excluded for in-process tools; only the export check is immune) |
| ADV-5 | Lake does not rebuild when only a data file changes; the FNV guard fires only on re-elaboration | MEASURED | SHA-256 manifests + clean-build audits | by design; documented |
| ADV-6 | `kdata_tree` reads any path; guard optional | SOURCE-READ | mandatory guard, path whitelist (loader) | fixed |
| ADV-7 | An omitted assembly piece is silently re-evaluated (5.34 s inside the join vs < 20 ms honest) | MEASURED | linter; `Checked` + heartbeat cap in the cost layout | fixed (legacy layout: linter only) |
| ADV-8 | Generator v1 accepted float/bool `j`, float `m`, ignored header and unknown records | MEASURED | strict v2 validation | fixed |
| ADV-9 | Unsanitised `NAME` allowed path traversal and injected `axiom evil : False` into `Data.lean` | MEASURED | `NAME` regex; output dirs may contain only generated files | fixed (re-run in round 2: rejected) |
| ADV-10 | In 4.35 `value?` skips theorem bodies by default, so a naive axiom walker reports "clean" | MEASURED (on the agent's own first walker) | `AxiomCheck` reads `thmInfo.value` directly; MEASURED: it finds `planted` and `sorryAx` through theorem bodies | not applicable to our checker |
| ADV-11 | FNV-1a-64 collisions | SOURCE-READ | pointless given ADV-5 and SHA-256; FNV is a stale-build guard only | documented |
| A (adv r2) | `closure.py` skipped `import X -- comment`; a hidden kernel-skipped module could escape `leanchecker` | SOURCE-READ + Python | `ModClosure.lean` (olean headers), strict `closure.py`, both must agree | fixed |
| B (adv r2) | `lake env lean --run AxiomCheck.lean` resolves `import Lean` with package dirs first; a planted `Lean/` tree could forge every OK line | UNTESTED | shadow scan for `Lean*`/`Init*` under `.lake/packages`; nanoda on the export is independent | partly open |
| C (adv r2) | `TRUSTED.sha256` is self-certifying (a PR edits file and hash together) | SOURCE-READ | gives visibility, not integrity | **open** (branch protection / CODEOWNERS: lead) |
| F1 (Lean r1) | Substituted piece given straight to the kernel: memory growth ≈ 1.3 GB in 19 s, unbounded | MEASURED | `Checked` type error; heartbeat cap | fixed in cost layout |
| R2-A2 (gen r2) | Audit script's negative controls counted *any* failure (e.g. a parse error for `K40F`) as "rejected" | SOURCE-READ | every negative control must fail with an expected message | fixed |
| R2-G1 (gen r2) | One false claim line made the generator's cost loop run ≈ 2^(0.585 b) steps | MEASURED (k40: est. 894 → 16,342 s) | sum-split cap; tighter `j` bound | fixed |
| R2-L1 (gen r2) | Lint without `--regen` accepted all K40F pieces moved into one module | MEASURED | cost-budget check in the linter | fixed |

## 2. Assembly-guard experiment (primary agent, MEASURED, K20, `tools/neg/Asm*.lean`)

A duplicated piece in the join for `GT0` (`Gc0000_all` passed for both children):

| Form | Options | Result |
|---|---|---|
| `allB … = true` | defaults | elaborator `maximum recursion depth` error, 13.5 s |
| `allB … = true` | `maxRecDepth 100000` (as in the legacy sliced modules) | elaborator heartbeat timeout, 26 s |
| `allB … = true` | `maxRecDepth 100000`, `maxHeartbeats 0` | killed by the 7 GB memory cap after 85 s |
| `Checked f t` | defaults, or `maxRecDepth 100000` | `Application type mismatch` immediately (whole file 3.1–3.7 s) |
| correct join | either form | 3.1–3.6 s for the whole file |

The legacy statement form fails loudly with default limits, but it fails slowly, and only because of an *elaborator*
limit. With limits raised it can consume unbounded memory, and a direct-to-kernel or omitted piece is silently
accepted (ADV-7). The `Checked` form makes the mistake a type error.

## 3. Negative controls in the K40 rehearsal (MEASURED; all rejected for the expected reason)

Statement swap via `OfNat Nat 82 := ⟨1⟩` against `TargetK40` ("Type mismatch"); root claim `‖2^40 − 1‖ > 82` ("decide
proved that the proposition … is false"; the genuine root entry is accepted as a positive control); a one-byte change
in a disposable data copy ("stale or modified data file"). `AxiomCheck` rejects: a planted axiom, `sorry`, an empty axiom
set, `sorry` behind the right pinned type, a wrong pinned type (`too_few`, the unpinned `kp40_lb`), a wrong target bound
(`…/83`) and a wrong fingerprint. nanoda's negative control is in [k40-audit-report.md](k40-audit-report.md).

## 4. Not attacked / open

- Native code in-process (`precompileModules` libraries, `initialize`): only an out-of-process checker that loads no
  project code (nanoda on the export) is immune. `AxiomCheck` does not run imported initializers, but it does load
  `Lean` from the search path (bypass B).
- A bug in the Lean kernel's GMP arithmetic: mitigated only by an independent kernel (nanoda), not by `leanchecker`
  (same C++ kernel).
- Tampering with the Mathlib binary cache: only a source rebuild excludes it (not done; trust assumption).
- Any attack at k = 61 scale (e.g. on a multi-GB export).
