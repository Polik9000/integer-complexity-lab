# EXP-0006 — Formal proof plan: kernel-only `LowerBound (2 ^ 61 - 1) 127` (Architecture D)

Status of this plan: **design**, backed by a working pilot for k = 20, 30, 40 (kernel-only theorems, see
[performance-model.md](performance-model.md)). Nothing here has been run at k = 61. Review state: challenged by six
independent specialist agents in two rounds ([agent-disagreement-log.md](agent-disagreement-log.md)); not reviewed by
any human or external expert.

## 1. Target

```lean
-- hand-written, in a module that imports only the soundness theorem and the generated assembly
theorem lowerBound_m61_kernel : IntegerComplexity.LowerBound (2 ^ 61 - 1) 127
```
`LowerBound n k := ∀ e : Expr, e.eval = n → k ≤ e.ones` (`lean-cert/IntegerComplexity/Basic.lean`, byte-identical to
`lean/IntegerComplexity/Basic.lean`, checked by CI). With the kernel-checked upper bound this gives
`HasComplexity (2 ^ 61 - 1) 127`. **Acceptance criterion:** `#print axioms` = `[propext, Classical.choice, Quot.sound]`
*and* the independent re-checks of §6 pass. The statement, N and the bound appear only in the hand-written file.

## 2. Architecture D in one paragraph

The certificate is two fixed tables, built once as literal data: **G** (claims `(m, j, fac)`: "‖m‖ > j", with `fac`
the prime factorization packed into one `Nat`) and **P** (primes `(p, a, qs)`: a Pratt/Lucas record, or `p < 2^16`
checked by trial division). Every entry is checked against the *whole* table, but each lookup made while checking the
entry for `m` (resp. `p`) is guarded to keys `< m` (resp. `< p`). Soundness is a strong induction on the value, so
**no record order, checker state or checkpoint exists**. The tables are balanced BSTs cut into named subtrees; each
subtree (or slice of one) is checked by its own `decide +kernel` declaration; the pieces are joined by small structural
lemmas. Pieces are independent and can be built in parallel and in any order.

## 3. Lean components (pilot code: `lean-cert/ICLCert/KPilot/`)

| File | Contents | Trusted? |
|---|---|---|
| `Core.lean` (imports `ICLCertCore`, `PoC.Checker`) | `KTree` (`leaf`, `node k a b l r`, `split pivot l r`), `find?`, `toL`, `allB` (= `List.all` over `toL`), `unpack`, `baseK`/`guessK`/`startK`/`lbK`, `prodsK`, `claimChk`, `primeChk`, `finalOK` | definitions only; evaluated by the kernel |
| `Sound.lean` (Mathlib) | `find?_mem`, `mem_toL`, `allB_mem`, `allB_split`, `all_of_take_drop`, `primes_valid` (induction on p), `lbK_sound`, `prodsK_sound`, `claims_valid` (induction on m), `final_sound`, **`kcert_sound`** | kernel-checked proofs; reuses `theoremC`, `sumsFrom_sound`, `lowerBound_of_cube`, `selfFrom_sound`, `mem_divisorsOf`, `tdPrime_sound`, `stripAll_sound`, `powMod_eq`, Mathlib `lucas_primality` |
| `Load.lean` (imports `Lean`) | `kdata_tree NAME "file"`: reads `k a b` lines, builds a balanced raw-literal `KTree`, `addDecl` | **not** trusted for soundness, but it is meta code: see §6 |
| `scripts/gen_kpilot.py` | certificate → sorted table files + `Gen/<NAME>/{Data,M_*,Assembly}.lean` | not trusted |
| `KPilot/K20.lean` etc. | hand-written statement: `kcert_sound P_all G_all (by decide +kernel)` | the statement is what we read |

### 3.1 The soundness theorem (proved, kernel-checked, pilot)

```lean
theorem ICLCert.K.kcert_sound {G P : KTree} {N B : Nat}
    (hP : P.allB (primeChk P) = true) (hG : G.allB (claimChk G P) = true)
    (hf : finalOK G N B = true) : IntegerComplexity.LowerBound N B
```
for **all** trees and all `N B`. Proof outline:
1. `primes_valid`: strong induction on `p`. For an entry `(p, a, qs)` with `p ≥ 2^16`, every `q ∈ qs` passes
   `q < p ∧ q ∈ P`, so `q` is prime by the induction hypothesis; Lucas (`lucas_primality`) gives `p` prime. Below 2^16:
   `tdPrime_sound`. The `q < p` guard is essential (proof auditor: without it two records could cite each other).
