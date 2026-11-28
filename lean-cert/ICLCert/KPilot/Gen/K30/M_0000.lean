import ICLCert.KPilot.Gen.K30.Data
open ICLCert.K

theorem ICLCert.KPilot.K30.Pc0000_all : ICLCert.KPilot.K30.Pc0000.allB (primeChk ICLCert.KPilot.K30.P) = true := by decide +kernel
theorem ICLCert.KPilot.K30.Pc0001_all : ICLCert.KPilot.K30.Pc0001.allB (primeChk ICLCert.KPilot.K30.P) = true := by decide +kernel
theorem ICLCert.KPilot.K30.Gc0000_all : ICLCert.KPilot.K30.Gc0000.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true := by decide +kernel
theorem ICLCert.KPilot.K30.Gc0001_all : ICLCert.KPilot.K30.Gc0001.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true := by decide +kernel
theorem ICLCert.KPilot.K30.Gc0002_all : ICLCert.KPilot.K30.Gc0002.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true := by decide +kernel
