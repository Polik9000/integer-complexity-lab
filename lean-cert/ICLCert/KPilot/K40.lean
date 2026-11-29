import ICLCert.KPilot.Gen.K40.Assembly
/-! EXP-0006 pilot, hand-written statement: kernel-only `‖2^40 - 1‖ > 81`. -/
open ICLCert.K IntegerComplexity
theorem kp40_lb : LowerBound (2 ^ 40 - 1) 82 :=
  kcert_sound ICLCert.KPilot.K40.P_all ICLCert.KPilot.K40.G_all (by decide +kernel)
#print axioms kp40_lb
