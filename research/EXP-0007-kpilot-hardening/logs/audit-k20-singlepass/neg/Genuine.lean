import ICLCert.KPilot.Gen.K20.Data
open ICLCert.K
kdata_tree NegGenuine "data/kp/NEGK20/G_0001.txt" 186 14534163654510855734
theorem neg_Genuine : NegGenuine.allB (claimChk ICLCert.KPilot.K20.G ICLCert.KPilot.K20.P) = true := by decide +kernel
