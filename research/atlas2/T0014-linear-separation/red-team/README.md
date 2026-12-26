# T0014 · Oponentura E (independent-context AI check, same model)

Oponent E je instance téhož modelu, spuštěná v novém kontextu. Mezi zadáním a koncem ho jednou přerušil limit použití a
po obnovení pokračoval. Doklad pořadí (`timeline.txt`, UTC, z protokolu volání nástrojů): `phase1.md` zapsán 03:20:19,
README T0014 poprvé otevřen 03:20:24. Před zápisem fáze 1 nečetl nic ze složky T0014 a recenze ani řídicí repozitář
nečetl vůbec. Programy: `dp.c` (tabulka C do 10⁷; výstup `C1e7.bin`, SHA-256 začíná `72e619f8606a3ed1`, stejný jako u
oponentů A a D), `rstar.py` (vlastní $R^*$), `phaseA.py` (Věta 3), `phaseD.py` (vlastní výčet kandidátů), `azsanity.py`
(reprodukce AZ2012 Thm 5.1 na $[1,10^7]$: 843 čísel). Verdikt a opravy jsou v `../README.md` v sekci „Oponentura E“.
Hlavní nález: (L1) předpokládá $a\ge2$, takže protipříklad s $a=1$ ho nevyvrací.
