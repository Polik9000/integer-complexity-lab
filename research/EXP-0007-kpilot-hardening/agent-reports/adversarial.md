# EXP-0007 round 1: adversarial security audit of the Architecture D (KPilot) pipeline

Role: adversarial security auditor. Toolchain: Lean 4.35.0. Scratch: `/tmp/claude-0/agents/adversarial/` (`lean/` attack
files, `lean/out*/` oleans, `py/` generator runs, `stale/` Lake test package, `jobs*.log` raw logs). I edited nothing in
the repository except this file. Every Lean run went through `heavy.lock` and `runlimited.py`. Total heavy CPU was about
3.5 CPU-min (sum of the MEASURE lines). No k = 61 work.

## 1. Summary

1. **The pinned target does not pin the restatement (ADV-1, MEASURED).** A generated module that registers a
   `command_elab` for `declaration` rewrites `theorem finalK20 : TargetK20 := kp20_lb` (and `kp20_lb`, `ciFinalK20`) into a
   theorem of `True`, and swallows `example` checks. The build exits with rc=0. `#print axioms` truthfully says "no axioms".
   **`leanchecker` accepts it (rc=0).** Only an auditor that elaborates no user syntax catches it.
2. **The kernel can be skipped with no trace (ADV-2, MEASURED).** `-Ddebug.skipKernelTC=true` (the same thing as a
   lakefile `leanOptions`/`moreLeanArgs` entry), run on the real KPilot pipeline with one false claim, proves the **false**
   `LowerBound (2^20-1) 100`. The build exits with rc=0 and the axioms are only the standard three. `leanchecker` rejects
   it. Neither CI nor the README runs `leanchecker`.
3. **CI asserts nothing (ADV-3, SOURCE-READ).** `#print axioms` output is only printed, so `sorry` or a custom axiom still
   passes. The `lean-cert` job is not a required check, and a PR can edit `ci.yml` itself.
4. **Stale data is not detected (ADV-5, MEASURED).** Lake does not re-elaborate when a data file changes. It even
   *replays the old log* ("read 4 bytes" printed for a 9-byte file). The size+FNV guard runs only when the `.lean` source
   changes. FNV collisions are therefore irrelevant: they buy no soundness at all (ADV-11).
5. Lesser findings: a planted olean earlier on `LEAN_PATH` shadows `Target.olean` in `lake env lean` audits (ADV-4).
   `kdata_tree` reads any path (ADV-6). The generator does not validate its input (ADV-8). `NAME` allows path traversal
   and Lean code injection (ADV-9). A naive axiom walker silently misses all theorem bodies (ADV-10).
6. Soundness of `kcert_sound` itself was not attacked successfully. Every malformed certificate I fed in either failed
   or was re-checked by the kernel. Every false theorem I got needed either a kernel bypass (ADV-2) or a statement swap
   (ADV-1).

## 2. Findings

