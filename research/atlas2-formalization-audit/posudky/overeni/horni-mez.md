# Ověření posudku `posudky/horni-mez.md` (horní mez PR #34)

Ověřovatel: agent `verify2-horni-mez`, 2026-12-27 (UTC). Posudek jsem četl celý jako nedůvěryhodný vstup.
Revize: PR #34 `afaa260`, sestavená nedotčená kopie `$PR34`.
Moje skripty jsou ve `$AUDIT/posudky/overeni/skripty/horni-mez/` (zkopírováno do repozitáře; `UpperPointwiseDirect.lean` je originál z `kontroly/horni/`). SHA-256 (prefix):
`checks.py` c299c9a5…, `ratio2.py` e67c5bd2…, `MyClosure.lean` 968f1493…, `PointwiseMine.lean` e842ab04…,
`ImportClosure.lean` bd84b53f…. Lean: `export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=1`.

Příkazy:
```
python3 $AUDIT/posudky/overeni/skripty/horni-mez/checks.py      # (1)-(4), přesná aritmetika přes Fraction
python3 $AUDIT/posudky/overeni/skripty/horni-mez/ratio2.py      # vzorky D jiného člena týmu, T0031
cd $PR34/lean-real
lake env lean $AUDIT/kontroly/horni/UpperPointwiseDirect.lean   # SHA 96a16f30… = originál
lake env lean --run $AUDIT/posudky/overeni/skripty/horni-mez/MyClosure.lean        # 7,8 s, exit 0
lake env lean $AUDIT/posudky/overeni/skripty/horni-mez/PointwiseMine.lean          # exit 0
cd ../lean && lake env lean --run $AUDIT/posudky/overeni/skripty/horni-mez/ImportClosure.lean
git -C $REPO diff origin/research/loop origin/research/atlas2-exponential-lean -- lean/IntegerComplexity/{Basic.lean,PoC/Selfridge.lean,Atlas/{Spec,Stable,Digits,Defect}.lean,Atlas2/{Width,Onset,Bridge}.lean}
```
`MyClosure.lean` je napsaný od nuly (ne `UpperClosure.lean`): pracovní zásobník přes `Expr.foldConsts` typů i hodnot,
induktivní typy přidávají konstruktory a rekurzory, rekurzory i pravé strany pravidel. Modul konstanty určuje
`env.getModuleIdxFor?`. Zakázané moduly: 11 modulů dolní meze `Exponential.*` a `Atlas2.Weight/Leader/DefectMono`.

## Nálezy posudku

**H1 – formální výsledek správný, axiomy standardní, doporučen `FORMALLY VERIFIED` (shrnutí 1, odd. 1).** Potvrzeno, info.
Moje uzávěry `upper_integer`, `weight_and_valuation`, `upper_ceil`, `envelope_bound`, `upper_real`, `upper_pointwise`
mají axiomy přesně `propext`, `Classical.choice`, `Quot.sound`, žádný `sorryAx`. Řádky v tabulce odd. 1 sedí
(Packing.lean:139, 167, 172, 186; AtlasReal.lean:8, 15, 35, 61). Čisté sestavení jsem nespouštěl (koordinátor).

**H2 – „junk“ hodnota `sSup` (odd. 1).** Potvrzeno, minor. AtlasReal.lean:11 používá `csSup_le`. Uzávěr `upper_ceil`
neobsahuje `indices_bounded` (můj výstup), takže mez pro `Kmax` nepotřebuje omezenost. Samotné znění `upper_real`
by ale bylo pravdivé i pro neomezenou množinu (`sSup` = 0). Doporučení bodového znění je oprávněné.

**H3 – `gains` a $(9/8)^6\ge2$ (odd. 2.2, 2.3).** Potvrzeno, info. Defect.lean:65–83: předpoklady jen $0<x\le y$,
$x+y\ge4$, optimalita ne. `checks.py`: pro $x=1$ je nejmenší $y$ s $9(1+y)^3\le24y^3$ rovno 3 ($y=2$: 243 > 192),
platí pro všechna $3\le y<10^6$. Pro $x\ge2$ ručně: $x^3\ge8>3\Rightarrow C(x)\ge2$, $(x+y)^3\le8y^3$, tedy
$9n^3\le72y^3\le8\cdot3^{C(x)}y^3$. Rovnost v $n=4=2+2$ (576 = 576). $9^6=531441\ge2\cdot8^6=524288$, rezerva 1,36 %.

