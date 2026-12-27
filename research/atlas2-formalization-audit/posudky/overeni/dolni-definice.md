# Ověření posudku `posudky/dolni-definice.md` (vrstva výroků dolní meze)

**Ověřovatel:** agent `verify2-dolni-definice`. **Datum:** 2026-12-27 (UTC). **Posuzovaná revize:** PR #34, `afaa260b3f3eb2186c1112396678a887c81560f2`.
Posudek beru jako nedůvěryhodný. Každý verdikt níže stojí na příkazu, který jsem sám spustil, nebo na řádku zdroje, který jsem
sám přečetl (`git show <rev>:<cesta>`). Kde jsem nic nedělal, píšu „nekontrolováno“.

## Prostředí a vlastní běhy

- Sestavená kopie PR #34 (koordinátorova, jen pro čtení). Shodu SHA-256 s `afaa260` jsem ověřil u 10 souborů: `Lower.lean`, `AtlasReal.lean`,
  `Targets.lean`, `Basic.lean`, `Atlas/{Spec,Stable,Separation}.lean`, `Atlas2/Onset.lean`, `Exponential/{Family,Constants}.lean`.
- Starší soubory s definicemi PR #34 nemění: `git diff --stat ec0eee3 afaa260 -- lean/IntegerComplexity/{Basic.lean,Atlas/Spec.lean,Atlas/Stable.lean,Atlas/Separation.lean,Atlas2/Onset.lean}` je prázdné.
- Lean 4.35.0 přes elan, `LEAN_NUM_THREADS=1`. Každý skript jsem spouštěl z adresáře `lean-real` kopie příkazem
  `LEAN_NUM_THREADS=1 lake env lean <skript>`. Skripty a jejich výstupy jsou zkopírovány do [`skripty/dolni-definice/`](skripty/dolni-definice/). `StatementLayer.lean` je příloha A posudku a zkopírován není, jen jeho výstup.

| Skript | Obsah | Výsledek | SHA-256 skriptu |
|---|---|---|---|
| `Defs.lean` (vlastní) | `#print` s `pp.fullNames`, charakterizace, nuly, kvantifikátory, podlaha, F1, F2 | rc 0, 0 chyb, 0 varování, 6 s | `3b0ad7ba…ac179f6` |
| `Mut.lean` (vlastní) | 2 pozitivní kontroly, 5 vlastních mutací | rc 1, přesně 5 chyb na ř. 25, 31, 33, 39, 45 | `31d26ac7…193bc98` |
| `NegativeChecks.lean` (z přílohy B posudku, doslovně) | 6 mutací N1–N6 | rc 1, přesně 6 chyb na stejných pozicích jako v posudku | `893d37d9…78eae61b` (= hash v posudku) |
| `StatementLayer.lean` (z přílohy A posudku, doslovně) | odvozené věty posudku | rc 0, 0 chyb, 1 varování (`Set.mem_setOf_eq`), 16 s | `51014151…07d1cacf9` (= hash v posudku) |

Plné hashe: `Defs.lean` `3b0ad7ba63be3d268f12c1162c8ca0d99418b3df0110c2ad4c3fd2ebfac179f6`, `Mut.lean`
`31d26ac784f78a953e7acc142569417f4fdfdf7d9be2ef31f0402bc69193bc98`. Hashe výstupů se od posudku liší, protože hlášky obsahují cestu k souboru.

## Verdikty k bodům posudku

### (1) Definice a technické hodnoty: **potvrzeno** (info)
- Přečetl jsem `Basic.lean:18–36` (`Expr` s konstruktory `one/add/mul`, `eval`, `ones`), `Spec.lean:17–21, 39–43` (`C`), `Stable.lean:41–65` (`L`, `star`, `K`, `attains`, `first`, `star_le`) a `Lower.lean:7–13`.
- `#print` s `pp.fullNames` (Defs.lean) ukazuje `stableDefect n = ↑(IntegerComplexity.Atlas.star n) - 3 * Real.logb 3 ↑n`.
  `star` je tedy `Atlas.star`, ne `Star.star` z Mathlibu. Ověřil jsem to i přes `simp [stableDefect, Real.logb]`, cíl je
  `↑(Atlas.star n) - 3 * (log n / log 3)`. `indices D = {z | ∃ n, 0 < n ∧ stableDefect n ≤ D ∧ z = ↑(K n)}`, `Kmax D = sSup (indices D)`.
