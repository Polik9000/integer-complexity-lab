# T0046 red team — phase 1 (Lean and statement, before reading the T0046 README)

Reviewer: independent-context AI red team (same model family as the author; fresh context).
Date: 2026-12-25. Worktree `research/loop`, reviewed at commit `5eb61bb` (the Lean file is
byte-identical to `f614ab0`; `5eb61bb` only adds RESULTS/LOG/paper rows).
Environment: x86_64, 4 cores, Lean 4.35.0 (local toolchain), Python 3.13.

Disclosure: before writing this file I had not opened `research/atlas2/T0046-product-heads/README.md`,
`check_cubic.py`/`.txt` or any review file. A `grep` of `RESULTS.md` for the rows R-0358, R-0372..R-0374
also printed the rows R-0376/R-0377 (added by the author while this review ran). I read them only
as a statement summary; the checks below are made on the Lean file.

## (a) Build and axioms

| Check | Result |
|---|---|
| `lake build` | `Build completed successfully (42 jobs)`; the only warnings are in `SuperCount.lean` and `Bridge.lean` (unrelated) |
| Fresh recompilation `lake env lean IntegerComplexity/Atlas2/Cubic.lean` (no cached olean) | no output (no error, no warning), 8.6 s wall |
| `lake env lean scripts/CheckAxioms.lean` | `rep_s_mul, peel_m, zsum`: `[propext, Quot.sound]`; `rep_mul, prod_head, two_aux, F_two_lower, zstruct, blockA5, zfull, cubic_lower, cubic_family, cubic_t, not_quadratic`: `[propext, Classical.choice, Quot.sound]` |
| `grep` of `Cubic.lean` for `sorry, native_decide, axiom, admit, unsafe, implemented_by, extern, opaque, ofReduceBool` | no hit |
| same `grep` over `IntegerComplexity/` (whole import chain) plus `skipKernelTC`, `set_option` in Cubic/Quadratic | no hit (only a comment in `ShiftPrime.lean` saying no `native_decide` is used) |
| `Cubic.lean` imported by `IntegerComplexity.lean` (so `lake build` covers it) | yes, line 26 |

Verdict (a): **passes.** Only the three standard axioms.

## (b) Faithfulness of the statements

Definitions checked at the source:
* `C n` (`Atlas/Spec.lean`): for `n > 0` the chosen `k` with `HasComplexity n k` = `UpperBound ∧ LowerBound`
  over `Expr` (`one | add | mul`, `ones` counts leaves). This is ‖n‖ (A005245).
* `L n j = C(3^j n) − 3j` (truncated subtraction, but `scale_lb` gives `3j ≤ C(3^j n)`, so no truncation).
* `star n` = the minimum value of `L n ·` (`hasMin` via `least`); `K n` = the least index attaining it.
  Since `L n` is antitone (`anti`), this is the usual stabilization index. Matches the claim.
* `δ_st(N) = star N − 3 log₃ N`. `3^(star N) ≤ 3^D·N^3` ⇔ `star N ≤ D + 3 log₃ N` ⇔ `δ_st(N) ≤ D`. Correct integer form.

Statements:
* `cubic_family (n q1 q2 X) (1 ≤ n) (1 ≤ q1) (3q1+1 ≤ q2) (q2+1 ≤ 2q1n) : ∃ N, X ≤ N ∧ q1*q2*n ≤ K N ∧ 3^(star N) ≤ 3^(2q1+q2+n+1)·N^3`.
  Exactly the claim; inequalities point the right way (lower bound on `K`, upper bound on `δ_st`).
* `cubic_t (t X) (1 ≤ t) : ∃ N, X ≤ N ∧ t(3t+1)(3t) ≤ K N ∧ 3^(star N) ≤ 3^(8t+2)·N^3`. This instantiates
  `cubic_family` with `n = 3t, q1 = t, q2 = 3t+1` and discharges `3t+2 ≤ 6t²` inside the proof, so the
  hypotheses of `cubic_family` are satisfiable for every `t ≥ 1` (not vacuous). `t(3t+1)(3t) = 9t³+3t²`.
* `not_quadratic (c X) : ∃ N D, X ≤ N ∧ 3^(star N) ≤ 3^D·N^3 ∧ c·D·D < K N`. No hypotheses. Since
  `0 ≤ δ_st(N) ≤ D` (lower bound from `cube`), `c·δ_st(N)² ≤ c·D² < K(N)`, so no bound `K ≤ c·δ_st²`
  (c natural; a real c is rounded up; an additive constant c′ is absorbed because D ≥ 2) holds for all n.
  Here `D = 8(12c+12)+2` is fixed by `c`; "arbitrarily large D" is true only across `c` (the phrase in R-0377
  "arbitrarily large N and D" is slightly loose; `N` is arbitrarily large for each `c`).

Constant: from `K ≥ 9t³` and `δ_st ≤ 8t+2` follows `K ≥ (9/512)(δ_st − 2)³` for the family. Correct.

Verdict (b): **faithful**, hypotheses satisfiable, no vacuity.

