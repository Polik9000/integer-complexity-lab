import ICLCert.Audit.Target
import ICLCert.KPilot.K20
import ICLCert.KPilot.K30
import ICLCert.KPilot.K40

/-! EXP-0006: the kernel-only pilot theorems, restated against the pinned targets (see `Target.lean`). -/

namespace ICLCert.Audit
theorem finalK20 : TargetK20 := kp20_lb
theorem finalK30 : TargetK30 := kp30_lb
theorem finalK40 : TargetK40 := kp40_lb
end ICLCert.Audit

#print axioms ICLCert.Audit.finalK20
#print axioms ICLCert.Audit.finalK30
#print axioms ICLCert.Audit.finalK40