- Sám jsem dokázal: `C n` je minimum počtu jedniček (existuje výraz s `C n` jedničkami a každý výraz pro `n` má aspoň `C n` jedniček,
  přes `exactC`). Dále: odečítání v `L` se pro `n>0` neořezává, `(L n j : ℤ) = C(3^j n) − 3j` (přes `scale_lb`). `star n ≤ L n j` pro všechna `j`
  a minimum se nabývá. `K n` je nejmenší `j` s `L n j = star n`. Tvar s obrazem: `Kmax D = sSup ((K ·) '' {m | 0<m ∧ δ_st(m) ≤ D})`.
- Technické hodnoty: sám jsem dokázal `C 0 = 0`, `L 0 j = 0`, `star 0 = 0`, `K 0 = 0`. Nula je z `indices` vyloučena podmínkou `0 < n`.
  Tvrzení $K(1)=1$, $\delta_{st}(1)=0$ a $D<0 \Rightarrow$ `Kmax D = 0` jsem neodvozoval sám. Prošla ale v mém běhu `StatementLayer.lean`.

### (2) Parametr $K_{\max}$ a $m=1$: **potvrzeno** (info)
Parametr je mez stabilního defektu (`Lower.lean:11`). Dosažení v $n>1$ dává `attained_max` (`Lower.lean:97–98`, přečteno). Mutace N3
a N4 jsou odmítnuty i v mém běhu.

### (3) Kvantifikátory a splnitelnost: **potvrzeno** (info)
- `#check` (Defs.lean): `theorem_R : … → ∃ l b, … ∧ Ev fun k => …`, `real_R : … → ∃ a b k₀, 1 < a ∧ 0 < b ∧ ∀ k ≥ k₀, …`,
  `exponential_family : ∀ r X, 2 ≤ r → ∃ N, X ≤ N ∧ 1 < N ∧ 3^r ≤ K N ∧ …`. Svědci `a, b, k₀` jsou tedy vybráni před `∀ k`.
- `Ev P = ∃ k₀, ∀ k, k₀ ≤ k → P k` platí přes `rfl` (`Separation.lean:107`). `real_R` jsem přijal i proti znění s rozepsaným
  `∀ k : ℕ, k₀ ≤ k → …`.
- Vlastní instance: `real_R` pro $(n,q,qs)=(2,3,[1,1,5])$, `theorem_R` pro $(4,2,[3])$, `exponential_family 2 1000`. Výrok není
  prázdný: z `real_R` pro $(2,3,[1])$ jsem odvodil, že čísla $3^ka+b$ rostou ostře a mají $K\ge6$ pro všechna $k\ge k_0$.
- Mutace M4 (`∀ k, ∃ a b` místo `∃ a b k₀, ∀ k ≥ k₀`) je odmítnuta (Mut.lean:39).

### (4) Libovolný počet semínek: **potvrzeno** (info), jedna oprava viz I5
`constants_eq`, `theorem_R_paper`, `rep_eq`, `more_eq` z přílohy A v mém běhu prošly (axiomy `propext, Classical.choice, Quot.sound`,
u `rep_eq` bez `Classical.choice`). Přečetl jsem `Core.lean:7–14, 33–35` (`Seed`, `Seed.a = 3^k + c`, `A` = součin) a
`Constants.lean:72–78` (`constants = more (m*n) qs ++ [qTail n m]`, klesající pořadí). Ověřil jsem čísla vzorku:
$1+3^9+3^{18}=387440173$, $1+3^3+3^6=757$. Nezávislé odvození jsem nedělal, jen jsem znovu spustil skript posudku.

### (5) Přechod na reálné $D$: **potvrzeno** (info)
- `pp.explicit` (Defs.lean): exponent je `HSub.hSub Nat Nat Nat (instSubNat)` aplikované na `Nat.floor (D / 3)` s reálným dělením
  a mocnina je `Monoid.npow`. `⌊D / 3⌋₊ = Nat.floor (D / 3)` platí přes `rfl`.
- Vlastní důkazy pro $D\ge9$: `((⌊D/3⌋₊ − 1 : ℕ) : ℝ) = (⌊D/3⌋ : ℝ) − 1` a `(3:ℝ)^(⌊D/3⌋₊ − 1) = (3:ℝ)^(⌊D/3⌋ − 1 : ℤ)` (`zpow`).
  Vzorky: $D=9\mapsto2$, $D=11{,}99\mapsto2$, $D=12\mapsto3$. Bod (c) zadání tedy platí: pro $D\ge9$ je výraz přesně $3^{\lfloor D/3\rfloor-1}$.
