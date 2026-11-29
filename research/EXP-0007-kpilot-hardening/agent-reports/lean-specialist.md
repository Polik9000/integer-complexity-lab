# EXP-0007 round 1: Lean specialist report (Architecture D, Lean side)

Scope: `KPilot/{Core,Sound,Load,K20,K30,K40,Fast,FastSound}.lean`, `Audit/{Target,Pilot}.lean`, `Gen/K20`, `Gen/K40`,
`scripts/AxiomCheck.lean` (untracked, work in progress), the CI diff in the working tree, and the toolchain sources
for `decide +kernel`, `addDecl`, `collectAxioms`, `leanchecker` and `leanexport` (Lean 4.35.0, commit `eb6cafb7`).
Work files: `/tmp/claude-0/agents/lean-specialist/`. Lean CPU used: about 6 CPU-min. Two of those minutes were
accidental (see F12).

## 1. Summary

1. **Soundness:** I found no soundness bug in `kcert_sound`, `kcertF_sound`, `allB_split`, `all_of_take_drop` or
   `Checked.split`. A wrong, missing or substituted assembly piece cannot prove a false statement. At worst the kernel
   proves the true statement again by evaluating it. Assembly completeness is a resource and audit question, not a
   soundness question.
2. **Hidden re-evaluation is worse than "silent extra cost"** (MEASURED, k = 20). In the legacy `allB … = true` layout,
   a substituted piece passed to the kernel directly grew past 4 GB RSS in 19 s and did not finish. Through the
   elaborator, the same substitution fails with `maxRecDepth` at the default setting. With the generator's
   `set_option maxRecDepth 100000` (emitted in sliced modules), it grew past 6 GB. One k = 20 chunk is enough to
   exhaust memory.
3. **Two cheap Lean-side guards work:**
   - The kernel honours `maxHeartbeats`. MEASURED: a substituted join under `set_option maxHeartbeats 1` gives
     `(kernel) deterministic timeout`, and a correct join passes under `maxHeartbeats 50`.
   - The new `Checked` structure (`Fast.lean`) turns a mismatch into a tree-literal comparison (SOURCE-READ +
     kernel semantics; not measured by me).

   I recommend both: `Checked` pieces, plus a small `maxHeartbeats` on every join and assembly declaration.
4. **Axiom checking:** in 4.35, `Lean.collectAxioms` and therefore `#print axioms` **trust a per-module axiom cache
   stored in each `.olean`** (`exportedAxiomsExt`, `Lean/Util/CollectAxioms.lean:120-157`). The new
   `scripts/AxiomCheck.lean` correctly walks bodies itself. But it does not check the *value* of the pinned target,
   and no negative control isolates the pinned-type check.
5. **Replay coverage:**
   - `leanchecker` with no arguments replays only modules under the root name `ICLCert`, so it skips `ICLCertCore`
     and `IntegerComplexity.*`, where `LowerBound` and `theoremC` live (SOURCE-READ, `src/lean/LeanChecker.lean`).
   - The recorded k = 20 replay (EXP-0006 README:122) listed 6 KPilot modules and skipped `ICLCert.Sound`,
     `ICLCertCore`, `IntegerComplexity.*`, `KPilot.Load` and `Audit.Target`.
   - The exports for nanoda and con-leche are of `kp20_lb`, not of the pinned `ICLCert.Audit.final…`.
6. **The pinned target is robust in the kernel** (MEASURED: the `Target` olean imports only `Init` and
   `IntegerComplexity.Basic`, and `TargetK20` has exactly the expected `Expr`). Kernel defeq ignores instances,
   reducibility attributes, simp sets and `@[csimp]`. The residual risk is in the *audit module*: imported modules can
   change how `Pilot.lean` parses or elaborates. Only an out-of-process check of the `.olean` closes that gap, and
   it must be combined with a replay.

## 2. Findings

