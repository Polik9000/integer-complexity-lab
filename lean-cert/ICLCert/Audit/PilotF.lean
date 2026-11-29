import ICLCert.Audit.Target
import ICLCert.KPilot.K40F

/-! EXP-0007: the optimised-checker K40 benchmark theorem restated against the same pinned target as `finalK40`. -/

namespace ICLCert.Audit
theorem finalK40F : TargetK40 := kp40f_lb
end ICLCert.Audit
