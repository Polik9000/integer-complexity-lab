import ICLCert.KPilot.Gen.K40F.Assembly
/-! EXP-0007 benchmark, hand-written statement: kernel-only `‖2^40 - 1‖ > 81` via cost-balanced leaves, `Checked` pieces and the optimised checker (`kcertF_sound`). -/
open ICLCert.K IntegerComplexity
theorem kp40f_lb : LowerBound (2 ^ 40 - 1) 82 :=
  kcertF_sound ICLCert.KPilot.K40F.P_ok ICLCert.KPilot.K40F.G_ok (by decide +kernel)
#print axioms kp40f_lb
