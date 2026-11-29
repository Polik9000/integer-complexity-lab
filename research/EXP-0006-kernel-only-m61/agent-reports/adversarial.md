# EXP-0006 — adversarial review of a split / kernel-only lower-bound proof

Role: adversarial. Toolchain: Lean 4.35.0 (`ELAN_HOME/toolchains/leanprover--lean4---v4.35.0`).
Scratch files: `SCRATCH/agentwork/adversarial/` (attack sources in `src/`, oleans and exports in `out/`,
standalone auditor `AxAudit.lean`, batch log `batch1.log`). Nothing in the repository was edited.
CPU used for experiments: about 45 s in total (every run below is a MEASURE line from `runlimited.py`; most runs took
0.2 to 3.4 s wall, peak RSS 3.5 GB or less).

## 0. Summary of measured findings

| # | Attack (all tested on tiny core or `import Lean` files) | `#print axioms` | `leanchecker` | external (`leanexport` + `nanoda_bin` / `con-leche`) | standalone body-walking auditor |
|---|---|---|---|---|---|
| A1 | `set_option debug.skipKernelTC true in #eval … addDecl` of `Eq.refl 4 : 4 = 5` | **clean ("no axioms")** | **rejects** | (not run; same as A2) | — |
| A2 | `Environment.addDeclCore … (doCheck := false)` then `setEnv`; proves `False`. No option set, `lean` rc=0 | **clean** | **rejects** | nanoda **rejects** (`assertion failed: def_eq`), con-leche **rejects** (`type mismatch in theorem bad2`), `leanchecker --from-export` **rejects** | — |
| A3 | `@[implemented_by fakeF]` + `native_decide` proves `False` | flags `f_true._native.native_decide.ax_1_1` | **accepts** | nanoda rejects (axiom not found), con-leche rejects ("non-standard axiom") | flags it |
| A4 | custom `axiom`, `sorry` | flags `myAx`, `sorryAx` | **accepts** | rejects (axiom not whitelisted) | flags it |
| A5 | imported module declares global `instance (priority := high) evilSub : HSub Nat Nat Nat := ⟨fun _ _ => 4⟩`; target theorem then "proves" `LowerBound (2 ^ 61 - 1) 127` of a predicate that is false at the real N | clean | accepts | both **accept** (the theorem is genuinely proven, of a different statement) | accepts the axioms. The raw `Expr` shows `evilSub` |
| A5' | naive audit file `example : IC.LowerBound (2 ^ 61 - 1) 127 := IC.lb_target` (imports the attack module) | — | — | — | **passes (fooled)**. `#check` prints the same text. Only `pp.all`, or restating with the literal `2305843009213693951`, exposes it |
| A6 | imported module installs `@[command_elab Lean.Parser.Command.printAxioms]` that always prints "does not depend on any axioms"; theorem uses `axiom evil : False` | **forged: prints "does not depend on any axioms"** | accepts (an axiom is legal for leanchecker) | con-leche rejects ("non-standard axiom (evil)"); nanoda with whitelist rejects | flags `evil` |
| A7 | **no trace in the source**: `lean -Ddebug.skipKernelTC=true` (equivalently a lakefile `leanOptions`/`moreLeanArgs` entry) with `decide +kernel` on the false `(2^61-1) % 3 = 0`, then `False` | **reports only `[propext]`** | **rejects** (`while replaying declaration 'bad7._proof_1_1': (kernel) application type mismatch`) | (not run) | **passes (fooled)**. Only a kernel re-check catches it |
| A9a | `@[implemented_by]` with `decide +kernel` | — | — | — | the kernel ignores it: the false claim is rejected at elaboration |
| A9b | `@[extern]` on a def with `decide +kernel` | — | — | — | the kernel uses the Lean body: rejected |
| A9c | `partial def` with `decide +kernel` | — | — | — | opaque, "failed to reduce": rejected (not unsound) |
| A9d | `unsafe def` used in a theorem | — | — | — | `(kernel) invalid declaration, it uses unsafe declaration` |
| G | positive control `(2^61-1) % 7 = 1 := by decide +kernel` | no axioms | accepts | nanoda "Checked 232 declarations with no errors", con-leche "accepted 181 declarations" | ok |

All rows are MEASURED. The commands are in Section 5.