- Neprázdnost: sám jsem z `R0399` odvodil `(indices D).Nonempty ∧ BddAbove (indices D)` pro $D\ge9$, jinou cestou než posudek
  (`Kmax D > 0`, potom `Real.sSup_empty` a `Real.sSup_of_not_bddAbove`). R-0399 tedy neplatí naprázdno.
- Číslo $2^{0{,}528\cdot11{,}9-2{,}65}=2^{3{,}6332}\approx12{,}41>9$ jsem přepočítal v Pythonu.

### (6) Dosažení maxima a omezenost: **potvrzeno** (info)
Přečetl jsem `Lower.lean:70–75` (`indices_bounded` přes `pow_conv` a `uniform_star`) a `97–128`. Explicitní maximalizátor z přílohy A
prošel v mém běhu. `Onset.lean` PR #34 nemění (prázdný diff, viz výše).

### (7) a nález F1: **potvrzeno, minor**
- `Targets.lean:23–25` (přečteno) pinuje jen `Kmax D ≤ 2^D·(4096(D+2)^2)` pro $D\ge0$. Sám jsem dokázal, že pro neomezenou množinu
  `S` platí `sSup S ≤ 2^D·4096(D+2)^2` naprázdno (`Real.sSup_of_not_bddAbove`).
- Doplnění: bodová mez v PR #34 **existuje**. Je to `upper_pointwise` (`AtlasReal.lean:61–62`) v logaritmickém tvaru a je v seznamu
  axiomových cílů (`Targets.lean:44`). Její znění ale v `Targets.lean` nikdo znovu nevypisuje. Sám jsem z `upper_pointwise` odvodil
  tvar `K n ≤ 4096(δ_st(n)+2)^2·2^{δ_st(n)}`, tedy obsah tvrzení PR #34 je formálně doložen. Nález se týká jen pinování a prezentace.
  Nezávislý přepis auditu ho už pinuje bodově: `lean-audit/scripts/Pinned.lean:49–52` (`upper_all`, `upper_point`).

### (8) a nález F2: **potvrzeno, minor**
- `AtlasReal.lean:64` (přečteno): `le_csSup (indices_bounded _) hi`. `Lower.lean:75`: `indices_bounded` volá `uniform_star`.
- Vlastní uzávěr (Defs.lean, vlastní `#dep`, jiný kód než v posudku): `upper_pointwise → indices_bounded: true`, `→ uniform_star: true`,
  `→ theorem_R: false`, `→ R0399: false`. `upper_ceil → indices_bounded/uniform_star/theorem_R: false`. `R0399 → upper_integer/upper_ceil: false`.
- UPPER.md (afaa260) ř. 17 zmiňuje starší hrubou mez jen u důkazu omezenosti v dolní mezi. Ř. 95 popisuje `upper_pointwise` jako dosazení
  $D=\delta_{st}(m)$ bez zmínky o `indices_bounded`. V REPORT.md, VERIFICATION.md ani audit.txt jsem takovou zmínku nenašel
  (`grep upper_pointwise|indices_bounded|uniform_star`). Nezávislost na `theorem_R` to neporušuje.

### Nález F3: **potvrzeno, minor**
`git show afaa260:RESULTS.md`, ř. **137** (R-0385): „…since K_max(D) ≥ 2^(0.528D − 2.65)“. Ř. **151** (R-0399):
„K_max(D) ≥ 3^(⌊D/3⌋−1) ≥ 2^(0.528D − 2.65) for D ≥ 9“ a ve sloupci stavu „r ≥ 3 not formalized“. `git diff --stat ec0eee3 afaa260 -- RESULTS.md`
je prázdné, PR #34 tedy RESULTS.md nemění. `git show 55a6586:RESULTS.md` ř. 154 má „≥ 2^((D/3−2) log₂ 3) for real D ≥ 9“, což odpovídá
`continuous_lower` (`Lower.lean:86–87`). Ke stupni závažnosti: chybná nerovnost v kanonickém RESULTS.md by sama o sobě mohla být
„major“. Je ale zděděná z `ec0eee3` a PR #32 ji opravuje, proto u PR #34 souhlasím s „minor“.

### Ekvivalence `stabilizes_iff`, `defect_iff`: **potvrzeno** (info)
Přečetl jsem `Lower.lean:15–38`. Charakterizace `IsLeast` přes `stabilizes_iff` prošla v mém běhu `StatementLayer.lean`. Tvar
`defect_iff` s přirozeným $E$ odpovídá použití na ř. 62 (`3r+3`) a 73 (`⌈D⌉₊`).