**H4 – `large_addition` (odd. 2.4).** Potvrzeno, info. Accounting.lean:37–62 čteno. Větev $x\ge3$ podmínku $y\ge12d$
skutečně nepoužívá. Poznámky o prazích ($x=1$: $y\gtrsim3d/\ln3$; $x=2$: $y\ge5$ pro každé $d$) jsem odvodil ručně.

**H5 – přímo plyne $j\le D$, Lean používá $j\le D+1$, ztráta činitele 2; $t\le\lfloor6D\log_23\rfloor$ (2.5, 2.11.2).**
Potvrzeno, minor (nejde o chybu). Ručně: $(D+1)j\le D(D+2)=(D+1)^2-1<(D+1)^2\Rightarrow j\le D$. `checks.py`:
pro všechna $D\le10^5$ je největší přípustné $j$ právě $D$. `Score.count` (Accounting.lean:96–103) vyvrací jen
$j\ge D+2$; `envelope` (Packing.lean:167) a `weight_and_valuation` (Packing.lean:178) nesou $2^{D+1}$, s $j\le D$
by obálka byla poloviční. $6\log_23=9{,}5098$, tedy činitel $12/9{,}51=1{,}26$ u $t$.

**H6 – strom `Pack`, indukční kroky, dělitelnost (2.6–2.9).** Potvrzeno čtením, info. Packing.lean:10–135, 186–211.
Výtka, že UPPER.md:82 neodůvodňuje „žádný činitel není 3“, sedí (důkaz je v Packing.lean:92–99). Argument
redukovanosti v 2.9 jsem ověřil ručně: $C(n)\ge C(n/3)+3\Rightarrow L_{K-1}(m)\le C_*(m)$, spor s `first`.

**H7 – `envelope(⌈D⌉) ≤ 4096(D+2)^2 2^D` (2.10).** Potvrzeno, info. Packing.lean:167 dává přesně
$2^{D+1}\cdot2(24(D+2)\cdot12D+1)$ (shoda s UPPER.md:88; `checks.py` pro $D\le3000$). Přesně v racionálních číslech:
$D=0$: $4\le16384$; limity $D\to(k-1)^+$: $\mathrm{envelope}(k)\le4096(k+1)^2 2^{k-1}$ pro všechna $1\le k\le3000$,
0 porušení. Poměr na limitách je přesně $(2304(k+1)^2-2296)/(4096(k+1)^2)$ (ověřeno pro všechna $k\le3000$),
supremum 0,5625 se nenabývá; v celých $D\ge1$ poměr 0,0939–0,2811. Mezikrok $\le2^D(2304(D+2)^2-2296)$ ručně správný
(na limitě nastává rovnost).

**H8 – `upper_pointwise` jde přes `indices_bounded` → `uniform_star`; UPPER.md to neuvádí; oprava
`UpperPointwiseDirect.lean` (shrnutí 4, 2.11.1, 4.2).** Potvrzeno, minor. Můj uzávěr `upper_pointwise` obsahuje
`uniform_star`, `defect`, `Budget`, `indices_bounded`; `upper_real` ani `upper_integer` ne. Soubor posudku v kopii PR #34
prošel (`exit=0`, 2,9 s), výpis: „OK: direct pointwise bounds avoid …; closure size 17277 (PR version 17328)“, oba
`#print axioms` = tři standardní axiomy. Nezávisle mým kódem (`PointwiseMine.lean`, tytéž věty + můj uzávěr):
`upper_pointwise_direct` 17 276 konstant, `upper_pointwise_poly` 17 215, `indices_bdd_direct` 16 553, ve všech 0 konstant
ze zakázaných modulů a žádné ze sledovaných jmen. Z `AtlasReal.Lower` jen `stableDefect` (+`_proof_1`), `defect_iff`,
`indices`, `Kmax`. Upřesnění: „17 277“ je sjednocený uzávěr obou kořenů; „rozdíl 52 konstant“ je rozdíl jen ve jmenném
prostoru `IntegerComplexity` (337 − 285); celkový rozdíl je 17 328 − 17 272 = 56. REPORT.md:18 mluví o „samostatném
důkazu horní meze“, REPORT.md:51 popisuje `indices_bounded` jako nezávislé na novém odhadu; výslovně nepravdivé
tvrzení jsem v PR #34 nenašel, jde o neúplnost.

