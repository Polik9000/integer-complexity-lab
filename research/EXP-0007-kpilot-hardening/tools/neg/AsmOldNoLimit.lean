import ICLCert.KPilot.Gen.K20.M_0000
import ICLCert.KPilot.Sound
/-! Assembly guard experiment, OLD statement form (`allB … = true`): the join for GT0 gets the piece for Gc0000
twice instead of Gc0000, Gc0001. EXP-0006 says this is accepted (the kernel re-evaluates Gc0001's check). -/
open ICLCert.K
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem dupJoin : ICLCert.KPilot.K20.GT0.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true :=
  KTree.allB_split (p := 308) (l := ICLCert.KPilot.K20.Gc0000) (r := ICLCert.KPilot.K20.Gc0001)
    ICLCert.KPilot.K20.Gc0000_all ICLCert.KPilot.K20.Gc0000_all
