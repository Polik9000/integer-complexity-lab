# Kontrola kompatibility PR #34 s opravami PR #32 a PR #33

Dílčí kontrola oponentury PR #34 (agent `compat`, 26. 12. 2026, UTC). Původní výzkum ani soubory PR #32, #33 a #34 nebyly
měněny, nic nebylo sloučeno ani odesláno. Všechny výpočty proběhly v dočasných kopiích mimo repozitář.

## Shrnutí

| Otázka | Výsledek | Stav kontroly |
|---|---|---|
| Lze rozdíl PR #34 v `lean/` aplikovat na hlavu PR #32? | Ano, `git apply --check` i `git apply` bez chyb (16 souborů). | zkontrolováno |
| Konflikt při sloučení větví? | Žádný. `git merge-tree --write-tree` skončil kódem 0, strom `afd60d6…`. Jeho `lean/`, `lean-real/` a `lean-cert/` jsou shodné se sestavovanou kopií. | zkontrolováno, nic nesloučeno |
| Čisté sestavení kombinace `bash lean-real/scripts/check.sh` | Kód 0, 151 s. 63 + 2 115 úloh, 0 varování, 20/20 kontrol axiomů, 18 233 deklarací přehráno v prázdném jádře. | zkontrolováno |
| `leanchecker --fresh IntegerComplexity` na kombinaci | Kód 0, 124 s. | zkontrolováno |
| Leží Lean soubor změněný PR #32 v uzávěru importů PR #34? | Jen `Atlas2/Cubic.lean`. Jeho změna v PR #32 je pouze v komentářích (řádky 6 a 621). | zkontrolováno |
| Mění PR #32 některou deklaraci, na níž stojí R-0399 nebo horní mez? | Ne. Otisky všech deklarací projektu `lean` se liší jen v modulech `Reduction`, `SubCount` a `Dichotomy`. Z hlavních vět PR #34 není dosažitelná žádná deklarace z těchto modulů. | zkontrolováno (64bitové strukturní otisky a přehrání jádrem) |
| Testy `pytest` na sloučeném stromu | 241 testů prošlo. Testy PR #32 v `tests/test_atlas2_review.py`: 16 prošlo. | zkontrolováno |
| Obsahový soulad formálních výroků PR #34 s opravami | Bez rozporu. Konvence koncového členu, reálné $D$ s celočíselnou podlahou i definice suprema odpovídají opravenému textu. Domény $\ell\ge3$ a posun T0036 se výsledků netýkají. | zkontrolováno čtením zdrojů |
| Soulad dokumentace PR #34 | Bez věcného rozporu. Značení $K_{\max}$ není sjednoceno s $K_{\max}^{st}$ z PR #32. Větev PR #34 nese zděděný, neopravený `RESULTS.md`. | zkontrolováno |

**Závěr.** PR #34 je s opravami PR #32 technicky i obsahově slučitelný. Formální důkaz R-0399 a horní meze na změnách PR #32
nezávisí a po jejich doplnění se nezmění. Před přijetím je třeba vyřešit pořadí sloučení a aktualizovat registr (oddíl 8).
Nález o zděděném `RESULTS.md` (oddíl 7, bod g) je důvod sloučit PR #34 až po PR #32, nebo spolu s aktualizací registru.

## 1. Vstupy

