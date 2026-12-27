import IntegerComplexity
-- Run: lake env lean scripts/CheckAxioms.lean
-- Expected: no `sorryAx`, and no axioms beyond Lean's standard ones (or none at all).
#print axioms IntegerComplexity.Certificates.M61.upperBound_c_m61_ub127_icl_peel
#print axioms IntegerComplexity.Certificates.M61.upperBound_c_m61_ub127_board_pr4
#print axioms IntegerComplexity.upperBound_self
-- EXP-0004 proof of concept (expected: at most [propext, Quot.sound])
#print axioms IntegerComplexity.Expr.selfridge
#print axioms IntegerComplexity.lowerBound_of_cube
#print axioms IntegerComplexity.theoremC
#print axioms IntegerComplexity.checkAll_sound
#print axioms IntegerComplexity.lowerBound_of_check
#print axioms IntegerComplexity.PoC.M10.exact
-- Structure Atlas F3
#print axioms IntegerComplexity.Atlas.fixed_family
#print axioms IntegerComplexity.Atlas.tree_family
#print axioms IntegerComplexity.Atlas.unbounded
#print axioms IntegerComplexity.Atlas.many_primes
-- Atlas II, loop T0010a (logarithmic-width separation)
#print axioms IntegerComplexity.Atlas.sep_add_log
#print axioms IntegerComplexity.Atlas.sep_mul_log
#print axioms IntegerComplexity.Atlas.sep_weight_log
-- Atlas II, loop T0010a (explicit onset of the affine recurrence, Theorem A in Lean)
#print axioms IntegerComplexity.Atlas.capture_explicit
#print axioms IntegerComplexity.Atlas.affine_explicit
#print axioms IntegerComplexity.Atlas.trajectory_explicit
-- Atlas II, loop T0010b-1 (explicit seed, Lemma 1 of T0007, the T0007 family)
#print axioms IntegerComplexity.Atlas.seed_explicit
#print axioms IntegerComplexity.Atlas.single_prices_explicit
#print axioms IntegerComplexity.Atlas.family_unstable
-- Atlas II, loop T0010: #U(X) ≥ c (log X)^(r+1) for every r (target statement in Atlas2/Target.lean)
#print axioms IntegerComplexity.Atlas.many_unstable
-- Atlas II, loop T0014 Věta 3 (onset of the affine formula is exponential in the defect)
#print axioms IntegerComplexity.Atlas.dip
#print axioms IntegerComplexity.Atlas.dip_corollary
-- Atlas II, loop T0016 (F lower bound; dips for every a > 0)
#print axioms IntegerComplexity.Atlas.F_lower
#print axioms IntegerComplexity.Atlas.dipA
-- Atlas II, loop T0021: F(a,b) = C_*(a) + s(b) for prime a and b < a; dips from any factorization D*R + 1 = 3^M
#print axioms IntegerComplexity.Atlas.F_prime
#print axioms IntegerComplexity.Atlas.dipG
-- Atlas II, loop T0029: superpolylogarithmically many unstable numbers
#print axioms IntegerComplexity.Atlas.super_unstable
-- Atlas II, loop T0030: long runs of unstable and of stable numbers
#print axioms IntegerComplexity.Atlas.Path.gap_lower
#print axioms IntegerComplexity.Atlas.unstable_runs
#print axioms IntegerComplexity.Atlas.stable_runs
-- Atlas II, loop T0033: runs inside every arithmetic progression
#print axioms IntegerComplexity.Atlas.unstable_runs_progression
#print axioms IntegerComplexity.Atlas.stable_runs_progression
-- Atlas II, loop T0034: conditional reductions (L1*) => #U(X) >= X^c, polynomial threshold => exp(c (log X)^(1/d))
#print axioms IntegerComplexity.Atlas.triple_cost
#print axioms IntegerComplexity.Atlas.l1star_count
#print axioms IntegerComplexity.Atlas.l1star_power
-- Atlas II, loop T0035: combinatorial step of the weight bound
#print axioms IntegerComplexity.Atlas.s_terms_bound
-- Atlas II, loop T0039: counting reduction for a selected sub-family
#print axioms IntegerComplexity.Atlas.l1star_count_sub
#print axioms IntegerComplexity.Atlas.goodBlk_all
-- Atlas II, loop T0042: the mu-refinement of the gap lower bound (T0039 Věta 1, Lemma 1a, Lemma 2b)
#print axioms IntegerComplexity.Atlas.Path.one_lower
#print axioms IntegerComplexity.Atlas.Path.mu_lower
#print axioms IntegerComplexity.Atlas.F_mu_lower
#print axioms IntegerComplexity.Atlas.muGe_two
#print axioms IntegerComplexity.Atlas.muGe_prime
#print axioms IntegerComplexity.Atlas.gap_prime
-- Atlas II, loop T0043-self: bridges over a zero block (T0041 Lemma 1 (b), Lemma 2, Věta 4 structural form)
#print axioms IntegerComplexity.Atlas.sum_bridge
#print axioms IntegerComplexity.Atlas.prod_inherit
#print axioms IntegerComplexity.Atlas.prod_block
#print axioms IntegerComplexity.Atlas.prod_bridge
#print axioms IntegerComplexity.Atlas.path_or_bridge
#print axioms IntegerComplexity.Atlas.F_of_no_bridge
#print axioms IntegerComplexity.Atlas.tight_sum_small
#print axioms IntegerComplexity.Atlas.F_of_digit_bounds
#print axioms IntegerComplexity.Atlas.F_of_digit_bound
#print axioms IntegerComplexity.Atlas.F_gen_lower
#print axioms IntegerComplexity.Atlas.qTail_spec
#print axioms IntegerComplexity.Atlas.no_pow
#print axioms IntegerComplexity.Atlas.wrap_cond
#print axioms IntegerComplexity.Atlas.quad_lower
#print axioms IntegerComplexity.Atlas.wrap_upper
#print axioms IntegerComplexity.Atlas.K_of_columns
#print axioms IntegerComplexity.Atlas.quad_family
#print axioms IntegerComplexity.Atlas.not_linear
#print axioms IntegerComplexity.Atlas.not_H0008
#print axioms IntegerComplexity.Atlas.K_of_columns'
#print axioms IntegerComplexity.Atlas.shift_family
#print axioms IntegerComplexity.Atlas.chk_spec
#print axioms IntegerComplexity.Atlas.prime_of_chk
#print axioms IntegerComplexity.Atlas.a482_chk
#print axioms IntegerComplexity.Atlas.a482_prime
#print axioms IntegerComplexity.Atlas.a482_C
#print axioms IntegerComplexity.Atlas.a482_star
#print axioms IntegerComplexity.Atlas.a482_family
#print axioms IntegerComplexity.Atlas.not_H0008_of
#print axioms IntegerComplexity.Atlas.not_H0008'
-- T0046-self: product-of-seed heads (Atlas2/Cubic.lean)
#print axioms IntegerComplexity.Atlas.rep_s_mul
#print axioms IntegerComplexity.Atlas.rep_mul
#print axioms IntegerComplexity.Atlas.prod_head
#print axioms IntegerComplexity.Atlas.two_aux
#print axioms IntegerComplexity.Atlas.F_two_lower
#print axioms IntegerComplexity.Atlas.peel_m
#print axioms IntegerComplexity.Atlas.zstruct
#print axioms IntegerComplexity.Atlas.zsum
#print axioms IntegerComplexity.Atlas.blockA5
#print axioms IntegerComplexity.Atlas.zfull
#print axioms IntegerComplexity.Atlas.cubic_lower
#print axioms IntegerComplexity.Atlas.cubic_family
#print axioms IntegerComplexity.Atlas.cubic_t
#print axioms IntegerComplexity.Atlas.not_quadratic
-- T0046 red-team fixes: weakened hypothesis 2q1+1 ≤ q2, t-line q2 = 2t+1, large-D form, remaining helpers
#print axioms IntegerComplexity.Atlas.s_mod2
#print axioms IntegerComplexity.Atlas.two_le_s_two_mul
#print axioms IntegerComplexity.Atlas.cubic_t2
#print axioms IntegerComplexity.Atlas.not_quadratic_large
#print axioms IntegerComplexity.Atlas.rep_s
#print axioms IntegerComplexity.Atlas.rep_add
#print axioms IntegerComplexity.Atlas.rep_lt
#print axioms IntegerComplexity.Atlas.rep_mod
#print axioms IntegerComplexity.Atlas.qTail_rep
#print axioms IntegerComplexity.Atlas.c0_eq
-- T0047: blocks of twos (Atlas2/TwoBlock.lean)
#print axioms IntegerComplexity.Atlas.sum_neg
#print axioms IntegerComplexity.Atlas.prod_inherit_neg
#print axioms IntegerComplexity.Atlas.pow_inherit_neg
#print axioms IntegerComplexity.Atlas.prod_block_neg
#print axioms IntegerComplexity.Atlas.prod_bridge_neg
-- T0048: factors of a leader (Atlas2/Leader.lean)
#print axioms IntegerComplexity.Atlas.min_split
#print axioms IntegerComplexity.Atlas.leader_no_three
-- T0053: dichotomy count for the block family (Atlas2/Dichotomy.lean)
#print axioms IntegerComplexity.Atlas.length_filter_split
#print axioms IntegerComplexity.Atlas.fama_inj
#print axioms IntegerComplexity.Atlas.dichotomy_count_sub
-- T0055: T0052 Tvrzení 1 (first inequality) and T0053 Věta 1 (counting form) (Atlas2/Barrier.lean)
#print axioms IntegerComplexity.Atlas.barrier_family
#print axioms IntegerComplexity.Atlas.unstable_of_margin
#print axioms IntegerComplexity.Atlas.nval_inj
#print axioms IntegerComplexity.Atlas.dichotomy_count
#print axioms IntegerComplexity.Atlas.dichotomy_count_Q
-- T0057: δ_st → ∞ in the quadratic and cubic families (Atlas2/StableLower.lean)
#print axioms IntegerComplexity.Atlas.star_lower_of_F
#print axioms IntegerComplexity.Atlas.cube_two
#print axioms IntegerComplexity.Atlas.K_of_columns_two
#print axioms IntegerComplexity.Atlas.quad_family_two
#print axioms IntegerComplexity.Atlas.quad_q_two
#print axioms IntegerComplexity.Atlas.cubic_head_lower
#print axioms IntegerComplexity.Atlas.cubic_family_two
#print axioms IntegerComplexity.Atlas.cubic_t2_two
-- T0056: plus-cost lemma (Lemma P) and Důsledek P for r = 1, 2 (Atlas2/PlusCost.lean)
#print axioms IntegerComplexity.Atlas.Path.plus_cost
#print axioms IntegerComplexity.Atlas.Path.plus_three
#print axioms IntegerComplexity.Atlas.plus_three_r2
#print axioms IntegerComplexity.Atlas.plus_three_r1
-- T0060: Horner certificates of T0054 (Věta 2, Tvrzení 3) (Atlas2/Horner.lean)
#print axioms IntegerComplexity.Atlas.horner_eq
#print axioms IntegerComplexity.Atlas.horner_bound
#print axioms IntegerComplexity.Atlas.horner_cert
#print axioms IntegerComplexity.Atlas.horner_minus
#print axioms IntegerComplexity.Atlas.horner_minus_delta
#print axioms IntegerComplexity.Atlas.alt_eq
#print axioms IntegerComplexity.Atlas.altG_bound
#print axioms IntegerComplexity.Atlas.alt_cert
#print axioms IntegerComplexity.Atlas.alt_plus
#print axioms IntegerComplexity.Atlas.alt_plus_delta
-- T0059: monotonicity of the defect function and the two-part digit bound (Atlas2/DefectMono.lean)
#print axioms IntegerComplexity.Atlas.lin_pow_mono
#print axioms IntegerComplexity.Atlas.s_two_terms