| ID | Severity | Claim | Evidence | Location | Suggested fix |
|---|---|---|---|---|---|
| F1 | resource-architecture | In the legacy layout, a substituted join piece makes the kernel re-evaluate both subtrees by delta unfolding. On a k = 20 chunk this exceeded 4 GB in 19 s (killed). It is not merely "the same cost moved". | MEASURED (X4k, §3) | `Gen/*/Assembly.lean`, `allB_split` | Use `Checked` pieces (already in `Fast.lean`). Add the heartbeat cap (F2). Add the olean-level lint (F3). |
| F2 | resource-architecture | The kernel respects `maxHeartbeats` (`Kernel.Environment.addDecl` passes `Core.getMaxHeartbeats opts`, `Lean/AddDecl.lean:23-28`). A cap on joins turns hidden re-evaluation into a hard error. | MEASURED (X1 `ctl` passes at 50; X4c `(kernel) deterministic timeout` at 1) | Assembly modules | The generator emits `set_option maxHeartbeats 200` (tune; X1 shows 50 suffices at k = 20) at the top of `Assembly.lean` and before every slice-chain `_all` theorem. The `decide +kernel` pieces keep their own setting. |
| F3 | audit-integrity | `lint_kpilot.py` is a text and regex linter. It cannot see elaboration effects (macros, `open`, notation from imported modules) or what the `.olean` actually contains. | SOURCE-READ `scripts/lint_kpilot.py:163-315` | — | Add the olean-level criterion C (§4) as a Lean `--run` script. |
| F4 | audit-integrity | 4.35 `collectAxioms` (and `#print axioms`) use axiom lists cached in each imported `.olean` (`exportedAxiomsExt`) and do not walk imported bodies. A hand-edited `.olean` can therefore hide an axiom from both. | SOURCE-READ `Lean/Util/CollectAxioms.lean:104-157`. On the honest k = 20 build both agree (MEASURED X2). | `#print axioms` in `K*.lean`, `Pilot.lean`, `CI.lean` | Never use `collectAxioms` in the audit. `AxiomCheck.lean` already walks bodies itself; keep it that way. |
| F5 | audit-integrity | `AxiomCheck.lean` `C:=T` checks only `type(C) == const T`. It does not check that `T`'s value is `LowerBound <lit> <lit>`, that `T` is defined in `ICLCert.Audit.Target`, or that the `Target` olean imports only `Basic`. A changed `Target.lean` passes; its SHA-256 sits only in EXP-0006 `INPUTS.sha256`, which is not checked in CI. | SOURCE-READ `scripts/AxiomCheck.lean:72-80`. My script `AuditStmt.lean` does these checks (MEASURED X2, `AUDIT OK`). | `scripts/AxiomCheck.lean` | Add: `T.value == mkApp2 (const LowerBound) (mkNatLit n) (mkNatLit k)` with `n` and `k` from the CLI; `T.type == Sort 0`; `levelParams = []`; the module of `T` is `ICLCert.Audit.Target`; `Target`'s imports ⊆ {Init, IntegerComplexity.Basic}. Also dump `LowerBound`, `Expr`, `Expr.eval` and `Expr.ones` (type and value via `toString`) and compare them with a committed golden file. |
| F6 | audit-integrity | CI negative controls never isolate the pinned-type check. `pinned_wrong` fails because of `sorryAx`, and `too_few:=TargetK20` fails because of its axiom set. A broken type comparison would still pass CI. | SOURCE-READ (CI diff, `Test/NegAxiom.lean`) | `.github/workflows/ci.yml` | Add a clean theorem with a wrong pinned type, e.g. `theorem wrong_t : IntegerComplexity.LowerBound 1048575 1 := lowerBound_one _` checked as `wrong_t:=ICLCert.Audit.TargetK20`. It uses the standard axioms only (or none), so give it its own whitelist, or check it after an axiom-free proof. Add a theorem whose type *unfolds* to the target but is not syntactically the constant, which must also be rejected. |
| F7 | audit-integrity | `leanchecker` with no arguments replays only the modules prefixed by the manifest name (`ICLCert`). `ICLCertCore` and `IntegerComplexity.*` are never replayed, although they hold `LowerBound`, `theoremC`, `sumsFrom_sound`, `selfFrom_sound` and `lowerBound_of_cube`. The EXP-0006 k = 20 replay listed 6 KPilot modules only. | SOURCE-READ `src/lean/LeanChecker.lean` (`getCurrentModule`, `isPrefixOf`); EXP-0006 README:122 | audit procedure step 4 | `lake env leanchecker ICLCert ICLCertCore IntegerComplexity`. Then assert from the module list that every module in the import closure of `ICLCert.Audit.Pilot` outside `Init`/`Std`/`Lean`/`Lake`/`Mathlib`/`Batteries`/`Aesop`/`Qq`/`ProofWidgets`/`Plausible`/`ImportGraph`/`LeanSearchClient` was replayed. |
| F8 | audit-integrity | The independent-checker exports (`leanexport ICLCert.KPilot.K20 -- kp20_lb`) export the *unpinned* theorem, whose statement is exposed to the A5'' instance swap. | SOURCE-READ EXP-0006 README:124 | audit procedure step 5 | `lake env leanexport ICLCert.Audit.Pilot -- ICLCert.Audit.finalK40 ICLCert.Audit.TargetK40 > k40.ndjson`. Set nanoda's `"pp_declars": ["ICLCert.Audit.finalK40","ICLCert.Audit.TargetK40","IntegerComplexity.LowerBound"]` and diff the printed statements against a golden file. That is an independent statement check by a process that loads no project code. |
| F9 | audit-integrity | EXP-0006 formal-proof-plan §6 step 6 as written ("a separate audit module that imports only `Basic` **and the final module**, `example : LowerBound (2^61 - 1) 127 := …`") is vulnerable to A5''. The final module's instances are visible in that file. Only the implemented design, with the target defined in a module that does not import the proof, is safe. | SOURCE-READ `formal-proof-plan.md` §6.6 | plan text | Correct the text. The target must be *defined* in a module without the proof in its closure, and *compared* out of process. |
| F10 | resource-architecture | `decide +kernel` evaluates twice on failure. After the kernel rejects (false entry, or a kernel heartbeat timeout), `Decide.lean` runs `whnf (decide p)` in `Meta` at default transparency to produce its diagnostic. The diagnostic is lazy but is rendered in batch builds. At k = 61, one bad or timed-out piece can then cost far more than the kernel check (Meta whnf is much slower). | SOURCE-READ `Lean/Elab/Tactic/Decide.lean:117-140`. MEASURED (X3b): the message "proved that the proposition … is false" appears, so Meta re-evaluated it (toy: 0.8 s vs 0.6 s). The k = 61 magnitude is CONJECTURE. | all `decide +kernel` pieces | Run each piece module under `runlimited` with a wall and RSS cap. Alternatively, replace `decide +kernel` by a 10-line term elaborator that builds `of_decide_eq_true (Eq.refl true)`, calls `mkAuxLemma`, and rethrows the kernel error without the Meta fallback (covered by the replay like any meta code). |
| F11 | resource-architecture | The generator emits `set_option maxRecDepth 100000` in sliced modules. With it, the elaborator does not stop a mismatched piece early: memory grew past 6 GB (X4, killed). At the default `maxRecDepth` the elaborator rejects at once (X1). | MEASURED (X1, X4) | `gen_kpilot.py:121` | Scope it: `set_option maxRecDepth 100000 in` only on the slice theorems that need it, never on `_all` chains or joins. Better: drop slices (F13). |
| F12 | cosmetic / ops | `leanchecker --help` and `lean4lean --help` ignore `--help` and start a full replay of every `ICLCert*` module (`leanchecker` ran 20 s until my timeout). `lean4lean` in this toolchain reports "incompatible header" on every 4.35 `.olean`, so it is unusable here. `leanchecker-paranoid` behaves like `leanchecker`. | MEASURED (accidental; `timeout 20 lake env leanchecker --help`) | toolchain `bin/` | Do not count on lean4lean. Do not run these tools with exploratory flags inside the repository. |
| F13 | resource-architecture | Slice `i` of a chunk is stated as `((toL c []).drop 24)…(i times).take 24`. Each slice declaration rebuilds the prefix of `toL c []` from scratch, so a chunk of `n` entries costs about n²/48 list steps across its slices (the kernel shares nothing across declarations). This is small at k = 40 but grows quadratically with chunk size. | SOURCE-READ `gen_kpilot.py:437-448` + kernel semantics; cost CONJECTURE | `Gen/K40/M_0007.lean` | Remove slicing. A `split` node costs nothing, so emit one `kdata_tree` constant per slice (finer leaves) and join with `allB_split` / `Checked.split`. `all_of_take_drop` then becomes unused; no new lemma is needed. |
| F14 | provenance | `Pilot.lean` (k = 30 and 40 against pinned targets) is not in CI. The working-tree CI names `ciFinalK30`, which is not in the committed `CI.lean`. | SOURCE-READ | `ci.yml`, `axioms-ci.txt` | Make sure the CI target that defines `ciFinalK30` is committed together with `axioms-ci.txt`. |

