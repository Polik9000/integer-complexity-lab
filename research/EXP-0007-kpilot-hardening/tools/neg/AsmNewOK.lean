import ICLCert.KPilot.Gen.K20.M_0000
import ICLCert.KPilot.FastSound
/-! Positive control for AsmNew: the correct join with `Checked` pieces type-checks quickly. -/
open ICLCert.K
theorem p0 : Checked (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) ICLCert.KPilot.K20.Gc0000 :=
  ⟨ICLCert.KPilot.K20.Gc0000_all⟩
theorem p1 : Checked (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) ICLCert.KPilot.K20.Gc0001 :=
  ⟨ICLCert.KPilot.K20.Gc0001_all⟩
theorem okJoin : Checked (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) ICLCert.KPilot.K20.GT0 :=
  Checked.split (p := 308) (l := ICLCert.KPilot.K20.Gc0000) (r := ICLCert.KPilot.K20.Gc0001) p0 p1
