import ICLCert.Sound
import ICLCert.Test.Kernel20
import ICLCert.KPilot.K20
import ICLCert.KPilot.K30
import ICLCert.KPilot.FastSound
import ICLCert.Audit.Target

/-! CI target: everything that needs no generated data outside the repository.
`checkCert_sound`, divisor completeness and Pratt soundness, and the kernel-only (`decide +kernel`)
proof of `‖2^20 - 1‖ > 41`, and the same bound through the EXP-0006 order-free table checker
(`ICLCert.KPilot`, kernel only), plus `‖2^30 - 1‖ > 62` (EXP-0007: K30 added to the required checks) and the
soundness of the EXP-0007 optimised checker (`kcertF_sound`). The axiom sets are *enforced* by
`scripts/AxiomCheck.lean` (list: `scripts/axioms-ci.txt`); the `#print axioms` lines below are informational only.
The full `2^61 - 1` run (`ICLCert.M61.Native`, trust level native_decide) and the k = 40 pilot are run by hand
or by the manual `k40-audit` workflow (see README). -/
#print axioms ICLCert.checkCert_sound
#print axioms ICLCert.mem_divisorsOf
#print axioms ICLCert.prattOK_sound
#print axioms k20_lb
#print axioms ICLCert.K.kcert_sound
#print axioms ICLCert.K.kcertF_sound
#print axioms kp20_lb
#print axioms kp30_lb

/-- The pilot theorems restated against the pinned targets (guards against statement swaps, EXP-0006). -/
theorem ICLCert.Audit.ciFinalK20 : ICLCert.Audit.TargetK20 := kp20_lb
theorem ICLCert.Audit.ciFinalK30 : ICLCert.Audit.TargetK30 := kp30_lb
#print axioms ICLCert.Audit.ciFinalK20
#print axioms ICLCert.Audit.ciFinalK30