Main consequences:
1. **`#print axioms` is not an audit by itself.** It misses kernel bypasses (A1, A2, A7) and can be forged by any
   imported module (A6). In 4.35 it is also computed from **per-module axiom tables cached inside the `.olean`**
   (`Lean/Util/CollectAxioms.lean`, `exportedAxiomsExt`: "Downstream modules look up pre-computed entries for
   imported declarations, so axiom collection never crosses module boundaries"). This was read in the source; it is
   not exploited here. So an `.olean` whose bytes were tampered with, or a stale or cached `.olean`, can lie to a
   downstream `#print axioms`. Status: source-read, CONJECTURE that a byte-edit exploit works.
2. **`leanchecker` replays the kernel check**, and so catches A1, A2 and A7. It does **not** check axioms or the
   statement (A3, A4, A5, A6 pass it). See `src/lean/LeanChecker.lean`: it is "simply a tool to detect environment
   hacking". Without `--fresh`, it replays only the constants of the named modules on top of imported oleans, so
   every module in the closure must be in the target set. It reads the oleans itself and does not elaborate any user
   syntax (source-read).
3. **The external route works and is cheap**: `leanexport <Mod> -- <thm>` exports only the dependency closure of the
   theorem (189 to 10,860 lines here). `nanoda_bin` (with a whitelist of the 3 axioms) and `con-leche` re-check the
   closure from scratch and reject every unpermitted axiom, including the 4.35 native_decide axiom, whatever its
   name. MEASURED.
4. **In 4.35, `native_decide` no longer uses `Lean.ofReduceBool`.** `Lean/Meta/Native.lean` adds a fresh `axiomDecl`
   named `<decl>._native.native_decide.ax_N_M`, and `grep -r ofReduceBool` over `src/lean/Init` finds nothing (source
   + MEASURED in A3). So **any blacklist audit ("grep for ofReduceBool/sorryAx") is wrong**. Only an exact whitelist
   `{propext, Classical.choice, Quot.sound}` is sound.
5. **No tool checks the statement for you.** nanoda's `pp_options.all` output for A5 *omits the instance argument*
   (it printed `@HSub.hSub.{0 0 0} (@HPow.hPow …) …` without `evilSub`, MEASURED). So even an independent pretty
   printer is not a statement check. The statement must be pinned by a reference whose elaboration the attacker
   cannot influence (Section 3, step 4).

## 1. Threat model

- **Malicious producer** of the certificate data, of the generated `.lean` data files, of any generator script, and
  possibly of the oleans (cache) and the lakefile.
- **Honest but sloppy engineer** writing the split architecture (checkpoint lemmas, glue, soundness).
- **Trusted**: the Lean 4.35.0 kernel (C++) including the GMP `Nat` extension, the OS, and at least one independent
  checker (nanoda / con-leche) with its own Nat support. Also trusted: the human-readable definitions in
  `IntegerComplexity/Basic.lean` at a pinned commit (`Expr`, `eval`, `ones`, `LowerBound`), and the reference
  statement written by us.

Key structural fact. Once the final theorem's type is pinned (step 4), and the kernel has re-checked the whole
closure with only the 3 standard axioms, **nothing in the data, checkpoints, DAG, fuel or parser needs auditing for
soundness**. The kernel forces every inference. Those aspects only affect whether the proof *builds*. So the audit
must concentrate on four questions:
(i) Was the kernel really run on every declaration in the closure?
(ii) Which axioms are in the closure?
(iii) Is the final type exactly the intended proposition, with the intended definitions?
(iv) Was the checked artifact built from the reviewed source?

## 2. Attack catalogue (requested categories a to g)

Notation. "PA" = `#print axioms` in a downstream file. "LC" = `leanchecker` on all modules. "EXT" =
`leanexport` + nanoda/con-leche with a whitelist. "STMT" = the pinned-statement check of Section 3, step 4.
"SRC" = review of the source and build configuration.

### (a) False claim in the data
- a1. A wrong lower bound `C m j` with `‖m‖ ≤ j`, a forged Pratt record, a wrong factorisation, a wrong divisor list.
  With a kernel-checked soundness theorem (`checkCert_sound` or its split analogue), a false claim makes the Boolean
  check evaluate to `false`. The kernel then rejects the `decide`/`rfl` step. **Not an attack on soundness.** It
  needs no audit beyond (i) to (iv). PROVEN modulo the soundness theorem (`ICLCert/Sound.lean`, kernel-checked).
- a2. The data producer uses the parser as the attack surface: `parse` is unverified, but soundness holds for every
  record list (README of `Data.lean`). Same conclusion.
- a3. Sloppy engineer: the per-chunk checker trusts an "imported table" or initial state `s₀` given as data, with
  `Valid s₀` taken as a **hypothesis** or an `axiom`. Caught by STMT (the final type would carry the hypothesis)
  or by EXT/PA (an axiom). The required check: the initial state must be `State.init` (empty), or its validity must be
  a *theorem* in the closure.

### (b) Hidden trust in the proof
- b1. `native_decide` on a hard chunk ("just this one"). Its axiom appears under a generated name (A3). Caught by
  whitelist PA/EXT. Not caught by LC.
- b2. `sorry`, a custom `axiom`, `Lean.trustCompiler`. Caught by whitelist PA/EXT. Not caught by LC (A4).
- b3. `implemented_by` / `@[extern]` / `csimp`. These are irrelevant to the kernel: the kernel uses the Lean body
  (A9a, A9b MEASURED). They matter only together with native_decide (b1) or `#eval`. Danger for *data
  generation*: if the generator is a Lean `#eval` over a function with `implemented_by`, the data could be wrong. But
  by (a) wrong data cannot produce a false theorem.
- b4. `unsafe`: the kernel rejects use in a safe declaration (A9d MEASURED). Only reachable via kernel bypass (c.f. g).
- b5. `opaque` / `partial`: the kernel cannot unfold them, so the proof gets stuck (A9c) rather than unsound. An
  `opaque` whose *property* is postulated needs an axiom, which b2 catches.
- b6. Kernel bypass via metaprogram: `addDeclWithoutChecking` (public, `Lean/Environment.lean:307`),
  `Environment.addDeclCore (doCheck := false)` (A2), `set_option debug.skipKernelTC` (A1), or `realizeConst` paths.
  These leave **no trace in PA**. Caught by LC and EXT. A generated `.lean` file can contain such an `#eval`/`run_cmd`
  among megabytes of data. SRC grep is a helpful defence in depth, but not sufficient (macros can hide it).
- b7. Stronger in-process attacks: a `precompileModules` shared library, or an `initialize` block, runs native code
  inside the `lean` process that imports it. In principle it can patch kernel memory, the environment or the message
  log. UNVERIFIED (not attempted). Only a **separate process that does not load that code** catches it. leanchecker
  does not call `enableInitializersExecution` (source-read of `LeanChecker.lean`; whether `importModulesCore` runs
  `[init]` code without it is UNVERIFIED). nanoda and con-leche read only the export, so they are immune (except to
  the `leanexport` step, see g6).

### (c) Subtly different statement
- c1. Shadowed `LowerBound` through `open ICLCert` or a local `def LowerBound`, or a homoglyph name. Caught by STMT
  (fully qualified constant compared structurally).
- c2. Global instance override in an imported module (A5, MEASURED: fools `#check` and a naive restating `example`).
  Possible targets: `HSub Nat`, `HPow Nat`, `OfNat Nat`, `LE Nat`. Caught by STMT if the reference is elaborated in a
  module that does **not** import attacker code. The kernel then checks the proof against the reference
  *definitionally*. Restating with the decimal literal also caught A5 in practice (MEASURED). But the literal itself
  goes through `OfNat`, so the robust form is the clean reference module.
- c3. Local or global `notation`, `macro`, `macro_rules`, or a `command_elab` overriding `theorem`, `#print`,
  `example` or `#check` (A6 MEASURED for `#print axioms`). Caught only by checks that do not elaborate user syntax:
  EXT, or a standalone `lean --run` auditor reading the environment.
- c4. Wrong N: `2^61 - 1` versus `2^(61-1)`, `2^61 - 1` in `Int`, `Nat` truncated subtraction (harmless here since
  2^61 ≥ 1), a `127` versus `126` off-by-one (`LowerBound N 127` means ‖N‖ ≥ 127 = "> 126"). Caught by STMT with a
  reference written once, by hand, as `LowerBound 2305843009213693951 127`. Plus a one-line kernel lemma
  `2^61 - 1 = 2305843009213693951` in the clean module.
- c5. A different `IntegerComplexity` package copy. `lean-cert/IntegerComplexity/` is declared an "unchanged copy"
  of `lean/IntegerComplexity/`. A modified copy (e.g. `ones (mul a b) = a.ones + b.ones - 1`, or `eval` with a
  different base case) changes the meaning silently. Caught only by SRC: a byte-equal diff (or SHA-256) of `Basic.lean`
  against the reviewed commit, *plus* a structural check that the `IntegerComplexity.LowerBound`/`Expr`/`eval`/`ones`
  constants in the export are the ones from that file (EXT pretty-prints them; compare with the reference export of a
  clean build of `Basic.lean` alone).
- c6. Extra hypotheses or universes: `theorem lb [Fact …] : LowerBound N 127`, or `theorem lb (h : chunk_17_ok) : …`.
  Caught by STMT (type must be *exactly* the reference constant, no binders).

### (d) Checkpoint forgery, skipping, reordering, wrong state (architecture A)
Typical design: `theorem step_i : runChunk s_i c_i = some s_{i+1}` with `s_i` closed constants, plus glue
`run_append`, plus a final `lb s_final N ≥ 127`.
- d1. Forged checkpoint `s_{i+1}`: if `step_i` is kernel-checked, the equation holds definitionally, whatever the
  data. A forged state just makes `step_i` fail to check. **Not a soundness attack.**
- d2. Skipped chunk or reordering: the glue must chain `step_0 … step_{n-1}` by rewriting. A missing link leaves a
  type mismatch. If the engineer "patches" a missing link with an `axiom` or `sorry`, PA/EXT catches it. If the patch
  is a hypothesis, STMT catches it. Reordering is harmless if every step is checked: the soundness invariant `Valid`
  is preserved per step, regardless of order. A sloppy invariant that depends on order would make the glue proof
  fail.
- d3. Checked against a different state: `step_i` mentions `s_i'` (a differently named constant with different
  content) while the glue uses `s_i`. The kernel identifies constants by name and checks defeq. A mismatch fails, or
  needs a defeq proof which the kernel checks. **Not a soundness attack.**
- d4. Defeq-by-unfolding cheat: the engineer defines `s_{i+1} := (runChunk s_i c_i).get!`. Then `step_i` is
  trivial, and the real work silently moves into the final `decide`, which re-runs everything. This is a
  **performance/feasibility** trap, not unsound. The audit should check that checkpoints are literal data (the
  `Expr` of `s_{i+1}` contains no `runChunk`), otherwise the per-declaration memory measurements are meaningless.
- d5. Kernel check deferred or skipped for chunk theorems through Lean's async elaboration: kernel errors are
  reported as errors (A1/A2 show that *bypasses* do not error at all). So "the build succeeded" is **not** evidence
  (A1, A2, A7 built with rc=0, MEASURED). LC/EXT is the evidence.

### (e) A lookup returns a value that was never verified (architecture B / DAG)
- e1. `find?` on the trie returns a claim never inserted (a trie corruption, or a hash-based map without a
  soundness lemma). Sound only if the lookup has a kernel-checked lemma `find? t k = some v → P k v` from
  `Valid P t`. The current `find?_sound` has this form. A sloppy engineer might use `Std.HashMap` or `Array`
  lookups with `get!` and an `Inhabited` default. A default value of a lower bound (e.g. 0) is harmless only if a
  wrong default *weakens* the bound. Caught by: the soundness proof fails to typecheck. Otherwise the engineer must
  add an axiom or hypothesis, which PA/EXT/STMT catches.
- e2. Per-claim theorems `claim_m : LowerBound m j` that cite `claim_d` for divisors. The kernel checks each
  citation's type. A missing dependency cannot be faked without an axiom. A dependency *cycle* is impossible in
  Lean's environment (declarations are ordered).
- e3. "Claim tables" given as a `def table : List (Nat × Nat)` together with an *assumed* `∀ (m,j) ∈ table,
  LowerBound m (j+1)`. This must be a theorem. Caught by PA/EXT (axiom) or STMT (hypothesis).

### (f) Fuel and termination tricks
- f1. Out-of-fuel returns `true` (e.g. `tdLoop` returning "prime" when fuel runs out). The soundness lemma would then
  be false, so it cannot be kernel-proved without an axiom or sorry. Caught by PA/EXT. With an honest soundness
  proof, insufficient fuel can only cause a *false* result, as the current design states.
- f2. `partial def` / `decreasing_by sorry` / `termination_by` with `sorry`: shows `sorryAx` (whitelist). A
  `partial def` is opaque and blocks evaluation (A9c).
- f3. Well-founded recursion in kernel evaluation: it does not reduce well, or uses `Acc.rec` with propext in
  defeq. This is a performance issue, not a soundness issue.

### (g) Build-system tricks
- g1. `debug.skipKernelTC` set through a lakefile (`leanOptions`, `moreLeanArgs`) or `-D` on the command line: no
  trace in the `.lean` files and no trace in PA (A7 MEASURED: `oops7 : False` reported as depending only on
  `[propext]`). Caught by LC (MEASURED) and EXT. SRC: inspect `lakefile.toml` and the exact build command.
- g2. A stale `.olean`: data or source changed after the build. Also, `include_str` data dependencies may not be
  traced by Lake (UNVERIFIED). Defence: clean checkout, delete `.lake/build`, rebuild, and record hashes of the
  sources and data.
- g3. Downloaded oleans or a cache (e.g. `lake exe cache get`, or a tarball from the producer). The olean can
  contain anything, including a forged axiom cache (point 1 of Section 0). Defence: build the project's own modules
  locally from source. EXT checks the closure from the export regardless of the oleans' history, *provided the
  export is produced from the same oleans whose module is being audited*. Mathlib oleans from cache are acceptable
  only because EXT re-checks the Mathlib declarations in the closure too.
- g4. `precompileModules = true` (already set for `ICLCertCore`): it loads a native shared library into every
  `lean` process importing the module. That is irrelevant to kernel soundness, but it is an in-process
  code-execution channel (b7). For the kernel-only proof, the final audit should build a variant **without**
  `precompileModules`, or rely only on out-of-process checkers.
- g5. A module that is not actually built or imported: the final theorem lives in module X, but `lake build` default
  targets do not include X, so an old `X.olean` is used. Or the audit file imports a different module that
  re-exports a theorem with the same short name. Defence: audit by fully qualified constant name, and build the target
  explicitly (`lake build ICLCert.M61.Kernel`).
- g6. Trust in `leanexport` itself: an exporter bug or an in-process compromise could omit declarations. nanoda and
  con-leche fail on any reference to a declaration that was not exported ("declaration not found in infer_const",
  MEASURED in A3/A4/A6). So omission makes the check fail, not pass. An exporter that *substitutes* declarations
  would be needed to fool them. Cross-check with LC (which reads the oleans directly) to cover this.
- g7. `lean4lean` in this toolchain failed with `incompatible header` on 4.35 oleans (MEASURED). Do not rely on it
  without rebuilding it. `leanchecker-paranoid` exists and rejected A2 (MEASURED). Its exact extra checks are
  UNVERIFIED.
- g8. Toolchain substitution: `lean-toolchain` changed to a fork, or `elan` overrides. Defence: record
  `lean --version` and the githash (export metadata showed githash `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`,
  version 4.35.0), and the toolchain binaries' SHA-256.

## 3. Final-audit checklist (what EXP-0006 must run before any `FORMALLY VERIFIED` claim)

Let `M` = the module with the final theorem (e.g. `ICLCert.M61.Kernel`), and `T` = its fully qualified name.

1. **Clean provenance.** Use a fresh clone at commit `C`:
   - `git status --porcelain` must be empty.
   - Record `sha256sum` of every `*.lean` file, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` and every
     data file used by `include_str`.
   - `diff -r lean/IntegerComplexity/Basic.lean lean-cert/IntegerComplexity/Basic.lean` must be empty (c5).
   - Record `lean --version` and `sha256sum $(which lean leanchecker nanoda_bin con-leche leanexport)`.
2. **Configuration review (SRC).**
   - `grep -nE 'skipKernelTC|leanOptions|moreLeanArgs|moreServerArgs|precompileModules|extern|plugin' lakefile.toml`
     must show only reviewed entries. For the audit build, do not use `precompileModules`.
   - `grep -rnE 'skipKernelTC|addDeclWithoutChecking|addDeclCore|doCheck|setEnv|modifyEnv|run_cmd|run_elab|#eval|initialize|implemented_by|extern|unsafe|native_decide|sorry|axiom|opaque|macro|notation|elab|instance \(priority' --include=*.lean ICLCert ICLCertCore.lean IntegerComplexity`
     Every hit must be explained. Generated data files must contain only data definitions: check with a strict
     line-format regex over the generated `.lean` files (e.g. only `def sNNN : String := include_str "…"` or literal
     lists).
3. **Build from scratch.** Run `rm -rf .lake/build && lake build M`, with no `-D` options and the plain lakefile. Log
   the exit code and time. A build success alone proves nothing (A1, A2, A7).
4. **Pin the statement in a clean module.** Create `Audit/Statement.lean`. It must import **only**
   `IntegerComplexity.Basic`, and it contains:
   ```lean
   def Audit.N : Nat := 2305843009213693951
   theorem Audit.N_eq : (2 ^ 61 - 1 : Nat) = Audit.N := by decide +kernel  -- or rfl
   def Audit.Target : Prop := IntegerComplexity.LowerBound 2305843009213693951 127
   ```
   Then create `Audit/Final.lean`, which imports `Audit.Statement` and `M`, and contains:
   `theorem Audit.final : Audit.Target := T`.
   The kernel checks `T`'s type against `Target` up to definitional equality. A wrong instance or definition makes
   it fail (A5 failed this way, MEASURED). Do not trust the *text* of `Final.lean`: an attacker macro could rewrite
   it. Steps 5 to 7 check the *result*.
5. **Kernel replay (catches A1, A2, A7, b6, g1).** Run `leanchecker Audit ICLCert ICLCertCore IntegerComplexity`.
   All project modules must be listed (prefix matching). Optionally also run
   `leanchecker --fresh Audit.Final` to replay everything into an empty environment (expensive: includes Mathlib
   in the closure; cost not measured). `leanchecker-paranoid` gives a second run.
6. **Independent external check with a whitelist (catches A2, A3, A4, A6, b1, b2, b7, g3).** Run
   `leanexport Audit.Final -- Audit.final Audit.Target Audit.N_eq > final.ndjson`, record its SHA-256, then:
   - `nanoda_bin cfg.json` with `{"permitted_axioms":["propext","Classical.choice","Quot.sound"],
     "unpermitted_axiom_hard_error":false,"nat_extension":true,"string_extension":true,
     "pp_declars":["Audit.Target","IntegerComplexity.LowerBound","IntegerComplexity.Expr.eval","IntegerComplexity.Expr.ones"],"pp_to_stdout":true}`
     must report "Checked N declarations with no errors".
     The pretty-printed definitions must match `Basic.lean` by eye. nanoda's pp hides instance arguments (MEASURED),
     so it is not the statement check. Step 7 is.
   - `con-leche final.ndjson` must report "accepted … declarations (--verified)", and must not report
     "non-standard axiom".
   - `leanchecker --from-export final.ndjson` gives a third run.
   Memory and time for a k=61 export were not measured. The export of a large kernel proof may itself be large.
7. **Structural statement and axiom check, outside the elaborator (catches A5, A6, c1 to c6).** Run a
   standalone `lean --run` program, or (better) a Python parser of `final.ndjson`. Model it on
   `SCRATCH/agentwork/adversarial/AxAudit.lean`, which walks *bodies* transitively with
   `value? (allowOpaque := true)` and so ignores the cached axiom tables. The program must assert:
   (a) `Audit.final` is a `thmInfo` whose type is exactly `Expr.const Audit.Target []`;
   (b) the value of `Audit.Target` is exactly `IntegerComplexity.LowerBound (OfNat.ofNat Nat 2305843009213693951 (instOfNatNat 2305843009213693951)) (OfNat.ofNat Nat 127 (instOfNatNat 127))`
       (compare the raw `Expr`, not the pretty-printed text);
   (c) the set of axioms reached from `Audit.final` is a subset of `{propext, Classical.choice, Quot.sound}`;
   (d) no constant reached is `unsafe`, and none has `partial` or `implemented_by` *on a path that matters*
       (informational only, because the kernel ignores implemented_by);
   (e) `IntegerComplexity.Expr` (constructors `one`, `add`, `mul`), `Expr.eval`, `Expr.ones` and `LowerBound` have
       values identical to those in an export of a clean, separate build of `Basic.lean` alone.
       A Python `==` on the canonicalised ndjson subtrees is enough for this.
   My `AxAudit.lean` (MEASURED) detected `evil` (A6) and the native_decide axiom (A3). It printed the raw type that
   exposes `evilSub` (A5). As expected, it did **not** detect A7, so steps 5 and 6 remain mandatory.
8. **`#print axioms` is a convenience only.** Run it in `Audit/Final.lean` and record the output, but never use it
   as the sole evidence (A6 forges it; A1, A2, A7 hide from it; olean caches feed it).
9. **Negative controls in the same pipeline.** Run steps 3 to 7 on (i) a mutated certificate (e.g. the existing
   `data/k61mut/chunk_031_root127.txt` or a small k=20 mutation), which must *fail to build*; and (ii) a planted
   `axiom`/`native_decide` variant, which steps 6 and 7 must reject. This shows the audit can fail.
10. **Record** in the experiment README: the commands, the hashes, the toolchain githash, every checker's output,
    runtime and peak RSS. Status `FORMALLY VERIFIED` only if steps 5, 6 and 7 all pass. Steps 1 to 4 are required
    preconditions.

## 4. Weaknesses of this review
- Attacks b7/g4 (in-process native code patching the kernel) were not attempted. Whether `leanchecker` executes
  `[init]` code from imported modules is UNVERIFIED.
- The forged olean axiom cache (point 1) was read in the source, not exploited.
- nanoda and con-leche were tested only on tiny closures (≤ 232 declarations). Their cost on a k=61 kernel proof
  (possibly millions of `Nat` reductions, large `String`/`List` literals) is unknown. The tested con-leche runs in
  `--verified` mode. Its exact Nat/String extension semantics are UNVERIFIED.
- The checklist assumes the 4.35 GMP-accelerated `Nat` kernel extension is trusted (it is in every checker used).
- I did not review Lake's tracing of `include_str` dependencies (g2: UNVERIFIED).

## 5. Reproduction (all under `SCRATCH/agentwork/adversarial`)
```
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin:$PATH; export LEAN_PATH=$PWD/out
lean -o out/AtkN.olean src/AtkN.lean          # N = 1..7; Atk7 with -Ddebug.skipKernelTC=true
lean src/Audit56.lean; lean src/Atk9.lean
leanchecker AtkN
leanexport AtkN -- <thm> > out/AtkN.ndjson
nanoda_bin out/AtkN.nanoda.json ; con-leche out/AtkN.ndjson ; leanchecker --from-export out/AtkN.ndjson
lean --run AxAudit.lean <Mod> <thm>
```
Selected MEASURE lines: `lean -o out/Atk2.olean` wall=0.8s rc=0 (proves `False`, "no axioms"); `leanchecker Atk7`
rc=1 wall=0.4s; `lean --run AxAudit.lean Atk6 bigResult` rc=1 wall=2.6s peak 3533MB; `nanoda_bin out/Good.nanoda.json`
rc=0 wall=0.2s.

## Round 2

Experiment files: `SCRATCH/agentwork/adversarial/r2/` (`src/EvilData.lean`, `src/K61Fake.lean`,
`src/Target.lean`, `src/Final.lean`, `run.sh`, `run2.sh`). These were built against the pilot's existing oleans in
`lean-cert/.lake/build` (read-only; nothing in the repository was edited). CPU used ≈ 15 s.

### R2.1 Concrete break of the pilot's pipeline: a "‖2^61−1‖ ≥ 127" theorem from EMPTY tables (MEASURED)
I imitated one generated data module (`Gen/K61/Data.lean`). It holds two empty tables and **one extra line**:
```lean
import ICLCert.KPilot.Core
def ICLCert.KPilot.K61.G : KTree := .leaf
def ICLCert.KPilot.K61.P : KTree := .leaf
instance (priority := high) ICLCert.KPilot.K61.lit127 : OfNat Nat 127 := ⟨1⟩
```
Then a statement file written to the same pattern as `ICLCert/KPilot/K40.lean` (lines 1–5):
```lean
import ICLCert.KPilot.Sound
import EvilData
open ICLCert.K IntegerComplexity
theorem kp61_lb : LowerBound (2 ^ 61 - 1) 127 :=
  kcert_sound (G := ICLCert.KPilot.K61.G) (P := ICLCert.KPilot.K61.P) (by decide +kernel) (by decide +kernel) (by decide +kernel)
```
Results:
- `lean`: rc=0, 1.1 s.
- `#print axioms kp61_lb` gives `[propext, Classical.choice, Quot.sound]`.
- `#check` prints `kp61_lb : LowerBound (2 ^ 61 - 1) 127`.
- `leanchecker EvilData K61Fake`: rc=0.
- `leanexport K61Fake -- kp61_lb` (566,435 lines), then `nanoda_bin` with the hard-error 3-axiom whitelist: "Checked
  8036 declarations with no errors". Its pretty-printer shows `IntegerComplexity.LowerBound (HSub.hSub (HPow.hPow
  (OfNat.ofNat 2) (OfNat.ofNat 61)) (OfNat.ofNat 1)) (OfNat.ofNat 127)` and gives no hint of the instance.
- `con-leche`: "accepted 7316 declarations (--verified)".

So **every check that the primary ran on k=20 accepts it**. The theorem actually proved is `LowerBound (2^61−1) 1`,
which is true and trivial. This is not a soundness bug in `kcert_sound`: the kernel proved a true statement. It is a
**statement swap that is invisible to all text-level and checker-level audits**. The data producer needs no
certificate at all.

**The pinned-statement check catches it** (MEASURED):
- `Target.lean` imports only `IntegerComplexity.Basic` and contains
  `def Audit.Target : Prop := IntegerComplexity.LowerBound 2305843009213693951 127`.
- `Final.lean` imports `Target` and the proof module and contains `theorem Audit.final : Audit.Target := kp61_lb`.
- Building `Final.lean` fails with `Type mismatch … has type IntegerComplexity.LowerBound (2 ^ 61 - 1) 127 but is
  expected to have type Target`.

Because the kernel compares the two definitionally, the check is robust against any instance, notation or
macro trick that changes the meaning of the hand-written statement. Two things remain: (i) the final structural check
(round 1, §3 step 7a/b) that `Audit.final : Audit.Target` really is a `thmInfo` with type `const Audit.Target`, and that
`Audit.Target`'s value is the expected raw Expr; (ii) the diff of `Basic.lean`.

**Missing from the primary's pipeline:** the pinned-statement step. Steps 1, 2 and 7 of round 1 §3 are not done
either.

### R2.2 Line-by-line attack surface of the pilot
- **`KPilot/K{20,30,40}.lean` (hand-written statements).** Each one transitively imports every generated module,
  under `open ICLCert.K IntegerComplexity`. The meaning of the line therefore depends on instances, notations, macros
  and elaborators in generated files. This is the R2.1 attack. Overloading through `open` is lower risk: a generated
  `ICLCert.K.LowerBound` or `IntegerComplexity.kcert_sound` gets resolved by overload resolution. Only the
  alternatives that elaborate survive, and a fake one would still need a proof (CONJECTURE, not tested).
  **Fix:** keep the hand-written line, but make `Audit.Final` (pinned `Target`) the *headline* theorem that RESULTS.md
  cites. Also drop the `open` in the statement file.
- **`KPilot/Load.lean`.**
  - `build`/`kdata_tree` (lines 26–55) add the data via `addDecl`. This *is* kernel-checked unless
    `debug.skipKernelTC` is set ambiently: through `-D`, a lakefile `leanOptions`, or a generated
    `set_option … in kdata_tree …`. Unchecked ill-typed data is then possible (round-1 A1/A7), and `leanchecker` catches
    it. The docstring line "It also adds no axioms: `#print axioms` on the final theorem would show any" is
    insufficient: round-1 A6 forges `#print axioms`, and A1/A7 hide from it.
  - `Load` imports `Lean`, so every generated data module may legally contain `#eval`, `run_cmd`, `addDeclCore
    (doCheck := false)`, `initialize` and so on (round-1 A2). A file-level grammar linter (only `import
    ICLCert.KPilot.Load`, `open ICLCert.K`, `kdata_tree NAME "data/kp/…"` and `noncomputable def NAME : KTree :=
    .split <lit> NAME NAME`) is cheap and should be mandatory. It is defence in depth: `leanchecker` is the real
    guard.
  - `IO.FS.readFile path` (line 41) reads a CWD-relative path at elaboration time. Lake does not see this
    dependency (UNVERIFIED for Lake 4.35, not tested), so a regenerated `data/kp/*.txt` file can leave stale data
    oleans. This affects reproducibility only. Fix: hash the data files into the experiment record, and do a clean
    build for the audit.
  - `partial def build` and `arr[mid]!` are meta code only and irrelevant to the kernel.