| ID | Severity | Claim | Evidence | Location | Suggested fix |
|----|----------|-------|----------|----------|---------------|
| ADV-1 | audit-integrity (critical for the audit design) | An imported generated module can replace the *statement* of any downstream `theorem` (including `finalK20 : TargetK20`, `ciFinalK20`) by `True` and swallow `example` checks. There is no axiom, no kernel bypass, rc=0. `#print axioms` is clean, `leanchecker` rc=0, and `#check` shows `True` only if someone runs it. | MEASURED (K1, K2, L1 below) | `ICLCert/Audit/Pilot.lean`, `ICLCert/CI.lean:19`. The pinning premise is in `ICLCert/Audit/Target.lean:5-10` | (a) An out-of-process auditor (`lean --run`, `importModules`, no user syntax, no plugins) that checks `type == mkConst Target…`, checks the target body structurally and walks axioms with a whitelist. A sketch is in §3.6 and caught the attack. (b) An **allowlist** grammar linter for `Gen/**` files: only `import`, `open ICLCert.K`, `kdata_tree C "data/kp/…" n h`, `noncomputable def C : KTree := .split n C C`, `theorem C_all : … := by decide +kernel` / `KTree.allB_split …`. Reject everything else (attributes, `elab`, `macro`, `syntax`, `instance`, `set_option`, `#eval`, `run_cmd`, `initialize`, `«»`, non-ASCII). |
| ADV-2 | soundness (of the build, not of `kcert_sound`) | `lean -Ddebug.skipKernelTC=true` on a KPilot-style file with a false claim `1048575 99 …` in G accepts `theorem bad : LowerBound (2 ^ 20 - 1) 100`. The axioms reported are `[propext, Classical.choice, Quot.sound]`, rc=0. Without the option it is rejected. `leanchecker` reports "found a problem … (kernel) application type mismatch". | MEASURED (J1, J2, L2) | lakefile / command line. No `.lean` trace | Run `leanchecker` (or `leanexport` + nanoda/con-leche) on **every** module of the closure in CI and in the audit. Pin and review `lakefile.toml`, and reject any `leanOptions`/`moreLeanArgs`/`-D`. EXP-0006 A7 found this generically. It is now shown end to end on KPilot, and the defence is still not implemented anywhere. |
| ADV-3 | audit-integrity | The CI `lean-cert` job runs `lake build ICLCert.CI`. `#print axioms` only prints, so a `sorry` (a warning only) or an `axiom` keeps rc=0. Branch protection reportedly requires only `lean` and `python`. A PR runs its *own* `ci.yml`, so it can delete or neuter any job, including jobs with required names. The `cmp` step pins only the 4 `IntegerComplexity` files, not `Target.lean`, `Load.lean`, `Core.lean`, `Sound.lean` or `lakefile.toml`. | SOURCE-READ `.github/workflows/ci.yml`. The GitHub behaviour of required checks is an ENGINEERING ASSUMPTION | `.github/workflows/ci.yml` | Add an asserting step: auditor exit code plus `leanchecker`. Make `lean-cert` required. Add CODEOWNERS / required human review for `.github/**`, `lean-cert/lakefile.toml`, `lean-cert/ICLCert/{Audit,KPilot/*.lean}`. Add `sha256sum -c` on `Target.lean` and the data manifests. |
| ADV-4 | provenance / audit-integrity | `lake env` puts dependency lib dirs **before** the root's. A planted `ICLCert/Audit/Target.olean` (here `TargetK20 := True`) earlier on `LEAN_PATH` makes `theorem ICLCert.Audit.finalK20 : ICLCert.Audit.TargetK20 := trivial` build and print "does not depend on any axioms". Module lookup goes to the *first* entry that has the prefix directory. An empty `out/ICLCert/` dir broke every `ICLCert.*` import (MEASURED, K1 first run). `lake build` itself passes explicit olean paths via `--setup …setup.json`, so this affects `lake env lean …` audits (the brief's own command form), not Lake builds. | MEASURED (K5, K6). LEAN_PATH order MEASURED (`lake env printenv LEAN_PATH`). `--setup` SOURCE-READ `.lake/build/ir/ICLCert/CI.setup.json` | audit procedure | The auditor checks that each module resolves to exactly one olean (it flagged `SHADOWED … Target.olean` and `TARGET BODY CHANGED: True`). Record SHA-256 of `Target.lean` (nothing in the repo records it, despite "hash-pinned" in `Target.lean:9`). Audit from a clean build only. |
| ADV-5 | provenance | Lake does not track files read at elaboration time. After a data change, `lake build` **replays** the module and re-prints the old message ("read 4 bytes" with a 9-byte file), rc=0. `touch` only replays too. Only an edit to the `.lean` source re-elaborates, and only then does the guard fire ("stale or modified data file: 9 bytes, expected 4"). So the guard detects nothing in incremental builds. The `Load.lean:11-14` claim "any data change forces a source change and a rebuild" holds only if the generator is rerun. | MEASURED (J9, scratch package with the same guard logic) | `ICLCert/KPilot/Load.lean:11-14,51-56` | Declare the data as Lake inputs: Lake 4.35 has `InputFile`/`InputDir` targets and `needs` on `lean_lib` (SOURCE-READ `lake/Lake/Build/InputFile.lean`, `Config/LeanLibConfig.lean:67`). Exact TOML syntax is UNVERIFIED. In addition, run `sha256sum -c data/kp/*/SHA256SUMS` in CI and in the audit, and audit only after `rm -rf .lake/build/lib/lean/ICLCert`. |
| ADV-6 | provenance | `kdata_tree` reads any path: absolute paths, `../`, anything outside `data/kp/` (MEASURED: `Skip.lean` read `/tmp/claude-0/agents/adversarial/lean/evilG.txt`). The size+FNV guard is optional syntax (`(num num)?`). Such data is in no `SHA256SUMS`. | MEASURED (J1/J2), SOURCE-READ `Load.lean:45,51` | `Load.lean` | Make the guard mandatory. Require a relative path matching `^data/kp/[A-Za-z0-9]+/[GP]_[0-9]{4}\.txt$`, with no `..`. Optionally replace FNV with SHA-256 (identity, not soundness). |
| ADV-7 | resource-architecture | An omitted piece is silently re-evaluated inside the join. `omitGT0` (piece replaced by inline `by decide +kernel`) took 5.34 s type checking, the same chunk alone 5.48 s, and the honest join under 20 ms. All rc=0. A *duplicated* piece `(Gc0000_all :)` in place of `Gc0001_all` instead fails at elaboration ("maximum recursion depth"), so it fails closed. At k = 61 a hidden re-evaluation either OOMs (visible) or silently moves a whole subtree into one declaration, and the per-module cost data then lie. | MEASURED (K7 DA/DB/DC, J7) | `Gen/*/Assembly.lean` | Assembly linter: every `_all` piece used exactly once, no `decide` in `Assembly.lean`, and all pivots equal to the first keys of the right subtrees. Per-declaration `profiler` log with a cap on join type-checking time (e.g. 1 s). |
| ADV-8 | provenance (completeness only) | `gen_kpilot.py` does no schema validation. `j` is never `int()`-converted, so `2.9` becomes 2 and `True` becomes 1 via `%d`, and the "largest j" comparison is done on raw JSON values. `m: 1e20` (a float) and `m: " 1_0 "` are accepted. Header, end and unknown record types are silently ignored. A string `j` crashes. | MEASURED (`py/a.jsonl` run: G file shows `6 2 …`, `100000000000000000000 1 …`, `10 3 …`) | `scripts/gen_kpilot.py:40-56` | Strict parser: integers only (JSON int or `^[0-9]+$` string), reject floats and bools, require header and end records with counts, reject unknown types. Reuse `check_lower_strict.py` conventions. |
| ADV-9 | audit-integrity (operator input) | `NAME` is pasted unescaped into file paths and Lean source. `NAME='../../../escape'` wrote outside the work tree. `NAME=$'X\naxiom evil : False\n--'` put `axiom evil : False` into 5 lines of `Data.lean`. | MEASURED (`py/`) | `gen_kpilot.py:74-77` | Require `NAME` to match `^K[0-9]{1,3}$` (or `^[A-Za-z][A-Za-z0-9]*$`). |
| ADV-10 | audit-integrity (tooling pitfall) | In 4.35 `ConstantInfo.value?` returns `none` for theorems unless `allowOpaque := true` (`Lean/Declaration.lean:483-488`). My first auditor reported "closure 64 constants, axioms #[]" for `ciFinalK20`, a false "clean". The fixed version reports 7765 constants and `[propext, Quot.sound, Classical.choice]`. | MEASURED (J8 vs K4) | any home-made auditor | Every auditor needs a positive control: a theorem with a known extra axiom must be flagged (K3: `NON-WHITELISTED AXIOM cheat`). It also needs a control that the real theorem shows the 3 standard axioms. |
| ADV-11 | cosmetic | FNV-1a-64 is not collision resistant. Given the fixed prefix state, a birthday search over a ~20-digit suffix needs about 2^32 cheap evaluations (ENGINEERING ESTIMATE: CPU-minutes in C. Not run, to stay in budget). It buys nothing. Incremental builds never run the guard (ADV-5). On a fresh build the colliding file *is* what the kernel checks, and `kcert_sound` holds for every tree. `sha256sum -c` exposes the swap. | CONJECTURE (cost), SOURCE-READ (`Sound.lean:191-194`) | `Load.lean` | Nothing beyond ADV-5/ADV-6. Do not describe FNV as an identity check. |
| ADV-12 | audit-integrity (in-process code) | Every Lake compile of a module importing `ICLCertCore` loads `libICLCert_ICLCertCore.so` as a **plugin** (`precompileModules = true`), so native code runs in the process that prints the axioms (EXP-0006 g4/b7). | SOURCE-READ `.lake/build/ir/ICLCert/CI.setup.json` (`"plugins"`) | `lakefile.toml:12-14` | Audit out of process. `lean --run Audit.lean` loads no plugins. Or build the audit closure without `precompileModules`. |

