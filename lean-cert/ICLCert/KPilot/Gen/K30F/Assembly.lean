import ICLCert.KPilot.FastSound
import ICLCert.KPilot.Gen.K30F.M_0000
import ICLCert.KPilot.Gen.K30F.M_0001
import ICLCert.KPilot.Gen.K30F.M_0002

open ICLCert.K

-- EXP-0007: joins must be cheap; a heartbeat cap (honoured by the kernel) turns hidden re-evaluation into an error
set_option maxHeartbeats 400

theorem ICLCert.KPilot.K30F.PT1_ok : Checked (primeChk ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.PT1 :=
  Checked.split (p := 1040447) (l := ICLCert.KPilot.K30F.Pc0001) (r := ICLCert.KPilot.K30F.Pc0002) ICLCert.KPilot.K30F.Pc0001_ok ICLCert.KPilot.K30F.Pc0002_ok
theorem ICLCert.KPilot.K30F.PT_ok : Checked (primeChk ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.PT :=
  Checked.split (p := 4049) (l := ICLCert.KPilot.K30F.Pc0000) (r := ICLCert.KPilot.K30F.PT1) ICLCert.KPilot.K30F.Pc0000_ok ICLCert.KPilot.K30F.PT1_ok
theorem ICLCert.KPilot.K30F.P_ok : Checked (primeChk ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.P := ICLCert.KPilot.K30F.PT_ok
theorem ICLCert.KPilot.K30F.GT00001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT00001 :=
  Checked.split (p := 399) (l := ICLCert.KPilot.K30F.Gc0001) (r := ICLCert.KPilot.K30F.Gc0002) ICLCert.KPilot.K30F.Gc0001_ok ICLCert.KPilot.K30F.Gc0002_ok
theorem ICLCert.KPilot.K30F.GT0000_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0000 :=
  Checked.split (p := 225) (l := ICLCert.KPilot.K30F.Gc0000) (r := ICLCert.KPilot.K30F.GT00001) ICLCert.KPilot.K30F.Gc0000_ok ICLCert.KPilot.K30F.GT00001_ok
theorem ICLCert.KPilot.K30F.GT00011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT00011 :=
  Checked.split (p := 860) (l := ICLCert.KPilot.K30F.Gc0004) (r := ICLCert.KPilot.K30F.Gc0005) ICLCert.KPilot.K30F.Gc0004_ok ICLCert.KPilot.K30F.Gc0005_ok
theorem ICLCert.KPilot.K30F.GT0001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0001 :=
  Checked.split (p := 708) (l := ICLCert.KPilot.K30F.Gc0003) (r := ICLCert.KPilot.K30F.GT00011) ICLCert.KPilot.K30F.Gc0003_ok ICLCert.KPilot.K30F.GT00011_ok
theorem ICLCert.KPilot.K30F.GT000_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT000 :=
  Checked.split (p := 557) (l := ICLCert.KPilot.K30F.GT0000) (r := ICLCert.KPilot.K30F.GT0001) ICLCert.KPilot.K30F.GT0000_ok ICLCert.KPilot.K30F.GT0001_ok
theorem ICLCert.KPilot.K30F.GT00101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT00101 :=
  Checked.split (p := 1565) (l := ICLCert.KPilot.K30F.Gc0007) (r := ICLCert.KPilot.K30F.Gc0008) ICLCert.KPilot.K30F.Gc0007_ok ICLCert.KPilot.K30F.Gc0008_ok
theorem ICLCert.KPilot.K30F.GT0010_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0010 :=
  Checked.split (p := 1293) (l := ICLCert.KPilot.K30F.Gc0006) (r := ICLCert.KPilot.K30F.GT00101) ICLCert.KPilot.K30F.Gc0006_ok ICLCert.KPilot.K30F.GT00101_ok
theorem ICLCert.KPilot.K30F.GT00111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT00111 :=
  Checked.split (p := 3096) (l := ICLCert.KPilot.K30F.Gc0010) (r := ICLCert.KPilot.K30F.Gc0011) ICLCert.KPilot.K30F.Gc0010_ok ICLCert.KPilot.K30F.Gc0011_ok
theorem ICLCert.KPilot.K30F.GT0011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0011 :=
  Checked.split (p := 2499) (l := ICLCert.KPilot.K30F.Gc0009) (r := ICLCert.KPilot.K30F.GT00111) ICLCert.KPilot.K30F.Gc0009_ok ICLCert.KPilot.K30F.GT00111_ok
theorem ICLCert.KPilot.K30F.GT001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT001 :=
  Checked.split (p := 2039) (l := ICLCert.KPilot.K30F.GT0010) (r := ICLCert.KPilot.K30F.GT0011) ICLCert.KPilot.K30F.GT0010_ok ICLCert.KPilot.K30F.GT0011_ok
theorem ICLCert.KPilot.K30F.GT00_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT00 :=
  Checked.split (p := 1008) (l := ICLCert.KPilot.K30F.GT000) (r := ICLCert.KPilot.K30F.GT001) ICLCert.KPilot.K30F.GT000_ok ICLCert.KPilot.K30F.GT001_ok
theorem ICLCert.KPilot.K30F.GT01001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01001 :=
  Checked.split (p := 6138) (l := ICLCert.KPilot.K30F.Gc0013) (r := ICLCert.KPilot.K30F.Gc0014) ICLCert.KPilot.K30F.Gc0013_ok ICLCert.KPilot.K30F.Gc0014_ok
theorem ICLCert.KPilot.K30F.GT0100_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0100 :=
  Checked.split (p := 4808) (l := ICLCert.KPilot.K30F.Gc0012) (r := ICLCert.KPilot.K30F.GT01001) ICLCert.KPilot.K30F.Gc0012_ok ICLCert.KPilot.K30F.GT01001_ok
theorem ICLCert.KPilot.K30F.GT01011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01011 :=
  Checked.split (p := 12495) (l := ICLCert.KPilot.K30F.Gc0016) (r := ICLCert.KPilot.K30F.Gc0017) ICLCert.KPilot.K30F.Gc0016_ok ICLCert.KPilot.K30F.Gc0017_ok
theorem ICLCert.KPilot.K30F.GT0101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0101 :=
  Checked.split (p := 9625) (l := ICLCert.KPilot.K30F.Gc0015) (r := ICLCert.KPilot.K30F.GT01011) ICLCert.KPilot.K30F.Gc0015_ok ICLCert.KPilot.K30F.GT01011_ok
theorem ICLCert.KPilot.K30F.GT010_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT010 :=
  Checked.split (p := 7473) (l := ICLCert.KPilot.K30F.GT0100) (r := ICLCert.KPilot.K30F.GT0101) ICLCert.KPilot.K30F.GT0100_ok ICLCert.KPilot.K30F.GT0101_ok
theorem ICLCert.KPilot.K30F.GT01101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01101 :=
  Checked.split (p := 25410) (l := ICLCert.KPilot.K30F.Gc0019) (r := ICLCert.KPilot.K30F.Gc0020) ICLCert.KPilot.K30F.Gc0019_ok ICLCert.KPilot.K30F.Gc0020_ok
theorem ICLCert.KPilot.K30F.GT0110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0110 :=
  Checked.split (p := 19436) (l := ICLCert.KPilot.K30F.Gc0018) (r := ICLCert.KPilot.K30F.GT01101) ICLCert.KPilot.K30F.Gc0018_ok ICLCert.KPilot.K30F.GT01101_ok
theorem ICLCert.KPilot.K30F.GT01110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01110 :=
  Checked.split (p := 39636) (l := ICLCert.KPilot.K30F.Gc0021) (r := ICLCert.KPilot.K30F.Gc0022) ICLCert.KPilot.K30F.Gc0021_ok ICLCert.KPilot.K30F.Gc0022_ok
theorem ICLCert.KPilot.K30F.GT01111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01111 :=
  Checked.split (p := 65552) (l := ICLCert.KPilot.K30F.Gc0023) (r := ICLCert.KPilot.K30F.Gc0024) ICLCert.KPilot.K30F.Gc0023_ok ICLCert.KPilot.K30F.Gc0024_ok
theorem ICLCert.KPilot.K30F.GT0111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0111 :=
  Checked.split (p := 52320) (l := ICLCert.KPilot.K30F.GT01110) (r := ICLCert.KPilot.K30F.GT01111) ICLCert.KPilot.K30F.GT01110_ok ICLCert.KPilot.K30F.GT01111_ok
theorem ICLCert.KPilot.K30F.GT011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT011 :=
  Checked.split (p := 32393) (l := ICLCert.KPilot.K30F.GT0110) (r := ICLCert.KPilot.K30F.GT0111) ICLCert.KPilot.K30F.GT0110_ok ICLCert.KPilot.K30F.GT0111_ok
theorem ICLCert.KPilot.K30F.GT01_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT01 :=
  Checked.split (p := 15424) (l := ICLCert.KPilot.K30F.GT010) (r := ICLCert.KPilot.K30F.GT011) ICLCert.KPilot.K30F.GT010_ok ICLCert.KPilot.K30F.GT011_ok
theorem ICLCert.KPilot.K30F.GT0_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT0 :=
  Checked.split (p := 3927) (l := ICLCert.KPilot.K30F.GT00) (r := ICLCert.KPilot.K30F.GT01) ICLCert.KPilot.K30F.GT00_ok ICLCert.KPilot.K30F.GT01_ok
theorem ICLCert.KPilot.K30F.GT10001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10001 :=
  Checked.split (p := 118514) (l := ICLCert.KPilot.K30F.Gc0026) (r := ICLCert.KPilot.K30F.Gc0027) ICLCert.KPilot.K30F.Gc0026_ok ICLCert.KPilot.K30F.Gc0027_ok
theorem ICLCert.KPilot.K30F.GT1000_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1000 :=
  Checked.split (p := 101220) (l := ICLCert.KPilot.K30F.Gc0025) (r := ICLCert.KPilot.K30F.GT10001) ICLCert.KPilot.K30F.Gc0025_ok ICLCert.KPilot.K30F.GT10001_ok
theorem ICLCert.KPilot.K30F.GT10011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10011 :=
  Checked.split (p := 245820) (l := ICLCert.KPilot.K30F.Gc0029) (r := ICLCert.KPilot.K30F.Gc0030) ICLCert.KPilot.K30F.Gc0029_ok ICLCert.KPilot.K30F.Gc0030_ok
theorem ICLCert.KPilot.K30F.GT1001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1001 :=
  Checked.split (p := 187880) (l := ICLCert.KPilot.K30F.Gc0028) (r := ICLCert.KPilot.K30F.GT10011) ICLCert.KPilot.K30F.Gc0028_ok ICLCert.KPilot.K30F.GT10011_ok
theorem ICLCert.KPilot.K30F.GT100_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT100 :=
  Checked.split (p := 149943) (l := ICLCert.KPilot.K30F.GT1000) (r := ICLCert.KPilot.K30F.GT1001) ICLCert.KPilot.K30F.GT1000_ok ICLCert.KPilot.K30F.GT1001_ok
theorem ICLCert.KPilot.K30F.GT10101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10101 :=
  Checked.split (p := 474057) (l := ICLCert.KPilot.K30F.Gc0032) (r := ICLCert.KPilot.K30F.Gc0033) ICLCert.KPilot.K30F.Gc0032_ok ICLCert.KPilot.K30F.Gc0033_ok
theorem ICLCert.KPilot.K30F.GT1010_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1010 :=
  Checked.split (p := 360800) (l := ICLCert.KPilot.K30F.Gc0031) (r := ICLCert.KPilot.K30F.GT10101) ICLCert.KPilot.K30F.Gc0031_ok ICLCert.KPilot.K30F.GT10101_ok
theorem ICLCert.KPilot.K30F.GT10110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10110 :=
  Checked.split (p := 737460) (l := ICLCert.KPilot.K30F.Gc0034) (r := ICLCert.KPilot.K30F.Gc0035) ICLCert.KPilot.K30F.Gc0034_ok ICLCert.KPilot.K30F.Gc0035_ok
theorem ICLCert.KPilot.K30F.GT10111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10111 :=
  Checked.split (p := 1127880) (l := ICLCert.KPilot.K30F.Gc0036) (r := ICLCert.KPilot.K30F.Gc0037) ICLCert.KPilot.K30F.Gc0036_ok ICLCert.KPilot.K30F.Gc0037_ok
theorem ICLCert.KPilot.K30F.GT1011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1011 :=
  Checked.split (p := 958698) (l := ICLCert.KPilot.K30F.GT10110) (r := ICLCert.KPilot.K30F.GT10111) ICLCert.KPilot.K30F.GT10110_ok ICLCert.KPilot.K30F.GT10111_ok
theorem ICLCert.KPilot.K30F.GT101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT101 :=
  Checked.split (p := 568116) (l := ICLCert.KPilot.K30F.GT1010) (r := ICLCert.KPilot.K30F.GT1011) ICLCert.KPilot.K30F.GT1010_ok ICLCert.KPilot.K30F.GT1011_ok
theorem ICLCert.KPilot.K30F.GT10_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT10 :=
  Checked.split (p := 296286) (l := ICLCert.KPilot.K30F.GT100) (r := ICLCert.KPilot.K30F.GT101) ICLCert.KPilot.K30F.GT100_ok ICLCert.KPilot.K30F.GT101_ok
theorem ICLCert.KPilot.K30F.GT11001_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11001 :=
  Checked.split (p := 2294319) (l := ICLCert.KPilot.K30F.Gc0039) (r := ICLCert.KPilot.K30F.Gc0040) ICLCert.KPilot.K30F.Gc0039_ok ICLCert.KPilot.K30F.Gc0040_ok
theorem ICLCert.KPilot.K30F.GT1100_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1100 :=
  Checked.split (p := 1851279) (l := ICLCert.KPilot.K30F.Gc0038) (r := ICLCert.KPilot.K30F.GT11001) ICLCert.KPilot.K30F.Gc0038_ok ICLCert.KPilot.K30F.GT11001_ok
theorem ICLCert.KPilot.K30F.GT11011_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11011 :=
  Checked.split (p := 6170929) (l := ICLCert.KPilot.K30F.Gc0042) (r := ICLCert.KPilot.K30F.Gc0043) ICLCert.KPilot.K30F.Gc0042_ok ICLCert.KPilot.K30F.Gc0043_ok
theorem ICLCert.KPilot.K30F.GT1101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1101 :=
  Checked.split (p := 4227328) (l := ICLCert.KPilot.K30F.Gc0041) (r := ICLCert.KPilot.K30F.GT11011) ICLCert.KPilot.K30F.Gc0041_ok ICLCert.KPilot.K30F.GT11011_ok
theorem ICLCert.KPilot.K30F.GT110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT110 :=
  Checked.split (p := 3085465) (l := ICLCert.KPilot.K30F.GT1100) (r := ICLCert.KPilot.K30F.GT1101) ICLCert.KPilot.K30F.GT1100_ok ICLCert.KPilot.K30F.GT1101_ok
theorem ICLCert.KPilot.K30F.GT11101_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11101 :=
  Checked.split (p := 21913098) (l := ICLCert.KPilot.K30F.Gc0045) (r := ICLCert.KPilot.K30F.Gc0046) ICLCert.KPilot.K30F.Gc0045_ok ICLCert.KPilot.K30F.Gc0046_ok
theorem ICLCert.KPilot.K30F.GT1110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1110 :=
  Checked.split (p := 13421772) (l := ICLCert.KPilot.K30F.Gc0044) (r := ICLCert.KPilot.K30F.GT11101) ICLCert.KPilot.K30F.Gc0044_ok ICLCert.KPilot.K30F.GT11101_ok
theorem ICLCert.KPilot.K30F.GT11110_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11110 :=
  Checked.split (p := 59652320) (l := ICLCert.KPilot.K30F.Gc0047) (r := ICLCert.KPilot.K30F.Gc0048) ICLCert.KPilot.K30F.Gc0047_ok ICLCert.KPilot.K30F.Gc0048_ok
theorem ICLCert.KPilot.K30F.GT11111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11111 :=
  Checked.split (p := 1073741823) (l := ICLCert.KPilot.K30F.Gc0049) (r := ICLCert.KPilot.K30F.Gc0050) ICLCert.KPilot.K30F.Gc0049_ok ICLCert.KPilot.K30F.Gc0050_ok
theorem ICLCert.KPilot.K30F.GT1111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1111 :=
  Checked.split (p := 119304645) (l := ICLCert.KPilot.K30F.GT11110) (r := ICLCert.KPilot.K30F.GT11111) ICLCert.KPilot.K30F.GT11110_ok ICLCert.KPilot.K30F.GT11111_ok
theorem ICLCert.KPilot.K30F.GT111_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT111 :=
  Checked.split (p := 35791394) (l := ICLCert.KPilot.K30F.GT1110) (r := ICLCert.KPilot.K30F.GT1111) ICLCert.KPilot.K30F.GT1110_ok ICLCert.KPilot.K30F.GT1111_ok
theorem ICLCert.KPilot.K30F.GT11_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT11 :=
  Checked.split (p := 8947848) (l := ICLCert.KPilot.K30F.GT110) (r := ICLCert.KPilot.K30F.GT111) ICLCert.KPilot.K30F.GT110_ok ICLCert.KPilot.K30F.GT111_ok
theorem ICLCert.KPilot.K30F.GT1_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT1 :=
  Checked.split (p := 1460873) (l := ICLCert.KPilot.K30F.GT10) (r := ICLCert.KPilot.K30F.GT11) ICLCert.KPilot.K30F.GT10_ok ICLCert.KPilot.K30F.GT11_ok
theorem ICLCert.KPilot.K30F.GT_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.GT :=
  Checked.split (p := 79272) (l := ICLCert.KPilot.K30F.GT0) (r := ICLCert.KPilot.K30F.GT1) ICLCert.KPilot.K30F.GT0_ok ICLCert.KPilot.K30F.GT1_ok
theorem ICLCert.KPilot.K30F.G_ok : Checked (claimChkF ICLCert.KPilot.K30F.G ICLCert.KPilot.K30F.P) ICLCert.KPilot.K30F.G := ICLCert.KPilot.K30F.GT_ok
