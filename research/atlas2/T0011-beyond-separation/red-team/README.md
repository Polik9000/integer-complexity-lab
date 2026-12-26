# T0011 · Oponentura D (independent-context AI check, same model)

Oponent D je instance téhož modelu jako autor, spuštěná v novém kontextu. Nejdřív sám dokázal nebo vyvrátil sedm tvrzení
(`phase1.md`), teprve pak četl README T0011 (`phase2.md`). Doklad z protokolu volání nástrojů (`timeline.txt`, UTC):
zadání 23:37:01, `phase1.md` zapsán 23:43:54, README T0011 poprvé otevřen 23:45:07. Před zápisem fáze 1 nečetl nic z T0011
ani z řídicího repozitáře a recenze nečetl vůbec. Programy: `cdp.c` (přesná tabulka C do 10⁷, porovnaná s naivním DP do
3000 a s OEIS A005245; výstup `c1e7.bin`, 10 000 001 B, SHA-256 `72e619f8606a3ed14aecf6a6bbfaee36dcbcbc19760bde2745217ecf0ce081b3`,
stejný jako u oponenta A v T0012), `num45.py`, `num6.py` a `l2r1.py` (kontroly Tvrzení 4–6 a (L2$_G$) pro $r=1$).
Verdikt: všech sedm tvrzení platí, opravy jsou zapracované v `../README.md` (commit `55af4e0`).