## 3. Experiments (all run as `flock heavy.lock runlimited.py … lake env lean …` from `lean-cert/`)

**X1** (`X1.lean`, imports the built `Gen.K20.Assembly`). Three joins:

- `ctl`: the correct join under `maxHeartbeats 50`. It passed with no error.
- `subst_default`: the right piece replaced by `Gc0000_all`, at default settings. Rejected by the elaborator:
  `maximum recursion depth has been reached`.
- `subst_capped`: the same substitution under `maxHeartbeats 50`. Rejected: `(deterministic) timeout at whnf`.

MEASURE: wall 16.1 s, cpu 15.7 s, peak 3.3 GB.

**X4e** (part of `X4.lean`): `subst_default` under `set_option maxRecDepth 100000`. The run was killed at 6 GB RSS
after 60 s wall.

**X4k / X4c** (kernel only, no elaborator). A command builds the substituted join `Expr` and calls `addDecl`:

```lean
let v := mkAppN (mkConst ``KTree.allB_split) #[f, mkRawNatLit 308, Gc0000, Gc0001, Gc0000_all, Gc0000_all]
addDecl (.thmDecl { name := nm, levelParams := [], type := (GT0.allB f = true), value := v })
```

- Default heartbeats (X4k): killed at 4 GB RSS after 19 s, with no result.
- `set_option maxHeartbeats 1` (X4c): `error: (kernel) deterministic timeout`, 3.2 s total including import.

