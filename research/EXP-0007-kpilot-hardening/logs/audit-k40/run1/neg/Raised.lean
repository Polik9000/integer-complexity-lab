import ICLCert.KPilot.Gen.K40.Data
open ICLCert.K
kdata_tree NegRaised "data/kp/NEGK40/G_0000.txt" 269 7814380685343594011
theorem raised : NegRaised.allB (claimChk ICLCert.KPilot.K40.G ICLCert.KPilot.K40.P) = true := by decide +kernel