-- PR #33 (63331d2), R-0359. Keep the old premise here solely as a negative control.
namespace Audit
open IntegerComplexity.Atlas

def OldMargin (G : Nat) (P : Nat → Nat → Nat) : Prop :=
  ∀ (es : List Nat) (l : Nat), Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) →
    3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))

-- R-0359. The original domain permits l = 0, es = [].
theorem impossible (G : Nat) (P : Nat → Nat → Nat) : ¬ OldMargin G P := by
  intro h
  have bad := h [] 0 (by trivial) (by simp) (by trivial)
  change 3 * P 0 1 + C 12 + 3 ≤ C (3^(P 0 1)*12 + 4) at bad
  generalize P 0 1 = k at bad
  have hc : 6 ≤ C 12 := by
    have e := cube (n := 12) (by decide)
    apply Nat.le_of_not_gt
    intro hlow
    have h5 := pm (show C 12 ≤ 5 by omega)
    omega
  have eq : 3^k * 12 + 4 = 4 * (3^(k+1)+1) := by
    rw [Nat.pow_succ, Nat.mul_add, Nat.mul_comm 4 (3^k * 3)]
    omega
  rw [eq] at bad
  have := cm (a := 4) (b := 3^(k+1)+1) (by decide) (by omega)
  have := cu (n := 4) (by decide)
  have := pow_add_one_cost k
  omega