In 4.35 the kernel check runs asynchronously, so the "accepted in 0 ms" line printed by my command is meaningless.

**X3a / X3b** (Init only):

- `(List.range 3000).all (fun x => decide (x*x < 9000000)) = true := by decide +kernel` passes in 0.6 s.
- The same with bound `8994001` (false only for x = 2999) fails with "Tactic `decide` proved that the proposition …
  is false" in 0.8 s. That wording means the Meta fallback evaluated the proposition a second time (F10).

**X2** (`AuditStmt.lean`, an out-of-process audit; `lake env lean --run AuditStmt.lean ICLCert.CI ICLCert.KPilot.K20 --
ICLCert.Audit.ciFinalK20 ICLCert.Audit.TargetK20 1048575 42`). Output:

```
ICLCert.Audit.ciFinalK20: type==const ICLCert.Audit.TargetK20: true; ICLCert.Audit.TargetK20 value==expected: true; defined in ICLCert.CI / ICLCert.Audit.Target
  axioms (Lean.collectAxioms, uses .olean cache): #[propext, Classical.choice, Quot.sound]
  axioms (own walk): #[Classical.choice, Quot.sound, propext]
IntegerComplexity.LowerBound in IntegerComplexity.Basic   (same for Expr, Expr.eval, Expr.ones)
imports of ICLCert.Audit.Target: #[Init, Init, IntegerComplexity.Basic]
AUDIT OK          (wall 7.4 s, 4.6 GB peak, because it imports the Mathlib closure)
```

