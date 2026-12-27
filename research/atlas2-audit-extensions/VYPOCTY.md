# Výpočty oponentury · přesné příkazy, prostředí a výstupy

Všechny výpočty proběhly 27. prosince 2026 v jednom cloudovém kontejneru, v pracovním stromu revize
`63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` (PR #33).

**Prostředí:** Intel Xeon @ 2,30 GHz, 4 jádra, 15 GB RAM, Linux 6.18, CPython 3.13.18, GCC 13.3.0,
mpmath, Lean 4.35.0 (commit `eb6cafb7290e`). Žádný jednotlivý běh nepřesáhl 5 minut CPU, celkem šlo zhruba o 20 minut.

Proměnné v příkazech: `T` je tabulka $C(n)$ pro $0\le n\le4\cdot10^9$ (jeden bajt na $n$), `COV` je adresář
s pokrytími `alt2`–`alt5` z `cover.py` auditu. Velké soubory nejsou v repozitáři, níže je jejich otisk a
postup regenerace. Pokud není uvedeno jinak, příkazy běží v této složce.

## Tabulka (třetí nezávislá implementace)

```
gcc -O2 -o ctable ctable.c
./ctable 4000000000 "$T"         # 3 min 51 s
sha256sum "$T"
```

| Soubor | SHA-256 | Shoda |
|---|---|---|
| tabulka do $4\cdot10^8$ | `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f` | T0056 README, audit |
| tabulka do $4\cdot10^9$ | `3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284` | EXP-0011, audit |

Pro $n\le30000$ program navíc kontroluje úplnou rekurenci přes všechny součty a dělitele. Nad touto tabulkou
dávají auditní `scan.cpp` a `primes.cpp` výstupy bajtově shodné s `scan.txt` a `primes.txt`.

## Pokrytí (kód auditu, spuštěný nad mou tabulkou)

```
python3 ../atlas2-independent-audit/cover.py "$T" "$COV"      # 4 min 20 s
```

| Soubor | dvojic | SHA-256 |
|---|---|---|
| `alt2` | 250 | `aa9b0aef329378030ac566703fea14ffc9548d48c04a4c246a78a211ffb7c962` |
| `alt3` | 3 990 | `1789208050bf71b66f8be7a63c19086d39bed223733ac648fbb4f961795e69a1` |
| `alt4` | 89 873 | `1df97985a4aec7e37b0d97a898702783d89382c781c9fdae69f7d842637fbc31` |
| `alt5` | 3 016 096 | `c6fcf84c36214bfefd5bfe51494ab4c4715b3ed51c8bca00bb2cacc6e87a8468` |

Výpis vstupů `cover.py` souhlasí s mým výpočtem ze znění zdrojů. $B_{0,95}$ = [2, 3, 4, 5, 7, 8, 10, 14, 16, 20,
28, 32, 40, 64, 128, 256] (AZ 2012 Thm 1.6). $T_{0,95}$ = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
43, 46, 47, 53, 55] (Altman 2015 Def. 2.8, m-nerozložitelnost a pevné sčítance počítány z tabulky).

Reprodukce auditu: `extra.py` dává „pairs 3016096 nodes 3333994 bound at N5 PASS … 243“ (23 s). `tails.py alt5`
je bajtově shodný s `tails5.txt` (SHA-256 `a2116e5d…ce1b`, 11,7 s).

## Bod 2: konstanta $c_5$

```
python3 ubound.py "$COV/alt5" 5 19 20           # PASS, 8,2 s
python3 ubound.py "$COV/alt5" 5 19 20 strict    # musí selhat
python3 covercheck.py "$T" "$COV/alt5" 5 19 20 100000000     # 2 min 34 s
python3 ../../certificates/verify.py N5-upper.json
```

| Běh | Výsledek |
|---|---|
| `ubound.py` alt2 / alt3 / alt4 / alt5 | PASS; 264 / 4 562 / 102 883 / 3 332 898 uzlů; remízy 1 / 2 / 4 / 12; pro alt5 355 rozhodnutí na 80 cifer, hloubka 69 |
| `ubound.py … strict` | selže pro $k=2,3,4,5$ přesně v $N_k$ s cenou 30, 61, 122, 243 |
| `covercheck.py`, $X=10^6$ | alt2 609, alt3 10 371, alt4 90 101, alt5 349 467 vůdců; chybí 0 |
| `covercheck.py`, $X=10^7$ | alt4 203 766, alt5 1 382 413 vůdců; chybí 0 |
| `covercheck.py`, $X=10^8$ | alt5: 85 516 920 bodů, 3 856 610 vůdců s $\delta<4{,}75$; chybí 0 |
| `verify.py N5-upper.json` | OK, $\|N_5\|\le243$; kopie s `"ones": 242` odmítnuta |

Hodnoty: $c_2=2{,}391838910715\ldots$, $c_3=2{,}391885155267\ldots$, $c_4=2{,}39188515605085899081\ldots$,
$c_5=2{,}391885156050858991041524875182098955\ldots$ Platí $c_5-c_4\approx2{,}25\cdot10^{-19}$,
$\delta(N_5)=4{,}608114843950\ldots$

## Bod 3: minima vzorů

