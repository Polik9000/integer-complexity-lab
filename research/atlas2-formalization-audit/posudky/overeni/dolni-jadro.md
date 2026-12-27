# Ověření posudku `posudky/dolni-jadro.md` (aritmetické jádro R-0399, PR #34)

- **Ověřovatel:** agent `verify2-dolni-jadro`, 2026-12-27 (UTC). Posudek jsem bral jako nedůvěryhodný vstup.
- **Předmět:** PR #34, hlava `afaa260b3f3eb2186c1112396678a887c81560f2` (= `origin/research/atlas2-exponential-lean`).
- **Prostředí:** čistá sestavená kopie `$PR34` (jen čtení). Moduly
  `Exponential/{Core,Recurrence,Regression,Paper,Family,Chain,Paths,Windows,Heads,Constants,Weight}.lean` a
  `lean-real/AtlasReal/Lower.lean` jsem porovnal s `git show afaa260:…` (`cmp`, shoda). Lean 4.35.0, `LEAN_NUM_THREADS=1`.
  Vlastní skripty a výstupy leží v `$AUDIT/posudky/overeni/skripty/dolni-jadro/`.

## Co jsem udělal (vlastní kontroly V1–V5)

| # | Kontrola | Výsledek |
|---|---|---|
| V1 | Vlastní meta-skript `Reach2.lean` (`lake env lean --run`, `importModules` s `trustLevel := 0`). Prochází typy, hodnoty, `ctors`/`all` induktivních typů, `induct` konstruktorů a `all` rekurzorů. Kořeny jsou `R0399`, `continuous_lower`, `attained_max`, `real_R` a `integer_budget`. | exit 0, ~47 s. Uzávěr `R0399` má 17 219 konstant. V něm je **0/21** konstant modulu `Recurrence` a **0/18** modulu `Regression`. Nejsou v něm `DChain`, `N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows`, `unshift`, `final_step_*`, `spacing_regression` ani `integer_budget`. Jsou v něm `exponential_family`, `theorem_R`, `R_at`, `theorem_N`, `theorem_N_at`, `theorem_Z`, `no_carry`, `compare_windows`, `addend`, `Route`, `Flow`, `loss`, `Separated`, `gamma`, `paperPad`, `starWidth`, `lemma_P`, `lemma_F` a `choose_levels`. Z axiomů jsou přítomné jen `propext`, `Classical.choice` a `Quot.sound`. Uzávěr `integer_budget` má 3 704 konstant, stejně jako K2 posudku. |
| V2 | `V.lean`: `#check` a `#print` elaborovaných výroků. Prahy přes `decide +kernel`. Vlastní věta `v_separated_instance`. | exit 0. Axiomy `v_separated_instance` jsou `[propext, Classical.choice, Quot.sound]`, u `v_gamma_cx` `[propext, Quot.sound]`. |
| V3 | `Tamper2.lean`: `gamma 3 4 1 6 = 5106`, `gamma 4 16 1 8 = 41129`, `gamma 2 3 3 5 = 1495` a zkrácená (N) `s 13+2+1 ≤ s((3^4488+1)(3^1496+2)+1)`. | exit 1, všechny čtyři výroky odmítnuty (3× `decide failed to reduce`, 1× `omega could not prove`). |
| V4 | `check.py`: vlastní implementace vzorců ze ZAROVNANI.md (PR #32 `55a6586`, ř. 21–25). Nepřebírá `recompute.py` z posudku. Obsahuje i protipříklad z PR #33. | exit 0, výstup v oddíle Reprodukce. |
| V5 | `R.lean` v `lean-real`: `#check R0399`, `real_witnesses`, `exponential_family` a `#print axioms R0399`. | `R0399 : ∀ D : ℝ, 9 ≤ D → 3^(⌊D/3⌋₊-1) ≤ Kmax D` s axiomy `[propext, Classical.choice, Quot.sound]`. |

Navíc jsem spustil přílohy posudku `FinalTerm.lean` (exit 0, tytéž tři řádky axiomů i varování `exponent 4488`) a
`Tamper.lean` (exit 1). Jejich SHA-256 i SHA-256 ostatních souborů v `review-lower-core/` sedí s posudkem.

## Verdikty k oddílům a nálezům posudku

**Oddíl 9 + N1 (rozhraní v řeči článku nejsou v uzávěru hlavní věty): potvrzeno se změnou závažnosti (minor → nit).**
- Fakt potvrzuje V1, a to přímo pro kořen `R0399` v `lean-real`, nejen pro `integer_budget` (viz Přehlédnuté body, P1).
- Hlavní cesta je skutečně `Route`/`CC` → `Route.flow` → `theorem_N` → `theorem_N_at` → `theorem_Z`, viz `below_wrap`
  (Paths.lean:26–43) a `R_at` (Family.lean:118–120).
- Výtka vůči dokumentaci je slabší, než posudek uvádí. REPORT.md ř. 174 už výslovně píše, že `below_wrap` používá `theorem_N`.
  `N_recurrence` je z `theorem_N` odvozena (Recurrence.lean:58–76), takže hlavní věta stojí na silnějším tvaru.
- Matematické riziko nevidím. Doplnění věty do REPORT je kosmetické.

**Oddíl 2 (opravený koncový člen): potvrzeno.**
- Elaborovaný typ `DChain.last` zní `0<i → 0<U → 3^i*T+d = A l*U+1 → DChain l d U (s T) (loss l)` pro libovolné `l`, tedy i `[]`.
- `loss [] = 0` je `rfl` (V2). Cena `s T` posledního kroku se tedy započte vždy.
- Na hlavní cestě nese koncový člen `Route.last l x : Route l x (s x) (loss l)` (Paths.lean:11).
  `Route.flow` (ř. 16–22) ho převede na `Flow.put` se stejnou cenou.
- Shoda s README PR #32 (ř. 19–30, oba součty do $p+1$, $\mathrm{def}(\varnothing)=0$) a s CORRECTIONS PR #33 (ř. 8–10).
- Lean je obecnější i v tom, že `DChain.last` na celém `l` připouští $p=0$, kdežto README má $p\ge1$. Posudek to zmiňuje.

**Oddíl 2 / N4 (zkrácená varianta selže i za `Separated`): potvrzeno vlastním důkazem.**
- `v_separated_instance` (V2) dokazuje existenci `l` s úrovněmi `[4488,1496]`, konstantami `[1,2]` a splněním **všech**
  předpokladů `N_recurrence` ($U=13$, $n=h=3$, `coeff l = 2 < 27`, `Separated (gamma 2 3 3 5)`), dále `DChain l 0 13 7 1`
  a `s 13+2+1 ≤ 7`.
- Pro tutéž instanci platí `s((A l+1)/3) = 5 < 6 = s 13+2+loss l`.
- Hranice $(1496,4488)$ je těsná: $\ell_1=\Gamma_0$, $\ell_2=2\ell_1+\Gamma_0$.

**Oddíl 3 (regrese protipříkladu PR #33): potvrzeno.**
- COUNTEREXAMPLES.md (PR #33, ř. 11): $r=2$, $n=3$, $q=(1,1)$, $U=13$, $c_1=2$, $c_2=1$, $D=(-1,1,13)$, $i_0=i_1=1$.
- Lean: `constants 3 1 [1] = [1,2]` (`decide`, V2). Seznam je v klesajícím pořadí úrovní, takže $c_2=1$ je na úrovni $j$ a
  $c_1=2$ na úrovni $i$. `loss [b,a] = s 1 = 1` $=\sigma_2=d(R_1)$.
- V4 pro 4 664 dvojic úrovní (včetně $i=1$, $j=i+1$, $(1496,4488)$ a $(5000,20000)$) ověřil:
  $X_1=A+1$, $X_2=12$, $3\mid X_1,X_2$, $X_1+AX_2=13A+1$, $s(T_1)=s(X_1)=5$, $s(T_2)=s(4)=2$, cíl $3+2+1=6$,
  zkrácený součet $5<6$ a úplný součet $7\ge6$. 0 selhání.
- Tím je potvrzeno i tvrzení posudku, že omezení $i\ge2$, $j\ge i+2$ v `final_step_regression` je jen technické.

**Oddíl 4 (žádný předpoklad o přenosech a výpůjčkách): potvrzeno.**
- Elaborované typy (V2) `theorem_Z`, `theorem_N_at`, `theorem_N`, `Z_cut`, `Z_recurrence` a `N_recurrence` mají jen
  `Layout`/`Separated`, `Part`, `p ≠ []`, `0 < D`, `Flow`/`DChain`, rovnici bilance, `3 ∣ x` a rozpočty na součty číslic
  (`cheap`, `c₁+c ≤ C₀`). Žádnou podmínku na jednotlivé číslice ani zákaz přenosu neobsahují.
- `no_carry` přenos **vylučuje** z `s x + s y < 2*v`. `borrow` má čistě aritmetické předpoklady (`x+y = 3^k*a+b`, `b < x`).
  `compare_windows` má závěr `∃ t, y = x+t ∧ Clean w q t`.
- `cheap` v `theorem_Z` je rozpočet ceny. V `theorem_N_at` se odvozuje sporem (Chain.lean:250–259).
- Rozhodující je V5: uzavřený typ `R0399` má jediný předpoklad `9 ≤ D` a standardní axiomy. Případný vnitřní předpoklad
  o cifrách by tedy musel být uvnitř dokázán.

**Oddíl 5 (M, B, v, w_*, Γ₀, `Separated`): potvrzeno.**
- `paperPad`, `starWidth`, `gamma` a `Separated` (Paper.lean:12–25) odpovídají ZAROVNANI ř. 13 a 21–25. Převody:
  `(C₀+B+1)/2` = $\lceil(C+B)/2\rceil$ v ℕ, `len3 (M-1)` = $\lceil\log_3 M\rceil$ a `len3 r` = $\lceil\log_3(r+1)\rceil$.
  Plyne to z `len3` = počet trojkových cifer (Width.lean:13).
- V4 z textových vzorců dává $\Gamma_0=1001$ ($n=1$, $q=(1,2)$, $h=2$, $C_0=4$), $5107$ ($q=(1,2,2)$, $h=4$, $C_0=6$),
  $41128$ ($q=(2,2,2,2)$, $h=16$, $C_0=8$) a $1496$ ($n=3$, $q=(1,1)$, $h=3$, $C_0=5$).
  Mezivýsledky $\delta_1=164,725,5126,245$ a $w_*=500,2918,25712,750$.
- Totéž dává jádro pro Leanové `gamma` (V2). Pozměněné hodnoty odmítá (V3).
- `C₀ = s U+1+loss l` v `N_recurrence`/`theorem_N` a `n+1+qs.sum` v `theorem_R` (Family.lean:152) odpovídá $C_0=n+1+\sum_{k\ge2}\sigma_k$.
- Mřížku 96 000 bodů (K5 d) jsem neopakoval.

**Oddíl 1 (libovolný počet semínek, `Part`, `loss`): potvrzeno** čtením Core.lean:7–12, 32–47 a 90–93.
`Separated` vynucuje ostrý pokles úrovní ($b.k\ge2\,\mathrm{lev}\,l+g>\mathrm{lev}\,l$ pro $g>0$).

**Oddíl 6 (Lemma P, F): potvrzeno na úrovni výroků.** Četl jsem `Head` (Heads.lean:10–14), `Ready`, typ `lemma_P`
(ř. 110–112), `Route`, `CC` a `lemma_F` (Paths.lean:10–24, 104–110). Důkazy jsem nepřepočítával. Spoléhám na jádro.

**Oddíl 7 (Věta R): potvrzeno.**
- Četl jsem `R_at`, `columns`, `wrap`, `residue`, `theorem_R`, `exponential_family` (Family.lean) a typ `trajectory`
  (Affine.lean:151–152, ∀ j uvnitř `Ev`).
- $h=3\cdot1\cdot3^{r-1}=3^r$, $E=3r+3$.
- Upřesnění: `R0399` nejde přes `integer_budget`, ale přes `real_witnesses` → `exponential_family` (Lower.lean:58–83, V1).

**Oddíl 8 (silnější vnitřní předpoklady): potvrzeno** v bodech, které jsem četl. Jde o `Separated` z `Spread.separated`
(Family.lean:86–92, 171–172), `C(A l) ≤ priceSum l` z `choose_levels`, `3 ∣ x` jen u prvního členu, `U < 3^n` bez identity
$Uc_{[r]}+1=3^h$ v `theorem_N` a `wrap` až v `R_at`. Úplnou tabulku jsem neprocházel řádek po řádku.

**N2 (minor, formální důkaz Z/N\* nesleduje kroky 3, 5, 6 ani Větu C′): potvrzeno.**
- V modulech `Exponential` neexistuje deklarace typu Lemma B/C, atomů, shluků ani Věty C′. `grep` našel jen nesouvisející
  `Pack.times_atom` v `Packing.lean`.
- REPORT ř. 141 to přiznává.

**N3 (info): potvrzeno.** Plyne z typu `theorem_N` (V2).
**N5 (nit): potvrzeno.** Viz Paper.lean:103. Zároveň `gamma ≥ 3v+4 > v`.
**N6 (nit): potvrzeno.** Viz Recurrence.lean:40–54. Prefix `DChain p 0 D` smí končit `last []`. Je to potřeba pro řez $t=p+1$
(druhá disjunkce `post`).
**N7 (nit): potvrzeno.** CORRECTIONS PR #33, oddíl „Nízká závažnost“, 4. odrážka. README PR #32 `55a6586` používá
$K_{\max}^{st}$ (4 výskyty).
**N8 (info): potvrzeno.** `git diff ec0eee3 55a6586` mění v ZAROVNANI.md jen meze součtů ($p+1$) a přidává odrážku o
povinném posledním kroku. Řádky konstant 21–25 jsou beze změny.

## Přehlédnuté body

- **P1 (minor, metodika posudku).** K2 posudku počítá uzávěr z `integer_budget` a nazývá ho „celočíselnou formou R-0399“.
  `integer_budget` však v uzávěru `R0399` vůbec neleží: `R0399` → `real_witnesses` → `exponential_family` (V1, V5).
  Závěr N1 přesto platí, protože uzávěr `R0399` (17 219 konstant) neobsahuje nic z `Recurrence` ani `Regression`.
  Pro článek by bylo přesnější uvádět uzávěr skutečné hlavní věty.
- **P2 (info, k N1).** Posudek přehlíží, že REPORT ř. 174 hlavní cestu přes `theorem_N` už popisuje (viz výše).
- Jiné věcné opomenutí v rozsahu jádra dolní meze jsem nenašel.

## Co jsem nekontroloval

- Důkazy `lemma_P`, `path_or_route`, `compare_windows`, `gain*` ani starších modulů (`Affine`, `Factors`, `Separation`,
  `Quadratic`, `Digits`) jsem nečetl řádek po řádku. Jejich správnost beru z kontroly jádrem.
- K1 posudku (202 deklarací, binder `F_1`) a mřížku K5 (d) jsem neopakoval.
- Ruční důkaz v ZAROVNANI (kroky 3–6, Věta C′) jsem matematicky neověřoval.
- Úplný build a `check.sh` jsem nespouštěl, převzal jsem je od koordinátora.

## Reprodukce

```
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=1; V=$AUDIT/posudky/overeni/skripty/dolni-jadro
cd $PR34/lean-real
lake env lean --run $V/Reach2.lean > $V/reach2.out   # exit 0, ~47 s
lake env lean $V/R.lean > $V/R.out                    # exit 0
cd ../lean
lake env lean $V/V.lean > $V/V.out 2>&1               # exit 0 (1 varování exponent 4488)
lake env lean $V/Tamper2.lean > $V/Tamper2.out 2>&1   # exit 1, 4 chyby (očekáváno)
python3 -I $V/check.py > $V/check.out                 # exit 0
```

Výstup `check.py`:
```
n=1 q=(1, 2): r=2 h=2 sigma=[2, 2] C0=4 delta1=164 w*=500 Gamma0=1001 expect=1001
n=1 q=(1, 2, 2): r=3 h=4 sigma=[2, 2, 2] C0=6 delta1=725 w*=2918 Gamma0=5107 expect=5107
n=1 q=(2, 2, 2, 2): r=4 h=16 sigma=[4, 2, 2, 2] C0=8 delta1=5126 w*=25712 Gamma0=41128 expect=41128
n=3 q=(1, 1): r=2 h=3 sigma=[2, 1] C0=5 delta1=245 w*=750 Gamma0=1496 expect=None
counterexample: 4664 level pairs (incl. i=1, j=i+1 and (1496,4488)), 0 failures
Gamma0(r=2,h=3,n=3,C0=5) = 1496 ; (1496,4488) separated: True
```

SHA-256:
```
0282389b81362c41e1f7f3d483ac1172bf10f93724c1dfad5b342ade6a156c19  Reach2.lean
f70d9113e238a83a960f828ad6600a3e9d1dc1f034c635a9bb1041caf16a12a0  reach2.out
a77532363f728f5b35a4d42d466ad32895a5f82a92b57facc2542fdf0bfb9228  check.py
0dfcdff7d59bc0e7ae08465a38fb7599cfdf8aea9a9e34dd8b8d1709d1459d96  check.out
6b1c370b95a6c111a396af0ec204574972654bf9aaa1e0cf56193930abe9aac0  V.lean
af57a07913d734cf65be71ed69a798ab4a792c4e3cd5413427742ade746cbc08  V.out
c2832f9f4377acb0efd670d449b582229abcbfab06a43118deb95c8d9ee5aa08  Tamper2.lean
6e80fb5e67a4a844ef241b17465e367b283b949c2ee8eecf8b4e47d36f227154  Tamper2.out
8c0311e9eaaf3383a0b32351ad8d0adb22e7811ec81e85b98371d952a2493c2c  R.lean
e9009068aa062e130bc849684020fcfdf60f636e7e274d639a7c2d5a0f5e6875  R.out
```

Status: kontroly V2, V3 a V5 jsou kontroly jádrem mimo `lean/`, nenesou tedy `FORMALLY VERIFIED`. V4 je `COMPUTATIONALLY VERIFIED`
(konečná tvrzení, jedna vlastní implementace, nezávislá na `recompute.py` posudku).
