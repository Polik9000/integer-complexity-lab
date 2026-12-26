import IntegerComplexity.PoC.Selfridge

/-! The specification uses the existing binary syntax. Only positive arguments
are mathematical inputs. The totalization at zero is kept out of all minima. -/
namespace IntegerComplexity.Atlas

theorem least {P : Nat → Prop} (h : ∃ n, P n) :
    ∃ n, P n ∧ ∀ m, P m → n ≤ m := by
  obtain ⟨n, hn⟩ := h
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases q : ∃ m, m < n ∧ P m
    · obtain ⟨m, hm, hp⟩ := q
      exact ih m hm hp
    · exact ⟨n, hn, fun m hp => Nat.le_of_not_gt fun hm => q ⟨m, hm, hp⟩⟩

theorem optimum {n : Nat} (hn : 0 < n) : ∃ k, HasComplexity n k := by
  obtain ⟨k, hk, hmin⟩ := least (P := UpperBound n) ⟨n, upperBound_self hn⟩
  exact ⟨k, hk, fun e he => hmin _ ⟨e, he, Nat.le_refl _⟩⟩

noncomputable def C (n : Nat) := if h : 0 < n then (optimum h).choose else 0

theorem exactC {n : Nat} (hn : 0 < n) : HasComplexity n (C n) := by
  unfold C
  rw [dite_eq_left hn]
  exact (optimum hn).choose_spec

theorem leC {n k : Nat} (hn : 0 < n) (h : LowerBound n k) : k ≤ C n := by
  obtain ⟨e, he, hc⟩ := (exactC hn).1
  exact Nat.le_trans (h e he) hc

theorem C_le {n k : Nat} (h : UpperBound n k) : C n ≤ k := by
  obtain ⟨e, rfl, he⟩ := h
  exact Nat.le_trans ((exactC e.eval_pos).2 e rfl) he

theorem complexity_iff {n k : Nat} (hn : 0 < n) : HasComplexity n k ↔ C n = k :=
  ⟨fun h => Nat.le_antisymm (C_le h.1) (leC hn h.2), fun h => h ▸ exactC hn⟩

theorem expression_min {n : Nat} (hn : 0 < n) :
    (∃ e : Expr, e.eval = n ∧ e.ones = C n) ∧
    ∀ e : Expr, e.eval = n → C n ≤ e.ones := by
  obtain ⟨e, hv, he⟩ := (exactC hn).1
  exact ⟨⟨e, hv, Nat.le_antisymm he ((exactC hn).2 e hv)⟩, (exactC hn).2⟩

/-- Only indices 1,2,... are sampled. The arbitrary value d 0 is irrelevant. -/
def FiniteSupport (d : Nat → Nat) : Prop := ∃ H, ∀ j, H < j → d j = 0

def Realizes (n : Nat) (d : Nat → Nat) : Prop :=
  0 < n ∧ ∀ i : Nat, C (3^i * n) + 3 = C (3^(i+1) * n) + d (i+1)

def Family (d : Nat → Nat) : Prop :=
  ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬3 ∣ b ∧
    ∀ k, k₀ ≤ k → Realizes (a * 3^k + b) d

/-- Target proposition, not a proof or a premise of the construction. -/
def TheoremE : Prop := ∀ d : Nat → Nat, FiniteSupport d → Family d

theorem specification : TheoremE ↔
    ∀ d : Nat → Nat, (∃ H, ∀ j, H < j → d j = 0) →
      ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬3 ∣ b ∧
        ∀ k, k₀ ≤ k → ∀ j : Nat, 1 ≤ j →
          C (3^(j-1) * (a * 3^k + b)) + 3 = C (3^j * (a * 3^k + b)) + d j := by
  constructor
  · intro h d hd
    obtain ⟨a,b,r,ha,hb,hr,hu,hk⟩ := h d hd
    refine ⟨a,b,r,ha,hb,hr,hu,fun k hle j hj => ?_⟩
    cases j with
    | zero => omega
    | succ i => exact (hk k hle).2 i
  · intro h d hd
    obtain ⟨a,b,r,ha,hb,hr,hu,hk⟩ := h d hd
    exact ⟨a,b,r,ha,hb,hr,hu,fun k hle => ⟨by omega, fun i => hk k hle (i+1) (by omega)⟩⟩

end IntegerComplexity.Atlas
