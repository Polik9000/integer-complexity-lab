# lean/: Lean 4 formalization

Core Lean 4 (toolchain in `lean-toolchain`), no Mathlib yet, so it builds in seconds.

```bash
cd lean
lake build                                  # build everything
lake env lean scripts/CheckAxioms.lean      # axiom report for headline theorems
```

| File | Contents |
|------|----------|
| `IntegerComplexity/Basic.lean` | `Expr`, `eval`, `ones`; `UpperBound`, `LowerBound`, `HasComplexity`; basic lemmas (sub-additivity, sub-multiplicativity, ‖n‖ ≤ n) |
| `IntegerComplexity/Certificates/M61.lean` | **Generated** by `scripts/gen_certificates.py`: kernel-checked `UpperBound (2^61-1) 127` (two independent certificates) and `150` |
| `IntegerComplexity/Atlas/*.lean` | Structure Atlas F3 (PR #29, copied unchanged from commit `3d8bf16`): Theorem E (realization of drop patterns) and its supporting library |
| `IntegerComplexity/Atlas2/Width.lean` | Atlas II, loop T0010: `len3`; separation lemmas with logarithmic width and a threshold depending only on the defect (`sep_add_log`, `sep_mul_log`) |
| `IntegerComplexity/Atlas2/Onset.lean` | Explicit onset of the affine recurrence (Theorem A of T0003): `capture_explicit`, `affine_explicit`, `trajectory_explicit`, with `DefectLe N D := 3^(C N) ≤ 3^D * N^3` |
| `IntegerComplexity/Atlas2/Family.lean` | Explicit stability and γ-margin of 3^ℓ + c (`seed_explicit`), Lemma 1 of T0007 (`single_prices_explicit`), the T0007 family (`family_unstable`) |
| `IntegerComplexity/Atlas2/Target.lean` | **Statement only**: `Unstable`, `ManyUnstable` (for every r, at least (len3 X)^(r+1)/c distinct unstable n ≤ X) |
| `IntegerComplexity/Atlas2/Count.lean` | Proof `many_unstable : ManyUnstable` (block lists of exponents, uniqueness of base-3 sums, counting) |
| `IntegerComplexity/Atlas2/Dips.lean` | T0014, Věta 3: `dip`, `dip_corollary` — the onset of the affine formula for (1, 3^(2^p) − 1 − 3^j) is at least 2^(2·2^p − 3), i.e. exponential in the defect |
| `IntegerComplexity/Atlas2/DipsA.lean` | T0016: `F_lower` (F(a,b) ≥ C_*(a) + s(b)/S for S ≥ digit sums of divisors of a), `dipA` (dips of the affine formula for every a > 0 up to k ≈ 2^{2m/σ(a)}) |
| `IntegerComplexity/Atlas2/DipsPrime.lean` | T0021: `F_prime` (F(a,b) = C_*(a) + s(b) when a has no proper divisors and b < a), `dipG` (dips of the affine formula from any factorization D·R + 1 = 3^M, e.g. odd divisors of 3^M − 1) |
| `IntegerComplexity/Atlas2/SuperCount.lean` | T0029: `super_unstable` (for all large X, (len3 X)^(len3(len3 X)/60 − 5) ≤ #(distinct unstable n ≤ X)², i.e. #U(X) ≥ exp(c (ln ln X)²) with an explicit small c > 0) |
| `IntegerComplexity/Atlas2/Runs.lean` | T0030: `Path.gap_lower` (score certificates pay min(s y, H+1) for a coefficient with gap H), `unstable_runs` (`UnstableRuns`: for every L, arbitrarily far out L consecutive unstable numbers), `stable_runs` (`StableRuns`: the same for stable numbers); T0033: `unstable_runs_progression`, `stable_runs_progression` (the same inside every progression ρ + qℕ) |
| `IntegerComplexity/Atlas2/Reduction.lean` | T0034: `L1StarAt G P` (the one-point margin (L1*) of T0025 at k = P ℓ r for ℓ ≥ 3), `triple_cost` (T0025 Lemma 1: C(3N) ≤ 3k + C(a) + 5), `l1star_count` (polynomial point ⇒ 2^n distinct unstable numbers ≤ X whenever A((5G+2)(n+1))^d < len3 X), `l1star_power` (linear point ⇒ X ≤ B·|l|^A, i.e. #U(X) ≥ X^c) |
| `IntegerComplexity/Atlas2/Weight.lean` | T0035: `s_sum_terms` (s(Σ cᵢ3^eᵢ) ≤ Σ s cᵢ), `s_terms_bound` (all cᵢ < 3^B ⇒ s ≤ #terms·2B): the combinatorial step of the weight bound R-0356 (the covering inputs are not formalized) |
| `IntegerComplexity/Atlas2/SubCount.lean` | T0039: `L1StarOn` ((L1*) only on members with ℓ ≥ 3 passing a test `good`), `l1star_count_sub` (then as many distinct unstable numbers ≤ X as selected members of the block family, at a polynomial point), `goodBlk_all` (all selected: 2^n) |
| `IntegerComplexity/Atlas2/MuBound.lean` | T0042: `Path.one_lower` (T0039 Lemma 1a: offsets 1 ≤ x < e cost ≥ C_*(e)+1), `Path.mu_lower` / `F_mu_lower` (T0039 Věta 1: F(a,b) ≥ C_*(a) + min(s b, M+H+2) for 3b = a+1, `Gap a H`, `MuGe a b M`), `muGe_two` (Lemma 2b, sufficient direction), `muGe_prime`, `gap_prime` |
| `IntegerComplexity/Atlas2/Bridge.lean` | T0043-self: bridges over a zero block (T0041). `sum_bridge` (Lemma 1 (b)), `prod_inherit` / `prod_block` / `prod_bridge` (Lemma 2), `path_or_bridge` (Věta 4, structural form: a `Path` certificate or a bridge node of no larger defect), `F_of_no_bridge`, `F_of_digit_bounds` / `F_of_digit_bound` (Důsledek 5, relative to digit-sum bounds as hypotheses) |
| `IntegerComplexity/Atlas2/Quadratic.lean` | T0044: unconditional quadratic family for the stabilization index. `F_gen_lower` (gap bound for offsets that may exceed the coefficient, with peelings `x = T + 3^v*(a*y)`), `qOnes`/`qTail` (`qOnes n * qTail n q + 1 = 3^(q*n)`), `no_pow`, `wrap_cond`, `quad_lower`, `wrap_upper`, `K_of_columns`, `quad_family` (∀ n q ≥ 1, ∃ N ≥ X: `q*n ≤ K N` and `3^(star N) ≤ 3^(2q+n+2) N^3`), `not_linear` (no `K ≤ c·δ_st`), `not_H0008` (negation of the integer form of H-0008 (a)) |
| `IntegerComplexity/Atlas2/ShiftPrime.lean` | T0045: T0040 Věta 1 (`shift_family`, with `K_of_columns'` giving `3^(star N)·a^3 < 3^z·N^3`), kernel trial division (`chk`, `chk_spec`, `prime_of_chk`; `decide +kernel`), the prime `482·3^14 − 1` (`a482_prime`, `a482_C` from the T0040 certificate, `a482_star`), `a482_family` (K ≥ 14, δ_st < 7.13), `not_H0008_of`, `not_H0008'` |
| `IntegerComplexity/Atlas2/Cubic.lean` | T0046-self: heads that are products of two seeds. Repunits in base 3^L (`rep`, `rep_s_mul`, `rep_mul`, `c0_eq`), relative gap of the product head (`prod_head`), two-level gap bound (`two_aux`, `F_two_lower`), peeling arithmetic (`peel_m`, `zstruct`, `zsum`, `zfull`, `blockA5`), `cubic_lower`, `cubic_family` (K ≥ q1·q2·n, δ_st ≤ 2q1+q2+n+1, for 2q1+1 ≤ q2 after the red team; `s_mod2`, `two_le_s_two_mul`), `cubic_t2` (K ≥ 4t³+2t², δ_st ≤ 6t+2), `not_quadratic_large`, `cubic_t`, `not_quadratic` (no bound K ≤ c·δ_st²) |
| `IntegerComplexity/Atlas2/TwoBlock.lean` | T0047: blocks of twos `Z = H·3^(α+W) − c`. Inheriting steps of the path theorem for a block of twos: `sum_neg` (sum keeps the shape, c ↦ c+x), `prod_inherit_neg` (u ∣ H ⇒ u ∣ c, cofactor keeps the block), `pow_inherit_neg` (factor 3^r). Lemma 2⁻: `prod_block_neg` (block digits Y of the cofactor satisfy e + u·Y = 3^W·(H mod u), 0 < e < u, as for a zero block), `prod_bridge_neg` (2W ≤ s(u)·s(Y) + 2k for u ≤ 3^k). |
| `IntegerComplexity/Atlas2/Leader.lean` | T0048: factors of a leader `3^(K n)*n`. `min_split` (a tight product of a minimizer splits into minimizers for the 3-free parts: Lemma 1 (c)), `leader_no_three` (a leader with `K n > 0` is not `3·(previous)` at equal price: Lemma 1 (a)). |

Roadmap (RQ-5): formalize ‖n‖ ≥ 3 log₃ n in the integer form n³ ≤ 3^‖n‖ (this needs E(k) = max value
with k ones), then decide whether to move to Mathlib.
