# External review package: a kernel-only Lean 4 proof that ‖2^61 − 1‖ ≥ 127 (Architecture D)

**For:** an independent mathematician and/or Lean 4 kernel expert.
**Status (2026-11-29):** prepared by AI agents. **No external or human review has taken place.** All review so far was by
AI agents of a single model family (Claude), whose agreement is correlated and is not independent validation. This package
supersedes `research/EXP-0006-kernel-only-m61/external-review-package.md`, which stays as the historical version.
Repository `Polik9000/integer-complexity-lab`, branch `research/exp-0007-hardening-k40` (EXP-0007). Nobody has been
contacted; the project lead decides whether and to whom this is sent.

## 1. Problem and precise statement

Integer complexity ‖n‖ is the least number of `1`s in an expression for `n` built from `1`, `+`, `*` and parentheses
(OEIS A005245). For `N = 2^61 − 1 = 2305843009213693951` the project's claim is ‖N‖ = 127. The upper bound is an
explicit, kernel-checked expression. This package is about the **lower bound**:

```lean
-- lean-cert/IntegerComplexity/Basic.lean (core Lean; byte-identical to lean/IntegerComplexity/Basic.lean, checked in CI)
inductive Expr | one | add (a b : Expr) | mul (a b : Expr)
def LowerBound (n k : Nat) : Prop := ∀ e : Expr, e.eval = n → k ≤ e.ones
-- lean-cert/ICLCert/Audit/Target.lean (imports only IntegerComplexity.Basic)
def ICLCert.Audit.TargetM61 : Prop := IntegerComplexity.LowerBound 2305843009213693951 127
```

Goal: a theorem of type `TargetM61` whose proof depends only on the Lean 4.35 kernel and the axioms `propext`,
`Classical.choice`, `Quot.sound` (no `native_decide`). **This has not been built.** The architecture has been built and
audited at k = 20, 30, 40, i.e. for `LowerBound (2^k − 1) B` with B = 42, 63, 82.

## 2. Mathematics

- **Selfridge:** `eval(e)^3 ≤ 3^ones(e)` for every `e`. So `3^j < m^3` implies ‖m‖ > j.
- **Decomposition:** a minimal expression for m ≥ 2 is a sum `x + (m−x)` (1 ≤ x ≤ m/2) or a product `d·(m/d)` (2 ≤ d,
  d² ≤ m).
- **Fact S (sum cut-off):** `x(m−x)` increases on `1 ≤ x ≤ m/2`, and ‖x‖ + ‖m−x‖ ≤ j forces `(x(m−x))^3 ≤ 3^j`.
- **Theorem C:** if `lb(v) ≤ ‖v‖` for all `v < m`, every sum split within the cut-off and every divisor pair has
  `lb(a) + lb(b) > j`, then ‖m‖ > j. The divisor list comes from the full factorization, with Pratt/Lucas-certified
  primes (Mathlib `lucas_primality`); primes below 2^16 are checked by trial division.

## 3. Architecture D and its soundness argument

- Data: two literal tables (balanced BSTs of raw `Nat` literals). G holds claims `(m, j, fac)`, meaning "‖m‖ > j", with
  `fac` the packed factorization. P holds primes `(p, a, qs)`.
- `claimChk G P m j fac` checks one claim **against the whole table**, but its lower-bound function `lbK G m` uses table
  entries only for keys `< m`. `primeChk P p a qs` requires every `q` to satisfy `q < p` and `q ∈ P`.
- **Soundness theorem** (`lean-cert/ICLCert/KPilot/Sound.lean`, kernel-checked, three standard axioms, for *all* trees):
  ```lean
  theorem ICLCert.K.kcert_sound {G P : KTree} {N B : Nat} (hP : P.allB (primeChk P) = true)
      (hG : G.allB (claimChk G P) = true) (hf : finalOK G N B = true) : IntegerComplexity.LowerBound N B
  ```
  The proof is a strong induction on p for primes, then a strong induction on m for claims. Theorem C is applied with
  `lb := lbK G m`, which the induction hypothesis makes sound below m. There is no record order, no checker state and
  no checkpoint. A lookup can only return an entry that is itself checked (`find?_mem`, `allB_mem`).
