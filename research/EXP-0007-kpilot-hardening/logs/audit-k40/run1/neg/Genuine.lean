import ICLCert.KPilot.Gen.K40.Data
open ICLCert.K
kdata_tree NegGenuine "data/kp/NEGK40/G_0001.txt" 269 10286426162054345780
theorem genuine : NegGenuine.allB (claimChk ICLCert.KPilot.K40.G ICLCert.KPilot.K40.P) = true := by decide +kernel
