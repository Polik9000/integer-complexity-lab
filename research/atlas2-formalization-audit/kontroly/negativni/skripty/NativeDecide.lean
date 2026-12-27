import AtlasAudit
/-! NEGATIVE CHECK: a statement proved with `native_decide` (not part of the audit). -/
theorem nd_check : AtlasAudit.Tm.val (.times (.plus .one .one) (.plus .one .one)) = 4 := by native_decide
#print axioms nd_check
theorem nd_ok : AtlasAudit.Tm.val (.times (.plus .one .one) (.plus .one .one)) = 4 := by decide
#print axioms nd_ok