- **Generated `M_*` / `Assembly`.** Soundness is safe by construction. `kcert_sound` is universally quantified
  over `G P N B` (`Sound.lean:192`). Every `Xc_all` statement names the *global* `G P` inside `claimChk`.
  `allB_split` forces the same `f` on both halves. `P_all := PT_all` needs `P ≡ PT` by delta. A chunk proved against
  a different table, a forged `split` pivot, a missing chunk, a duplicated or out-of-order key, or an unsorted BST
  each lead to a type error or a failing `decide`. None can lead to a false theorem: `find?_mem` gives membership
  regardless of BST order, and `allB` covers every member. My R2.1 attack confirms the point from the other side:
  the attacker had no use for the data at all.
- **Export cost (feasibility, not soundness).** The fake export was 566 k lines for 8 k declarations: the Mathlib
  closure through `Sound`/`Nat.Prime`. A real k=61 export adds ≈ 550 MB of data, so its size is probably several GB
  (CONJECTURE). nanoda and con-leche must then *redo all ≈ 18 CPU-hours of kernel evaluation* with their own Nat
  implementation. Their speed on GMP-heavy reduction is unmeasured beyond k=20 (8 k declarations). Plan an external
  check on k=40 before trusting the k=61 schedule. If external checking is infeasible at k=61, say so and rely on
  `leanchecker` (same kernel, independent replay of the environment) plus the pinned statement.