-- Pin the corrected domain in both directions. In particular ℓ = 3 is included.
def Margin (G : Nat) (P : Nat → Nat → Nat) : Prop :=
  ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) →
    3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))

example (G P) : L1StarAt G P = Margin G P := rfl
example (G P) : L1StarOn G P (fun _ _ => true) ↔ Margin G P :=
  ⟨fun h es l hl ha he hg => h es l hl ha he hg rfl, fun h es l hl ha he hg _ => h es l hl ha he hg⟩

-- The dichotomy branch must also accept the corrected premise, with no obligations below 3.
example {G A d : Nat} {P : Nat → Nat → Nat} {good : List Nat → Nat → Bool} (hG : 1 ≤ G)
    (hL : ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) → good es l = true →
      Unstable (fama es l) ∨ 3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es))))
    (hP1 : ∀ l r, l + 1 ≤ P l r) (hP2 : ∀ l r, 1 ≤ r → P l r + l + 1 ≤ A * (l + r)^d) :
    ∀ X n, A * ((5*G+2)*(n+1))^d < len3 X →
      ∃ lst : List Nat, lst.Nodup ∧ (goodBlk G n good).length ≤ 2 * lst.length ∧
        ∀ N ∈ lst, Unstable N ∧ N ≤ X :=
  dichotomy_count_sub hG hL hP1 hP2

end Audit
#print axioms Audit.impossible

-- Atlas III A, RQ-15
#print axioms IntegerComplexity.Atlas.BaseTwo.consecutive_gap
#print axioms IntegerComplexity.Atlas.BaseTwo.block_cost
#print axioms IntegerComplexity.Atlas.BaseTwo.from_block
#print axioms IntegerComplexity.Atlas.BaseTwo.dyadic_lower
#print axioms IntegerComplexity.Atlas.BaseTwo.offset_price
#print axioms IntegerComplexity.Atlas.BaseTwo.lift_stable
#print axioms IntegerComplexity.Atlas.BaseTwo.pulse_from_block