Here `expected = mkApp2 (mkConst `IntegerComplexity.LowerBound) (mkNatLit 1048575) (mkNatLit 42)`. This is exactly
the elaborated form of decimal numerals in a file that imports only `Basic` (`OfNat.ofNat Nat n (instOfNatNat n)`).
The script uses `importModules (loadExts := false)`, elaborates nothing from the project, and does not call
`collectAxioms` for its verdict.

## 4. Assembly-completeness criterion (precise, checkable on the `.olean`)

Soundness needs none of this. The criterion guarantees that no declaration other than a leaf piece evaluates table
data.

**Criterion C (opaque-data replay).** Let `D` be the set of constants added by `kdata_tree`/`kdata_list` (identify
them from the manifest and check them in the olean as `defnInfo` of type `KTree` whose value is a closed
constructor/literal term). Let `L` be the leaf piece theorems (proved by `decide +kernel`; their value is an
`_auxLemma` constant or `Checked.mk <auxLemma>`). Build a fresh kernel environment from the imported closure of
`ICLCert.KPilot.Sound` (or `FastSound`), then:

1. add every `d ∈ D` as an **axiom** of the same type (no value);
2. add every routing `split` definition, `G` and `P` unchanged;
3. add every `l ∈ L` as an **axiom** with its stored type. Additionally require that its type mentions exactly one
   `d ∈ D` and has the shape `allB F d = true` or `Checked F d`, with `F` syntactically equal to the table's checker
   term;
4. replay every other declaration of the Assembly and chunk modules (joins, slice chains, `G_all`/`P_all`, the
   `K*.lean` statement) with `Kernel.Environment.addDecl` under a small `maxHeartbeats`.

C holds iff step 4 succeeds. A substituted, missing or duplicated piece, a `by decide +kernel` hidden in a join, or a
wrong pivot fails with a type mismatch, because data cannot be unfolded and the replay has nothing to evaluate. Two
more checks close the coverage question:

- every `d ∈ D` is reachable from `G` or `P` through the routing definitions exactly once;
- every `l ∈ L` is used.

The cost is milliseconds per join, because no data is evaluated. Failure modes:

- the script must enumerate *all* constants of the generated modules, not only the names the linter expects. An
  extra unlisted `theorem` that evaluates data must fail C or be flagged as an unknown constant;
- it trusts the olean reader, like `AxiomCheck`;
- the classification "leaf = value is an aux lemma" must be strict, or a heavy join could be hidden as a "leaf".

**Cheaper guards, by strength:**

1. **`Checked` pieces.** Recommended. `Checked` is an inductive without a value, so the kernel cannot unfold it, and
   `Checked F A ≡ Checked F B` reduces to `A ≡ B`. That unfolds two abbrev tree literals and fails at the first
   differing key. This is not measured by me; EXP-0007 `AsmGuard` tests were cited by `Fast.lean`, but I did not find
   them in the tree.
2. **`set_option maxHeartbeats N` on joins.** MEASURED to work in the kernel (F2).
3. `@[irreducible]`, `seal` and `ReducibilityHints.opaque` do **not** help. The first two are elaborator-only. The
   kernel's `is_delta` unfolds any constant with a value, theorems included, and hints only order the unfolding
   (SOURCE-READ semantics; not separately measured).
4. Making the data `opaque` is impossible, because the leaf pieces must evaluate it.

## 5. Other questions in the brief

**Pinned target.** The `Target` olean is built from a module whose closure is `Init` and `IntegerComplexity.Basic`
(MEASURED, X2), so it is elaborated before any generated module exists in its closure. The kernel compares
`finalK40 : TargetK40` by unfolding to literals. Instances, `OfNat` priorities, `@[csimp]`, `implemented_by`,
`attribute [irreducible]` and simp sets have no effect on kernel defeq, and the Nat GMP extension is keyed to Init
constants that cannot be redefined.

What an imported module *can* still do inside `Pilot.lean`:

- register syntax or macros, e.g. `syntax "TargetK40" : term` plus `macro_rules`, or a `command_elab` for `theorem`,
  so that the text `theorem finalK40 : TargetK40 := kp40_lb` produces a different declaration;
- replace `#print axioms`;
- add `finalK40` without the kernel.

The defence is out of process: replay (F7) plus the X2-style check of the olean (`type == const Target…`, the value
of `Target…`, the imports of `Target`). This is CONJECTURE, not built: the macro attack is standard Lean
extensibility.

**`kdata_tree`.** It uses `liftCoreM addDecl`, so it is kernel-checked unless `debug.skipKernelTC` is set
(`AddDecl.lean:25`). `hints := .abbrev` affects only unfolding order. There is no bypass in the source, but the
interpreter runs Load's IR, not its source. Replay covers its constants: `leanchecker` replays every constant stored
in the module's olean parts, including `addDecl`'d ones and the `_auxLemma`s. `realizeConst` adds realised constants
with `skipKernelTC` (`Environment.lean:2717`) and type-checks them later; replay re-checks these too.
`leanchecker` does **not** check axioms, statements, IR or environment extensions.

**Exact axiom set.** For `finalK*`, `kp*_lb`, `kcert_sound` and `kcertF_sound`: exactly `{propext, Classical.choice,
Quot.sound}` (MEASURED for `ciFinalK20`). Enforce it with `AxiomCheck.lean` (body walk) plus F5. Run the check on
the same olean set that `leanchecker` replayed, in the same job, and also through nanoda's
`permitted_axioms` + `unpermitted_axiom_hard_error: true` on the export of the pinned theorem (F8).

**Replay commands (4.35).**