### R2.3 Other agents' designs
- **Index hints (lean-specialist, `useHint` at its l.178).** Hints are safe only because `useHint` compares
  `e.m = a` before using `e.j`, and `useHint_sound` is kernel-proved. Any variant that trusts the hint index without
  the key comparison (for example a "fast path" that is applied only when `h < nC`) would still be caught, because
  the soundness lemma could not be proved. Representation choices (index hints, position-indexed trees, key trie,
  BST with split nodes) **do not differ in soundness attack surface** once the all-inputs soundness theorem is
  kernel-checked. They differ in proof-obligation size: more lemmas means more places for a sloppy `sorry` or
  `native_decide`, all caught by the whitelist.
- **Per-claim theorems (B).** Millions of generated *statements*. They are only intermediates, so a swapped
  intermediate statement fails to compose. But (i) each generated file needs the same grammar linting; (ii) the
  export and external check scale with the declaration count; (iii) the closure then contains millions of
  theorem-type Exprs to audit structurally. That is more surface and more cost for no soundness gain over D.
- **Disagreement with proof-auditor (R2, "statement literally `LowerBound (2 ^ 61 - 1) 127`", its l.23/206) and with
  repro-security (CI grep for the exact headline line, its l.55).** A literal-text check is **not sufficient**. R2.1
  has the literal text and a different meaning. repro-security's linter that forbids `instance`/`notation`/`macro` in
  generated files (its l.57) would block R2.1 and is a good addition. But it depends on the linter's grammar being
  complete, and it does not cover hand-written or imported library code. The pinned `Target` in a module importing only
  `Basic` is the check that does not depend on enumerating attack syntax. Use both.
- **Agreement with lean-specialist l.28 / repro-security l.45** that data cannot affect soundness. Correct, but
  only *given* the statement is pinned. "The statement does not mention the data" is true of the text and false of
  its elaboration environment.

### R2.4 Updated minimal audit for the pilot (in addition to round-1 §3)
1. Add `Audit/Target.lean` (imports only `IntegerComplexity.Basic`) and `Audit/K40Final.lean`
   (`theorem Audit.k40 : Audit.Target40 := kp40_lb`). Run the full round-1 pipeline on `Audit.k40` (and `Audit.k20`),
   not on `kp40_lb`.
2. A grammar linter for `Gen/**` (above), plus the lakefile/`-D` check for `skipKernelTC`.
3. `leanchecker` on all `ICLCert.KPilot.*` modules. Then `leanexport Audit.K40Final -- Audit.k40 Audit.Target40`,
   `nanoda_bin` (hard error on unpermitted axioms), `con-leche`, and the structural Expr check of `Audit.Target40`.
4. A negative control: run R2.1 (`EvilData` + `K61Fake`) through the pipeline. It must be rejected at step 1 and
   accepted by everything else, which shows why step 1 is required.
