import ICLCert.KPilot.Gen.K20.Data
open ICLCert.K
kdata_tree NegRaised "data/kp/NEGK20/G_0000.txt" 186 10249917752796703719
theorem neg_Raised : NegRaised.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
