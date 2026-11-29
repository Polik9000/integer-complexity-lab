# EXP-0006 — External review package: a kernel-only Lean proof of ‖2^61 − 1‖ ≥ 127

> **Superseded** (2026-11-29) by [`research/EXP-0007-kpilot-hardening/external-review-package.md`](../EXP-0007-kpilot-hardening/external-review-package.md). Kept unchanged below as the EXP-0006 record.

**For:** an independent mathematician or Lean 4 specialist. **Status:** prepared 2026-11-28; **no external review has
taken place.** Everything below was produced or checked by AI agents of one model family and by machine checks.
Repository: `Polik9000/integer-complexity-lab`; the files named are on branch `ccr-47a62b74-7qgnpd` (EXP-0006).

## 1. The statement

Integer complexity ‖n‖ is the least number of 1s in an expression for n using `+`, `*` and parentheses (OEIS A005245).
For N = 2^61 − 1 = 2305843009213693951 the project claims ‖N‖ = 127.

```lean
-- lean-cert/IntegerComplexity/Basic.lean (core Lean only)
inductive Expr | one | add (a b : Expr) | mul (a b : Expr)
def LowerBound (n k : Nat) : Prop := ∀ e : Expr, e.eval = n → k ≤ e.ones
def UpperBound (n k : Nat) : Prop := ∃ e : Expr, e.eval = n ∧ e.ones ≤ k
```
- Upper bound `UpperBound N 127`: an explicit expression, kernel-checked, no axioms (R-0003).
- Lower bound `LowerBound N 127` (i.e. ‖N‖ > 126): currently checked only via `native_decide` (R-0010), which trusts the
  Lean compiler and runtime. **The goal is a proof that depends only on the kernel and `propext`, `Classical.choice`,
  `Quot.sound`.**

## 2. Mathematics (spec: `research/2026-11-25-certificate-architecture.md`)

- **Selfridge:** `e.eval ^ 3 ≤ 3 ^ e.ones` for every expression, hence ‖m‖ ≥ λ(m) = min{j : m³ ≤ 3^j}.
- **Decomposition:** an expression for m ≥ 2 with the fewest ones is a sum x + (m − x) with 1 ≤ x ≤ m/2, or a product
  d · (m/d) with 2 ≤ d ≤ m/d.
- **Fact S:** x(m − x) is strictly increasing on 1 ≤ x ≤ m/2, and ‖x‖ + ‖y‖ ≤ j forces (xy)³ ≤ 3^j, so only an initial
  range of x matters.
- **Theorem C:** let LB satisfy LB(v) ≤ ‖v‖ **for all v < m**. If every sum split inside the cut-off and every divisor
  pair (2 ≤ d ≤ m/d) has LB-sum > j, then ‖m‖ > j.
- **Primes:** divisor completeness needs the full factorization with *proved* primes: Pratt/Lucas records (Mathlib
  `lucas_primality`), trial division below 2^16.

## 3. Certificate

Table-free (only ‖1‖ = 1 assumed): 2,906,430 claims (1,664,219 distinct m) and 161,681 Pratt records, regenerated three
times from committed files with identical content (body SHA-256 `ba70b22d…9f59`; Lean text data SHA-256
`a562ff007fb281efcd09baf0e427cdf14b7950836eddc704d5d3b8d8b7f56ce2`). Accepted by two independent Python checkers and
by the Lean checker via `native_decide`; the same certificate with the root raised to "> 127" is rejected by all.

## 4. The current Lean proof and its limitation

`lean-cert/ICLCert/Sound.lean` proves `checkCert_sound : checkCert N B chunks = true → LowerBound N B` for **all** inputs
(kernel-checked, three standard axioms). `checkCert` streams the records, keeping a trie of proved claims and primes.
`checkCert (2^61 - 1) 127 data = true` is established by `native_decide` (≈ 110 s). By `decide +kernel` a single
declaration already fails at k = 30 (> 11.8 GB): the Lean 4.35 kernel reuses nothing across declarations and its memory
grows linearly with work inside one declaration.

## 5. Proposed kernel-only architecture ("D")

- The certificate becomes two **fixed tables** (balanced BSTs of raw `Nat` literals): G with entries `(m, j, fac)`
  (one per m, largest j; `fac` = packed factorization) and P with `(p, a, qs)`.
- `claimChk G P m j fac` checks one claim **against the whole table**, but its lower-bound function looks up only keys
  `< m`; `primeChk P p a qs` requires every Pratt q to satisfy `q < p` and `q ∈ P`.
- **Soundness theorem (proved, kernel-checked; `lean-cert/ICLCert/KPilot/Sound.lean`):**
  ```lean
  theorem ICLCert.K.kcert_sound {G P : KTree} {N B : Nat}
      (hP : P.allB (primeChk P) = true) (hG : G.allB (claimChk G P) = true)
      (hf : finalOK G N B = true) : IntegerComplexity.LowerBound N B
  ```
  by strong induction on p (primes) and on m (claims); Theorem C is used with `lb := lbK G m`.
  No record order, no checker state, no checkpoints.