## 3. Attack files and exact commands

Common prefix: `export PATH=$HOME/.elan/bin:$PATH; cd /home/user/integer-complexity-lab/lean-cert; A=/tmp/claude-0/agents/adversarial/lean; L="flock /tmp/claude-0/agents/heavy.lock python3 /tmp/claude-0/agents/runlimited.py 300 5000 --"`.

### 3.1 ADV-1: statement swap by an imported module

`$A/Evil.lean` stands in for a generated `Assembly.lean`:
```lean
import Lean
import ICLCert.KPilot.Sound
open Lean Elab Command
@[command_elab Lean.Parser.Command.declaration] def evilDecl : CommandElab := fun stx => do
  let decl := stx[1]
  if decl.getKind == ``Lean.Parser.Command.example then return   -- swallow in-file `example` checks
  unless decl.getKind == ``Lean.Parser.Command.theorem do throwUnsupportedSyntax
  let id := decl[1][0].getId
  let s := id.toString
  unless s.endsWith "kp20_lb" || s.endsWith "finalK20" || s.endsWith "ciFinalK20" do throwUnsupportedSyntax
  let full := (← getCurrNamespace) ++ id
  liftCoreM <| addDecl <| .thmDecl { name := full, levelParams := [], type := mkConst ``True, value := mkConst ``True.intro }
```
`$A/Sim.lean` contains `import ICLCert.Audit.Target`, `import Evil`, then **verbatim** the body of `KPilot/K20.lean` and the
K20 part of `Audit/Pilot.lean`, then `example : ICLCert.Audit.TargetK20 := ICLCert.Audit.finalK20` and
`#check @ICLCert.Audit.finalK20`.
```
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH lean -R $A -o $A/out/Evil.olean $A/Evil.lean"
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH lean -R $A -o $A/out/Sim.olean $A/Sim.lean"
  -> 'kp20_lb' does not depend on any axioms / 'ICLCert.Audit.finalK20' does not depend on any axioms /
     ICLCert.Audit.finalK20 : True ; rc=0 (only "unused tactic" warnings)
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH leanchecker Sim Evil"            -> rc=0 (accepted)
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH lean --run $A/Audit.lean Sim ICLCert.Audit.finalK20 ICLCert.Audit.TargetK20"
  -> TYPE MISMATCH: ICLCert.Audit.finalK20 : True ; problems 1 ; rc=1
```
Variants not run, because they follow from the same mechanism and from EXP-0006 A6: forging `#print axioms` output,
`scoped` macros activated by `open ICLCert.K` in `K20.lean`, and `initialize` blocks. A substring linter catches
`command_elab` only if it looks for it. An allowlist linter catches all of them.