```
gcc -O2 -o patscan patscan.c
./patscan "$T" targets_D.txt \
  1:1 2:683 3:166571 4:4721323 01:3019 02:55997 03:2657849 04:40324589 11:22643 13:93019847 21:203999 \
  001:1787 002:85523 003:6586523 011:670739 012:11553779 021:30450419 101:127507 102:2272463 201:1150763 \
  202:54208439 0001:10929 0002:229553 0003:44812401 0011:2671367 0012:36727331 0101:1902899 1001:153071 \
  1002:9224819 2001:1377359 K:1:1 K:2:3019 K:3:1787 K:4:10929 K:5:3643 K:6:38249 K:7:249779 K:8:217697 \
  D:2:683 D:3:166571 D:4:1081079
python3 tailcert.py "$T" "$COV/alt5" 5 19 20 @targets_D.txt
python3 tailcert.py "$T" "$COV/alt5" 5 19 20 683:20 166571:36 4721323:46 3019:26 55997:34 2657849:44 \
  40324589:52 22643:32 93019847:55 203999:38 1787:24 85523:35 6586523:48 670739:41 11553779:49 30450419:52 \
  127507:36 2272463:45 1150763:43 54208439:54 10929:29 229553:38 44812401:53 2671367:46 36727331:53 \
  1902899:45 153071:37 9224819:49 1377359:43 107:15 3641:25 3643:26 14513:30 38249:33 249779:39 217697:39 \
  98999:37 590399:42
```

| Běh | Výsledek |
|---|---|
| `patscan` (41 dotazů, $n\le93\,019\,847$) | 0 výjimek, 5,4 s; `targets_D.txt` má 1 248 330 řádků, SHA-256 `6ac576c0ee4ad4d6e8e6d061896d5bf702204d9f8af7c89b8d495069ba640339` |
| `tailcert @targets_D.txt` | 720 719 normalizovaných cílů, 240 zásahů za tabulkou, vše certifikováno, 13,1 s |
| `tailcert` 38 svědků | 37 cílů po normalizaci $10929=3\cdot3643$, 0 zásahů za tabulkou, vše certifikováno, 10,1 s |

**Negativní kontroly:**

* `head -c 1000001 "$T" > c1e6.bin`. S touto tabulkou projde sedm pravdivých cílů (217697:39, 249779:39,
  38249:33, 3019:26, 1787:24, 3643:26, 166571:36) s 33 zásahy za tabulkou. Podvržený cíl `38249:34` je
  odmítnut („cheaper column found“, $3^6\cdot38249$ s cenou 51). `217697:40` a `249779:40` jsou mimo rozsah
  pokrytí. `3019:27` a `166571:37` vyvrátí tabulka.
* `./patscan "$T" neg.txt 2:684 K:8:217698 D:5:4721324 D:4:1081080` hlásí čtyři chyby: menší výskyt vzoru
  i chybného svědka. Cíl `1081079:44` z `D:4:1081080` odmítne `tailcert.py` jako mimo rozsah pokrytí.
  Potřebný defekt je $5{,}04>4{,}75$, což je otevřený případ R-0345.

## Body 4 a 5: Lean a pomocná data

Lean soubory se kontrolují proti sestavenému stromu PR #33 (`cd lean && lake build`, 50 úloh, 29 s):

```
cd lean
lake env lean ../research/atlas2-independent-audit/AllHeads.lean
lake env lean ../research/atlas2-audit-extensions/Siblings.lean
lake env lean ../research/atlas2-audit-extensions/HeadOne.lean
python3 ../research/atlas2-independent-audit/repair.py > /tmp/Fixed.lean && lake env lean /tmp/Fixed.lean
```

Všechny čtyři překlady skončily bez varování, chyb a `sorry`. Každá zkontrolovaná věta (`Audit.residue`,
`Audit.allHeads`, `Audit.dichotomy`, `Review.subcount_true_impossible`, `Review.dichotomy_true_impossible`,
`Review.F_one`, `domain_count`, `domain_power`) závisí pouze na `propext`, `Classical.choice` a `Quot.sound`.
Vygenerovaný `Fixed.lean` má SHA-256 `fb455602443efef8f97a77fcd6785ac33c9198176e3a416048a6efed533b5193`.

```
ICL_COST_BIN="$T" python3 heads.py > heads.txt     # 9,8 s
```

Výstup je v [heads.txt](heads.txt) (SHA-256 `f46c94ce…4479`). Používá přesné $F$ z `fpath.py` T0056 (jen import, beze
změny) a tabulku. Jde o konečná data se statusem `OBSERVATION`.

## Literatura

Z arXivu staženo 27. 12. 2026. Otisky se shodují s BIBLIOGRAPHY:

| Zdroj | SHA-256 | Co jsem četl |
|---|---|---|
| Altman 2015, arXiv:1310.2894 | `fd855da5…1dfe` | Def. 2.3, 2.5, 2.8, Thm 2.7, 2.9, 4.10 včetně důkazu |
| Altman–Zelinsky 2012, arXiv:1207.4841 | `5ee225ff…4137` | Thm 1.6 |
| Altman–Arias de Reyna 2025, arXiv:2111.00671v6 | `93778bb4…12dd` | §1.1–1.3 (Thm 1.18, 1.20), výskyty „stable/unstable/densit“ |