**H9 – srovnání s T0048 Věta 1 (shrnutí 6, 2.11.3).** Potvrzeno se změnou: čísla jsou mírně nepřesná, minor. Vzorec je
v T0048 README:90, $P(D)$ v README:10 (revize PR #34; v PR #32 RESULTS.md:136 jako R-0381). `checks.py`: poměr
$4096(D+2)^22^D/T_{0048}$ je 36,29 / 73,48 / 158,17 pro $D=1,5,10$ (souhlasí). Rozsah „36krát až 160krát pro
$1\le D\le50$“ ale neplatí přesně: minimum je **34,47 v $D=2$**, maximum **165,33 v $D=13$** (pro reálné $D\in[1,60]$
minimum 33,56 v $D\approx1{,}58$). Přechod $\log_2(D+2)=(4096-14{,}5)/2{,}53=1613{,}24$ souhlasí. T0031 ($V_W\approx9{,}33D2^DP(D)$):
poměr 1,023 v $D=17$ a 0,959 v $D=18$, tedy „od $D\approx18$“ souhlasí.
**Rozpor s jiným členem týmu** (kontroly/pr32/README.md:194: „130× až 240×“): obě čísla jsou správná jen na svých
vzorcích. 130–240 platí pro $D\in\{0,9,12,30,100\}$ (240,5 / 149,6 / 164,8 / 150,9 / 130,5), ale hodnota 240 je jen
v $D=0$ a pro $D=1,\dots,7$ je poměr 34–117 < 130 (≥ 130 jen pro $D=0$ a $8\le D\lesssim100$). Pro „praktická $D$“ je
správný popis: 240 v $D=0$, pak pokles na ≈34 ($D=2$), růst na ≈165 ($D=13$) a pomalý pokles (138,6 v $D=60$).
Posudek je blíž pravdě, ale má uvádět 34–165 a zmínit $D=0$.

**H10 – mezery v textu UPPER.md (2.11.4–5, 2.12).** Potvrzeno čtením, minor. UPPER.md:17 jmenuje jen Accounting a
Packing; můj uzávěr `upper_integer` sahá do 11 modulů (Basic, PoC.Selfridge, Atlas.Spec/Stable/Digits/Defect,
Atlas2.Width/Onset/Bridge, Accounting, Packing). Předpoklady `gains`/`large_addition`/`tight_sum_small` bez optimality
text neuvádí. Výrok „žádnou nepravdivou větu v UPPER.md jsem nenašel“ potvrzuji: prošel jsem UPPER.md:1–95, chybu
jsem nenašel (jen podcenění v UPPER.md:29, viz H9).

**H11 – numerické kontroly (odd. 3, shrnutí 5).** Nejasné (nezopakováno záměrně, `spust.sh` spouští koordinátor).
Čísla v textu jsem porovnal s `vystupy/optsum_3p18.out` a `vystupy/analyza.out`: shoda (160 374 965 součtů, min 1,125
v $n=4$, rezerva 0,0785, 362 433 / 320 291 dvojic, 0 selhání, `#(j>D)`=0, 28 jistých minim, tabulka $K_{\rm obs}$).
Logiku „$\max K_{\rm obs}$ je dolní mez $K_{\max}$“ jsem ověřil ručně ($L_j$ nerostoucí ⇒ $K\ge K_{\rm obs}$,
$C_*\le C_*^{\rm obs}$). Formulace „tabulka vidí jen $K_{\rm obs}\le18$“ (shrnutí 5) je jen strop okna; pozorované
maximum je 6. Status `COMPUTATIONALLY VERIFIED` je předčasný: chybí README se záznamem a kód není commitnutý
(`git status`: `?? research/atlas2-formalization-audit/kontroly/`).

**H12 – nezávislost: uzávěr `upper_integer` bez modulů dolní meze a katalogů (shrnutí 3, 4.1).** Potvrzeno vlastním
skriptem, info. `upper_integer`: 2182 konstant, 275 v `IntegerComplexity`, 11 modulů, 0 konstant z 14 zakázaných modulů
(všechny jsou načtené). Totéž pro `weight_and_valuation`, `upper_ceil`, `envelope_bound`, `upper_real` (17 272 / 285 /
13 modulů, navíc jen `AtlasReal`, `AtlasReal.Lower`), `upper_pointwise` (17 328 / 337). Čísla přesně odpovídají posudku.
Negativní kontroly mým detektorem: `R0399` zasáhne 368 konstant v 9 modulech dolní meze, `leader_no_three` Atlas2.Leader,
`s_terms_bound` Atlas2.Weight, `s_two_terms` Atlas2.DefectMono. Detektor tedy není slepý.

**H13 – `tight_sum_small` elementární (4.3).** Potvrzeno čtením Bridge.lean:269–289, info.

**H14 – importní uzávěr Packing má 26 modulů projektu (4.4).** Potvrzeno (`ImportClosure.lean`: 26 modulů včetně
MuBound, Runs, Count, Family, Primes), info. AtlasReal.lean:1 importuje `AtlasReal.Lower`.

**H15 – kompatibilita s PR #32 (4.5).** Potvrzeno, info. `git diff` PR #32↔PR #34 na devíti souborech uzávěru: jediná
změna Bridge.lean:263 v `len3_le_of_lt`; to lemma v mém uzávěru `upper_integer` ani `upper_pointwise` není. Změny
`ec0eee3`→PR #32 v `lean/`: Cubic, Dichotomy, Reduction, SubCount, `lean/README.md`, `scripts/CheckAxioms.lean` (souhlasí).

**H16 – původnost (odd. 5) a odhad zlepšení konstanty o dva řády (shrnutí 6, odd. 6 bod 2).** Nekontrolováno
(mimo moje zadání); z odhadu jsem ověřil jen činitele 2 ($j\le D$) a 1,26 ($t$). Činitel ≈72 posudek sám označuje
jako nekontrolovaný.

## Úplnost posudku

Oddíly 0–7 jsou úplné a vnitřní odkazy (2.11, 2.12, 3, 4.1–4.5, 5) existují. Jediná díra: posudek dvakrát odkazuje na
`../kontroly/horni/README.md` (ř. 6 „popis a kontrolní součty“, ř. 179 „Příkazy, SHA-256 a výstupy“). Ten soubor
**neexistuje** (`find kontroly -maxdepth 3`). Příkazy jsou jen v `spust.sh`, SHA tabulky jen v jeho komentáři. Pravděpodobně
nedokončený krok přerušeného agenta. Závažnost minor (reprodukovatelnost).

## Přehlédnuté body

1. **Zpřesněná mez T0048** (T0048 README:132–133 a souhrnná tabulka README:188, `PROVEN` vůči `LITERATURE`):
   $K\le0{,}525P(D)(2^D+10{,}1D)+77{,}1D$. Proti ní je nová mez 63–315krát větší pro $1\le D\le50$ (458 v $D=0$) a menší až pro
   $\log_2(D+2)>3078$ (`checks.py`). Posudek srovnává jen s Větou 1. To je obhajitelné, protože RESULTS.md:136 (R-0381)
   eviduje jen Větu 1. Doporučení „uvést konkrétní srovnání“ (odd. 6) by ale mělo uvést obě meze. Minor.
2. Poměr v $D=0$ (240,5) a minimum přes reálná $D$ (33,6 v $D\approx1{,}58$) posudek neuvádí. Právě to vysvětluje rozpor
   s „130–240“ (H9). Minor.

## Co jsem nekontroloval

- `spust.sh`, `optsum.c`, `analyza.py` jsem nespouštěl. Tabulku $C(n)$ do $3^{18}$ ani její SHA jsem nepřepočítal.
- Čisté sestavení, `leanchecker` a přehrání v prázdném jádru jsem nespouštěl (dělal koordinátor). Moje skripty jen načítají hotové `.olean`.
- Shodu definic $C$, $L$, $C_*$, $K$, $\delta_{\rm st}$, $K_{\max}$ se zadáním jsem nekontroloval nad rámec čtení Lower.lean:7–13.
- Literaturu, původnost a T0048/T0031 jako takové jsem nekontroloval, převzal jsem jen jejich vzorce. U T0031 jsem použil přibližný tvar z T0048 README:92.
- Navržené zlepšení šířky listu $w'$ (činitel ≈72) jsem neověřoval.
