import ICLCert.KPilot.Sound
import ICLCert.KPilot.Fast

/-!
# EXP-0007: soundness of the optimised checker (`kcertF_sound`) and of `Checked` assembly

Same strong induction on the value as `kcert_sound`; only the lower-bound function changes (`lbF`). Reused unchanged:
`find?_mem`, `allB_mem`, `allB_split`, `startK_sound`, `selfFrom_sound`, `theoremC`, `sumsFrom_sound`,
`prodsK_sound`, `lowerBound_of_cube`, `primes_valid`, `final_sound`.
-/

namespace ICLCert.K
open IntegerComplexity ICLCert

theorem Checked.split {f : Nat → Nat → Nat → Bool} {p : Nat} {l r : KTree}
    (hl : Checked f l) (hr : Checked f r) : Checked f (KTree.split p l r) :=
  ⟨KTree.allB_split hl.ok hr.ok⟩

theorem lbF_sound {G : KTree} {bound : Nat}
    (h : ∀ w, w < bound → ∀ j b, G.Mem w j b → LowerBound w (j + 1)) (v : Nat) :
    LowerBound v (lbF G bound v) := by
  have hs : LowerBound v (selfFrom (v ^ 3) 16 (startK (v ^ 3) 1)) :=
    selfFrom_sound v 16 _ (startK_sound (lowerBound_one v))
  unfold lbF
  split
  · next hb =>
    split
    · next j b' hf => exact h v (by simpa using hb) j b' (KTree.find?_mem G v j b' hf)
    · exact hs
  · exact hs

theorem claims_validF {G P : KTree} (hP : PValid P) (h : G.allB (claimChkF G P) = true) :
    GValid G := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
  intro j b hm
  have hc := KTree.allB_mem G h hm
  unfold claimChkF at hc
  simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, beq_iff_eq] at hc
  obtain ⟨⟨⟨⟨hm2, _⟩, hall⟩, hprod⟩, hrest⟩ := hc
  rcases hrest with hcube | ⟨hs, hpr⟩
  · exact lowerBound_of_cube hcube
  · have hlb : ∀ v, v < m → LowerBound v (lbF G m v) :=
      fun v _ => lbF_sound (fun w hw j' b' hm' => ih w hw j' b' hm') v
    have hfp : ∀ pe ∈ pairs (unpack 64 b), pe.1.Prime := fun pe hpe => by
      have := List.all_eq_true.mp hall pe hpe
      simp only [inP, Option.isSome_iff_exists] at this
      obtain ⟨⟨a', b'⟩, hf⟩ := this
      exact hP _ a' b' (KTree.find?_mem P _ a' b' hf)
    apply theoremC (lbF G m) m j hm2 hlb
    · exact fun x hx => sumsFrom_sound (lbF G m) m j m 1 hs x hx
    · exact prodsK_sound hfp hprod hpr

/-- **Soundness of the optimised table certificate**, for all trees `G P` and all `N B`. -/
theorem kcertF_sound {G P : KTree} {N B : Nat} (hP : Checked (primeChk P) P)
    (hG : Checked (claimChkF G P) G) (hf : finalOK G N B = true) : LowerBound N B :=
  final_sound (claims_validF (primes_valid hP.ok) hG.ok) hf

end ICLCert.K
