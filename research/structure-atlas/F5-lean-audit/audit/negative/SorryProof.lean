import F5Audit.Target

/-! Negative test: the target "proved" with `sorry`. Lean accepts the file with a
warning; the harness must reject it (sorryAx in the axiom closure). -/

theorem F5Neg.bad : F5Audit.TargetE := sorry