2. `lbK_sound`: if every entry with key `< bound` is a true claim, then `lbK G bound v ≤ ‖v‖` for every `v`
   (`baseK`: table value only below `bound`, else 1; `startK`: a guess `r` used only after checking `3^r < v^3`;
   `selfFrom`: Selfridge steps).
3. `claims_valid`: strong induction on `m`. The entry's factor primes are in `P` (valid by 1), their product is `m`, so
   `mem_divisorsOf` lists every divisor; `theoremC` needs `lb` sound only for `v < m`, which is exactly what
   `lbK G m` provides by the induction hypothesis. Or the cube rule `3^j < m^3`.
4. `final_sound`: `B ≤ lbK G (N+1) N` and every entry is valid, so `LowerBound N B`.

### 3.2 Declarations generated for k = 61 (plan)

| Declaration kind | Count (k = 61, plan) | Kernel work | Statement |
|---|---|---|---|
| table subtree constant `…Gc####`, `…Pc####` (meta loader, raw literals) | ≈ 512–2,048 | type check of a literal | `: KTree` |
| top routing node `…GT<path>` | one fewer than subtrees | none | `noncomputable def … : KTree := .split pivot l r` |
| piece theorem `…Gc####_s#` / `…_all` | ≈ 5,000–8,000 (≈ 10–15 kernel-s each) | the real computation | `(slice of toL subtree).all (fun e => claimChk G P …) = true` |
| join `…_all` (slices) | one per subtree | none | via `all_of_take_drop` chain |
| join `…GT<path>_all` | one per routing node | none | via `allB_split` |
| final | 1 | one lookup + `lbK` | hand-written, §1 |

Chunking rule (from k=40): **by estimated cost, not by count** — the cost model (performance-model §7) predicts each
entry's kernel time from its numbers of product and sum splits; the generator fills declarations up to a budget of
≈ 10–15 kernel-seconds and modules up to ≈ 10 declarations.

## 4. How the pieces compose (and why none can be forged, skipped or reordered)

- Every piece theorem is about a **named constant** (a subtree of the one `G` or `P`) and the **same** `claimChk G P` /
  `primeChk P`. The join lemmas need `allB` facts whose types are definitionally equal to the children of the `split`
  node being joined. **Correction (proof auditor, round 2, MEASURED in a toy file):** if a piece is missing, used twice
  or belongs to another subtree, the join still type-checks whenever the omitted subtree really passes — the kernel just
  evaluates it inside the join declaration. So the structure guarantees soundness (nothing is assumed), *not* that the
  work was split as intended. Required guards: (i) the generator/linter checks that every piece name occurs exactly once
  in the assembly and every subtree has exactly one piece; (ii) every join declaration runs under a time cap (it should
  take milliseconds).
- Slices: `all_of_take_drop f n l : (l.take n).all f → (l.drop n).all f → l.all f`. The generated chain ends with the
  *whole* remaining list (no `take`), so no entry can be dropped by a wrong slice count (checked in `Gen/K40/M_0007.lean`
  by the proof auditor).
- There is no state to forge: lookups go to `G`/`P` themselves, and every entry a lookup can return is itself checked
  (`find?_mem` + `allB_mem`). Duplicate keys, an unsorted tree or a wrong pivot can only make lookups fail.
- Dependencies on "future" claims are impossible to exploit: the guard `v < m` is in the checker, not in the data, and
  the induction is on the value.
- The target `N = 2^61 − 1` and bound `127` are in the hand-written theorem statement; `finalOK` is evaluated on them.

## 5. Implementation steps (ordered; each ends with a gate)