## (c) Mathematical reconstruction from the Lean file

Notation: `U = (3^n−1)/2` (`qOnes`), `c1 = qTail n q1 = 2·rep n q1` (s = 2q1), `c2 = rep (q1 n) q2` (s = q2),
`c0 = c1c2 = qTail n (q1q2)` (`c0_eq` via `rep_mul`), `U·c0 + 1 = 3^h`, `h = q1q2n` (`qTail_spec`).
`a1 = 3^ℓ1 + c1`, `a2 = 3^ℓ2 + c2`, `a = a1a2`.

1. **Seeds** (`seed_explicit`, earlier work): for ℓ1, ℓ2 beyond an explicit onset, `Gap a1 (n+2+q2)`,
   `Gap a2 (n+1)` and `C = star = 3ℓ + s(c)` for both seeds.
2. **`prod_head`** (k = ℓ2 ≥ k0, k0 non-explicit, depends on a1): `a = 3^k a1 + c2 a1`. If a split `d·f`
   (d ≤ f, d ≠ a1) had `star d + star f < star a1 + 3k + s c2 + G`, `sep_mul` gives `d | c2a1` and
   `d | 3^k a1`, hence `d | a1` (`cancel3`, 3 ∤ d), `a1 = d·i` with `i > 1`; then `f = 3^k i + c2 i` and
   `star f ≥ 3k + star i` (`stable_bound`, uniformly over i ≤ a1, v ≤ c2a1 via `Ev.bound`), and `Gap a1 H1`
   with `H1 ≥ G + s c2` gives the contradiction. Second part: `star a ≥ 3ℓ2 + star a1` (`stable_bound`).
   Checked: the statement excludes exactly the two factors `a1`, `a2` (`u ≠ a1 ∧ c ≠ a1`).
3. **`two_aux`/`F_two_lower`**: induction over `Path (a1a2) y z` with an accumulated offset
   `x = T + 3^w y`. Cases: `stop` → `hal`; `plus` → `s(T+3^w x') ≤ s T + C x'`; `times` with `u = 1`
   (shift), `c = 1` (whole multiple of `a` peeled → `hbe` plus `Path.unit`), `u = a1` (then `c = a2`,
   finish with `gen_aux` on `a2`, `G − s T`, needs `G ≤ H2+1`), `c = a1` (symmetric with `a1`, `G ≤ H1+1`),
   otherwise `hrel` + `Path.lower`. All constructors of `Path` are covered; the case split is exhaustive.
   Correctly no "Gap a" for the composite head is assumed — only the weaker `hrel` (all splits except a1·a2).
4. **`peel_m`**: from `3^i x = U·A + 1` and `x = T + 3^v A y` one gets `3^i T = A·m + 1`, `m = U − 3^(i+v)y`,
   `1 ≤ m < U` (m = 0 would give 3 | 1), and `s U ≤ s m + s y` (subadditivity). Correct.
5. **`zstruct`/`zsum`/`zfull`**: `3^i Z = a·m + 1`, `1 ≤ i ≤ h`, `1 ≤ m ≤ U` forces
   `Z = 3^(ℓ2−i)(3^ℓ1 m + c1 m) + 3^(ℓ1−i) c2 m + W`, `3^i W = c0 m + 1`, the blocks do not overlap
   (ℓ1 ≥ 2h+n, ℓ2 ≥ ℓ1+h+n), `s(c1 m) = q1 s(2m)` (2m < 3^n) and `s(c2 m) = q2 s(m)` (m < 3^(q1 n)), so
   `s Z = s m + q1 s(2m) + q2 s m + s W`, `s W ≥ 1`. Correct.
6. **`cubic_lower`** (j < h, x = 3^j b, i = h − j ≥ 1), `G = n+2`:
   * `hal`: `s x = n + 2q1 n + q2 n + s W0 ≥ q2 + n + 2` and `star a ≥ star a1 + star a2 − q2`.
   * `hbe` (peel a): `s T + s y ≥ (s m + s y) + q1 + q2 + 1 ≥ n + q1 + q2 + 1 ≥ q2 + n + 2`.
   * `hd1` (peel a1 first): `s x ≤ s T + (1+2q1) s y`; if `s y ≤ n+1` then
     `s T + s y ≥ n + q2 n + 1 − 2q1 ≥ n + 2 + q1` (uses q2 ≥ 3q1+1). Then a2 from y: re-peel the whole `a`
     from `T' = T + 3^v a1 T1`, use `zfull` on `T'`; if `s T1 ≤ s m + 1`,
     `s T + s T1 + s y' ≥ n + 1 + (q1+1) s m − q1 ≥ n + 2` (uses q2 ≥ 3q1+1 again).
   * `hd2` (peel a2 first): if `s y ≤ n+1`, `s T + s y ≥ n + 2q1 n + 1 − q2 ≥ n + 2` **iff** `q2 + 1 ≤ 2q1 n`
     — this is where the second hypothesis is used. Then a1 from y: `blockA5` (far block 3^ℓ2 aligns;
     either D = 0 → 3^i T = 1, impossible; or a borrow → `s T ≥ 2(e−P) ≥ n+2`; or no borrow →
     `s T + s T1 ≥ s HZ + 1 ≥ s m + 2`).