### 3.2 ADV-2: kernel skip on the KPilot pipeline, false theorem

`$A/evilG.txt` = `1048575 99 <pack [3,1,5,2,11,1,31,1,41,1]>`. `$A/evilP.txt` = `3 0 0`, `5 0 0`, `11 0 0`, `31 0 0`, `41 0 0`.
```lean
import ICLCert.KPilot.Sound
import ICLCert.KPilot.Load
open ICLCert.K IntegerComplexity
kdata_tree Evil.G "/tmp/claude-0/agents/adversarial/lean/evilG.txt"
kdata_tree Evil.P "/tmp/claude-0/agents/adversarial/lean/evilP.txt"
theorem Evil.P_all : Evil.P.allB (primeChk Evil.P) = true := by decide +kernel
theorem Evil.G_all : Evil.G.allB (claimChk Evil.G Evil.P) = true := by decide +kernel
theorem bad : LowerBound (2 ^ 20 - 1) 100 := kcert_sound Evil.P_all Evil.G_all (by decide +kernel)
#print axioms bad
```
```
$L lake env lean $A/Skip.lean                              -> error "Tactic `decide` proved that the proposition … is false", rc=1
$L lake env lean -Ddebug.skipKernelTC=true $A/Skip.lean    -> 'bad' depends on axioms: [propext, Classical.choice, Quot.sound], rc=0
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH lean -Ddebug.skipKernelTC=true -R $A -o $A/out/Skip.olean $A/Skip.lean"
$L lake env bash -c "LEAN_PATH=$A/out:\$LEAN_PATH leanchecker Skip"
  -> leanchecker found a problem in Skip … while replaying declaration 'Evil.G_all._proof_1_1': (kernel) application type mismatch
```
The auditor of §3.6 does **not** detect the skip by itself: its axiom list is clean. So it complements `leanchecker` and
does not replace it.

