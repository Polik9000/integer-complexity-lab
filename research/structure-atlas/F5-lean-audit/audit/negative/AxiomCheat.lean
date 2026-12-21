import F5Audit.Target

/-! Negative test: the target "proved" from a new axiom. Lean and its kernel accept
this; the harness must reject it (axiom outside the three standard ones). -/

axiom F5Neg.cheat : F5Audit.TargetE

theorem F5Neg.bad : F5Audit.TargetE := F5Neg.cheat
