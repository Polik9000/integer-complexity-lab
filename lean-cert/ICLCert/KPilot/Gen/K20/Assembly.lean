import ICLCert.KPilot.Sound
import ICLCert.KPilot.Gen.K20.M_0000

open ICLCert.K

theorem ICLCert.KPilot.K20.P_all : ICLCert.KPilot.K20.P.allB (primeChk ICLCert.KPilot.K20.P) = true := ICLCert.KPilot.K20.Pc0000_all
theorem ICLCert.KPilot.K20.GT0_all : ICLCert.KPilot.K20.GT0.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true :=
  KTree.allB_split (p := 308) (l := ICLCert.KPilot.K20.Gc0000) (r := ICLCert.KPilot.K20.Gc0001) ICLCert.KPilot.K20.Gc0000_all ICLCert.KPilot.K20.Gc0001_all
theorem ICLCert.KPilot.K20.GT1_all : ICLCert.KPilot.K20.GT1.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true :=
  KTree.allB_split (p := 920) (l := ICLCert.KPilot.K20.Gc0002) (r := ICLCert.KPilot.K20.Gc0003) ICLCert.KPilot.K20.Gc0002_all ICLCert.KPilot.K20.Gc0003_all
theorem ICLCert.KPilot.K20.GT_all : ICLCert.KPilot.K20.GT.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true :=
  KTree.allB_split (p := 614) (l := ICLCert.KPilot.K20.GT0) (r := ICLCert.KPilot.K20.GT1) ICLCert.KPilot.K20.GT0_all ICLCert.KPilot.K20.GT1_all
theorem ICLCert.KPilot.K20.G_all : ICLCert.KPilot.K20.G.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := ICLCert.KPilot.K20.GT_all
