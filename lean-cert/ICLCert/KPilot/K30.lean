import ICLCert.KPilot.Gen.K30.Assembly
/-! EXP-0006 pilot, hand-written statement: kernel-only `‖2^30 - 1‖ > 62`. -/
open ICLCert.K IntegerComplexity
theorem kp30_lb : LowerBound (2 ^ 30 - 1) 63 :=
  kcert_sound ICLCert.KPilot.K30.P_all ICLCert.KPilot.K30.G_all (by decide +kernel)
#print axioms kp30_lb
