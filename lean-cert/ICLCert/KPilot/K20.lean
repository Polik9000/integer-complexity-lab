import ICLCert.KPilot.Gen.K20.Assembly
/-! EXP-0006 pilot, hand-written statement: kernel-only `‖2^20 - 1‖ > 41` via the order-free table checker. -/
open ICLCert.K IntegerComplexity
theorem kp20_lb : LowerBound (2 ^ 20 - 1) 42 :=
  kcert_sound ICLCert.KPilot.K20.P_all ICLCert.KPilot.K20.G_all (by decide +kernel)
#print axioms kp20_lb