- The tables are cut into named subtrees; each subtree (or slice) is checked by its own `decide +kernel` declaration;
  structural lemmas join them. Pieces are independent, so they can be built in parallel.
- Data enters through a metaprogram (`kdata_tree`, `addDecl` of a raw-literal term). It is untrusted for soundness but
  is meta code, hence the replay in §7.

**Pilot results (MEASURED, kernel only, axioms exactly the three standard ones):** `LowerBound (2^20 - 1) 42` (16 s),
`LowerBound (2^30 - 1) 63` (126.5 CPU-s; the single-declaration check failed here), `LowerBound (2^40 - 1) 82`
(≈ 14 CPU-min, 8 modules, ≤ 4.4 GB per process). k = 20 re-checked by `leanchecker`, nanoda and con-leche.
**Estimate for k = 61 (CONJECTURE):** 18–30 CPU-hours as piloted, ≈ 8–15 CPU-hours with planned optimisations;
≈ 550 MB of data `.olean`; one independent re-check costs about as much again.

## 6. Trust assumptions of the proposed final theorem

| Trusted | Not trusted (can only make a check fail) |
|---|---|
| Lean 4.35 kernel, incl. its GMP-accelerated `Nat` operations | the certificate generator, both Python checkers, the table, gcc, gzip |
| the three standard axioms | the data files and the metaprogram loader *for soundness* (but see §7) |
| `IntegerComplexity/Basic.lean` (definitions, ~100 lines) and the hand-written statement | the generated `Gen/*` modules (pieces and joins) |
| Mathlib proofs used (`lucas_primality`, `ZMod`, `Nat.Prime`), as kernel-checked terms; Mathlib oleans from the binary cache unless replayed | fuel values, tree shape, chunking |

## 7. Audit procedure (why `#print axioms` is not enough)

MEASURED on toy files: meta code can add declarations without the kernel check (`addDeclCore … doCheck := false`;
`-Ddebug.skipKernelTC=true` with no trace in the source); an imported module can replace `#print axioms`; and a
high-priority `OfNat Nat 127` instance in a generated module turns the textually identical statement into ‖N‖ ≥ 1, which
`leanchecker`, nanoda and con-leche all (correctly) accept as proved. The plan therefore requires: a clean build without
options; a whitelist linter on generated files; a kernel replay (`leanchecker`) and/or an independent kernel (nanoda or
con-leche) on an export; and a **pinned target** defined in a module that imports only `Basic`
(`lean-cert/ICLCert/Audit/Target.lean`, implemented; the swap attack is rejected there).

## 8. Questions for the external reviewer

1. **Soundness argument.** Is the strong-induction argument in `KPilot/Sound.lean` (and its reuse of `theoremC`,
   `sumsFrom_sound`, `mem_divisorsOf`, Lucas) correct and complete? Is there any way for an accepted table to contain a
   false claim, e.g. through duplicate keys, a `split` node, packed-number decoding, or the `q < p` guard?
2. **Definitions.** Do `Expr`, `eval`, `ones`, `LowerBound` in `Basic.lean` capture ‖n‖ exactly as in the literature
   (A005245)? Is `LowerBound (2 ^ 61 - 1) 127` (Nat, no wrap-around) the intended statement?
3. **Kernel trust.** Is relying on the Lean 4.35 kernel's GMP-accelerated `Nat` operations acceptable for
   "formally verified"? Would you require a second kernel (nanoda / lean4lean / con-leche) on the export?
4. **Meta-code data path.** Is a metaprogram that builds the data via `addDecl`, followed by a kernel replay and an
   independent export check, an acceptable trust story? Is there a known way in Lean 4.35 to bypass both?
5. **Statement pinning.** Is the `Target` module (imports only `Basic`, plain decimal numerals) sufficient against
   notation/instance/namespace attacks, or should the type of the final theorem be compared with a reference `Expr`
   produced by a separate tool?
6. **Mathlib.** Is using Mathlib's `lucas_primality` (from the binary cache) acceptable, or should the Pratt soundness be
   re-proved in core Lean / Mathlib be rebuilt from source for the final audit?
7. **Cost/benefit.** Given ≈ 10–30 CPU-hours (plus a replay), is the kernel-only route worth it compared with stating the
   result as "checked by `native_decide` + independent Python checkers"? Is there a materially cheaper sound encoding we
   missed (e.g. reflection over a compact proof-carrying format, or an external verified checker)?
8. **Prior art.** Are you aware of kernel-only certificate checks of comparable size (millions of entries) in Lean 4,
   and of pitfalls in splitting them over thousands of declarations?

## 9. What to read (≈ 600 lines in total)

`lean-cert/IntegerComplexity/Basic.lean`, `lean-cert/IntegerComplexity/PoC/{Selfridge,Checker}.lean` (Theorem C),
`lean-cert/ICLCert/KPilot/{Core,Sound,Load}.lean`, `lean-cert/ICLCert/KPilot/K40.lean`, `lean-cert/ICLCert/Audit/*.lean`,
`research/EXP-0006-kernel-only-m61/formal-proof-plan.md` §4 and §6, `adversarial-review.md`.