### Souhrnné položky I1–I9
- **I1, I2, I4:** potvrzeno, viz body (1), (3) a (5).
- **I3:** potvrzeno jen opakovaným během skriptu posudku. Vlastní nezávislé odvození konstant jsem nedělal.
- **I5: potvrzeno se změnou (drobná nepřesnost posudku).** Posudek v bodě (4) píše, že „prahy (L1), (L2) jsou i v rukopisu
  neexplicitní (HLAVY ř. 167)“. `git show 55a6586:…/HLAVY.md` ale na ř. 37 uvádí, že (L1) je „za **explicitním** prahem
  `seed_explicit`“, a ř. 167 jmenuje jen „Prahy (L2) a $k$“. Na hodnocení Leanu to vliv nemá.
- **I6:** potvrzeno. `Targets.lean:10` používá `IntegerComplexity.Atlas.star` a `K` z PR #34.
- **I7:** potvrzeno. CORRECTIONS.md (63331d2) ř. 39 doporučuje $K_{\max}^{st}(D)$, REPORT.md (afaa260) ř. 43 na rozdíl upozorňuje.
- **I8:** potvrzeno. `git diff ec0eee3 afaa260` v `Atlas2/Bridge.lean` (`simp [len3]` → `simp`) a v `Atlas2/SuperCount.lean`
  (odstraněné pomocné `have`) mění jen skripty důkazů, ne znění vět.
- **I9 („6 z 6 odmítnuto“): potvrzeno, s upřesněním výkladu.** Spustil jsem všech 6 doslovně. Chyby jsou na ř. 9, 11, 16, 20, 22, 26,
  hlášky odpovídají účelu: N1, N3, N4, N6 „Type mismatch“ s mutovaným cílem, N2 `8 ≤ D` versus `9 ≤ D`, N5 `decide` dokázal nepravdivost.
  Ověřil jsem i vlastní mutace (Mut.lean): bez `0 < n` (M1), ostrá nerovnost `<` (M2), strop místo podlahy (M3), prohozené kvantifikátory (M4)
  a $\log_2$ místo $\log_3$ (M5). Všech pět je odmítnuto. Pozitivní kontroly P1 (znění z `Targets.lean`) a P2 (`1 ≤ n` místo `0 < n`,
  definičně totéž) jsou přijaty. **Upřesnění:** N1–N4 a N6 dokazují jen to, že pinovaný term nemá mutovaný typ, tedy citlivost pinu.
  Nepravdivost mutovaného výroku dokazují jen u N5. Označení „úmyslně chybná přeformulování“ je proto příliš silné: například N2
  (hypotéza $D\ge8$) může být pravdivý výrok, jen není tím, co PR #34 dokazuje. Jde o formulaci, ne o vadu.

## Přehlédnuté body

Ve vrstvě výroků dolní meze jsem žádné podstatné opomenutí nenašel. Ověřoval jsem zejména to, k čemu se jméno `star` uvnitř
`stableDefect` skutečně vyhodnotí, protože Mathlib exportuje `Star.star`. Posudek to výslovně neřeší, `#print` s `pp.fullNames` ale
ukazuje `IntegerComplexity.Atlas.star`. Riziko tedy nenastává. Dvě nepřesnosti posudku (I5, I9) jsou uvedeny výše.

## Co jsem nekontroloval

- Správnost důkazů (`theorem_R`, `lemma_P/F`, `theorem_Z/N`, `upper_integer`). Plné sestavení, `check.sh` ani `leanchecker` jsem nespouštěl.
  Moje skripty prošly jen běžnou elaborací a jádrem při `lake env lean`.
- `gamma` versus $\Gamma_0$ z rukopisu a nezávislý přepis `lean-audit` (kromě řádků 46–52 souboru `Pinned.lean`).
- $K(1)=1$, $\delta_{st}(1)=0$, $D<0\Rightarrow$ `Kmax D = 0`, `constants_eq`, `theorem_R_paper` a explicitní maximalizátor jsem neodvozoval
  vlastním kódem. Jen jsem znovu spustil skript posudku.
- Pravdivostní hodnotu mutovaných výroků N1–N4 a N6.
- Odkazy posudku na PR #32/#33 kromě ověřených řádků HLAVY 37, 119–121, 167; RESULTS (55a6586) 154; CORRECTIONS 32, 39; COUNTEREXAMPLES 14;
  REPORT (afaa260) 43, 51, 52.