```
lake env leanchecker ICLCert ICLCertCore IntegerComplexity
lake env leanchecker --fresh ICLCert.Audit.Pilot      # whole closure incl. Mathlib; expensive
lake env leanexport ICLCert.Audit.Pilot -- ICLCert.Audit.finalK40 ICLCert.Audit.TargetK40 > k40.ndjson
nanoda_bin cfg.json      # cfg: export_file_path, permitted_axioms [3], unpermitted_axiom_hard_error true,
                         #      nat_extension true, string_extension true, pp_declars [...]
con-leche --verified k40.ndjson                       # also: con-ron (same CLI)
lake env leanchecker --from-export k40.ndjson         # Lean kernel on the export
```

All of these are already in the toolchain's `bin/` (MEASURED listing; nanoda 0.4.19, leanexport 3.1.0). No cargo
build is needed: `cargo` exists, but I did not try any network installation. `lean4lean` is unusable (F12).

**Performance and which lemmas each change touches.**

| Change | Lemmas to re-prove |
|---|---|
| Skip Selfridge on a table hit (`lbF`) | Already done; it touches only `lbF_sound` and `claims_validF`. It is complete only because the generator raises `j` to `jcube(m)`: an entry with `j < jcube` would make `lbF` weaker. That is a completeness condition, not a soundness one. |
| Lazy per-pair `prodsK` | Only `prodsK_sound`. |
| Removing slices | Nothing. |
| A `Checked` wrapper | Done (`Checked.split`, `kcertF_sound`). |

`import Lean`: every Data module imports `Load`, which imports `Lean`, so every chunk module loads the `Lean`
`.olean`s, and every module that imports `Sound` also loads Mathlib's LucasPrimality closure. The X2 process peaked
at 4.6 GB, and X1 at 3.3 GB, mostly mmapped imports. At thousands of modules this is a fixed per-module cost
(CONJECTURE: about 1–3 s and shared pages). Options:

- move the loader into a separate build step that writes the data constants into one or a few Data modules, so that
  check modules import Data only;
- make `Core`/`Fast` independent of Mathlib (they already are), and import `Sound` only in `Assembly`.

`M_0007` currently imports `Sound` just for `all_of_take_drop`. Removing slices (F13) removes that import.

## 6. Checked and found no problem

- `kcert_sound` and `kcertF_sound` statements: they quantify over all trees, and `N` and `B` come only from the
  hand-written statement.
- `allB_split` and `Checked.split` (exact `mem_toL` iff, including `split` nodes and duplicates).
- `all_of_take_drop`, and the chain shape in `M_0007` (last slice has no `take`).
- `claims_valid` and `primes_valid` lookups are guarded `< m` and `< p`.
- `finalOK` uses `N + 1`, so all entries are visible.
- In `Pilot`, name resolution of `TargetK40` inside `namespace ICLCert.Audit` picks the innermost namespace.
- `kdata_tree` source contains no kernel bypass.
- `decide +kernel` produces a single `mkAuxLemma` (type-cached per module), so a successful piece is not evaluated
  twice.

## 7. Open questions

- Is the `Checked` mismatch actually fast in both the elaborator and the kernel when two leaves share a long common
  prefix, or when `F` differs (`claimChk` vs `claimChkF`)? Comparing the open lambda bodies may unfold `G`. Not
  measured.
- Do Lean 4.35 `module`-system private imports (`meta import Lean`) avoid loading `Lean` in downstream check
  modules? CONJECTURE; it needs a toy measurement.
- What do nanoda and con-leche cost on a k = 40 export of the pinned theorem? Not run (budget).
- Why does `Target`'s olean header list `Init` twice? Harmless, but the X2-style check should compare *sets*.

## Round 2

Scope: commits `c7c857e` and `43d5c6f` (`AxiomCheck.lean`, `closure.py`, `audit_pilot.sh`, `TRUSTED.sha256`,
`Fast*.lean`, the hardened `Load.lean`, the K40F cost layout), the K40 audit logs in `/tmp/claude-0/audit-k40/`, and the
adversarial and perf reports. Lean CPU used in round 2: 0. The heavy lock stayed busy, and two `flock -w 30` attempts
failed, so the nanoda negative control below was **not run**. Everything else here is source-read, or Python over
existing files.

### R2 findings

