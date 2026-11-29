import ICLCert.KPilot.Sound
import ICLCert.KPilot.Gen.K30.M_0000
import ICLCert.KPilot.Gen.K30.M_0001
import ICLCert.KPilot.Gen.K30.M_0002
import ICLCert.KPilot.Gen.K30.M_0003

open ICLCert.K

theorem ICLCert.KPilot.K30.PT_all : ICLCert.KPilot.K30.PT.allB (primeChk ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 5813) (l := ICLCert.KPilot.K30.Pc0000) (r := ICLCert.KPilot.K30.Pc0001) ICLCert.KPilot.K30.Pc0000_all ICLCert.KPilot.K30.Pc0001_all
theorem ICLCert.KPilot.K30.P_all : ICLCert.KPilot.K30.P.allB (primeChk ICLCert.KPilot.K30.P) = true := ICLCert.KPilot.K30.PT_all
theorem ICLCert.KPilot.K30.GT000_all : ICLCert.KPilot.K30.GT000.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 301) (l := ICLCert.KPilot.K30.Gc0000) (r := ICLCert.KPilot.K30.Gc0001) ICLCert.KPilot.K30.Gc0000_all ICLCert.KPilot.K30.Gc0001_all
theorem ICLCert.KPilot.K30.GT001_all : ICLCert.KPilot.K30.GT001.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 899) (l := ICLCert.KPilot.K30.Gc0002) (r := ICLCert.KPilot.K30.Gc0003) ICLCert.KPilot.K30.Gc0002_all ICLCert.KPilot.K30.Gc0003_all
theorem ICLCert.KPilot.K30.GT00_all : ICLCert.KPilot.K30.GT00.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 600) (l := ICLCert.KPilot.K30.GT000) (r := ICLCert.KPilot.K30.GT001) ICLCert.KPilot.K30.GT000_all ICLCert.KPilot.K30.GT001_all
theorem ICLCert.KPilot.K30.GT010_all : ICLCert.KPilot.K30.GT010.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 2336) (l := ICLCert.KPilot.K30.Gc0004) (r := ICLCert.KPilot.K30.Gc0005) ICLCert.KPilot.K30.Gc0004_all ICLCert.KPilot.K30.Gc0005_all
theorem ICLCert.KPilot.K30.GT011_all : ICLCert.KPilot.K30.GT011.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 6949) (l := ICLCert.KPilot.K30.Gc0006) (r := ICLCert.KPilot.K30.Gc0007) ICLCert.KPilot.K30.Gc0006_all ICLCert.KPilot.K30.Gc0007_all
theorem ICLCert.KPilot.K30.GT01_all : ICLCert.KPilot.K30.GT01.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 3932) (l := ICLCert.KPilot.K30.GT010) (r := ICLCert.KPilot.K30.GT011) ICLCert.KPilot.K30.GT010_all ICLCert.KPilot.K30.GT011_all
theorem ICLCert.KPilot.K30.GT0_all : ICLCert.KPilot.K30.GT0.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 1390) (l := ICLCert.KPilot.K30.GT00) (r := ICLCert.KPilot.K30.GT01) ICLCert.KPilot.K30.GT00_all ICLCert.KPilot.K30.GT01_all
theorem ICLCert.KPilot.K30.GT100_all : ICLCert.KPilot.K30.GT100.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 26630) (l := ICLCert.KPilot.K30.Gc0008) (r := ICLCert.KPilot.K30.Gc0009) ICLCert.KPilot.K30.Gc0008_all ICLCert.KPilot.K30.Gc0009_all
theorem ICLCert.KPilot.K30.GT101_all : ICLCert.KPilot.K30.GT101.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 117812) (l := ICLCert.KPilot.K30.Gc0010) (r := ICLCert.KPilot.K30.Gc0011) ICLCert.KPilot.K30.Gc0010_all ICLCert.KPilot.K30.Gc0011_all
theorem ICLCert.KPilot.K30.GT10_all : ICLCert.KPilot.K30.GT10.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 56394) (l := ICLCert.KPilot.K30.GT100) (r := ICLCert.KPilot.K30.GT101) ICLCert.KPilot.K30.GT100_all ICLCert.KPilot.K30.GT101_all
theorem ICLCert.KPilot.K30.GT110_all : ICLCert.KPilot.K30.GT110.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 617093) (l := ICLCert.KPilot.K30.Gc0012) (r := ICLCert.KPilot.K30.Gc0013) ICLCert.KPilot.K30.Gc0012_all ICLCert.KPilot.K30.Gc0013_all
theorem ICLCert.KPilot.K30.GT111_all : ICLCert.KPilot.K30.GT111.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 7304365) (l := ICLCert.KPilot.K30.Gc0014) (r := ICLCert.KPilot.K30.Gc0015) ICLCert.KPilot.K30.Gc0014_all ICLCert.KPilot.K30.Gc0015_all
theorem ICLCert.KPilot.K30.GT11_all : ICLCert.KPilot.K30.GT11.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 1649372) (l := ICLCert.KPilot.K30.GT110) (r := ICLCert.KPilot.K30.GT111) ICLCert.KPilot.K30.GT110_all ICLCert.KPilot.K30.GT111_all
theorem ICLCert.KPilot.K30.GT1_all : ICLCert.KPilot.K30.GT1.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 266303) (l := ICLCert.KPilot.K30.GT10) (r := ICLCert.KPilot.K30.GT11) ICLCert.KPilot.K30.GT10_all ICLCert.KPilot.K30.GT11_all
theorem ICLCert.KPilot.K30.GT_all : ICLCert.KPilot.K30.GT.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true :=
  KTree.allB_split (p := 13212) (l := ICLCert.KPilot.K30.GT0) (r := ICLCert.KPilot.K30.GT1) ICLCert.KPilot.K30.GT0_all ICLCert.KPilot.K30.GT1_all
theorem ICLCert.KPilot.K30.G_all : ICLCert.KPilot.K30.G.allB (claimChk ICLCert.KPilot.K30.G ICLCert.KPilot.K30.P) = true := ICLCert.KPilot.K30.GT_all