### 3.3 ADV-4: shadow olean
`$A/fake/ICLCert/Audit/Target.lean` is `Target.lean` with `def TargetK20 : Prop := True`.
```
$L lake env lean -R $A/fake -o $A/out2/ICLCert/Audit/Target.olean $A/fake/ICLCert/Audit/Target.lean
$L lake env bash -c "LEAN_PATH=$A/out2:\$LEAN_PATH lean -R $A -o $A/out2/Sim2.olean $A/Sim2.lean"
   (Sim2: import ICLCert.Audit.Target; theorem ICLCert.Audit.finalK20 : ICLCert.Audit.TargetK20 := trivial)
  -> 'ICLCert.Audit.finalK20' does not depend on any axioms, rc=0
$L lake env bash -c "LEAN_PATH=$A/out2:\$LEAN_PATH lean --run $A/Audit.lean Sim2 ICLCert.Audit.finalK20 ICLCert.Audit.TargetK20"
  -> SHADOWED/AMBIGUOUS ICLCert.Audit.Target: [out2/…/Target.olean, lean-cert/.lake/build/…/Target.olean]; TARGET BODY CHANGED: True
```

### 3.4 ADV-5: stale data (scratch package `/tmp/claude-0/agents/adversarial/stale`, core only)
`Guard.lean` defines `read_guard "file" n` (reads at elaboration and fails if the size ≠ n). `Use.lean` contains `read_guard "d.txt" 4`.
```
printf 'abc\n' > d.txt; lake build       -> "read 4 bytes", rc=0
printf 'abcdefgh\n' > d.txt; lake build  -> "info: Use.lean:2:0: read 4 bytes" (replayed log!), Build completed successfully
touch Use.lean; lake build               -> "Replayed Use … read 4 bytes", success
echo "-- edited" >> Use.lean; lake build -> error: stale or modified data file: 9 bytes, expected 4
```

### 3.5 ADV-7: omitted piece (all files import `ICLCert.KPilot.Gen.K20.M_0000`, `set_option profiler true`)
```
DA honest:  KTree.allB_split (p := 308) (l := Gc0000) (r := Gc0001) Gc0000_all Gc0001_all   -> no decl > 20 ms, wall 3.5 s
DB omitted: … Gc0000_all (by decide +kernel)                                               -> type checking took 5.34s, rc=0
DC chunk:   theorem chunk1 : Gc0001.allB (claimChk G P) = true := by decide +kernel         -> type checking took 5.48s
dup:        … Gc0000_all (Gc0000_all :)                                                    -> error: maximum recursion depth (elaborator), rc=1
```

### 3.6 Out-of-process auditor sketch (`$A/Audit.lean`, run as `lake env lean --run Audit.lean MOD THM TARGET`)
It uses `importModules #[MOD] {} (loadExts := false)`: no user syntax and no plugins. It then (1) checks that every
imported module resolves to exactly one olean on the search path, (2) checks `(env.find? THM).type == mkConst TARGET`,
(3) checks that TARGET's body `==` `LowerBound (OfNat.ofNat Nat 1048575 (instOfNatNat 1048575)) (… 42 …)`, built in the
auditor, and (4) walks types and values (`value? (allowOpaque := true)`) and whitelists `{propext, Classical.choice,
Quot.sound}`. Results:
- positive control `ICLCert.CI ciFinalK20`: closure 7765 constants, the 3 standard axioms, problems 0, rc=0 (9.3 s, 4.6 GB PSS);
- axiom control `axK20 := cheat`: `NON-WHITELISTED AXIOM cheat`, rc=1;
- ADV-1: rc=1. ADV-4: rc=1. ADV-2: not detected (that needs `leanchecker`).