| ID | Severity | Claim | Evidence | Fix |
|---|---|---|---|---|
| R2-1 | audit-integrity | **AxiomCheck closes F4 and F5's value check, but it pins only the module of `IntegerComplexity.LowerBound`, not its definition.** A weakened `LowerBound`/`Expr.eval`/`Expr.ones` in a `Basic.olean` gets past every audit step. It is kernel-consistent, so `leanchecker` accepts it. The export is taken from the same oleans, so nanoda accepts it. `TRUSTED.sha256` hashes sources, not oleans. The ways in are a forged or stale olean, or ADV-4 shadowing through a dependency lib directory, which `rm -rf .lake/build` (audit step 2) does not clean. | SOURCE-READ `AxiomCheck.lean:checkTarget`, `audit_pilot.sh` step 2; ADV-4 (adversarial, MEASURED) | (a) In AxiomCheck, compare the `type`/`value` `Expr` of `LowerBound`, `Expr`, its constructors, `Expr.eval` and `Expr.ones` against a committed golden dump (`toString` of the `Expr`, which is deterministic for a fixed toolchain). (b) For every loaded project module, print the olean path resolved via `findOLean` and its SHA-256. Fail if it is not under `lean-cert/.lake/build/lib/lean`, or if the same module name also exists in another search-path entry (the ADV-4 check). Record the hashes before step 5 and after step 7. |
| R2-2 | audit-integrity | **AxiomCheck cannot be made to lie through environment extensions**, because it reads only `env.find?`, which comes from the olean constant arrays, and the module headers. `importModules` with default `loadExts := false` and no plugins runs no user `initialize`. Built-in extensions such as the `exportedAxiomsExt` cache are loaded but not consulted. It *can* be fooled by a forged olean. That case is covered only when `leanchecker` replays the **same files**, so TOCTOU between steps matters (see the hashing in R2-1b). | SOURCE-READ `AxiomCheck.lean`, `Lean/Environment.lean:importModules` | As R2-1b. |
| R2-3 | audit-integrity | **`closure.py` silently drops imports.** Its regex `\s*import\s+(\S+)\s*$` does not match `import A B` (several modules on one line), `public import X`, or `import X -- comment`. Such modules are skipped: they are not replayed and the script raises no error. | MEASURED (Python on the regex: `import A.B C.D` → False, `public import X` → False, `  import X -- c` → False) | Take the closure from Lean itself: `importModules [AUDIT]`, then `env.header.moduleNames` filtered to modules whose `.lean` lies under `lean-cert/`. Or make `closure.py` fail on any line that starts with `import`/`public`/`meta`/`private` and is not of the single-module form. |
| R2-4 | coverage (minor) | AxiomCheck checks `ICLCert.K.kcertF_sound`, but `FastSound` is not in the `leanchecker` closure of `ICLCert.Audit.Pilot` (32 modules, none of them FastSound; MEASURED). It is not on `finalK40`'s path, but a K61 run on `kcertF_sound` must use `closure.py <final module>`. | MEASURED (`closure.py ICLCert.Audit.Pilot`) | Run `closure.py` on every module given to AxiomCheck. |
| R2-5 | assessment | **Per-module `leanchecker` gives the same coverage as one process.** `checkOlean` in non-fresh mode already runs one `replayFromImports m` task per module. Each task loads that module's imports from oleans and replays only the module's own constants, which is also why 32 parallel tasks reached 9.4 GB. Running one module per process executes the same function sequentially. Neither form replays `Init`/`Lean`/`Mathlib`; nanoda covers those. Conditions: the module list must be complete (R2-3), and the olean files must not change between the 32 runs (R2-1b). | SOURCE-READ `src/lean/LeanChecker.lean:checkOlean/replayFromImports` | — |
| R2-6 | assessment | **nanoda's printer error does not weaken the axiom check for this export.** I scanned `/tmp/claude-0/audit-k40/export.ndjson` independently. It holds 3 axiom records, `propext`, `Quot.sound` and `Classical.choice`, plus 331 inductives, 2591 defs (all `safe`), 4839 theorems, 2 opaques and 4 quot records. No unpermitted axiom is present, so the hard error could not have triggered. "Unable to print axioms" is a pretty-printer failure (no `pp_declars` were configured), and nanoda exited with rc 0 after "Checked 8490 declarations with no typechecker errors". What this run does **not** show is that this nanoda build really aborts on an unpermitted axiom: `audit_pilot.sh` has no nanoda negative control. | MEASURED (Python scan of the export) | Add the Python export scan (a few lines; it parses `in`/`str` name records and `axiom` records) as a mandatory step independent of nanoda. Add the control `leanexport ICLCert.Test.NegAxiom -- ICLCert.Test.NegAxiom.bad_lb`, which nanoda must **reject** (tiny export, seconds). Not run here because the lock was busy. |
| R2-7 | resource-architecture | **`Checked` + `maxHeartbeats 400` on joins.** Heartbeats count small allocations (`lean_inc_heartbeat`, `lean.h:490-524`), not time. A `Checked.split` join's cost does not depend on table size: the arguments are constants, and the kernel compares their types syntactically and unfolds one routing definition. 400 (×1000 allocations) is therefore as safe at K61 as at K40 (CONJECTURE, strong). **Not shown:** that the kernel's count is per declaration rather than cumulative per thread. The C++ side is not in the toolchain, so I could not read it. X1 is indirect evidence for per-declaration counting: a join under a cap of 50 passed after a Mathlib-closure import. No cost-layout Assembly (K30F/K40F, about 300 joins in one file under one `set_option`) has been built yet: there are no `.olean`s under `Gen/` for K30F/K40F. If counting were cumulative, the failure would be a false alarm, not a soundness hole. | SOURCE-READ; MEASURED (absence of the K*F oleans) | Build `Gen/K30F/Assembly` as the positive control. If it passes, the last joins in the file prove the count is per declaration. Keep the AsmNew negative control. |
| R2-8 | soundness check | **`FastSound.lean`: no problem found.** `lbF_sound` uses the table only for keys `< bound` and Selfridge otherwise. `claims_validF` is the same induction as before. `kcertF_sound` combines `Checked.ok` with the *old* `finalOK`/`lbK`, which is still sound because it needs only `GValid`. Completeness depends on the generator raising `j` to `jcube(m)`, which the cube branch of `claimChkF` then accepts. | SOURCE-READ | — |
| R2-9 | assessment | **The loader hardening** (path whitelist, mandatory guard, canonical decimals, sorted keys) narrows what a data module can do, but has no effect on soundness. A symlinked data path is still followed. That is harmless, because the content is pinned by FNV and SHA256SUMS. | SOURCE-READ | — |
| R2-10 | closure of F6 | `audit_pilot.sh` step 8 now has controls that isolate each check: `kp40_lb:=TargetK40` (clean axioms, wrong type) and `TargetK40=N/(B+1)`. Both were rejected in the K40 run (`summary.txt`). F6 is resolved for the audit script. CI should run the same two controls. | MEASURED (log read) | Copy both controls into `ci.yml`. |