- **Optimised variant** (EXP-0007, `KPilot/Fast.lean`, `FastSound.lean`): `lbF` returns the table value on a hit and
  runs the Selfridge search only on a miss. Its soundness theorem is `kcertF_sound`, kernel-checked with the same three
  axioms. Pieces are stated as `Checked f t`, a one-field structure, so the kernel compares trees instead of evaluating
  them when a join gets the wrong piece.
- **Engineering:** the tables are cut into named subtrees. Each subtree is checked by its own `decide +kernel`
  declaration, and small structural lemmas (`allB_split` / `Checked.split`) join them. Data enter through a
  metaprogram (`kdata_tree`, `addDecl`). It is untrusted for soundness, but it is meta code, so the audit includes
  kernel replays.

## 4. Files to read (≈ 900 lines)

| File | Role |
|---|---|
| `lean-cert/IntegerComplexity/Basic.lean` | definitions (trusted) |
| `lean-cert/IntegerComplexity/PoC/{Selfridge,Checker}.lean`, `lean-cert/ICLCert/Sound.lean` | Selfridge, Theorem C, sum rule, divisors, Pratt (proofs) |
| `lean-cert/ICLCertCore.lean` | executable helpers (`selfFrom`, `divisorsOf`, `powMod`, `tdPrime`, …) |
| `lean-cert/ICLCert/KPilot/{Core,Sound}.lean` | Architecture D checker and `kcert_sound` |
| `lean-cert/ICLCert/KPilot/{Fast,FastSound}.lean` | optimised checker, `Checked`, `kcertF_sound` |
| `lean-cert/ICLCert/KPilot/Load.lean` | the data loader (meta code) |
| `lean-cert/ICLCert/Audit/{Target,Pilot}.lean`, `KPilot/K40.lean` | pinned targets and the K40 statement |
| `lean-cert/scripts/AxiomCheck.lean`, `scripts/audit_pilot.sh` | audit tooling |
| `research/EXP-0007-kpilot-hardening/k40-audit-report.md`, `generator-security.md`, `adversarial-review.md` | evidence and attacks |

## 5. Trust assumptions

| Trusted | Untrusted (can only make a check fail, or waste resources) |
|---|---|
| the Lean 4.35 kernel, incl. GMP-accelerated `Nat` operations; the three standard axioms | certificate producer and generator (`gen_kpilot.py`), Python checkers, linter |
| `Basic.lean` and the hand-written statement and target files | data files, `Gen/**` modules (pieces, joins, routing) |
| Mathlib's kernel-checked proofs used (`lucas_primality`, `ZMod`, `Nat.Prime`); Mathlib `.olean`s from the binary cache unless replayed | tree shape, chunking, fuel |
| for the audit tools: `leanchecker`, `nanoda` and the `.olean` reader | the loader *for soundness* (it is meta code; see §6) |

## 6. Audit procedure and the complete K40 evidence

`lean-cert/scripts/audit_pilot.sh` (procedure intended for k = 61; rehearsed on K40). Results:
[k40-audit-report.md](k40-audit-report.md). In short (MEASURED):

1. Provenance: SHA-256 of data, generated Lean, manifest, trusted sources; byte-exact regeneration; grammar and
   structure linter.
2. Clean build; `kp40_lb : LowerBound (2 ^ 40 - 1) 82` and `finalK40 : TargetK40`.
3. Out-of-process axiom check. The axioms are exactly `{propext, Classical.choice, Quot.sound}`. `finalK40`'s type is
   literally `TargetK40`. `TargetK40 := LowerBound 1099511627775 82` comes from `ICLCert.Audit.Target`, which imports
   only `Init` and `Basic`. The structural fingerprints of `LowerBound`, `Expr`, `eval` and `ones` match.
4. `leanchecker` replay of all 32 project modules in the closure (one process each).
5. Export of `finalK40` + `TargetK40`: 37 MB. Checks on it: an independent Python scan (axioms, no unsafe
   declarations, target value), **nanoda** ("Checked 8490 declarations with no typechecker errors"; its axiom printer
   reported an error, hence the scan and a nanoda negative control, run on K20), and **con-leche** with `--jobs=1`
   ("accepted 7770 declarations (--verified)"; with default parallelism it exceeded the 9 GB cap).