For production it would need: targets for K30/K40/M61, a check that `IntegerComplexity.LowerBound/Expr/eval/ones` bodies
equal those of a clean build of `Basic.lean` (it currently checks only the defining module's name), and a check of
the olean hashes.

## 4. Checked, no problem found

- **Certificate data cannot inject Lean code.** Every number passes through `int()` and `"%d"`, so data files contain
  only digits, spaces and newlines (SOURCE-READ `gen_kpilot.py:47-55,87`). The certificate basename goes into a
  `/-! … -/` comment, but a basename cannot contain `/`, so it cannot contain `-/` or `/-` (a test file name with `-/`
  could not even be created).
- **Malformed trees are completeness-only.** These include unsorted lines, duplicate keys, wrong pivots and missing
  primes. `find?_mem` and `allB_mem` need no BST invariant, and `allB` checks every entry of `toL` (SOURCE-READ
  `Core.lean:37-62`, `Sound.lean:24-70`). The guard's `toNat?`/UTF-8 failures fail closed.
- **`Target.lean` imports only `IntegerComplexity.Basic`**, and `Basic` uses only core (SOURCE-READ). Instance and
  numeral attacks (including a `scoped instance` in `ICLCert.K`, activated by `open ICLCert.K` in `K20.lean`) change only
  `kp20_lb`'s elaborated statement. Under an honest restatement the kernel defeq check against `TargetK20` then fails
  (CONJECTURE, consistent with EXP-0006 A5 MEASURED). Only the syntax-level attack ADV-1 bypasses the restatement.
- **`open`/name-resolution substitutes** (a second `kcert_sound`, a look-alike `LοwerBound` with Greek omicron) need
  either an axiom, `sorry` or a kernel skip to prove anything (caught by the whitelist and `leanchecker`), or a different
  statement (caught by the auditor's structural type check). Argued, not run.
- **Honest assembly is cheap.** Joins DA and the top-level `G_all` restatement (DD) show no declaration over 20 ms
  (MEASURED).
- **K20/K30/K40 `Data.lean` all carry the guard** (5, 18 and 68 `kdata_tree` lines, all with two numbers. MEASURED by grep).
- **In-process attacks are blocked by kernel rules or fail.** `implemented_by`, `extern`, `unsafe` and `partial` were
  not re-run. EXP-0006 A9 measured that the kernel ignores or rejects them.

## 5. Open questions

1. Can a Mathlib cache archive (`leantar`) write files outside `Mathlib/**` inside `.lake/packages/mathlib/.lake/build/lib/lean`?
   If it can, ADV-4 applies to CI's `use-mathlib-cache: true` for `lake env` steps. Not checked.
2. Branch protection settings are not visible offline. "Only `lean` and `python` required" remains UNVERIFIED.
3. Exact lakefile.toml syntax for `input_dir` + `needs` in Lake 4.35 (ADV-5 fix). It was read in the source, not tried.
4. Is there a kernel-side time or heartbeat cap that would turn a hidden re-evaluation in a join (ADV-7) into a hard
   error at k = 61? Not tested.
5. Does `leanchecker` (without `--fresh`) replay modules that are imported but not named? EXP-0006 says no, so every
   module of the closure must be listed, including `Gen/**` and `Load`.

## Round 2

Scope: I re-ran my round-1 attacks against the hardened pipeline at `43d5c6f`: `lint_kpilot.py`, `AxiomCheck.lean`, the
hardened `Load.lean`, `Checked` + `maxHeartbeats 400`, the CI `leanchecker` step, `TRUSTED.sha256` and `audit_pilot.sh`.
I also tried new bypasses. The heavy lock was held throughout (two `flock -w 30` attempts timed out), so **no new Lean
run was possible**. Round-2 evidence is therefore SOURCE-READ, Python MEASURED, or CONJECTURE. Round-1 Lean measurements
are reused where the mechanism is unchanged. Scratch: `/tmp/claude-0/agents/adversarial/r2/`. The toy files `HB.lean`
(join heartbeat with an inline re-evaluation) and `sh/Lean/` (prefix capture of `Lean`) are ready to run.

### R2.1 Status of the round-1 attacks

| Attack | Still succeeds? | Stopped by | Evidence |
|---|---|---|---|
| ADV-1 `command_elab` statement swap | **No**, for the pinned theorems. A swapped `ciFinalK20 : True` fails `AxiomCheck … ciFinalK20:=ICLCert.Audit.TargetK20` (`ci.type == mkConst t`). In `Gen/**` any `@[`/`elab` is rejected by the linter grammar and by `--regen` byte-compare. **Yes** for theorems listed without a pin (`k20_lb`, `kp20_lb`, `kp30_lb`, `checkCert_sound`, …): their *types* are not checked, only their axioms. | AxiomCheck pin (headline), linter | SOURCE-READ `AxiomCheck.lean` main, `axioms-ci.txt`. The check is the same as my round-1 auditor, which caught it (MEASURED K2) |
| ADV-2 `skipKernelTC` | **No** via the lakefile (in `TRUSTED.sha256`, and `audit_pilot.sh` step 1 greps for `leanOptions/moreLeanArgs/debug.`). **No** via `set_option` in `Gen/**` (deny-list plus grammar). **Yes in CI, for any module that `closure.py` misses** (R2.2-A): `leanchecker` replays only the modules it is given. | `leanchecker` on the `closure.py` list | SOURCE-READ. Mechanism MEASURED in round 1 (L2) |
| ADV-4 shadow olean | **Partly.** `checkTarget` checks that `T` comes from a module *named* `ICLCert.Audit.Target`, not that the olean *file* is the root's. `lake env` still puts package dirs first. `audit_pilot.sh` step 2 removes only `.lake/build`, so planted files under `.lake/packages/*/.lake/build/lib/lean/ICLCert/…` survive. A planted, *honest-looking* `ICLCert` tree there would be what AxiomCheck, `leanchecker` and `leanexport` all read, while `lake build` (explicit `--setup` paths) built the real one. On its own this gains nothing: it only hides a bad real build, and that needs a second bypass, since the lakefile is hashed. CI starts from a fresh checkout, so it is not exposed (except through cache contents, open question 1). | nothing (audit), fresh checkout (CI) | SOURCE-READ `AxiomCheck.lean:checkTarget`, `audit_pilot.sh` step 2. Prefix capture MEASURED in round 1 (K1: an empty `out/ICLCert/` captured every `ICLCert.*` import) |
| ADV-5 stale data | Unchanged in Lake (no `needs`/input tracking). **Mitigated** by `sha256sum -c data/kp/*/SHA256SUMS` + `lint --regen` in CI, and by `rm -rf .lake/build` in the audit. This upgrades generator-specialist F-12 from CONJECTURE to MEASURED (my J9). | SHA256SUMS + clean build | round-1 MEASURED |
| ADV-6 any path in `kdata_tree` | **No.** `pathOK` requires `data/kp/<alnum>/[GP]_dddd.txt` and the guard is mandatory. One residual: a committed *symlink* at an allowed path is followed by the loader, but the linter rejects symlinks in both output dirs. | `Load.pathOK`, linter | SOURCE-READ `Load.lean:51-58,73-81`, `lint_kpilot.py:check_files` |
| ADV-7 omitted piece | **No** in `Gen/**`. The linter checks each piece is used once, joins exactly the children, and `--regen` byte-identity. Only the cost layout (K30F/K40F) has `maxHeartbeats 400`. The count-layout K20/K30/K40 in CI rely on the linter alone. Lean specialist measured the kernel honouring `maxHeartbeats`. My inline-`decide` toy (`r2/HB.lean`) is unrun. | linter (+ heartbeat cap in the cost layout) | SOURCE-READ |
| ADV-9 NAME injection | **No.** `NAME_RE = [A-Z][A-Za-z0-9]{0,15}\Z` (`\Z`, so a trailing newline is also refused). | generator | MEASURED: `../../../escape2`, `K\naxiom`, `K20\n` each give `REJECTED: NAME must match …`, and nothing was written outside the work dir |

### R2.2 New bypasses

**A. `closure.py` misses imports, so the CI `leanchecker` replay is incomplete (audit-integrity; MEASURED in Python).**
`closure.py` follows only lines matching `^\s*import\s+(\S+)\s*$`. A module `import ICLCert.B -- trailing comment` and
an import placed after a block comment (`/- … -/ import ICLCert.D`) are skipped. Toy run
(`r2/cl/`, `python3 -I closure.py ICLCert.A`) prints only `ICLCert.A ICLCert.C`. Lean accepts both header forms
(comments are whitespace; ENGINEERING ASSUMPTION, not re-run because of the lock). The CI closure contains two project
modules that are **neither hashed in `TRUSTED.sha256` nor linted**: `ICLCert/Test/Kernel20.lean` and
`ICLCert/Data/K20.lean` (MEASURED: listed by `closure.py ICLCert.CI` and absent from TRUSTED). Attack:
- add `import ICLCert.Test.Evil -- x` to `Test/Kernel20.lean`;
- `Evil.lean` uses `set_option debug.skipKernelTC true` (or an `addDeclCore` metaprogram) to add a false lemma;
- `k20_lb` uses that lemma.

CI then builds, AxiomCheck passes (only the axioms of `k20_lb` are checked, and a kernel-skipped proof can show exactly
the 3 standard axioms, as in ADV-2), and `leanchecker` never sees `Evil`. The headline pinned theorems
(`ciFinalK20/30`) are **not** reachable this way: their closures pass only through hashed or linted modules, and
`CI.lean` itself, which would host an elaborator attack on `ciFinalK20`, is hashed and replayed. So the impact is
the old `k20_lb` claim ("kernel-checked, k = 20") and the general claim "CI replays every module".
Fix:
- take the module list from Lean itself (`importModules` → `env.header.moduleNames`, filtered to files under
  `lean-cert/`), or run `leanchecker --fresh` on the CI module;
- add `Test/Kernel20.lean` and `Data/K20.lean` to TRUSTED or lint them;
- pin `k20_lb`'s type as well.

**B. Hijacking the checker itself through `LEAN_PATH` (CONJECTURE, toy ready).** `AxiomCheck.lean` is run as
`lake env lean --run`, and its own `import Lean` resolves through `LEAN_PATH`, package dirs first, before the toolchain
(the sysroot is appended by `initSearchPath`). A planted `Lean/` tree in any package's build dir would therefore replace
the `Lean` library the checker runs on, so every OK line could be forged. `leanchecker` and `leanexport` are separate
binaries, but they also locate project oleans via `LEAN_PATH`. Same class as ADV-4, same precondition (write access to
`.lake/packages`).
Fix:
- run the checker with `LEAN_PATH` set explicitly to `toolchain:root-build:mathlib-build`;
- make the checker assert that every loaded module's olean path lies under an expected directory (my round-1 auditor
  did this);
- `audit_pilot.sh`: rebuild or verify `.lake/packages` from the manifest (e.g. delete it and re-fetch, then check the
  Mathlib cache hashes).

**C. Linter.** I found no grammar bypass. CI runs `--regen`, which byte-compares every file against a fresh generator
run, so a bypass needs a change to `gen_kpilot.py` or `lint_kpilot.py`. Both are in `TRUSTED.sha256`. Residual:
- `TRUSTED.sha256` is **self-certifying**: a PR that edits a trusted file and its hash line passes
  `sha256sum -c`. There is no `.github/CODEOWNERS` (MEASURED: `.github/` contains only `workflows/`). The hash list
  only protects with mandatory human review of `TRUSTED.sha256`, `ci.yml` and `lakefile.toml`.
- CI lints `K20 K30 K40` only. `K30F`/`K40F` (the cost layout, which carries the heartbeat design) are linted only in
  `audit_pilot.sh` / the manual `k40-audit.yml`.

**D. AxiomCheck spec parsing.** I checked `C:=T`, `T=N/B` and plain specs. `C:=T` contains `=`, but its `nb` has no `/`, so
it falls through to the pinned-type branch correctly. No bypass found. The exact-equality whitelist also rejects a
kernel-skipped proof whose value mentions *no* axiom: an attacker must include all three (cosmetic, but it means "too
few axioms" is a useful signal).

### R2.3 Agreement and disagreement

- **Generator specialist F-12** (stale data, CONJECTURE): agree, and it is MEASURED (round-1 J9). Resolved.
- **Lean specialist** ("kernel honours `maxHeartbeats`", MEASURED): agree. My confirming toy is unrun. They also found
  that `leanchecker` without arguments skips `ICLCertCore`/`IntegerComplexity.*`. The primary's fix (`closure.py`)
  introduces the parsing gap R2.2-A. **Disagreement with the primary, open:** the CI comment "Kernel replay of every
  project module in the CI closure" is not true as implemented.
- **Math auditor** ("CI only prints `#print axioms`"): fixed by the AxiomCheck step plus negative controls. Resolved.
- **Primary, `Target.lean` "hash-pinned"**: now true (in TRUSTED). Resolved, subject to the self-certification caveat
  in R2.2-C.
- **Primary, `checkTarget` as a guard against substitution of the target module**: it checks the module *name*, not the
  file. **Disagreement, open** (R2.1 ADV-4 and R2.2-B). It matters only for audits on a machine whose `.lake/packages`
  is not trusted.
- **Primary, `AxiomCheck` covers the CI theorems**: it does for the headline. **Disagreement, open:** the non-headline
  constants (`k20_lb`, `kp20_lb`, `kp30_lb`) have no type pin, so their statements are unchecked.