### Disagreements and corrections

- **My F1 magnitude (correction).** The perf report (P9) is right that `runlimited.py` PSS and RSS include shared
  mmapped oleans. With the same imports, X4c peaked at 2.7 GB, so the *anonymous* growth in X4k was about 1.3 GB in
  19 s, not 4 GB. It was still growing. The qualitative finding stands, and the primary's AsmOldNoLimit run (killed at
  7 GB) confirms it. **Resolved.**
- **Perf, import-Lean.** I accept the measured figures, ≈ 0.1 GB physical and ≈ 0.8 s per process, in place of my
  round-1 CONJECTURE of 1–3 s. One caveat: page cache was warm. A cold-cache K61 build reads the `Lean` oleans once,
  and that is shared afterwards, so the conclusion does not change. **Resolved.**
- **ADV-1 (agree, measured by them; my round-1 CONJECTURE).** AxiomCheck's `C:=T` check catches it, because the
  statement is compared in the olean, not in the elaborated text. ADV-1 also implies that every in-file
  `#print axioms` and `theorem … : Target…` line in CI/Pilot is decoration and must not be cited as evidence.
  **Resolved by AxiomCheck.**
- **ADV-4 (agree, extend).** The primary's AxiomCheck does not perform the adversarial auditor's SHADOWED check. A
  shadowed `Target.olean` is caught by the value check. A shadowed `Basic.olean` is caught by nothing (R2-1).
  **Open.**
- **Primary: "leanchecker on the CI closure" equals "every project module".** It holds only if `closure.py` is
  complete, and it is not robust (R2-3). **Open.**
- **Primary: nanoda "PASS".** Valid for this export by my independent scan (R2-6). Unproven as a general guard
  without a nanoda negative control. **Partly open.**
- **con-leche.** It was killed at more than 9 GB in 200 s. The CPU figure of 1.1 s is a limiter artefact, the same
  pattern as my X4 runs. Until the `--jobs=1` re-run finishes, the K40 audit has only **one** independent kernel
  (nanoda). Do not report K40 as "re-checked by two external checkers". **Open.**
