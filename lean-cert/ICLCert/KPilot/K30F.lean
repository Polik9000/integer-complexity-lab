import ICLCert.KPilot.Gen.K30F.Assembly
/-! EXP-0007 benchmark, hand-written statement: kernel-only `‖2^30 - 1‖ > 62` via cost-balanced leaves, `Checked` pieces and the optimised checker (`kcertF_sound`). -/
open ICLCert.K IntegerComplexity
theorem kp30f_lb : LowerBound (2 ^ 30 - 1) 63 :=
  kcertF_sound ICLCert.KPilot.K30F.P_ok ICLCert.KPilot.K30F.G_ok (by decide +kernel)
#print axioms kp30f_lb
