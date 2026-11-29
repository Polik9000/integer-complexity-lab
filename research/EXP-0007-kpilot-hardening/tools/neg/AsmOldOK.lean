import ICLCert.KPilot.Gen.K20.M_0000
import ICLCert.KPilot.Sound
/-! Assembly guard experiment, OLD form, correct join (positive control and timing baseline). -/
open ICLCert.K
theorem dupJoin : ICLCert.KPilot.K20.GT0.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true :=
  KTree.allB_split (p := 308) (l := ICLCert.KPilot.K20.Gc0000) (r := ICLCert.KPilot.K20.Gc0001)
    ICLCert.KPilot.K20.Gc0000_all ICLCert.KPilot.K20.Gc0001_all