7. **Wrap** (`wrap_upper`): `F(a, U a + 1) ≤ C a + s U + 1 ≤ C a1 + C a2 + n + 1`. With `K_of_columns`
   (`trajectory`): all columns j < h cost ≥ z+1, column h costs ≤ z = star a1 + star a2 + n + 1 ⇒
   `K(N) ≥ h` and `star N ≤ 3k + z`, and `3^z ≤ 3^(2q1+q2+n+1) a^3` because `3^(3ℓ1+3ℓ2) ≤ a^3`.

I re-derived every inequality in 6 by hand; they agree with the Lean `omega` goals. No lemma statement is
trivially true or misleading. Docstrings match the statements (`prod_head` "penalized by G" = non-strict ≤).
Small remark: `blockA5`'s docstring says "a long run of 2s"; the Lean conclusion is just `n+2 ≤ s T`
(fine). The "ℓ2 ≫ ℓ1" threshold k0 is **non-explicit** (`Ev` from `prod_head`), so the witnesses N are not
explicit numbers; this is fine for an existence theorem but must not be advertised as explicit.

Extra check (not in Lean, my own argument): along the constructed family also
`δ_st(N) ≥ 2q1 + q2 − o(1)` (stronger than `2q1 − o(1)`): ℓ2 ≥ k0 ≥ the `trajectory` threshold of
(a1, c2a1), so `star a = 3ℓ2 + min_j F(a1, 3^j c2 a1)`, and `F_gen_lower` with `G = q2`, `H = n+2+q2`
applies: `s(c2a1) = q2 + 2q1q2 ≥ q2`, and every peeling `3^j c2 a1 = T + 3^v a1 y` has
`s T + s y ≥ s(c2 a1) − 2q1 s y ≥ q2` (if `s y ≤ q2`; trivially otherwise). So `star a = star a1 + star a2`
exactly, `δ_st(a) = 2q1 + q2 − O(3^(−ℓ1+h))` and `δ_st(N) ∈ [2q1+q2 − o(1), 2q1+q2+n+1]`. In particular
the family really is cubic in δ_st (δ_st ≥ 5t+1−o(1) on the t-line), not an artefact of a loose upper bound.

Verdict (c): **no gap found**; proof understood and consistent with the Lean development.

## (d) Consistency with earlier results

* **R-0358** (`PROVEN` rel. `LITERATURE`): `K ≤ 2^(δ_st + O(log(δ_st+2)))`. Cubic `K ≈ (9/512)δ³` is far below. ✔
* **R-0372/R-0373** (quadratic family, `not_linear`, `not_H0008`): weaker lower bounds, same mechanism. ✔
  R-0373's "context" line `(D−2)²/8 ≲ K_max(D)` is superseded, not contradicted.
* **R-0374**: lemma `s(T) + s(a′)s(y) ≥ 2h+1` — at the wrap `T = 1, y = U, a′ = a mod 3^h = c0`:
  `1 + 2q1q2·n = 2h+1`, equality, consistent. The consequence (`δ_st(N) ≥ 2√(2h)+1−o(1)`) needs (ii)
  `δ_st(a) ≥ s(a mod 3^h) − o(1) = 2q1q2 − o(1)`, but here `δ_st(a) ≈ 2q1+q2 < 2q1q2` (q2 ≥ 4). (ii) fails, so
  no contradiction. The general version is only `CONJECTURE`; its hypothesis "stable head with gap ≥ s(b)"
  also fails here (`a1·a2` is a cheap split: no `Gap a H` with `H ≥ q2`, while `s(b) = n(1+2q1+q2)+1`).
* **R-0344** (H-0008 for δ_st < 4.61, conditional on S_43): family members have `K ≥ 12 > 7`, so they must
  have δ_st ≥ 4.61. By the extra check above `δ_st(N) ≥ 2q1+q2 − o(1) ≥ 6 − o(1)`. ✔ (With only the
  `2q1 − o(1)` bound this would not be visible for q1 ≤ 2; worth recording the stronger bound.)
* R-0311, R-0314, R-0366 (lower bounds / conditional superpolynomial): no conflict (lower bounds cannot
  contradict lower bounds; N is huge).

Verdict (d): **consistent**; no `PROVEN` statement is contradicted.

## Phase-1 verdict

**Correct and faithfully formalized.** `cubic_family`, `cubic_t`, `not_quadratic` are machine-checked with
only `propext, Classical.choice, Quot.sound`, state exactly the claim (integer form of δ_st is right), have
satisfiable hypotheses and no hidden conditions. Points to carry into phase 2: (1) witnesses are not explicit
(k0 from `Ev`); (2) "arbitrarily large D" only across c; (3) the lower bound `δ_st(N) ≥ 2q1+q2−o(1)` is
provable and should replace/augment `2q1 − o(1)` (needed to see consistency with R-0344 for q1 ≤ 2).
