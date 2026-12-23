import IntegerComplexity.Atlas.Results

open IntegerComplexity IntegerComplexity.Atlas

#check fixed_family
#check tree_family
#check pair_iff
#check many_primes

#print axioms IntegerComplexity.Atlas.expression_min
#print axioms IntegerComplexity.Atlas.complexity_iff
#print axioms IntegerComplexity.Atlas.specification
#print axioms IntegerComplexity.Atlas.necessary
#print axioms IntegerComplexity.Atlas.saving
#print axioms IntegerComplexity.Atlas.defect
#print axioms IntegerComplexity.Atlas.uniform
#print axioms IntegerComplexity.Atlas.sep_add
#print axioms IntegerComplexity.Atlas.sep_mul
#print axioms IntegerComplexity.Atlas.affine
#print axioms IntegerComplexity.Atlas.roots
#print axioms IntegerComplexity.Atlas.trajectory
#print axioms IntegerComplexity.Atlas.transfer
#print axioms IntegerComplexity.Atlas.seed
#print axioms IntegerComplexity.Atlas.single
#print axioms IntegerComplexity.Atlas.pairs
#print axioms IntegerComplexity.Atlas.unbounded
#print axioms IntegerComplexity.Atlas.full_charge
#print axioms IntegerComplexity.Atlas.insertion
#print axioms IntegerComplexity.Atlas.records
#print axioms IntegerComplexity.Atlas.prepend
#print axioms IntegerComplexity.Atlas.encode
#print axioms IntegerComplexity.Atlas.digits
#print axioms IntegerComplexity.Atlas.targets
#print axioms IntegerComplexity.Atlas.rich_step
#print axioms IntegerComplexity.Atlas.construction
#print axioms IntegerComplexity.Atlas.theoremE
#print axioms IntegerComplexity.Atlas.fixed_family
#print axioms IntegerComplexity.Atlas.tree_family
#print axioms IntegerComplexity.Atlas.characterization
#print axioms IntegerComplexity.Atlas.pair_iff
#print axioms IntegerComplexity.Atlas.many_primes

-- This type unfolds neither the sequence predicates nor any cost abbreviation.
example (d : Nat → Nat) (hd : ∃ H, ∀ j, H < j → d j = 0) :
    ∃ a b k₀ : Nat, 1 ≤ a ∧ 1 ≤ b ∧ 1 ≤ k₀ ∧ ¬3 ∣ b ∧
      ∀ k, k₀ ≤ k → ∀ j : Nat, 1 ≤ j →
      ∃ c c' : Nat,
        HasComplexity (3^(j-1)*(a*3^k+b)) c ∧
        HasComplexity (3^j*(a*3^k+b)) c' ∧ c+3 = c'+d j := by
  obtain ⟨a,b,k₀,ha,hb,h0,hu,h⟩ := fixed_family d hd
  refine ⟨a,b,k₀,ha,hb,h0,hu,fun k hk j hj => ?_⟩
  have hn : 0 < a*3^k+b := by omega
  exact ⟨_,_,exactC (pos hn (j-1)),exactC (pos hn j),h k hk j hj⟩

-- Empty support including a deliberately nonzero dummy index.
example : Family (fun j => if j = 0 then 99 else 0) :=
  theoremE _ ⟨0,fun j hj => by simp [show j ≠ 0 by omega]⟩

-- §7, waits 2 and 3. The second event is at absolute index 5.
example : Family (fun j => if j = 2 then 1 else if j = 5 then 4 else 0) :=
  theoremE _ ⟨5,fun j hj => by simp [show j ≠ 2 by omega, show j ≠ 5 by omega]⟩
example : mass [(3,4)] 1 = 13 := by decide
example : loss [(2,1),(3,4)] 0 4 = 1 ∧ loss [(2,1),(3,4)] 0 5 = 5 := by decide

-- Consecutive positive drops and an infinite tail, no horizon supplied to the conclusion.
example : Family (fun j => if j ≤ 2 then 7 else 0) :=
  theoremE _ ⟨2,fun j hj => by simp [show ¬j ≤ 2 by omega]⟩

-- Necessity rules out infinitely many positive terms, even if all are small.
example (n : Nat) : ¬ Realizes n (fun _ => 1) := by
  intro h
  obtain ⟨r,hr⟩ := necessary h
  exact Nat.one_ne_zero (hr (r+1) (by omega))

example : K 1 = 1 ∧ Delta 1 = 1 := one_case.2.2
example : ¬ ∃ e : Expr, e.eval = 0 := by
  rintro ⟨e,he⟩
  have := e.eval_pos
  omega