| # | Step | Gate (must hold before the next step) | Cost class |
|---|---|---|---|
| 1 | Review this plan and the pilot code (`Core`, `Sound`, `Load`, generator) — external review package | reviewer sign-off on the soundness argument and the audit procedure | — |
| 2 | Optimisations of performance-model §8: skip the Selfridge search on table hits; lazy per-pair test; `Nat.ble`/`cond` instead of `decide`/`if` in inner loops; compute `guessK`/`v^3` once. Re-prove `lbK_sound`/`baseK_sound` (statement of `kcert_sound` unchanged). Re-run k=40 | k=40 kernel-only theorem against the pinned target; time and memory measured | cheap |
| 3 | Generator: cost-based leaves (estimated ms per claim, greedy to ≈ 8–10 kernel-s per declaration; heavy single claims alone); header/end validation; full manifest (input certificate, arguments, generated `.lean`, data); path whitelist; whitelist linter for generated modules; assembly linter (each piece used once); optionally the module-system layout without `import Lean` (D6) | byte-identical regeneration; CI regenerates k=20 and diffs; linters pass; k=40 audit-pipeline rehearsal (replay + one external checker + pinned target) with measured cost | cheap |
| 4 | **Load** the full k=61 tables (data module only, no checks) | load time, `.olean` size (≈ 550 MB predicted), memory measured | cheap–medium (plan + lead's OK) |
| 5 | Check a random 1 % of the k=61 pieces | measured per-piece time vs. the model; revise the 15–30 CPU-h estimate | medium (plan + lead's OK) |
| 6 | Full k=61 build (all pieces, then the final theorem) | `#print axioms` exact whitelist; negative controls (§6) | **medium/large: separate explicit decision by the lead** |
| 7 | Independent re-check (§6) | leanchecker + nanoda (or con-leche) pass; pinned-statement check passes | as step 6 |
| 8 | Record: R-0010 → candidate `FORMALLY VERIFIED`; **only after** external review of the plan, code and audit logs | lead decides | — |

## 6. Audit procedure for the final theorem (from the adversarial and reproducibility reviews)

`#print axioms` alone is **not** evidence (adversarial reviewer, MEASURED: meta code can add a declaration without the
kernel check, `-Ddebug.skipKernelTC=true` on the command line skips it, and an imported module can replace the
`#print axioms` command). Required, in a clean checkout:
1. Hash all sources, data files and the toolchain binaries; byte-compare the two `Basic.lean` copies.
2. Lint generated modules: only the fixed shapes (`kdata_tree`, `noncomputable def … := .split …`, `theorem … := by
   decide +kernel`, the join terms); no `set_option` except `maxRecDepth`, no `axiom`, `sorry`, `elab`, `macro`,
   `run_cmd`, `#eval`, `instance`, `notation`, `native_decide`, `implemented_by`, `extern`.
3. Fresh build with no `-D` options and no `leanOptions` in the lakefile.
4. Kernel replay: `lake env leanchecker` on every project module (catches skipped kernel checks).
5. Export the closure of the final theorem (`leanexport Mod -- thm`) and check it with **nanoda** (axiom whitelist,
   hard error) and/or **con-leche** — independent implementations that read only the export.
6. Pinned statement: in a separate audit module that imports only `IntegerComplexity.Basic` and the final module,
   `example : IntegerComplexity.LowerBound (2 ^ 61 - 1) 127 := lowerBound_m61_kernel`, and compare the theorem's type
   with the expected raw `Expr` outside the elaborator (guards against notation/instance swaps, e.g. a malicious
   `HSub Nat Nat Nat` instance found by the adversarial reviewer).
7. Negative controls through the same pipeline: a table with one claim raised by one, and a planted `axiom`, must fail.

Status on the pilot: steps 4 and 5 ran on k=20 (leanchecker, nanoda, con-leche: all pass). Step 6 is implemented
(`lean-cert/ICLCert/Audit/Target.lean` imports only `IntegerComplexity.Basic`; `ICLCert/Audit/Pilot.lean` restates
k=20/30/40; CI restates k=20); its negative control (an `OfNat Nat 42 := ⟨1⟩` swap) is rejected. Step 7's raised-claim
control ran on a k=61 sample; the planted-axiom control ran on the adversarial reviewer's toy files only.
**At k=61, one heavy replay** (an independent kernel if its k=40 cost is ≤ 2–3× the build, else `leanchecker`) plus the
cheap checks is the default; a second heavy replay only if the lead wants defence against a Lean-kernel bug (D4).
**Stale builds:** Lake does not track files read at elaboration time; the loader therefore checks each data file's size
and FNV-1a-64 against the generated source (implemented), and the final audit always starts from a clean build.

## 7. Known weaknesses of this plan

- The loader is meta code; soundness relies on the replay (§6.4/6.5) to exclude kernel-bypass tricks in it.
- Single claims with thousands of product splits (max 4,607) cost ≈ 16 kernel-s each and cannot be sliced in the
  current design; if memory forces it, a claim-internal split (divisor ranges as separate facts) must be designed.
- The k=61 cost estimate is an extrapolation (factor ≈ 100 in entries from k=40) with a ±2× range.
- Mathlib oleans come from the binary cache; a fresh replay of the closure (or a source build) is needed for the final
  audit and has not been costed.
- `lucas_primality`, `ZMod` and Mathlib's `Nat.Prime` enter the trust base only as kernel-checked proofs, but they enlarge
  what an external reviewer may want to inspect; an alternative is a core-only Pratt proof (not planned).
