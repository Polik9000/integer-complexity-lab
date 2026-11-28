import ICLCert.Sound
import ICLCert.Test.Kernel20
import ICLCert.KPilot.K20
import ICLCert.Audit.Target

/-! CI target: everything that needs no generated data outside the repository.
`checkCert_sound`, divisor completeness and Pratt soundness, and the kernel-only (`decide +kernel`)
proof of `‖2^20 - 1‖ > 41`, and the same bound through the EXP-0006 order-free table checker
(`ICLCert.KPilot`, kernel only). The full `2^61 - 1` run (`ICLCert.M61.Native`, trust level native_decide)
needs the 94 MB data from `scripts/gen_lean_data.py` and is run by hand (see README). -/
#print axioms ICLCert.checkCert_sound
#print axioms ICLCert.mem_divisorsOf
#print axioms ICLCert.prattOK_sound
#print axioms k20_lb
#print axioms ICLCert.K.kcert_sound
#print axioms kp20_lb

/-- The pilot theorem restated against the pinned target (guards against statement swaps, EXP-0006). -/
theorem ICLCert.Audit.ciFinalK20 : ICLCert.Audit.TargetK20 := kp20_lb
#print axioms ICLCert.Audit.ciFinalK20