| Položka | Hodnota |
|---|---|
| PR #32, větev `research/loop` | `55a658676d225ed96fc865cfdc28e9222249f496` |
| PR #33, větev `research/atlas2-independent-audit` | `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` |
| PR #34, větev `research/atlas2-exponential-lean` | `afaa260b3f3eb2186c1112396678a887c81560f2` |
| Společný základ (`git merge-base` PR #32 a PR #34, také PR #33 a PR #34) | `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4` |
| Opravné commity PR #32 po základu | `bead08b`, `7c50ffa`, `a30e231`, `b2cac95`, `e55d70c`, `3292f90`, `55a6586` |
| Nástroje | Lean 4.35.0 (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`, Release), Lake z téže sady, git 2.43.0, Python 3, pytest 9.1.1 |
| Stroj | sdílený Linux x86-64, 4 jádra, 15 GB RAM, souběžně běžely další kontroly; `LEAN_NUM_THREADS=2` |

`git diff --stat ec0eee3 55a6586 -- lean` (změny PR #32 v projektu `lean`):

```
 lean/IntegerComplexity/Atlas2/Cubic.lean     |  4 +--
 lean/IntegerComplexity/Atlas2/Dichotomy.lean |  6 ++--
 lean/IntegerComplexity/Atlas2/Reduction.lean | 10 +++---
 lean/IntegerComplexity/Atlas2/SubCount.lean  |  6 ++--
 lean/README.md                               |  4 +--
 lean/scripts/CheckAxioms.lean                | 51 ++++++++++++++++++++++++++++
 6 files changed, 66 insertions(+), 15 deletions(-)
```

V `lean-cert/` a `lean-real/` PR #32 nic nemění (`git diff --stat ec0eee3 55a6586 -- lean-cert lean-real` je prázdné).
PR #34 mění v `lean/` 16 souborů: 13 nových modulů `Atlas2/Exponential/*`, importy v `IntegerComplexity.lean` a dvě úpravy
důkazů v `Bridge.lean` a `SuperCount.lean`. Žádný z těchto souborů PR #32 nemění. V celém repozitáři mění PR #32 proti
základu 54 souborů a PR #34 31 souborů. Průnik obou seznamů `git diff --name-only` je prázdný.

## 2. Sestavení kombinace PR #32 + PR #34

Příkazy (pracovní adresář `$W` je prázdný dočasný adresář mimo repozitář):

```bash
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=2
git -C <repo> archive 55a658676d225ed96fc865cfdc28e9222249f496 lean lean-cert | tar -x -C $W
git -C <repo> diff ec0eee3 afaa260b3f3eb2186c1112396678a887c81560f2 -- lean > pr34-lean.diff   # 2081 řádků, SHA-256 1dba887168b1aa37b9e4b3e9edf2391a5ad47f5ef154e1e69e3562174e8834bd
cd $W && git apply --check -v pr34-lean.diff && git apply -v pr34-lean.diff
git -C <repo> archive afaa260b3f3eb2186c1112396678a887c81560f2 lean-real | tar -x -C $W
(cd $W/lean-real && lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Base Mathlib.Algebra.Order.Archimedean.Real.Basic)
cd $W && bash lean-real/scripts/check.sh
(cd $W/lean && lake env leanchecker -v --fresh IntegerComplexity)
```

Před sestavením neexistoval v `$W/lean` adresář `.lake`. V `$W/lean-real` byly jen balíčky stažené příkazem `cache get`.
Revize všech externích balíčků souhlasí s `lake-manifest.json`, například Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`
([logy/package-revs.txt](logy/package-revs.txt)). Řádek `IntegerComplexity None … MISMATCH` v tomto logu znamená jen, že jde o místní závislost `../lean` bez revize. Mezipaměť Mathlibu byla na stroji již stažena. `cache get` jen rozbalil 2 058
souborů, kód 0, 75 s včetně klonování balíčků ([logy/cache-get-tail.log](logy/cache-get-tail.log)).

| Krok `check.sh` | Výsledek v kombinaci ([logy/check.log](logy/check.log)) |
|---|---|
| `lake build` v `lean` | `Build completed successfully (63 jobs).` |
| `lean/scripts/CheckAxioms.lean` (verze z PR #32) | 141 řádků: 138 se seznamem axiomů, 3 bez axiomů. Množiny: 103× {propext, Classical.choice, Quot.sound}, 32× {propext, Quot.sound}, 3× {propext}. Žádný `sorryAx` ani `ofReduceBool`. Navíc oproti samotnému PR #34 je zde negativní kontrola PR #32 `Audit.impossible` (staré doméně R-0359 nelze vyhovět). |
| `leanchecker -v IntegerComplexity` | 61 modulů přehráno bez chyby |
| `lake build` v `lean-real` | `Build completed successfully (2115 jobs).` |
| `scripts/Targets.lean` | tři typové kontroly prošly, 21 výpisů axiomů |
| `scripts/Closure.lean` | 16 modulů, 482 teorémových deklarací, 18 233 dosažitelných konstant, všech 18 233 souhlasí po přehrání v prázdném jádře. `final_step_chain` má přesně {propext, Quot.sound}. |
| `AxiomCheck.lean` z `lean-cert` | `axiom check: 20/20 OK`, každá věta přesně {propext, Classical.choice, Quot.sound} |
| `leanchecker -v AtlasReal` | 3 moduly přehrány |
| Celkem | `EXIT 0 TIME 151s`. Žádné varování (`grep -ci warning` = 0, `grep -c ⚠` = 0). SHA-256 logu `1fa68221f6a426940e999d5d0f0bbcdc1a3482f2d747957656ec5314150c6c46`. |
| `leanchecker -v --fresh IntegerComplexity` | `EXIT 0 TIME 124s` ([logy/leanchecker-fresh.log](logy/leanchecker-fresh.log)) |

Porovnání s během nad samotným PR #34 (čistá kopie `afaa260`, log koordinátora). Výstup `CheckAxioms.lean` se liší jedině řádkem
`Audit.impossible`. Část `lean-real` (od `Build completed successfully (2115 jobs)`) dává po seřazení řádků totožný výstup,
tedy stejné počty deklarací, stejný uzávěr 18 233 konstant a stejné axiomy.

## 3. Uzávěr importů

Skript [nastroje/closure.py](nastroje/closure.py) prochází řádky `import` od 13 nových modulů a `AtlasReal`, `AtlasReal.Lower`,
`AtlasReal.Imports` ([logy/import-closure.txt](logy/import-closure.txt)):

```bash
python3 -I nastroje/closure.py $W lean/IntegerComplexity/Atlas2/Cubic.lean lean/IntegerComplexity/Atlas2/Dichotomy.lean \
  lean/IntegerComplexity/Atlas2/Reduction.lean lean/IntegerComplexity/Atlas2/SubCount.lean -- \
  IntegerComplexity.Atlas2.Exponential.{Accounting,Chain,Constants,Core,Family,Heads,Packing,Paper,Paths,Recurrence,Regression,Weight,Windows} \
  AtlasReal AtlasReal.Lower AtlasReal.Imports
```

Uzávěr má 42 interních modulů (39 v `lean`, 3 v `lean-real`) a dva externí importy z Mathlibu. Ze změněných Lean modulů
PR #32 leží v uzávěru jen `IntegerComplexity.Atlas2.Cubic` (importuje ho `Exponential/Core.lean`). `Reduction`, `SubCount`
a `Dichotomy` v uzávěru nejsou. `lean/README.md` a `lean/scripts/CheckAxioms.lean` nejsou moduly knihovny. Druhý z nich ale
spouští `check.sh`, a proto se v kombinaci provádí i kontrola `Audit.impossible`.

Změna PR #32 v `Cubic.lean` (commit `bead08b`, oprava podle PR #33 CORRECTIONS.md:37) mění jen modulový komentář na řádku 6
a dokumentační komentář věty `cubic_family` na řádku 621 ($3q_1+1\to2q_1+1$). Typ věty už předtím obsahoval
`2*q1 + 1 ≤ q2`.

## 4. Dosažitelné deklarace a otisky

Uzávěr importů je hrubý. Proto jsem spočítal i uzávěr konstant (typy i těla, stejné pravidlo jako `Closure.lean`).
[nastroje/ModuleDeps.lean](nastroje/ModuleDeps.lean) vypisuje pro hlavní věty dotčené moduly a všechny dosažitelné
konstanty z modulů změněných PR #32 ([logy/module-deps.txt](logy/module-deps.txt)):

```bash
(cd $W/lean-real && lake env lean --run <cesta>/ModuleDeps.lean real deps)          # 55 s
(cd $W/lean-real && lake env lean --run <cesta>/ListFrom.lean IntegerComplexity.Atlas.Exponential.upper_real \
   AtlasReal.Lower AtlasReal IntegerComplexity.Atlas2.Onset IntegerComplexity.Atlas2.Bridge IntegerComplexity.Atlas2.Width)
```

| Věta | Dosažitelné konstanty | Z `Cubic` | Z `Reduction`, `SubCount`, `Dichotomy` |
|---|---:|---|---|
| `R0399` | 17 219 | 16 pomocných: `rep`, `rep_s`, `rep_mod`, `rep_s_mul`, `s_mod2`, `two_le_s_two_mul`, `qTail_rep` a jejich generované části. Ne `cubic_family`. | 0 |
| `continuous_lower`, `attained_max`, `real_witnesses` | 17 916 / 17 251 / 17 202 | tytéž 16 | 0 |
| `exponential_family`, `theorem_R` | 3 701 / 3 682 | tytéž 16 | 0 |
| `N_recurrence`, `Z_recurrence` | 2 241 / 2 182 | 0 | 0 |
| `upper_real`, `upper_pointwise`, `upper_integer` | 17 272 / 17 328 / 2 182 | 0 | 0 |

Horní mez dosahuje ze souboru `AtlasReal.Lower` jen definic `Kmax`, `indices`, `stableDefect` a lemmatu `defect_iff`, ne
`R0399`, `real_witnesses` ani `indices_bounded` ([logy/upper-real-local-deps.txt](logy/upper-real-local-deps.txt)). Z modulů
`Exponential` používá jen `Accounting` a `Packing`.

**Otisky.** Režim `fingerprint` téhož skriptu vypíše pro každou konstantu modulů `IntegerComplexity` modul, jméno
a strukturní 64bitový hash typu a těla (`Expr.hash`). Komentáře nejsou součástí `ConstantInfo`. Běh v kombinaci
a v čisté kopii samotného PR #34:

```bash
(cd $W/lean && lake env lean --run <cesta>/ModuleDeps.lean fingerprint > fp-combined.txt)
(cd <čistá kopie afaa260>/lean && lake env lean --run <cesta>/ModuleDeps.lean fingerprint > fp-pr34.txt)
diff fp-pr34.txt fp-combined.txt > fp-diff.txt
```

| Soubor | Řádků | SHA-256 |
|---|---:|---|
| `fp-pr34.txt` (není v repozitáři, 313 828 B) | 3 108 | `00cfbfc61a30103b3a2e2995cd5df39cb4d6668bae3d6caeab880fc95d7b1af4` |
| `fp-combined.txt` (není v repozitáři, 314 044 B) | 3 110 | `3ed8749e2417e173d7b15d84c48aa902ec56120458707e42dbab4709f81dcdda` |
| [logy/fp-diff.txt](logy/fp-diff.txt) | 62 | `e848304ace3601da6247dd53755d26e90610a6a4c97f8ad1505d34d32afc0a52` |

Rozdíly jsou jen v `Reduction` (`L1StarAt`, `l1star_count` a jeho části), `SubCount` (`L1StarOn`, `l1star_count_sub`
a jeho části) a `Dichotomy` (`dichotomy_count_sub`). V `Cubic` (232 konstant) a ve všech ostatních modulech včetně všech
13 modulů `Exponential` jsou otisky shodné. Žádná konstanta dosažitelná z hlavních vět PR #34 neleží v modulu s rozdílem.
Zdroje `lean-real` jsou v obou bězích tytéž. Proto jsou deklarace, na nichž R-0399 a horní mez stojí, v obou stromech
strukturně shodné. Nejde o úplné porovnání výrazů, jen o shodu hashů. Doplňuje ho přehrání všech 18 233 konstant jádrem
přímo v kombinaci (oddíl 2).

## 5. Sloučení a testy

```bash
git merge-tree --write-tree --name-only origin/research/loop origin/research/atlas2-exponential-lean
```

Výstup je jen strom `afd60d677e0492476d7ee39bb259ecf1aea8a804` bez konfliktů, kód 0 ([logy/merge-tree.txt](logy/merge-tree.txt)).
Podstromy `lean` `92c6637…`, `lean-real` `c3ae3f5…` a `lean-cert` `7f9e334…` jsou soubor po souboru shodné se sestavovanou
kopií (`diff -rq` bez výstupu). Nic nebylo sloučeno, strom existuje jen jako objekt v lokální databázi Gitu.

Na rozbaleném sloučeném stromu prošlo `python3 -m pytest -q -p no:cacheprovider` 241 testů za 35,8 s
([logy/pytest-merged-full.log](logy/pytest-merged-full.log)). V samotném `tests/test_atlas2_review.py` z PR #32 prošlo
16 testů ([logy/pytest-merged-atlas2.log](logy/pytest-merged-atlas2.log)). PR #34 testy ani registr nemění, takže to
odpovídá stavu PR #32. Příkaz `git merge-tree` zapsal do lokální databáze Gitu jen neodkazované objekty, žádná větev ani
reference se nezměnila.

## 6. Obsahová kontrola oprav

Řádky souborů PR #32 se vztahují k `55a6586`, řádky PR #33 k `63331d2`, řádky PR #34 k `afaa260`.

| Oprava | PR #32 / PR #33 | Formální výrok PR #34 | Dokumentace PR #34 | Verdikt |
|---|---|---|---|---|
| Koncový člen: obě sumy v (N) do $p+1$, $d(\varnothing)=0$ | #33 CORRECTIONS.md:8–10, COUNTEREXAMPLES.md:11; #32 `7c50ffa`: T0049 README.md:26–34, ZAROVNANI.md:18–20 a 159–162, RESULTS.md:145, 153 | `DChain.last` vždy účtuje $s(T)$ a `loss l`, pro prázdný zbytek `loss [] = 0` (Recurrence.lean:9–15, Core.lean:45–47). `N_recurrence` má závěr `s U+2+f ≤ c`, kde `c` obsahuje i poslední krok (Recurrence.lean:56–61). Protipříklad z PR #33 realizují `final_step_regression` a `final_step_chain` (Regression.lean:7–60). | REPORT.md:80–105 | v souladu |
| $r\ge2$ ve Větě T a (N); $\mathrm{def}(R)=\sigma(R)-\sigma_{\min R}$ jen pro neprázdné $R$ | #32 README.md:26–28, 61 | `hr : 2 ≤ l.length` (Recurrence.lean:59). `loss` vynechává poslední prvek seznamu seřazeného podle klesající úrovně, tedy $\sigma_{\min R}$ (Core.lean:45–47). | REPORT.md:76–78 | v souladu |
| Monotónnost $i_0\le i_1\le\dots$ | #32 README.md:21 | Libovolná kladná $i$ (Recurrence.lean:5–6) | REPORT.md:100 | zobecnění, v souladu |
| Konstanty $\Gamma_0$ | #32 ZAROVNANI.md:21–25 (PR #32 je nemění), RESULTS.md:153 („$\Gamma_0=1001$ pro $n=1$, $q=(1,2)$“) | `spacing_regression`: `gamma 2 2 1 4 = 1001` (Regression.lean:63–65). Parametry odpovídají $r=2$, $h=2$, $n=1$, $C_0=4$. | REPORT.md:111–120, vzorce shodné se ZAROVNANI | v souladu. Definici `gamma` jsem s rukopisem neporovnával řádek po řádku. |
| Doména $\ell\ge3$ u okrajových premis (R-0359, R-0364, R-0389) | #33 CORRECTIONS.md:7, COUNTEREXAMPLES.md:9; #32 `bead08b` (Reduction, SubCount, Dichotomy, CheckAxioms) | Moduly nejsou v uzávěru importů, žádná konstanta z nich není dosažitelná (oddíly 3–4). Kombinace se sestaví s opravenou doménou i s `Audit.impossible`. | nezmíněno | výsledků PR #34 se netýká, mlčí správně |
| Rozsah přenosu posunu (R-0361, T0036) | #33 CORRECTIONS.md:11; #32 `7c50ffa`, RESULTS.md:116 | Nepoužito. T0049 README, HLAVY a ZAROVNANI ani PR #34 (Lean i dokumentace) T0036 ani R-0361 nezmiňují. `trajectory` z `Atlas/Affine.lean` je explicitní Věta A (R-0331), ne T0036. | nezmíněno | netýká se, mlčí |
| Reálné $D$ s celočíselnou podlahou | #33 COUNTEREXAMPLES.md:14, CORRECTIONS.md:32; #32 RESULTS.md:154, HLAVY.md:142–148, PREHLED.md:83–85, main.md:1034 | `R0399`: `(3:ℝ)^(⌊D/3⌋₊ - 1) ≤ Kmax D` pro reálné `9 ≤ D` (Lower.lean:79–83). `continuous_lower`: `2^((D/3-2)·logb 2 3) ≤ Kmax D` (Lower.lean:86–93). Z $D\ge9$ plyne `3 ≤ ⌊D/3⌋₊`, takže přirozené odčítání je přesné (Lower.lean:60, 89). | REPORT.md:183–190 | v souladu. Starý převod $2^{0{,}528D-2{,}65}$ PR #34 nepřebírá. Při $D=11{,}9$ jsem přepočetl $9<12{,}408$, tedy protipříklad PR #33 platí. |
| Symbol $K_{\max}$: omezení defektem proti omezení velikostí | #33 CORRECTIONS.md:39; #32 `3292f90`, RESULTS.md:49–50, T0048 README.md:11 | `Kmax D = sSup {K n : 0<n, δ_st(n) ≤ D}` (Lower.lean:10–13) je přesně $K_{\max}^{st}(D)$ z RESULTS.md:49. `attained_max` (Lower.lean:97–128) dává maximum v $n>1$, takže pro $D\ge9$ je $K_{\max}^{st}(D)=K_{>1}^{st}(D)$. To odpovídá RESULTS.md:50. | Píše $K_{\max}(D)$ bez „st“ (REPORT.md:6, 40, UPPER.md:12). REPORT.md:43 upozorňuje na dvojznačnost. Velikostní maximum nikde nepoužívá. | obsahově v souladu, značení nesjednoceno |
| Horní meze R-0358, R-0381, T0048 | #33 CORRECTIONS.md:29, 39; #32 `b2cac95`, `3292f90`: RESULTS.md:113, 136, T0031 README.md:50–51, T0048 README.md:11–19, 188 | `upper_pointwise` pro každé $m>0$ včetně $m=1$, `upper_real` pro reálné $D\ge0$. Převod na mocninu $n$ ani konstanty T0048 nedokazuje. | UPPER.md:21–29 | v souladu, doplňuje. Viz poznámku pod tabulkou. |
| Existence a dosažení maxima | #32 RESULTS.md:49 („maximum by R-0358 and integrality“) | `indices_bounded` pro každé $D$ přes starší `uniform_star`. `attained_max` pro $D\ge9$, nezávisle na R-0358. | REPORT.md:51–52 | v souladu. Formální dosažení je dokázáno jen pro $D\ge9$. |
| Status R-0399 a `cubic_family` | #33 CORRECTIONS.md:14; #32 RESULTS.md:154, T0049 README.md:52–54, 279–280, HLAVY.md:7–11, PREHLED.md:25, 89–91, main.md:1034–1035, 1420 | `R0399` pro všechna reálná $D\ge9$ bez `cubic_family`. Z `Cubic.lean` používá jen pomocná lemmata o ciferném součtu. Omezení $2q_1+1\le q_2\le2q_1n-1$ není potřeba, `theorem_R` dovoluje všechna $q_k\ge1$ (Family.lean:149). | REPORT.md:9, 70 | bez rozporu. Zúžení PR #32 na $9\le D<12$ bylo správné pro stav před PR #34. Po přijetí PR #34 je zastaralé. |
| Komentář `Cubic.lean` 621–626 | #33 CORRECTIONS.md:37; #32 `bead08b` | jen komentář, otisky shodné | — | bez vlivu |

**Poznámka k horní mezi.** UPPER.md:29 uvádí, že přímá mez „může být pro konkrétní $D$ větší než dřívější meze“. Podle mého
přepočtu je $4096(D+2)^2\,2^D$ pro $D\in\{0,9,12,30,100\}$ 130× až 240× větší než mez R-0381
$P(D)(2^D+10{,}1D)+15{,}7D$. Podle hlavních členů je menší až pro $\log_2(D+2)>1613$. Proti tabulce T0048 README.md:188
($0{,}525P(D)\dots$) je to až pro $\log_2(D+2)>3078$. Asymptoticky je nová mez o faktor $\Theta(\log D)$ lepší, protože
nemá člen $\log_2(D+2)$ z $P(D)$. Věcně je tedy tvrzení UPPER.md správné, prakticky je nová konstanta horší pro každé
rozumné $D$. Její přínos je formální ověření a nezávislost na literatuře, ne číselná síla. Test PR #32
`test_unit_exception_in_defect_budget` (při $D=0$ nelze mez s činitelem $D$) je s novou mezí slučitelný díky činiteli
$(D+2)^2$. Při $D=0$ dává mez 16 384, zatímco $K(1)=1$.

## 7. Konkrétní tvrzení o PR #32 a PR #33

a. **VERIFICATION.md:56–58** (PR #34): kontrola s `55a6586` prošla `git apply --check` a `check.sh` s kódem 0, 20 + 1 cílů,
   18 233 deklarací. **Nezávisle zopakováno, potvrzeno** (oddíl 2).

b. **VERIFICATION.md:60**: ve starších zdrojích jsou kromě importů jen dvě lokální úpravy důkazů, v `Bridge.lean` a
   `SuperCount.lean`. **Potvrzeno** z `git diff ec0eee3 afaa260`. `Bridge.lean` mění jen argument `simp` uvnitř důkazu
   `len3_le_of_lt`, `SuperCount.lean` nahrazuje dva řádky jedním uvnitř důkazu `super_unstable`, `IntegerComplexity.lean`
   přidává tři importy. Typy vět se textově nemění. Sémanticky jsem tyto soubory proti `ec0eee3` neporovnával.

c. **REPORT.md:22** („PR #32, pevná revize ec0eee3“). `ec0eee3` je předek `55a6586` a společný základ. PR #34 tedy vychází
   ze stavu před opravami PR #32. Tvrzení je přesné. Relativní odkazy na T0049 ale na větvi PR #34 vedou na neopravené
   texty. Například `ec0eee3:research/atlas2/T0049-r-seeds/README.md:28` stále říká, že součet jde jen přes neprázdná
   $R_t$. To je konvence, kterou PR #33 označil za chybnou. REPORT.md:95 přitom výslovně přebírá opravené čtení. Po sloučení
   s PR #32 povedou odkazy na opravené texty.

d. **REPORT.md:23** (pro důkaz jsou důležité opravy konce řetězce a přechodu na reálné $D$): odpovídá
   CORRECTIONS.md:8–10 a 32. **Potvrzeno.**

e. **REPORT.md:95** (opravené čtení R-0390 a R-0398, varianta bez poslední ceny by byla chybná i při libovolných
   rozestupech): odpovídá COUNTEREXAMPLES.md:11 („pro libovolně roztažené úrovně“), PR #32 README.md:32–34
   a RESULTS.md:145 („Omitting it is `REFUTED`“). **Potvrzeno.**

f. **REPORT.md:105** (`final_step_regression` realizuje příklad oponentury). Čísla v Regression.lean:7–60 jsou přesně čísla
   PR #33: $n=3$, $q=(1,1)$, $c=(2,1)$, $U=13$, $D=(-1,1,13)$, $i_0=i_1=1$, $s(X_1)=5$, $s(X_2)=2$, cíl $3+2+1=6$. Lean navíc
   vyžaduje $i\ge2$ a $j\ge i+2$. **Potvrzeno čtením zdroje**, sestavení prošlo.

g. **REPORT.md:190** (z podlahy se nepřebírá dřívější desetinná aproximace). Pro Lean výroky a dokumentaci PR #34 platí.
   **Výhrada:** větev PR #34 nemění `RESULTS.md`. Zděděný řádek `afaa260:RESULTS.md:151` proto dosud obsahuje starý převod
   „$\ge 2^{0.528D-2.65}$ for $D\ge9$“, který je pro reálné $D$ nepravdivý. Obsahuje také „Důsledek E for D ∈ {9, 10, 11}
   (r = 2) `FORMALLY VERIFIED` via `cubic_family`; r ≥ 3 not formalized“, což odporuje výsledku samotného PR #34. Při
   sloučení po PR #32 tento text nahradí opravený řádek `55a6586:RESULTS.md:154`, protože PR #34 registr nemění
   a `merge-tree` je bez konfliktu.

h. **„HLAVY.md 125–138 už používá opravenou verzi“.** Tvrzení pochází z PR #33 (CORRECTIONS.md:10, COUNTEREXAMPLES.md:11),
   dokumentace PR #34 ho neopakuje. Ověřeno na `ec0eee3`. HLAVY.md:79–82 definuje CC s $T_{p+1}:=y_p$, $\mathrm{def}(\emptyset)=0$
   a sumami do $p+1$. Řádky 129–136 obsahují rovnici pro $t=p+1$ i (N) se sumami do $p+1$. **Potvrzeno.** Lemma F v PR #34
   (`Route.last` započte celý zbytek, REPORT.md:160) používá stejnou konvenci.

i. **Znění R-0399 na `research/loop`** (RESULTS.md:154, main.md:1034–1036, PREHLED.md:82–93, HLAVY.md:142–148): reálné
   $D\ge9$, celočíselná podlaha, $2^{(D/3-2)\log_23}$, supremum přes $\delta_{st}\le D$. Odpovídá `R0399`,
   `continuous_lower` a definici `Kmax`. main.md:1034 a PREHLED.md:83 píší „max“. PR #34 používá `sSup` a dosažení
   dokazuje pro $D\ge9$, takže zápis „max“ je pro tento obor formálně podložen. Rozdíl je jen ve značení $K_{\max}$
   proti $K_{\max}^{st}$.

## 8. Co by po přijetí PR #34 bylo nutné aktualizovat v PR #32

Nic z toho jsem neměnil. Řádky se vztahují k `55a6586`.

**Zastaralé po přijetí (dnes správné, potom nepravdivé nebo neúplné):**

1. `RESULTS.md:154` (R-0399), sloupec statusu. Bylo by třeba odstranit „Unrestricted r = 2 and r ≥ 3 are hand proofs“
   a „`FORMALLY VERIFIED` only for 9 ≤ D < 12“. Nový stav: Lemma P (`lemma_P`), Lemma F (`lemma_F`), Věta R
   (`theorem_R`, `real_R`) a Důsledek E (`exponential_family`, `R0399`, `continuous_lower`) jsou `FORMALLY VERIFIED`.
   Důsledek pro $W_{\mathrm{neg}}$ zůstává `PROVEN` relativně k T0048 Důsledku 3 (`LITERATURE`). Ve větě „With R-0358 …
   ≤ 2^(D + O(log D))“ lze doplnit explicitní formální mez $K_{\max}^{st}(D)\le4096(D+2)^2\,2^D$ pro $D\ge0$.
2. `RESEARCH_QUESTIONS.md:19` (RQ-15): „The restricted Lean family at (3,1,3) covers 9 ≤ D < 12. The general formalization
   remains open here“. Otevřená by zůstala jen limitní báze a obrácení R-0382.
3. `papers/atlas2/main.md:1034–1036` („The hand proof uses r=⌊D/3⌋−1. A constrained Lean family at (3,1,3) covers 9≤D<12.“)
   a řádky indexu `main.md:1419–1420` (R-0398, R-0399). Dále oddíl 2.4 s tabulkou Lean vět (`main.md:285–327`), kde chybí
   moduly `Exponential` a `AtlasReal`. Věta „No human has read the Lean target statements“ (`main.md:325`) by se týkala
   i nových cílů.
4. `papers/atlas2/PREHLED.md:25` („Obecný důkaz je ruční …“), `:89–91` („Obecná věta Z v tomto projektu formalizována
   není“), `:73–74` (horní mez) a tabulka v oddílu 3 (`:170–208`).
5. `research/atlas2/T0049-r-seeds/README.md:52–54`, `:279–280` („Pro r≥3 nic, Věta Z ani Lemma F/P formalizované nejsou“)
   a `:285–288` (kroky 1 a 2 návrhu jsou splněny). Dále `HLAVY.md:7–11` (oddíl Stav).

**K doplnění (dnes správné, ale bez odkazu na nový formální důkaz):**

6. `RESULTS.md:153` (R-0398): Věta Z (`theorem_Z`, `Z_cut`, `Z_recurrence`) a Důsledek N\* (`theorem_N`, `N_recurrence`).
   Věta C′ v doslovném znění formalizována není, PR #34 dokazuje (N) přímo z odhadů vah v řezu (REPORT.md:141).
7. `RESULTS.md:145` (R-0390): Lemma R (`lemma_R`, Constants.lean:38) a formální realizace protipříkladu k vynechání
   posledního členu (`final_step_regression`, `final_step_chain`). Věta T, Věta C a Lemma O formalizovány nejsou.
8. `RESULTS.md:113` (R-0358), část o $K$: formální explicitní verze nezávislá na literatuře (`upper_pointwise`, všechna
   $n>0$). Práh $\kappa_W$ Věty A a $K_{\le N}\le N^{0,3503+o(1)}$ (přes KO, `LITERATURE`) zůstávají beze změny.
9. `RESULTS.md:136` (R-0381) a T0048 README.md:188: existuje formální mez s větší konstantou (oddíl 6). Status konstanty
   R-0381 se nemění.
10. `RESULTS.md:111` (R-0356), volitelně: `weight_and_valuation` (Packing.lean:172) dává pro celé $D$ s
    $3^{C(n)}\le3^Dn^3$ odhad $s(n)\le2^{D+1}\cdot2(24(D+2)\cdot12D+1)$, formálně a bez literatury, s jinou konstantou.
11. `RESULTS.md:49`: „maximum by R-0358 and integrality“ lze doplnit odkazem na `attained_max` ($D\ge9$) a `upper_real`.
12. `lean/README.md`: chybí řádky pro 13 modulů `Exponential`, nedoplňuje je ani jeden PR. Celočíselné cíle
    (`exponential_family`, `theorem_R`, `upper_integer`) se kontrolují jen v `lean-real/scripts/Targets.lean`, ne
    v `lean/scripts/CheckAxioms.lean`.
13. `RESEARCH_LOG.md`: záznam o přijetí. PR #34 nemění `RESULTS.md` ani `RESEARCH_LOG.md`, ačkoli CLAUDE.md §9 to po změně
    stavu požaduje.
14. `hypotheses/H-0014` (část b) a `HLAVY.md:147` ($3^{1/3}\le\liminf\le\limsup\le2$): obě meze jsou nyní formální.
    Výrok o liminf a limsup sám formalizován není.

**K rozhodnutí člověka:**

15. CLAUDE.md §4 požaduje pro `FORMALLY VERIFIED` „Lean file in `lean/` builds with no `sorry`“. Reálné znění R-0399
    a horní meze leží v samostatném projektu `lean-real/` s Mathlibem. V `lean/` jsou celočíselná jádra
    (`exponential_family`, `upper_integer`). Je třeba rozhodnout, zda `lean-real/` pravidlu vyhovuje, nebo upravit
    formulaci statusu. CLAUDE.md jsem neměnil.
16. Pořadí sloučení. Sloučit PR #34 až po PR #32, nebo spolu s aktualizací registru, jinak zůstane na hlavní větvi
    neopravený řádek R-0399 (oddíl 7 g).
17. Značení. Dokumentace PR #34 (REPORT.md, UPPER.md, `lean-real/README.md`) by měla psát $K_{\max}^{st}$ podle
    RESULTS.md:49, nebo uvést, že Lean `Kmax` je $K_{\max}^{st}$. Věta REPORT.md:43 o dvojznačném symbolu je po PR #32
    zastaralá.

## 9. Co nebylo ověřeno

- Matematickou správnost důkazů PR #34 nad rámec kontroly jádrem jsem neposuzoval (jiné části oponentury). Stejně tak
  shodu definic `C`, `K`, `star` a `gamma` s rukopisem.
- Mathlib jsem nesestavoval ze zdrojů. Použil jsem oficiální mezipaměť, revize balíčků odpovídají manifestu.
- Otisky jsou 64bitové strukturní hashe, ne úplné porovnání výrazů. Kombinaci navíc přehrálo jádro (18 233 konstant
  a `leanchecker --fresh`).
- Otisky jsem nepočítal pro `ec0eee3`. Tvrzení VERIFICATION.md:60 o úpravách v `Bridge.lean` a `SuperCount.lean` jsem
  ověřil jen textově.
- Neformální změny PR #32 mimo seznam v oddílu 6 (H-0006, H-0013, T0004, T0052 `negshare.py`, R-0386) jsem jen prošel
  podle zpráv commitů a REVIEW-RESPONSE.md:73. R-0399 ani horní mez na nich nestojí a PR #34 je nepoužívá. Jejich
  správnost jsem nekontroloval.
- CLAIMS.md a ostatní soubory PR #33 kromě CORRECTIONS.md a COUNTEREXAMPLES.md jsem nečetl celé.

## Soubory

- [logy/apply-check.log](logy/apply-check.log), [logy/apply.log](logy/apply.log): aplikace rozdílu PR #34 na `55a6586`
- [logy/diff-vs-pr34-lean.txt](logy/diff-vs-pr34-lean.txt): kombinace proti `afaa260:lean` se liší přesně v 6 souborech PR #32
- [logy/check.log](logy/check.log): úplný výstup `check.sh` (25 461 B)
- [logy/leanchecker-fresh.log](logy/leanchecker-fresh.log), [logy/package-revs.txt](logy/package-revs.txt), [logy/cache-get-tail.log](logy/cache-get-tail.log)
- [logy/import-closure.txt](logy/import-closure.txt), [logy/module-deps.txt](logy/module-deps.txt), [logy/upper-real-local-deps.txt](logy/upper-real-local-deps.txt), [logy/fp-diff.txt](logy/fp-diff.txt)
- [logy/merge-tree.txt](logy/merge-tree.txt), [logy/pytest-merged-full.log](logy/pytest-merged-full.log), [logy/pytest-merged-atlas2.log](logy/pytest-merged-atlas2.log)
- [nastroje/closure.py](nastroje/closure.py): uzávěr importů z řádků `import`
- [nastroje/ModuleDeps.lean](nastroje/ModuleDeps.lean): dosažitelné moduly a otisky deklarací
- [nastroje/ListFrom.lean](nastroje/ListFrom.lean): výpis dosažitelných konstant vybraných modulů
