/-! Negative control for the axiom allow-list of external checkers (NOT part of any proof). -/
axiom AxiomCtl.myAx : False
theorem AxiomCtl.uses_ax : 1 = 2 := AxiomCtl.myAx.elim
theorem AxiomCtl.uses_sorry : 1 = 2 := sorry
