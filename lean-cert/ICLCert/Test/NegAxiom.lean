import ICLCert.Audit.Target

/-! EXP-0007 negative control for `scripts/AxiomCheck.lean`. NOT part of any default or CI build target except the
negative-control step, which must see the axiom check FAIL on every constant below. -/

namespace ICLCert.Test.NegAxiom

/-- A planted forbidden axiom proving a false bound (`‖2^20 - 1‖ = 42`, so `≥ 43` is false). -/
axiom planted : IntegerComplexity.LowerBound 1048575 43

/-- Uses the planted axiom; its axiom set is `[planted]`. -/
theorem bad_lb : IntegerComplexity.LowerBound 1048575 43 := planted

/-- Uses `sorry`; its axiom set is `[sorryAx]`. -/
theorem sorry_lb : IntegerComplexity.LowerBound 1048575 43 := sorry

/-- Uses no axiom at all: the exact-set check must reject this too (a missing axiom signals a changed proof). -/
theorem too_few : True := trivial

/-- Correct type but the wrong pinned-type claim is tested via `bad_lb:=ICLCert.Audit.TargetK20`. -/
theorem pinned_wrong : ICLCert.Audit.TargetK20 := sorry

end ICLCert.Test.NegAxiom
