import ICLCert.KPilot.Gen.K20.M_0000
import ICLCert.KPilot.FastSound
/-! Assembly guard experiment, NEW statement form (`Checked f t`, a structure): the same duplicated piece. -/
open ICLCert.K
set_option maxRecDepth 100000
theorem p0 : Checked (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) ICLCert.KPilot.K20.Gc0000 :=
  ⟨ICLCert.KPilot.K20.Gc0000_all⟩
theorem dupJoin : Checked (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) ICLCert.KPilot.K20.GT0 :=
  Checked.split (p := 308) (l := ICLCert.KPilot.K20.Gc0000) (r := ICLCert.KPilot.K20.Gc0001) p0 p0