6. Negative controls, all rejected for the expected reason:
   - an `OfNat` statement swap against the pinned target;
   - the root claim raised by one;
   - a one-byte change in a disposable data copy (stale-data guard);
   - a planted axiom, `sorry`, a wrong pinned type, a wrong target bound and a wrong fingerprint (axiom checker);
   - in the linter tests: skipped, duplicated and substituted pieces, slices, forbidden constructs and path escapes.

## 7. Known security and reproducibility risks

- `#print axioms` is bypassable (meta code can add declarations without a kernel check; an imported module can replace the
  command; `-Ddebug.skipKernelTC`). Hence the out-of-process axiom check and the replays.
- A generated module with an elaborator hook can rewrite theorem statements, and the build, `#print axioms` and
  `leanchecker` all pass (MEASURED). Defence: a grammar linter on generated files, and the pinned-type check.
- `lake env` searches dependency directories before the project, so a planted `.olean` could shadow `Basic`/`Target`
  or even `Lean` (MEASURED for `Target`). Defence: a shadow scan, definition fingerprints, and nanoda, which reads only
  the export. Not fully closed for in-process tools.
- `TRUSTED.sha256` and the manifests make changes visible. They do not prevent a reviewer-approved change: that needs
  branch protection and code-owner review (a decision for the repository owner).
- Lake does not rebuild when a data file read during elaboration changes. Defence: the size+FNV guard (fires only on
  a rebuild), SHA-256, and audits from a clean build.
- Session-to-session CPU variance of 1.33–1.5× on nominally identical machines; resource claims must be re-measured per session.

## 8. Questions for the external reviewer

1. **Soundness.** Is the strong-induction argument in `KPilot/Sound.lean` (and `FastSound.lean`) correct and complete?
   Can an accepted table contain a false claim (duplicate keys, `split` nodes, packed-number decoding, the `q < p` guard,
   `finalOK` with bound `N+1`)?
2. **Definitions.** Do `Expr`, `eval`, `ones` and `LowerBound` capture ‖n‖ exactly as A005245 does? Is
   `LowerBound 2305843009213693951 127` the intended statement?
3. **Kernel arithmetic.** Is trusting the Lean kernel's GMP-accelerated `Nat` operations acceptable, given that nanoda
   independently re-checks the export? Would you also require con-leche or lean4lean?
4. **Meta-code data path.** Is a metaprogram building data via `addDecl`, followed by a `leanchecker` replay and an
   external-checker check of the export, an acceptable trust story? Do you know a Lean 4.35 bypass of *both*?
5. **Statement pinning.** Is a pinned target checked out of process (type `== const Target`, target value literal,
   module and imports, definition fingerprints) sufficient against notation, instance, elaborator and olean-shadowing
   attacks? What would you add?
6. **Audit completeness.** Which audit step in `audit_pilot.sh` would you consider insufficient or redundant?
7. **Mathlib.** Is `lucas_primality` from the binary cache acceptable for the final audit, or should Mathlib be rebuilt
   from source, or Pratt soundness be re-proved in core Lean?
8. **Cost/benefit.** Is a ≈ 25–70 CPU-h audited kernel-only run (CONJECTURE) worth doing, compared with reporting the
   result as "`native_decide` + two independent Python checkers"?
9. **Prior art.** Do you know of kernel-only certificate checks in Lean 4 with millions of table entries spread over
   thousands of declarations, and of pitfalls in doing so?

## 9. Conditions before starting k = 61 (all open)

1. External review of §8 Q1–Q6, by at least one human outside the project.
2. The full-depth measurement of the heaviest claims ([k61-readiness-assessment.md §5](k61-readiness-assessment.md)),
   which needs the lead's go-ahead, and a claim-internal split if its decision rule fires.
3. A written k = 61 execution plan with budgets derived from (2), including the export size and replay strategy.
4. A repository-settings decision on branch protection for the pins (open risk E7).
5. **The lead's explicit approval of the full run.** Passing the K40 audit does not authorise it.
