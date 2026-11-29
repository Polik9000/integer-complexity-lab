import ICLCert.KPilot.Gen.K20.Data
open ICLCert.K

theorem ICLCert.KPilot.K20.Pc0000_all : ICLCert.KPilot.K20.Pc0000.allB (primeChk ICLCert.KPilot.K20.P) = true := by decide +kernel
theorem ICLCert.KPilot.K20.Gc0000_all : ICLCert.KPilot.K20.Gc0000.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
theorem ICLCert.KPilot.K20.Gc0001_all : ICLCert.KPilot.K20.Gc0001.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
theorem ICLCert.KPilot.K20.Gc0002_all : ICLCert.KPilot.K20.Gc0002.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
theorem ICLCert.KPilot.K20.Gc0003_all : ICLCert.KPilot.K20.Gc0003.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
