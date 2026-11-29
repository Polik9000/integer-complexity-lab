# EXP-0006 — Adversarial review: attack attempts and findings

Attackers: the adversarial reviewer (two rounds, ≈ 12 + 4 attacks on toy Lean 4.35 files), the proof auditor (piece
skipping), the reproducibility reviewer (Lake tracking), the math auditor (cyclic counterexamples), and the primary
agent (negative controls on the pilot). All results MEASURED unless marked. Full write-ups:
[`agent-reports/adversarial.md`](agent-reports/adversarial.md) (attack table §0, commands §5),
[`agent-reports/proof-auditor.md`](agent-reports/proof-auditor.md) (Round 2),
[`agent-reports/repro-security.md`](agent-reports/repro-security.md) (Round 2).
Attack files were in the agents' scratch space and are not committed; the commands to rebuild them are in the reports.

## 1. Attacks that produce a theorem that *looks* right but is not what we want

| ID | Attack | `#print axioms` | `leanchecker` | nanoda / con-leche (export) | Pinned target (§3) | Status in the pilot |
|---|---|---|---|---|---|---|
| A1 | `set_option debug.skipKernelTC true` + `addDecl` of a false theorem | clean | **rejects** | (not run) | — | meta loader could do this; replay required |
| A2 | `addDeclCore … (doCheck := false)` + `setEnv`, proves `False`, no option needed | clean | **rejects** | **reject** | — | same |
| A3 | `@[implemented_by]` + `native_decide` | flags `…native_decide.ax_1_1` | accepts | reject | — | `native_decide` is not used; whitelist check catches it |
| A4 | custom `axiom`, `sorry` | flags | accepts | reject | — | whitelist |
| A5 | imported module adds a high-priority `instance HSub Nat Nat Nat` | clean | accepts | **accept** (real proof of another statement) | **rejects** | pinned target implemented (`ICLCert/Audit/Target.lean`) |
| A5'' | round 2: a fake generated data module with empty tables plus `instance (priority := high) : OfNat Nat 127 := ⟨1⟩`; the statement file is textually identical to `KPilot/K40.lean`'s pattern and "proves" `LowerBound (2 ^ 61 - 1) 127`, i.e. really ‖N‖ ≥ 1 | clean | accepts | **accept** | **rejects** (type mismatch) | primary's own control: an `OfNat Nat 42 := ⟨1⟩` swap against `TargetK20` is rejected |
| A6 | imported module replaces the `#print axioms` command | **forged** | accepts | reject | — | never trust in-process `#print axioms` alone |
| A7 | no trace in source: `lean -Ddebug.skipKernelTC=true` (or a lakefile option) | clean | **rejects** | (not run) | — | fresh build without `-D`; lakefile review; replay |
| A8 | `.olean` per-module axiom cache (4.35 `exportedAxiomsExt`) | could lie (source-read; not exploited) | — | independent | — | CONJECTURE only |

Harmless to the kernel (A9, MEASURED): `implemented_by` and `@[extern]` are ignored by `decide +kernel`, `partial`
definitions are opaque ("failed to reduce"), `unsafe` declarations are rejected by the kernel.

**Consequence.** No single check suffices. `#print axioms` misses kernel bypasses and can be forged; `leanchecker` misses
axioms and statement swaps; external checkers miss statement swaps; only the pinned target catches A5/A5''. The audit
procedure ([formal-proof-plan.md §6](formal-proof-plan.md)) combines them.

## 2. Attacks on the split architecture itself

| Attack | Result | Why |
|---|---|---|
| Forge / skip / reorder a checkpoint state (family A) | not applicable to D (no state); for A it is sound only if each theorem pins both endpoint states | proof auditor |
| A claim that depends on a later or unverified claim | impossible to exploit | lookups are guarded to keys `< m` *in the checker*; induction on the value (math auditor: cyclic examples via the trivial splits x = 0, d = 1 fail because the genuine splits still have to pass) |
| Two Pratt records citing each other | blocked by the `q < p` check in `primeChk` | proof auditor: without it there is a real gap; math auditor: mathematically `q ≥ p` already fails the `a^0 ≠ 1` test, but the proof uses the guard |
| A lookup returns an entry that was never checked | impossible | `find?_mem` + `mem_toL` (an iff for all three constructors, incl. `split` and duplicate keys) + `allB_mem` |
| Malformed tree (unsorted, duplicate keys, wrong pivot) | only makes lookups fail | every node stores its key; `find?` compares it |
| **Skip a piece / reuse a piece / wrong pivot in the assembly** | **accepted when the skipped subtree is true** (proof auditor, round 2, toy file); rejected when it contains a false entry | the kernel evaluates the missing part by definitional unfolding inside the join declaration. *Not unsound*, but work can silently move into one huge declaration. **Correction** of an earlier primary-agent claim ("a missing piece does not type-check"). Guard: assembly linter (every piece used exactly once) + time cap on joins |
| Slice chain that drops entries | impossible as generated | the chain ends with the whole remaining list (no `take`), checked in `Gen/K40/M_0007.lean` |
| Fuel too small | only makes a check fail or a bound weaker | all loops are fuel-bounded; soundness proofs are fuel-independent |
| Raised claim in the data (k=61 sample, `j` 116 → 117) | **rejected** by the kernel | primary's negative control |
| Root raised to `> 127` | rejected by both Python checkers (EXP-0004/0005); kernel run not done at k=61 | — |
| Target or bound taken from data | impossible | N and B appear only in the hand-written statement; `finalOK` is evaluated on them |

## 3. Attacks on reproducibility and provenance

| Finding | Effect | Fix |
|---|---|---|
| **Lake does not rebuild when a file read at elaboration time changes** (`IO.FS.readFile` in the loader, and `include_str` in the existing `M61/Data.lean`) — MEASURED in a toy project | stale `.olean`s; provenance, not soundness | implemented: `kdata_tree NAME "path" BYTES FNV` refuses data whose size or FNV-1a-64 digest differs from the generated source (tested: a one-byte change is refused) |
| `gen_kpilot.py` does not validate the certificate header/end record | wrong input accepted silently (completeness only) | to do before k=61 |
| Manifests cover data files only, not the input certificate, the generator arguments or the generated `.lean` files | identity gaps | the EXP-0006 README records all commands and input hashes; a full manifest is a step-3 gate |
| `kdata_tree` reads any path | a generated module could read outside `data/kp/` | whitelist linter restricts paths (to do) |
| Generated files may contain arbitrary Lean | could carry A1/A2/A5'' | whitelist linter on generated modules (to do) + replay + pinned target |

## 4. What was *not* attacked (open)

- In-process native code from a `precompileModules` library or an `initialize` block patching the checker (b7/g4,
  UNVERIFIED). Only a separate checker process that does not load project code (nanoda, con-leche) is immune.
- A kernel bug in Lean's GMP-accelerated `Nat` operations; no kernel C++ ships with the toolchain. Mitigation: a second,
  independent kernel (nanoda or con-leche) on the export.
- The behaviour of nanoda and con-leche on a multi-GB k=61 export (size and time unmeasured).
- Tampering with the Mathlib binary cache (only a source build or a full `--fresh` replay excludes it).
