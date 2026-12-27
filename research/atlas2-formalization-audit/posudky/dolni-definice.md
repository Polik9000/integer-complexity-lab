# Posudek: vrstva výroků dolní meze v PR #34

**Agent:** `review-lower-spec` (část týmové oponentury PR #34). **Datum:** 2026-12-26 (UTC).

**Otázka.** Říkají formální výroky PR #34 o dolní mezi (R-0399, Věta R, Důsledek E) přesně to, co matematické zadání? Správnost
samotných důkazů tu nehodnotím, tu kontroluje jádro Leanu (viz společný protokol týmu). Hodnotím definice, kvantifikátory,
předpoklady, technické hodnoty (nula, oříznuté odčítání, `sSup`) a převod na reálné $D$.

**Celkový verdikt.** Výroky dolní meze odpovídají zadání. Nenašel jsem žádnou závadu, která by měnila význam hlavních vět
`R0399`, `theorem_R`, `real_R`, `exponential_family`, `continuous_lower` ani `attained_max`. Mám tři drobné nálezy k prezentaci
a dokumentaci (F1–F3). Ostatní položky jsou potvrzení (`info`).

## 1. Vstupy a prostředí

| Položka | Hodnota |
|---|---|
| PR #34 (posuzovaný) | větev `research/atlas2-exponential-lean`, head `afaa260b3f3eb2186c1112396678a887c81560f2`, základ `ec0eee3` |
| PR #32 | `research/loop`, head `55a658676d225ed96fc865cfdc28e9222249f496` |
| PR #33 | `research/atlas2-independent-audit`, head `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` |
| Sestavená kopie PR #34 | `git archive afaa260` týmového koordinátora (jen pro čtení). Shodu SHA-256 s `afaa260` jsem ověřil u 11 posuzovaných souborů. Adresáře `lean`, `lean-real`, `lean-cert` na větvi auditu se od `afaa260` neliší (`git diff --quiet afaa260 HEAD`). |
| Nástroje | Lean 4.35.0 (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), Lake 5.0.0, Mathlib `v4.35.0` podle `lean-real/lake-manifest.json`, `LEAN_NUM_THREADS=2`, Linux x86-64, 4 jádra, 15 GB RAM (sdílený stroj) |

Přečetl jsem tyto soubory (čísla řádků platí pro `afaa260`):
- `lean/IntegerComplexity/Basic.lean`, `Atlas/Spec.lean`, `Atlas/Stable.lean`;
- `Atlas/Separation.lean:107` (`Ev`), `Atlas2/Onset.lean`, `Atlas2/Cubic.lean:23–25` (`rep`), `Atlas2/Quadratic.lean:79–86` (`qOnes`, `qTail`);
- `Atlas2/Exponential/{Core,Constants,Paper,Family,Packing}.lean`;
- `lean-real/AtlasReal.lean`, `lean-real/AtlasReal/Lower.lean`, `lean-real/scripts/{Targets.lean,Closure.lean,check.sh}`;
- `research/atlas2-exponential-lean/{REPORT.md,UPPER.md,VERIFICATION.md}`;
- na `55a6586` soubory `research/atlas2/T0049-r-seeds/{README.md,HLAVY.md}` a `RESULTS.md`, rozdíl T0049 proti `ec0eee3`;
- na `63331d2` soubory `research/atlas2-independent-audit/{CORRECTIONS.md,COUNTEREXAMPLES.md}`.

## 2. Vlastní kontrolní kód v Leanu

Napsal jsem tři soubory. Žádný z nich není součástí PR #34 a PR #34 je neimportuje. Pouze čtou jeho zkompilované deklarace.
Plné znění všech tří souborů je v přílohách A, B a D. Spouštěly se z adresáře `lean-real` sestavené kopie PR #34 příkazem
`LEAN_NUM_THREADS=2 lake env lean <soubor>`.

| Soubor | Účel | Výsledek | Čas | SHA-256 souboru / výstupu |
|---|---|---|---|---|
| `StatementLayer.lean` (436 ř.) | výpis definic a výroků, charakterizace, technické hodnoty, převod podlahy, Věta R v notaci článku, závislosti | návratový kód 0, 0 chyb, 1 varování (zastaralý název `Set.mem_setOf_eq`) | 25 s | `51014151…cacf9` / `3162881a…e6ebf` (13 502 B) |
| `NegativeChecks.lean` (26 ř.) | šest úmyslně chybných přeformulování, každé musí selhat | návratový kód 1, právě 6 chyb na očekávaných místech | 3 s (moduly již v mezipaměti OS) | `893d37d9…ae61b` / `7009140b…4e59a` |
| `ModuleUse.lean` | které deklarace z `AtlasReal.Lower`, `Atlas2.Onset`, `Atlas.Defect` používá horní mez | návratový kód 0 | 14 s | `de8f4e56…f86a9` / `88d96377…5608` |

Plné hashe: `StatementLayer.lean` `51014151ded8db21ca8c432c63f2d1f862c7823826b71482c03c07a07d1cacf9`, jeho výstup
`3162881a339de49a4ced4549004b637545093c525d5a40e0a8261499953e6ebf`; `NegativeChecks.lean`
`893d37d9fda3bb4a7296a9913a874e8861a68e8e7a1f22a488f29e5c78eae61b`, výstup
`7009140bfb31a8d700f0e8656f6da44e2a07cb6bbe11f50b52bbe79dadb4e59a`; `ModuleUse.lean`
`de8f4e5605b89b7385d33cfa39cbafc11376ce947781a0a56b9fc3c12c4f86a9`, výstup
`88d963776c1a25e5f4a200682d211842cbbacbc42023aaf777b72b83dbda5608`. Úplné výstupy `StatementLayer.lean` a `NegativeChecks.lean`
v repozitáři nejsou (výběr je v přílohách B a C), vzniknou znovu stejným příkazem. Výstup `ModuleUse.lean` je celý v příloze D.

**Rozsah důkazní síly.** Moje odvozené věty (`theorem_R_paper`, `constants_eq`, `floor_exact`, `pointwise_direct` a další) prošly
elaborací a jádrem při běžném `lake env lean`. `#print axioms` u nich dává `propext`, `Classical.choice`, `Quot.sound`, u
`rep_eq` jen `propext`, `Quot.sound`. Zvláštní přehrání `leanchecker` jsem pro tyto skripty nespouštěl. Jako `FORMALLY VERIFIED`
je proto lze vést jen ve smyslu „sestaveno bez `sorry`, axiomy vypsány“, ne jako druhou kontrolu jádrem.

## 3. Verdikty k jednotlivým bodům

### (1) Definice C, $L_j$, $C_*$, K, $\delta_{st}$, $K_{\max}$ a technické hodnoty — **OK**

- **C.** `Expr` má právě konstruktory `one`, `add`, `mul` (`Basic.lean:18–22`). `eval` a `ones` jsou definovány po složkách
  (`27–36`). `C n := if h : 0 < n then (optimum h).choose else 0` (`Spec.lean:21`). `expression_min` (`39–43`) dává optimální
  výraz i dolní mez pro každý výraz. Ve skriptu jsem z toho odvodil
  `IsLeast {k | ∃ e, e.eval = n ∧ e.ones = k} (C n)` pro $n>0$. To je přesně zadání.
- **$L_j$.** `L n j := C (3^j*n) - 3*j` v ℕ (`Stable.lean:41`). Oříznutí nenastává, protože `scale_lb` (`34`) dává
  $3j\le C(3^jn)$ pro $n>0$ a `price` (`43–44`) rovnost $C(3^jn)=L_j(n)+3j$. Ve skriptu jsem ověřil
  `(L n j : ℤ) = C(3^j n) - 3j` pro $n>0$.
- **$C_*$.** `star n` je minimum hodnot $L_n(\cdot)$ (`Stable.lean:54–58`). Odvodil jsem `IsLeast (Set.range (L n)) (star n)`.
- **K.** `K n` je nejmenší $j$ s $L_j(n)=C_*(n)$ (`59`, `attains` `62`, `first` `63`). Odvodil jsem
  `IsLeast {j | L n j = star n} (K n)`. Ze `stabilizes_iff` navíc plyne charakterizace bez $L$ a bez minima:
  K je nejmenší $j$, za nímž každá další trojka stojí přesně 3 jedničky.
- **$\delta_{st}$.** `stableDefect n := (star n : ℝ) - 3 * Real.logb 3 n` (`Lower.lean:7–8`), skutečný logaritmus o základu 3.
- **$K_{\max}$.** `indices D := {z | ∃ n, 0 < n ∧ stableDefect n ≤ D ∧ z = K n}` a `Kmax D := sSup (indices D)` v ℝ
  (`Lower.lean:10–13`). Výpis `#print` ve skriptu tento tvar potvrzuje.
- **Technické hodnoty.** Ověřil jsem $C(0)=0$, $C_*(0)=0$, $K(0)=0$ a $\delta_{st}(0)=0$. Nula je z `indices` vyloučena podmínkou
  `0 < n`. I kdyby vyloučena nebyla, $K(0)=0$ by supremum nezvětšilo. Pro $D<0$ je `indices D = ∅` a `Kmax D = 0`, to leží mimo
  všechny hlavní věty. Supremum neomezené množiny je v ℝ rovno 0 (předvedeno na `Set.range Nat.cast`). U dolní meze to ale
  nevadí: **ze samotného znění `R0399` jsem bez `indices_bounded` odvodil, že `indices D` je pro $D\ge9$ neprázdná a shora
  omezená.** Kdyby nebyla, bylo by `Kmax D = 0 < 3^{⌊D/3⌋-1}`. Výrok R-0399 proto nemůže platit „naprázdno“.

### (2) Parametr $K_{\max}$ a případ $m=1$ — **OK**

Parametr je mez stabilního defektu, ne velikost čísla: `indices` používá `stableDefect n ≤ D`. Negativní kontrola N4 potvrzuje, že
varianta s omezením velikosti `n ≤ D` je jiný výrok a typ se neshoduje. Případ $m=1$ je přípustný. Ověřil jsem $K(1)=1$ a
$\delta_{st}(1)=0$, protože $C(1)=1$ a $C(3)=3$. `attained_max` (`Lower.lean:97–128`) dává pro $D\ge9$ maximalizátor $n>1$, takže
vynechání $m=1$ hodnotu nemění. Na odlišnost od obyčejného defektu upozorňuje už REPORT (ř. 43). Negativní kontrola N3 ukazuje, že
záměna za obyčejný defekt $C(n)-3\log_3n$ je typově odmítnuta.

### (3) Kvantifikátory a neprázdnost předpokladů — **OK**

- `Ev P := ∃ k₀, ∀ k, k₀ ≤ k → P k` (`Separation.lean:107`). Ve skriptu `Iff.rfl`. Jde tedy skutečně o „pro všechna dost velká k“.
- `theorem_R` (`Family.lean:149–155`): $\exists\, l\, b$ (semínka a posun), pak `Ev (fun k => …)`. Semínka, $b$ i práh $k_0$ jsou
  pevné před kvantifikátorem přes $k$, stejně jako v HLAVY.md (55a6586, ř. 119–121: nejdřív $A$ a $b$, potom „pro všechna dost
  velká $k$“). `real_R` (`Lower.lean:42–46`) má pořadí `∃ a b k₀, 1 < a ∧ 0 < b ∧ ∀ k ≥ k₀, …`.
- Předpoklady `0 < n`, `0 < m`, `qs ≠ []`, `∀ i ∈ qs, 0 < i` jsou splnitelné. Ve skriptu je `theorem_R` instanciováno pro
  $(n,q_1,\text{qs})=(1,1,[1])$ a pro libovolné $r\ge2$ se seznamem $r-1$ jedniček. `real_R` je instanciováno pro
  $(2,2,[4,6,2])$, tedy s opakovanou a soudělnou hodnotou. Závěry nejsou prázdné: obsahují `Ev` s netriviální podmínkou na K a $C_*$.
- `exponential_family` (`186–187`) má pořadí `∀ r X, 2 ≤ r → ∃ N, X ≤ N ∧ 1 < N ∧ …`, svědek tedy leží nad libovolnou mezí.
- `R_at` (`97–103`) je univerzální tvar pro každou hlavu s hypotézami `Ready`, `C (A l) ≤ priceSum l`, `Separated` a
  $U\prod c+1=3^h$. Jejich současnou splnitelnost dává `choose_levels` (`11–13`), které `theorem_R` přímo používá (`160–175`).

### (4) Libovolný počet semínek — **OK**

- **Kódování.** `m` je $q_1$ a `qs` je $(q_2,\dots,q_r)$, takže $r=|\text{qs}|+1$ a `qs ≠ []` znamená přesně $r\ge2$. Jediná omezení
  jsou kladnost $n$, $q_1$ a prvků `qs`. Jedničky, opakování a soudělnost jsou povoleny, nesoudělnost se nepožaduje. Podmínky
  struktury `Seed` (`Core.lean:7–12`: $\ell>0$, $3\nmid c$, $s(ct)\ge s(c)$) nejsou předpoklady věty, ale dokázané vlastnosti
  výstupu (`constants_spec`, `lemma_R`).
- **Konstanty.** Dokázal jsem obecně (ne jen na vzorcích) `constants_eq`: `constants n q₁ qs = (paperConsts n q₁ qs).reverse`.
  Zde `paperConsts` je moje nezávislá definice $c_1=2R(q_1;n)$ a $c_k=R(q_k;nQ_{k-1})$ s $R(q;L)=\sum_{j<q}3^{jL}$ přes
  `List.range`. PR #34 tedy ukládá konstanty v klesajícím pořadí úrovní $(c_r,\dots,c_1)$, jak uvádí komentář
  `Constants.lean:76–77`. Pomocná `rep_eq` dokazuje `rep L q = R(q;L)`. Vzorek
  `constants 3 1 [3,3] = [387440173, 757, 2]` odpovídá $1+3^9+3^{18}$, $1+3^3+3^6$, $2$. Negativní kontrola N5 (pořadí bez
  obrácení) je odmítnuta.
- **Závěr.** $K\ge n\cdot q_1\cdot\prod\text{qs}=nQ_r=h$ a rozpočet `2*m+qs.sum+n+1` $=2q_1+\sum_{j\ge2}q_j+n+1$ přesně
  odpovídají Větě R v HLAVY.md (55a6586, ř. 121). Negativní kontrola N6 s rozpočtem o 1 menším je odmítnuta.
- **Co jsou $a$ a $b$.** V `theorem_R` je přímo vidět `l.map Seed.c = constants n m qs`, `A l = ∏ (3^{b.k}+b.c)` (přes definice
  `A`, `Seed.a`, `Core.lean:14, 33–35`) a `3^h * b = A l * qOnes n + 1` s `qOnes n` $=(3^n-1)/2$. V `real_R` jsou $a,b$ skryté
  (jen $1<a$, $0<b$). To je v pořádku pro důsledek, ale v článku je lépe citovat úplný tvar. Proto jsem odvodil
  **`theorem_R_paper`**: Věta R v notaci článku. Úrovně $\ell_1,\dots,\ell_r>0$ jsou v pořadí článku,
  $A=\prod_i(3^{\ell_i}+c_i)$, $3^hb=A\cdot\frac{3^n-1}{2}+1$ a pro všechna $k\ge k_0$ platí $K(3^kA+b)\ge h$ a
  $\delta_{st}(3^kA+b)\le2q_1+\sum q_j+n+1$ (reálně). Důkaz používá jen `theorem_R`, `constants_spec`, `defect_iff` a moje
  pomocná lemmata, axiomy jsou standardní trojice.
- **Rozdíl formy (info).** HLAVY formuluje Větu R „za volby parametrů (L1)–(L3)“, tedy pro každou takovou volbu úrovní. Lean
  `theorem_R` tvrdí existenci úrovní a z (L1)–(L3) ukazuje jen (L3) (`Separated (gamma …)`). Prahy (L1), (L2) jsou i v rukopisu
  neexplicitní (HLAVY ř. 167). Pro Důsledek E stačí existenční tvar. Univerzální tvar nad hlavami poskytuje `R_at`.

### (5) Přechod na reálné $D$ — **OK**

- `R0399 : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D`. Výpis s `pp.explicit` potvrzuje, že mocnina je
  `Monoid.npow` s exponentem v ℕ a odčítání je `instSubNat`, nikoli reálná mocnina.
- `floor_exact`: pro $D\ge9$ platí `((⌊D/3⌋₊ - 1 : ℕ) : ℤ) = ⌊D/3⌋ - 1`. Odvodil jsem i tvar s celočíselnou podlahou a `zpow`
  $(3:\mathbb R)^{\lfloor D/3\rfloor-1}\le K_{\max}(D)$. Pro ilustraci: při $D=2$ by se přirozený a celočíselný tvar lišily
  (0 proti −1). Na oboru $D\ge9$ (ve skutečnosti už pro $D\ge3$) jsou ale totožné.
- Rozpočet $3r+3=3\lfloor D/3\rfloor_+\le D$ pro $r=\lfloor D/3\rfloor_+-1\ge2$ je ověřen samostatně. Bod $D=9$ je zahrnut,
  odvodil jsem `9 ≤ Kmax 9`. Negativní kontrola N2 (`8 ≤ D`) je odmítnuta.
- `continuous_lower`: $2^{(D/3-2)\log_23}\le K_{\max}(D)$. Ověřil jsem rovnost $2^{(D/3-2)\log_23}=3^{D/3-2}$ a odvodil
  $3^{D/3-2}\le K_{\max}(D)$. To je přesně opravený převod z PR #33 (CORRECTIONS.md ř. 32: $2^{D\log_2(3)/3-2\log_2(3)}$) i znění
  RESULTS.md na PR #32 (55a6586, ř. 154: „$\ge2^{((D/3-2)\log_23)}$ for real $D\ge9$“). Vyvrácený tvar
  $3^{\lfloor D/3\rfloor-1}\ge2^{0{,}528D-2{,}65}$ (COUNTEREXAMPLES.md ř. 14) jsem v Leanu vyvrátil při $D=11{,}9$:
  $9<2^{3{,}6332}$. Lean ani dokumentace PR #34 ho nepoužívají (`git grep` v `research/atlas2-exponential-lean`, `lean-real`,
  `Exponential/`).

### (6) Existence a dosažení maxima, omezenost — **OK**

- `indices_bounded` (`Lower.lean:70–75`) dává horní závoru $(3^{\lceil D\rceil_++2})^{13}$. Postup: `defect_iff` s
  $E=\lceil D\rceil_+$, pak `pow_conv` (`Onset.lean:15–27`: z $3^c\le3^Dn^3$ plyne $3^{\mathrm{len}_3n-1}\le n$ a
  $c\le3(\mathrm{len}_3n-1)+D+2$), pak `uniform_star` (`Onset.lean:61–89`: z $3^k\le n$ a $C_*(n)\le3k+D$ plyne
  $K(n)\le(3^D)^{13}$). Obě lemmata jsou starší: `Onset.lean` přidal commit `5b2f4a7` (T0010a), předek `ec0eee3`, a PR #34 soubor
  nemění. `#print axioms`: `uniform_star` a `indices_bounded` mají standardní trojici, `pow_conv` jen `propext`, `Quot.sound`.
- `attained_max` dává $n>1$, $\delta_{st}(n)\le D$ a `Kmax D = K n`. Spolu s `indices_bounded` jsem odvodil explicitní
  maximum: $\forall m>0,\ \delta_{st}(m)\le D\Rightarrow K(m)\le K(n)$.
- Uzávěr ukazuje, že `R0399` ani `attained_max` nepoužívají novou horní mez (`upper_integer`, `envelope`,
  `weight_and_valuation`: vše `false`).
- **Info.** `attained_max` je jen pro $D\ge9$. Pro $0\le D<9$ PR #34 dosažení nevyslovuje (REPORT ř. 52 to tak i popisuje).
  Pro dolní mez to není potřeba.

### (7) Nezeslabuje se některý výrok? — **OK s poznámkou (F1)**

Dolní mez se zeslabit nemůže, viz bod (1). `real_R` skrývá $a=A_{[r]}$ a $b$, ale to je důsledek. Úplné znění má `theorem_R`
a `theorem_R_paper`. U horní meze je pinovaný výrok `Kmax D ≤ 2^D·4096(D+2)^2` (`Targets.lean:23–25`) **sám o sobě** slabší, než
se zdá: pro neomezenou množinu by platil triviálně, protože `sSup = 0`. PR #34 obsah skutečně dokazuje. `upper_ceil` jde přes
`csSup_le`, tedy po prvcích, `upper_integer` je bodová mez a `indices_bounded` omezenost. Výrok pro článek ale doporučuji pinovat
bodově (F1).

### (8) Nezávislost horní a dolní meze na úrovni výroků — **OK s poznámkou (F2)**

Uzávěr deklarací jsem počítal vlastním programem (`#uses`, `#modules`, `#fromModule`):

| Výrok | používá | výsledek |
|---|---|---|
| `upper_ceil`, `envelope_bound` | `theorem_R`, `exponential_family`, `R0399`, `indices_bounded`, `uniform_star` | vše `false` |
| `upper_ceil`, `upper_real` | z `AtlasReal.Lower` | jen definice `Kmax`, `indices`, `stableDefect` a `defect_iff` |
| `upper_pointwise` | `theorem_R` / `indices_bounded` / `uniform_star` | `false` / **`true`** / **`true`** |
| `R0399`, `attained_max` | `upper_integer`, `envelope`, `weight_and_valuation` | vše `false` |
| `pointwise_direct` (můj) | `uniform_star`, `indices_bounded`, `theorem_R` | vše `false` |

Moduly v uzávěru `upper_ceil` z projektu: `Basic`, `PoC.Selfridge`, `Atlas.{Spec,Stable,Digits,Defect}`,
`Atlas2.{Width,Onset,Bridge}`, `Exponential.{Accounting,Packing}`, `AtlasReal.Lower`, `AtlasReal`. Nejsou mezi nimi
`Exponential.{Core,Family,Chain,…}`.

### Ekvivalence `stabilizes_iff` a `defect_iff` — **OK, přesné**

- `stabilizes_iff` (`Lower.lean:29–38`): pro $n>0$ platí $K(n)\le j\iff\forall t,\ C(3^t\cdot3^jn)=C(3^jn)+3t$. Matematicky:
  pravá strana je $L_{j+t}=L_j$ pro všechna $t$, a to při nerostoucím a nakonec konstantním $L$ nastává právě při
  $L_j=C_*$, tedy $K\le j$. Z ekvivalence jsem odvodil `IsLeast`.
- `defect_iff` (`15–26`): pro $n>0$, $E\in\mathbb N$ platí $\delta_{st}(n)\le E\iff3^{C_*(n)}\le3^En^3$. Je přesná a v
  hlavních větách se používá jen s přirozeným $E$: $3r+3$ u dolní meze, $\lceil D\rceil_+$ u omezenosti a horní meze.

## 4. Nálezy

| ID | Závažnost | Nález | Doporučení |
|---|---|---|---|
| F1 | minor | Pinovaná horní mez v `Targets.lean:23–25` je jen ve tvaru `Kmax D ≤ …`. Ten by pro neomezenou množinu platil naprázdno (`Real.sSup_of_not_bddAbove`). Obsah je dokázán jinde (`indices_bounded`, `upper_integer`, `upper_pointwise`), chybí ale jeho výslovné pinování v bodovém tvaru s $4096(D+2)^2$. | Pinovat a v článku uvádět bodové znění $\forall m>0:\ \delta_{st}(m)\le D\Rightarrow K(m)\le4096(D+2)^2\,2^D$. `pointwise_direct` ukazuje, že plyne přímo z `upper_integer` a `envelope_bound`. |
| F2 | minor | `upper_pointwise` (`AtlasReal.lean:61–64`) jde přes `le_csSup (indices_bounded _)`, a tím přes starší `uniform_star` (T0010a). UPPER.md ř. 17 a 95 to neuvádí. Výslovně říká jen, že starší hrubou mez používá důkaz omezenosti u dolní meze. Nezávislost na dolní mezi (`theorem_R`) to neporušuje. | Doplnit větu do UPPER.md, nebo dokazovat bodovou mez přímo jako `pointwise_direct` (bez `uniform_star`, ověřeno uzávěrem). |
| F3 | minor | `RESULTS.md` na `afaa260` (zděděno z `ec0eee3`, PR #34 ho nemění) stále obsahuje vyvrácený převod $2^{0{,}528D-2{,}65}$ (ř. 137, 151) a status „r ≥ 3 not formalized“. PR #32 (55a6586, ř. 154) má opravený tvar, který přesně odpovídá `continuous_lower`. | Při slučování převzít znění řádku R-0399 z PR #32. Status doplnit odkazem na PR #34 až po schválení (`FORMALLY VERIFIED` pro R-0399 a Větu R pro všechna $r\ge2$). Nic neslučovat bez rozhodnutí vedoucího. |
| I1 | info | Definice C, $L_j$, $C_*$, K, $\delta_{st}$, $K_{\max}$ odpovídají zadání. Technické hodnoty (0, oříznutí, prázdné či neomezené `sSup`) se do hlavních vět nedostanou. `R0399` samo implikuje omezenost a neprázdnost. | — |
| I2 | info | Kvantifikátory: `Ev` = „pro všechna $k\ge k_0$“; $a,b,k_0$ jsou pevné před $k$; předpoklady jsou splnitelné (instanciováno). | — |
| I3 | info | Věta R pro libovolné $r\ge2$ bez skrytých omezení. `constants_eq` je obecně dokázaná shoda s $c_1=2R(q_1;n)$, $c_k=R(q_k;nQ_{k-1})$ v obráceném pořadí. `theorem_R_paper` je úplný tvar v notaci článku. | V článku citovat tvar s explicitním $A$ a $b$, ne `real_R`. |
| I4 | info | Přirozená podlaha a odčítání jsou pro $D\ge9$ přesné. `continuous_lower` = $3^{D/3-2}$ = oprava z PR #33. Vyvrácený desetinný tvar selhává při $D=11{,}9$ (ověřeno v Leanu). | — |
| I5 | info | `theorem_R` je existenční v úrovních, HLAVY tvrdí větu pro každou volbu (L1)–(L3). Pro R-0399 stačí existenční tvar, univerzální verzi nad hlavami dává `R_at`. | V článku formulovat Větu R jako existenci úrovní, nebo uvést `R_at` s jeho hypotézami. |
| I6 | info | `Targets.lean:7–11` rozepisuje `Kmax`, `indices` a `stableDefect`, ale používá definice `C`, `star` a `K` z PR #34. Nezávislost na úrovni definic proto nedokládá. Tu poskytuje samostatná specifikace `lean-audit/AtlasAudit/Spec.lean` (jiná část auditu). | — |
| I7 | info | Značení: PR #34 píše `Kmax`/$K_{\max}$, PR #32 a PR #33 (CORRECTIONS.md ř. 39) doporučují $K_{\max}^{st}$. Význam je v PR #34 správný (stabilní defekt) a REPORT ř. 43 na rozdíl upozorňuje. | V článku používat $K_{\max}^{st}(D)$. |
| I8 | info | PR #34 mění dva starší soubory (`Atlas2/Bridge.lean`, `Atlas2/SuperCount.lean`), ale jen skripty důkazů kvůli varováním. Znění vět se nemění (`git diff ec0eee3 afaa260`). | — |
| I9 | info | Negativní kontroly pinování: 6 z 6 chybných přeformulování odmítnuto (N1 exponent bez −1, N2 `8 ≤ D`, N3 obyčejný defekt, N4 omezení velikosti, N5 pořadí konstant, N6 rozpočet o 1 menší). | — |

## 5. Doporučení pro odborný článek

1. Hlavní větu uvádět ve tvaru $K_{\max}^{st}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro reálné $D\ge9$ s celočíselnou podlahou. Jako
   hladký důsledek uvádět $K_{\max}^{st}(D)\ge3^{D/3-2}=2^{(D/3-2)\log_23}$. Desetinné přiblížení $0{,}528D-2{,}65$ nepoužívat.
2. Definovat $K_{\max}^{st}(D)=\max\{K(m):m\ge1,\ \delta_{st}(m)\le D\}$. Uvést, že maximum existuje a pro $D\ge9$ je dosaženo
   v $m>1$, a že množina je omezená nezávisle na nové horní mezi.
3. Větu R uvádět s explicitními $c_k$, $A=\prod(3^{\ell_k}+c_k)$, $3^hb=AU+1$ a pořadím kvantifikátorů
   $\exists\,\ell_1,\dots,\ell_r,b,k_0\ \forall k\ge k_0$. Zmínit, že $q_k\ge1$ mohou být libovolné (i jedničky, opakované,
   soudělné). Odkazovat na `theorem_R`, případně na tvar `theorem_R_paper`.
4. Horní mez uvádět bodově (F1). U tvrzení o nezávislosti přesně říct, co se kde používá (F2).

## 6. Co jsem nekontroloval

- Správnost důkazů (Věta Z, N\*, Lemma P/F, `upper_integer`). To je úkolem jádra a jiných členů týmu. Sestavení ani
  `check.sh` jsem znovu nespouštěl. Řádky axiomů pro cíle PR #34 cituji z koordinátorova běhu `check-pr34.log` (např. ř. 217
  `R0399`, ř. 214 `theorem_R`: `[propext, Classical.choice, Quot.sound]`), ne z vlastního běhu.
- Rovnost `gamma` s $\Gamma_0(C)$ z ZAROVNANI.md jsem jen přečetl (`Paper.lean:12–21`, REPORT ř. 111–120), neověřil. Pro význam
  hlavních vět to není podstatné: `Separated (gamma …)` je v `theorem_R` jen dodatečná konjunkce existenčního závěru.
- Shodu nezávislé specifikace `lean-audit/AtlasAudit/Spec.lean` s PR #34 (`cx_eq_C` atd.) řeší jiná část auditu.
- Své skripty jsem nepřehrával přes `leanchecker`.

---

## Příloha A: `StatementLayer.lean`

Spuštění: `cd <kopie PR #34>/lean-real && LEAN_NUM_THREADS=2 lake env lean StatementLayer.lean` (návratový kód 0, 25 s).

```lean
import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

/-!
Statement-layer checks for the lower bound of PR #34 (agent review-lower-spec).
Run from a built copy of PR #34:  cd lean-real && lake env lean <this file>
Nothing here is imported by PR #34; it only reads its compiled declarations.
-/

open IntegerComplexity IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

/-! ## 0. Printed definitions and statements -/
#print C
#print L
#print Atlas.star
#print K
#print Ev
#print stableDefect
#print indices
#print Kmax
#print A
#print Seed
#print constants
#print more
#print rep
#print qTail
#print qOnes

set_option pp.numericTypes true in
set_option pp.coercions true in
#check @R0399
set_option pp.explicit true in
#check @R0399
#check @real_witnesses
#check @exponential_family
#check @theorem_R
#check @R_at
#check @choose_levels
#check @real_R
#check @attained_max
#check @continuous_lower
#check @indices_bounded
#check @uniform_star
#check @pow_conv
#check @stabilizes_iff
#check @defect_iff
#check @upper_integer
#check @upper_ceil
#check @upper_pointwise

/-! ## 1. Definitions agree with the assignment (characterisations) -/

-- C(n) is the least number of ones over all expressions with value n (n > 0).
example (n : ℕ) (hn : 0 < n) :
    IsLeast {k : ℕ | ∃ e : Expr, e.eval = n ∧ e.ones = k} (C n) := by
  obtain ⟨⟨e, he, hc⟩, hmin⟩ := expression_min hn
  exact ⟨⟨e, he, hc⟩, by rintro k ⟨f, hf, rfl⟩; exact hmin f hf⟩

-- The truncated subtraction in L is exact for n > 0: L n j + 3j = C(3^j n) as integers.
example (n j : ℕ) (hn : 0 < n) : (L n j : ℤ) = (C (3 ^ j * n) : ℤ) - 3 * j := by
  have := price hn j; omega

-- Atlas.star n = min_j L n j.
example (n : ℕ) : IsLeast (Set.range (L n)) (Atlas.star n) :=
  ⟨⟨K n, attains n⟩, by rintro _ ⟨i, rfl⟩; exact Atlas.star_le n i⟩

-- K n = least j with L n j = Atlas.star n.
example (n : ℕ) : IsLeast {j : ℕ | L n j = Atlas.star n} (K n) :=
  ⟨attains n, fun _ h => first h⟩

-- K without L, Atlas.star or min (from stabilizes_iff): least j after which every
-- further factor 3 costs exactly 3 ones.
example (n : ℕ) (hn : 0 < n) :
    IsLeast {j : ℕ | ∀ t : ℕ, C (3 ^ t * (3 ^ j * n)) = C (3 ^ j * n) + 3 * t} (K n) :=
  ⟨(stabilizes_iff hn).1 le_rfl, fun _ h => (stabilizes_iff hn).2 h⟩

-- Ev is "there is one threshold k₀ and the property holds for ALL k ≥ k₀".
example (P : ℕ → Prop) : Ev P ↔ ∃ k₀, ∀ k, k₀ ≤ k → P k := Iff.rfl

-- defect_iff read in ℝ (natural E, as in PR #34): the exponential form is exact.
example (n : ℕ) (hn : 0 < n) (E : ℕ) :
    stableDefect n ≤ (E : ℝ) ↔ (3 : ℝ) ^ (Atlas.star n) ≤ (3 : ℝ) ^ E * (n : ℝ) ^ 3 := by
  rw [defect_iff hn]; constructor
  · intro h; exact_mod_cast h
  · intro h; exact_mod_cast h

/-! ## 2. Junk values cannot reach the main statements -/

-- The value at 0: C 0 = 0, Atlas.star 0 = 0, K 0 = 0, stableDefect 0 = 0.
example : C 0 = 0 := by simp [C]
example : Atlas.star 0 = 0 := by
  have h := Atlas.star_le 0 0; simp [L, C] at h; omega
example : K 0 = 0 := by
  have h : L 0 0 = Atlas.star 0 := by
    have h := Atlas.star_le 0 0; simp [L, C] at h ⊢; omega
  have := first h; omega
example : stableDefect 0 = 0 := by
  have h := Atlas.star_le 0 0; simp [L, C] at h
  simp [stableDefect, h]

-- m = 1 is admissible with K 1 = 1 and stableDefect 1 = 0.
example : K 1 = 1 ∧ stableDefect 1 = 0 := by
  have h1 : K 1 ≤ 1 := first (by
    rw [Atlas.star_one, L, Nat.mul_one, Nat.pow_one]
    exact Nat.sub_eq_zero_of_le (cu (by decide)))
  have h0 : K 1 ≠ 0 := by
    intro h
    have := attains 1
    rw [h, Atlas.star_one, Lzero, Atlas.one] at this
    exact absurd this (by decide)
  refine ⟨by omega, by simp [stableDefect, Atlas.star_one, Real.logb]⟩

-- For D < 0 the index set is empty, Kmax D = sSup ∅ = 0 (junk, outside all main theorems).
example (D : ℝ) (hD : D < 0) : indices D = ∅ ∧ Kmax D = 0 := by
  have he : indices D = ∅ := by
    ext z
    simp only [indices, Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false]
    rintro ⟨n, hn, hd, rfl⟩
    have := stableDefect_nonneg hn
    linarith
  exact ⟨he, by simp [Kmax, he, Real.sSup_empty]⟩

-- Real sSup of an unbounded set is 0: an upper estimate `sSup S ≤ x` alone would be vacuous then.
example : sSup (Set.range (fun n : ℕ => (n : ℝ))) ≤ 0 := by
  rw [Real.sSup_of_not_bddAbove]
  rintro ⟨M, hM⟩
  obtain ⟨n, hn⟩ := exists_nat_gt M
  have := hM ⟨n, rfl⟩
  linarith

-- But R0399 cannot hold vacuously: its own statement forces BddAbove (indices D)
-- (proved here WITHOUT indices_bounded).
example (D : ℝ) (hD : 9 ≤ D) : BddAbove (indices D) ∧ (indices D).Nonempty := by
  have h1 := R0399 D hD
  have hp : (0 : ℝ) < (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) := by positivity
  constructor
  · by_contra h
    rw [Kmax, Real.sSup_of_not_bddAbove h] at h1
    linarith
  · by_contra h
    rw [Set.not_nonempty_iff_eq_empty] at h
    rw [Kmax, h, Real.sSup_empty] at h1
    linarith

-- Consequently the lower bound is a statement about actual admissible integers.
example (D : ℝ) (hD : 9 ≤ D) :
    ∃ n : ℕ, 0 < n ∧ stableDefect n ≤ D ∧ (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ (K n : ℝ) := by
  obtain ⟨n, -, hn, hd, hk⟩ := real_witnesses D hD 0
  exact ⟨n, by omega, hd, by exact_mod_cast hk⟩

/-! ## 3. Natural floor and truncated subtraction in R0399 are exact for D ≥ 9 -/

theorem floor_exact (D : ℝ) (hD : 9 ≤ D) : ((⌊D / 3⌋₊ - 1 : ℕ) : ℤ) = ⌊D / 3⌋ - 1 := by
  have h0 : (0 : ℝ) ≤ D / 3 := by linarith
  have hk : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  rw [Nat.cast_sub (by omega), Int.natCast_floor_eq_floor h0]
  simp

-- R0399 restated with the integer floor and integer subtraction (zpow).
example (D : ℝ) (hD : 9 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ Kmax D := by
  rw [← floor_exact D hD, zpow_natCast]
  exact R0399 D hD

-- The exponent of R0399 really is the natural number ⌊D/3⌋₊ - 1 (Monoid.npow, not rpow):
example (D : ℝ) (hD : 9 ≤ D) :
    @HPow.hPow ℝ ℕ ℝ instHPow (3 : ℝ) (HSub.hSub (⌊D / 3⌋₊) 1) ≤ Kmax D := R0399 D hD

-- D = 9 is included; the bound there is 9.
example : (9 : ℝ) ≤ Kmax 9 := by
  have h := R0399 9 le_rfl
  have : ⌊(9 : ℝ) / 3⌋₊ = 3 := by norm_num
  rw [this] at h; norm_num at h; exact h

-- 3r+3 ≤ D for r = ⌊D/3⌋₊ - 1 (the budget used by real_witnesses).
example (D : ℝ) (hD : 9 ≤ D) : ((3 * (⌊D / 3⌋₊ - 1) + 3 : ℕ) : ℝ) ≤ D := by
  have hk : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  have hf := Nat.floor_le (show 0 ≤ D / 3 by linarith)
  rw [show 3 * (⌊D / 3⌋₊ - 1) + 3 = 3 * ⌊D / 3⌋₊ by omega]
  push_cast; linarith

-- continuous_lower equals 3^(D/3-2), the form of the PR #33 correction.
example (D : ℝ) : (2 : ℝ) ^ ((D / 3 - 2) * Real.logb 2 3) = (3 : ℝ) ^ (D / 3 - 2) := by
  rw [mul_comm, Real.rpow_mul (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]

-- The refuted decimal form of RESULTS.md (ec0eee3) 3^(⌊D/3⌋-1) ≥ 2^(0.528 D - 2.65) fails at D = 11.9:
example : (3 : ℝ) ^ (⌊(11.9 : ℝ) / 3⌋₊ - 1) < (2 : ℝ) ^ ((0.528 : ℝ) * 11.9 - 2.65) := by
  have hf : ⌊(11.9 : ℝ) / 3⌋₊ = 3 := by
    rw [Nat.floor_eq_iff (by norm_num)]; norm_num
  have he : (0.528 : ℝ) * 11.9 - 2.65 = 3 + 0.6332 := by norm_num
  rw [hf, he, Real.rpow_add (by norm_num)]
  -- 2^0.6332 ≥ 2^0.5 = √2 ≥ 1.4, so the right side is ≥ 8 · 1.4 = 11.2 > 9
  have h2 : (1.4 : ℝ) ≤ (2 : ℝ) ^ ((0.6332 : ℝ)) := by
    have hm : (2 : ℝ) ^ ((0.5 : ℝ)) ≤ (2 : ℝ) ^ ((0.6332 : ℝ)) :=
      Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
    have hs : (1.4 : ℝ) ≤ (2 : ℝ) ^ ((0.5 : ℝ)) := by
      rw [show (0.5 : ℝ) = 1 / 2 by norm_num, Real.rpow_div_two_eq_sqrt _ (by norm_num), Real.rpow_one]
      rw [Real.le_sqrt (by norm_num) (by norm_num)]; norm_num
    linarith
  have h3 : (2 : ℝ) ^ (3 : ℝ) = 8 := by
    rw [show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  rw [h3]; norm_num; linarith

/-! ## 4. Hypotheses of the family theorems are satisfiable -/

-- r = 2 with all radices equal to 1 (ones allowed everywhere).
#check theorem_R (n := 1) (m := 1) (by decide) (by decide) [1] (by simp) (by simp)
-- Arbitrary r ≥ 2 (here a list of r-1 ones).
example (r : ℕ) (hr : 2 ≤ r) := theorem_R (n := 1) (m := 1) (by decide) (by decide)
  (List.replicate (r - 1) 1)
  (by intro h; have := congrArg List.length h; simp at this; omega)
  (by intro i hi; rw [(List.mem_replicate.mp hi).2]; decide)
-- Repeated and non-coprime radices (2, 4, 6, 2) are allowed.
#check real_R (n := 2) (q := 2) (by decide) (by decide) [4, 6, 2] (by simp) (by simp)

/-! ## 5. The constants are the paper's c_k (sample check, independent formula) -/

/-- Paper: R(q;L) = Σ_{j<q} 3^{jL}. -/
def Rpaper (q L : ℕ) : ℕ := ((List.range q).map (fun j => 3 ^ (j * L))).sum

/-- Paper order c_1, …, c_r with c_1 = 2R(q₁;n), c_k = R(q_k; n Q_{k-1}). -/
def paperConsts (n q₁ : ℕ) (qs : List ℕ) : List ℕ :=
  2 * Rpaper q₁ n ::
    (List.range qs.length).map (fun i => Rpaper (qs.getD i 0) (n * q₁ * (qs.take i).prod))

-- PR #34 stores the constants in decreasing level order (c_r, …, c_1).
example : constants 3 1 [3, 3] = (paperConsts 3 1 [3, 3]).reverse := by decide
example : constants 1 1 [1] = (paperConsts 1 1 [1]).reverse := by decide
example : constants 2 2 [1, 3, 2] = (paperConsts 2 2 [1, 3, 2]).reverse := by decide
example : constants 3 1 [3, 3, 3] = (paperConsts 3 1 [3, 3, 3]).reverse := by decide
#eval (constants 3 1 [3, 3], paperConsts 3 1 [3, 3])

-- U = qOnes n = (3^n - 1)/2, and U·∏c + 1 = 3^h with h = n·q₁·∏qs.
example : qOnes 3 = 13 := by decide
example : qOnes 3 * (constants 3 1 [3, 3]).prod + 1 = 3 ^ (3 * 1 * [3, 3].prod) := by decide

/-! ## 6. Dependency checks between the two main results -/

open Lean Elab Command in
def closureOf (env : Environment) (root : Name) : NameSet := Id.run do
  let mut todo := #[root]
  let mut seen : NameSet := {}
  -- fuel: the closure is finite; bound the loop generously
  for _ in [0:2000000] do
    if h : todo.size > 0 then
      let n := todo[todo.size - 1]
      todo := todo.pop
      if seen.contains n then continue
      seen := seen.insert n
      match env.find? n with
      | some ci =>
        todo := todo ++ ci.type.getUsedConstants
        match ci with
        | .defnInfo v => todo := todo ++ v.value.getUsedConstants
        | .thmInfo v => todo := todo ++ v.value.getUsedConstants
        | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
        | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
        | .ctorInfo v => todo := todo.push v.induct
        | .recInfo v => todo := todo ++ v.all.toArray
        | _ => pure ()
      | none => pure ()
    else break
  return seen

open Lean Elab Command in
elab "#uses " a:ident b:ident : command => do
  let env ← getEnv
  let na ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo a
  let nb ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo b
  let s := closureOf env na
  logInfo m!"{na} uses {nb}: {s.contains nb}"

open Lean Elab Command in
elab "#modules " a:ident : command => do
  let env ← getEnv
  let na ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo a
  let s := closureOf env na
  let mut mods : NameSet := {}
  for n in s do
    if let some idx := env.getModuleIdxFor? n then
      let m := env.header.moduleNames[idx.toNat]!
      if (`IntegerComplexity).isPrefixOf m || m.getRoot == `AtlasReal then
        mods := mods.insert m
  logInfo m!"{na}: {s.size} constants; project modules: {mods.toList.map toString |>.toArray.qsort (· < ·) |>.toList}"

-- Lower bound must not use the new upper estimate.
#uses R0399 upper_integer
#uses R0399 envelope
#uses R0399 weight_and_valuation
#uses attained_max upper_integer
#uses R0399 uniform_star
#uses R0399 theorem_R
-- Upper estimate must not use the lower-bound family.
#uses upper_ceil theorem_R
#uses upper_ceil exponential_family
#uses upper_ceil R0399
#uses upper_ceil indices_bounded
#uses upper_ceil uniform_star
#uses envelope_bound theorem_R
#uses upper_pointwise indices_bounded
#uses upper_pointwise uniform_star
#uses upper_pointwise theorem_R
#modules R0399
#modules upper_ceil
#modules upper_integer
#modules indices_bounded

/-! ## 7. Pointwise upper estimate directly from upper_integer (no indices_bounded) -/

theorem pointwise_direct {n : ℕ} (hn : 0 < n) :
    (K n : ℝ) ≤ 4096 * (stableDefect n + 2) ^ 2 * (2 : ℝ) ^ (stableDefect n) := by
  have hd := stableDefect_nonneg hn
  have h := upper_integer hn ((defect_iff hn).1 (Nat.le_ceil _))
  have e := envelope_bound _ hd
  calc (K n : ℝ) ≤ (envelope ⌈stableDefect n⌉₊ : ℝ) := by exact_mod_cast h
    _ ≤ _ := e
    _ = _ := by ring

#uses pointwise_direct uniform_star
#uses pointwise_direct indices_bounded
#uses pointwise_direct theorem_R

/-! ## 8. Theorem R in the paper's notation (paper order of seeds, explicit A and b) -/

theorem rep_eq (L q : ℕ) : rep L q = Rpaper q L := by
  induction q with
  | zero => simp [rep, Rpaper]
  | succ q ih =>
    rw [rep, ih, Rpaper, Rpaper, List.range_succ_eq_map, List.map_cons, List.sum_cons, List.map_map]
    have : (List.map ((fun j => 3 ^ (j * L)) ∘ Nat.succ) (List.range q)) =
        List.map (fun j => 3 ^ L * 3 ^ (j * L)) (List.range q) := by
      apply List.map_congr_left; intro j _
      simp only [Function.comp_apply, Nat.succ_mul, pow_add]; ring
    rw [this, List.sum_map_mul_left]; simp; ring

theorem more_eq (L : ℕ) (qs : List ℕ) :
    more L qs = ((List.range qs.length).map
      (fun i => Rpaper (qs.getD i 0) (L * (qs.take i).prod))).reverse := by
  induction qs generalizing L with
  | nil => simp [more]
  | cons q qs ih =>
    rw [more, ih, List.length_cons, List.range_succ_eq_map, List.map_cons, List.reverse_cons,
      List.map_map, rep_eq]
    congr 2
    · apply List.map_congr_left; intro i _
      simp only [Function.comp_apply, List.getD_cons_succ, List.take_succ_cons, List.prod_cons]
      ring_nf
    · simp

theorem constants_eq (n q₁ : ℕ) (qs : List ℕ) :
    constants n q₁ qs = (paperConsts n q₁ qs).reverse := by
  unfold constants paperConsts
  rw [more_eq, List.reverse_cons, qTail_rep, rep_eq]
  congr 2
  apply List.map_congr_left; intro i _; ring_nf

theorem zip_rev {α β : Type} {l : List α} {l' : List β} (h : l.length = l'.length) :
    (l.zip l').reverse = l.reverse.zip l'.reverse := by
  simp only [List.zip_eq_zipWith]; exact List.reverse_zipWith h

theorem A_eq (l : Seeds) :
    A l = (((l.map Seed.k).zip (l.map Seed.c)).map (fun p : ℕ × ℕ => 3 ^ p.1 + p.2)).prod := by
  induction l with
  | nil => simp [A]
  | cons b l ih => simp [A, Seed.a, ih]

/-- Theorem R exactly as in HLAVY.md: seeds in the paper's order c₁, …, c_r, levels ℓ₁, …, ℓ_r,
A = ∏ (3^{ℓ_i} + c_i), 3^h b = A U + 1, h = n q₁ ⋯ q_r, and for ALL k ≥ k₀:
K(3^k A + b) ≥ h and δ_st(3^k A + b) ≤ 2q₁ + q₂ + ⋯ + q_r + n + 1. -/
theorem theorem_R_paper (n q₁ : ℕ) (qs : List ℕ) (hn : 0 < n) (hq : 0 < q₁) (hne : qs ≠ [])
    (hpos : ∀ q ∈ qs, 0 < q) :
    ∃ (ℓ : List ℕ) (b k₀ : ℕ), ℓ.length = qs.length + 1 ∧ (∀ x ∈ ℓ, 0 < x) ∧ 0 < b ∧
      3 ^ (n * q₁ * qs.prod) * b =
        ((ℓ.zip (paperConsts n q₁ qs)).map (fun p => 3 ^ p.1 + p.2)).prod * ((3 ^ n - 1) / 2) + 1 ∧
      ∀ k, k₀ ≤ k →
        n * q₁ * qs.prod ≤
          K (3 ^ k * ((ℓ.zip (paperConsts n q₁ qs)).map (fun p => 3 ^ p.1 + p.2)).prod + b) ∧
        stableDefect (3 ^ k * ((ℓ.zip (paperConsts n q₁ qs)).map (fun p => 3 ^ p.1 + p.2)).prod + b)
          ≤ 2 * (q₁ : ℝ) + (qs.sum : ℝ) + n + 1 := by
  obtain ⟨l, b, he, -, hb, hb', k₀, hk⟩ := theorem_R hn hq qs hne hpos
  have hlen : l.length = qs.length + 1 := by
    have := congrArg List.length he
    rw [List.length_map, (constants_spec hn hq qs hpos).1] at this; exact this
  have hc : l.map Seed.c = (paperConsts n q₁ qs).reverse := by rw [he, constants_eq]
  have hA : (((l.map Seed.k).reverse.zip (paperConsts n q₁ qs)).map
      (fun p : ℕ × ℕ => 3 ^ p.1 + p.2)).prod = A l := by
    rw [A_eq, ← List.reverse_reverse (paperConsts n q₁ qs), ← hc, ← zip_rev (by simp),
      List.map_reverse, List.prod_reverse]
  have hU : (3 ^ n - 1) / 2 = qOnes n := by have := qOnes_spec n; omega
  refine ⟨(l.map Seed.k).reverse, b, k₀, by simp [hlen], ?_, hb, ?_, ?_⟩
  · intro x hx
    simp only [List.mem_reverse, List.mem_map] at hx
    obtain ⟨s, -, rfl⟩ := hx; exact s.hk
  · rw [hA, hU]; exact hb'
  · intro k hk'
    rw [hA]
    have h := hk k hk'
    refine ⟨h.1, ?_⟩
    have hd := (defect_iff (show 0 < 3 ^ k * A l + b by omega)).2 h.2
    rw [show ((2 * q₁ + qs.sum + n + 1 : ℕ) : ℝ) = 2 * (q₁ : ℝ) + (qs.sum : ℝ) + n + 1 by
      simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]] at hd
    exact hd

#print axioms theorem_R_paper
#print axioms constants_eq
#print axioms pointwise_direct

/-! ## 9. Attainment as an explicit maximum; smooth form; where truncation would bite -/

-- attained_max + indices_bounded give a genuine maximiser over ALL admissible m (incl. m = 1).
example (D : ℝ) (hD : 9 ≤ D) : ∃ n : ℕ, 1 < n ∧ stableDefect n ≤ D ∧
    ∀ m : ℕ, 0 < m → stableDefect m ≤ D → K m ≤ K n := by
  obtain ⟨n, hn, hd, he⟩ := attained_max D hD
  refine ⟨n, hn, hd, fun m hm hdm => ?_⟩
  have := le_csSup (indices_bounded D) (show (K m : ℝ) ∈ indices D from ⟨m, hm, hdm, rfl⟩)
  rw [← Kmax, he] at this
  exact_mod_cast this

-- Smooth form 3^(D/3 - 2) ≤ Kmax D (equivalent to continuous_lower).
example (D : ℝ) (hD : 9 ≤ D) : (3 : ℝ) ^ (D / 3 - 2) ≤ Kmax D := by
  have h := continuous_lower D hD
  rwa [mul_comm, Real.rpow_mul (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)] at h

-- Natural floor / truncated subtraction WOULD differ from the integer version below D = 3:
example : (⌊(2 : ℝ) / 3⌋₊ - 1 : ℕ) = 0 ∧ (⌊(2 : ℝ) / 3⌋ - 1 : ℤ) = -1 := by
  constructor
  · have : ⌊(2 : ℝ) / 3⌋₊ = 0 := by rw [Nat.floor_eq_zero]; norm_num
    rw [this]
  · have : ⌊(2 : ℝ) / 3⌋ = 0 := by rw [Int.floor_eq_iff]; norm_num
    rw [this]; rfl

#print axioms uniform_star
#print axioms pow_conv
#print axioms indices_bounded
#print axioms floor_exact
#print axioms rep_eq
#print axioms more_eq
```

## Příloha B: `NegativeChecks.lean` a jeho výstup

Spuštění stejně jako v příloze A. Očekávaný výsledek: návratový kód 1 a právě 6 chyb.

```lean
import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

/-! Negative controls for the pinning of R0399: every example below is a
deliberately WRONG restatement and MUST be rejected (6 errors expected). -/
open IntegerComplexity IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

-- N1: exponent without "- 1" (stronger claim)
example (D : ℝ) (hD : 9 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋₊) ≤ Kmax D := R0399 D hD
-- N2: weaker hypothesis 8 ≤ D
example (D : ℝ) (hD : 8 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D := R0399 D hD
-- N3: ordinary defect C(n) - 3 log₃ n instead of the stable defect
example (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧ (C n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hD
-- N4: size bound n ≤ D instead of the defect bound
example (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧ (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hD
-- N5: constants in paper order without the reversal
example : constants 3 1 [3, 3] = [2, 1 + 3^3 + 3^6, 1 + 3^9 + 3^18] := by decide
-- N6: budget 2q₁ + Σqs + n (one less) in exponential_family form
example (r X : ℕ) (hr : 2 ≤ r) :
    ∃ N, X ≤ N ∧ 1 < N ∧ 3^r ≤ K N ∧ 3^Atlas.star N ≤ 3^(3*r+2)*N^3 :=
  exponential_family r X hr
```

Řádky chyb ve výstupu:

```text
NegativeChecks.lean:9:64: error: Type mismatch
NegativeChecks.lean:11:76: error: Application type mismatch: The argument
NegativeChecks.lean:16:2: error: Type mismatch
NegativeChecks.lean:20:2: error: Type mismatch
NegativeChecks.lean:22:74: error: Tactic `decide` proved that the proposition
NegativeChecks.lean:26:2: error: Type mismatch
```

## Příloha C: výběr z výstupu `StatementLayer.lean` (závislosti a axiomy)

```text
IntegerComplexity.Atlas.Exponential.R0399 uses IntegerComplexity.Atlas.Exponential.upper_integer: false
IntegerComplexity.Atlas.Exponential.R0399 uses IntegerComplexity.Atlas.Exponential.envelope: false
IntegerComplexity.Atlas.Exponential.R0399 uses IntegerComplexity.Atlas.Exponential.weight_and_valuation: false
IntegerComplexity.Atlas.Exponential.attained_max uses IntegerComplexity.Atlas.Exponential.upper_integer: false
IntegerComplexity.Atlas.Exponential.R0399 uses IntegerComplexity.Atlas.uniform_star: true
IntegerComplexity.Atlas.Exponential.R0399 uses IntegerComplexity.Atlas.Exponential.theorem_R: true
IntegerComplexity.Atlas.Exponential.upper_ceil uses IntegerComplexity.Atlas.Exponential.theorem_R: false
IntegerComplexity.Atlas.Exponential.upper_ceil uses IntegerComplexity.Atlas.Exponential.exponential_family: false
IntegerComplexity.Atlas.Exponential.upper_ceil uses IntegerComplexity.Atlas.Exponential.R0399: false
IntegerComplexity.Atlas.Exponential.upper_ceil uses IntegerComplexity.Atlas.Exponential.indices_bounded: false
IntegerComplexity.Atlas.Exponential.upper_ceil uses IntegerComplexity.Atlas.uniform_star: false
IntegerComplexity.Atlas.Exponential.envelope_bound uses IntegerComplexity.Atlas.Exponential.theorem_R: false
IntegerComplexity.Atlas.Exponential.upper_pointwise uses IntegerComplexity.Atlas.Exponential.indices_bounded: true
IntegerComplexity.Atlas.Exponential.upper_pointwise uses IntegerComplexity.Atlas.uniform_star: true
IntegerComplexity.Atlas.Exponential.upper_pointwise uses IntegerComplexity.Atlas.Exponential.theorem_R: false
pointwise_direct uses IntegerComplexity.Atlas.uniform_star: false
pointwise_direct uses IntegerComplexity.Atlas.Exponential.indices_bounded: false
pointwise_direct uses IntegerComplexity.Atlas.Exponential.theorem_R: false
'theorem_R_paper' depends on axioms: [propext, Classical.choice, Quot.sound]
'constants_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'pointwise_direct' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.uniform_star' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.pow_conv' depends on axioms: [propext, Quot.sound]
'IntegerComplexity.Atlas.Exponential.indices_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'floor_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
'rep_eq' depends on axioms: [propext, Quot.sound]
'more_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Příloha D: `ModuleUse.lean` a jeho výstup

```lean
import AtlasReal
open Lean Elab Command IntegerComplexity.Atlas.Exponential

def closureOf (env : Environment) (root : Name) : NameSet := Id.run do
  let mut todo := #[root]
  let mut seen : NameSet := {}
  for _ in [0:2000000] do
    if h : todo.size > 0 then
      let n := todo[todo.size - 1]
      todo := todo.pop
      if seen.contains n then continue
      seen := seen.insert n
      match env.find? n with
      | some ci =>
        todo := todo ++ ci.type.getUsedConstants
        match ci with
        | .defnInfo v => todo := todo ++ v.value.getUsedConstants
        | .thmInfo v => todo := todo ++ v.value.getUsedConstants
        | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
        | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
        | .ctorInfo v => todo := todo.push v.induct
        | .recInfo v => todo := todo ++ v.all.toArray
        | _ => pure ()
      | none => pure ()
    else break
  return seen

elab "#fromModule " a:ident m:ident : command => do
  let env ← getEnv
  let na ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo a
  let s := closureOf env na
  let mut out : Array String := #[]
  for n in s do
    if let some idx := env.getModuleIdxFor? n then
      if env.header.moduleNames[idx.toNat]! == m.getId then out := out.push n.toString
  logInfo m!"{na} uses from {m.getId}: {out.qsort (· < ·)}"

#fromModule upper_ceil AtlasReal.Lower
#fromModule upper_real AtlasReal.Lower
#fromModule upper_pointwise AtlasReal.Lower
#fromModule upper_ceil IntegerComplexity.Atlas2.Onset
#fromModule upper_ceil IntegerComplexity.Atlas.Defect
#fromModule R0399 IntegerComplexity.Atlas2.Onset
```

```text
IntegerComplexity.Atlas.Exponential.upper_ceil uses from AtlasReal.Lower: [IntegerComplexity.Atlas.Exponential.Kmax,
 IntegerComplexity.Atlas.Exponential.defect_iff,
 IntegerComplexity.Atlas.Exponential.indices,
 IntegerComplexity.Atlas.Exponential.stableDefect,
 IntegerComplexity.Atlas.Exponential.stableDefect._proof_1]
IntegerComplexity.Atlas.Exponential.upper_real uses from AtlasReal.Lower: [IntegerComplexity.Atlas.Exponential.Kmax,
 IntegerComplexity.Atlas.Exponential.defect_iff,
 IntegerComplexity.Atlas.Exponential.indices,
 IntegerComplexity.Atlas.Exponential.stableDefect,
 IntegerComplexity.Atlas.Exponential.stableDefect._proof_1]
IntegerComplexity.Atlas.Exponential.upper_pointwise uses from AtlasReal.Lower: [IntegerComplexity.Atlas.Exponential.Kmax,
 IntegerComplexity.Atlas.Exponential.defect_iff,
 IntegerComplexity.Atlas.Exponential.indices,
 IntegerComplexity.Atlas.Exponential.indices_bounded,
 IntegerComplexity.Atlas.Exponential.stableDefect,
 IntegerComplexity.Atlas.Exponential.stableDefect._proof_1]
IntegerComplexity.Atlas.Exponential.upper_ceil uses from IntegerComplexity.Atlas2.Onset: [IntegerComplexity.Atlas.DefectLe,
 IntegerComplexity.Atlas.DefectLe.prod,
 IntegerComplexity.Atlas.DefectLe.sum,
 IntegerComplexity.Atlas.DefectLe.sum._proof_1_1,
 IntegerComplexity.Atlas.pow_cancel]
IntegerComplexity.Atlas.Exponential.upper_ceil uses from IntegerComplexity.Atlas.Defect: [IntegerComplexity.Atlas.Reduced,
 IntegerComplexity.Atlas.distribute,
 IntegerComplexity.Atlas.distribute._proof_1_1,
 IntegerComplexity.Atlas.distribute._proof_1_2,
 IntegerComplexity.Atlas.gains,
 IntegerComplexity.Atlas.gains._proof_1_1,
 IntegerComplexity.Atlas.gains._proof_1_2,
 IntegerComplexity.Atlas.gains._proof_1_3,
 IntegerComplexity.Atlas.gains._proof_1_4,
 IntegerComplexity.Atlas.gains._proof_1_5,
 IntegerComplexity.Atlas.gap,
 IntegerComplexity.Atlas.gap._proof_1_1,
 IntegerComplexity.Atlas.reduced_factor,
 IntegerComplexity.Atlas.reduced_factor._proof_1_1,
 IntegerComplexity.Atlas.root,
 IntegerComplexity.Atlas.root._proof_1_1,
 IntegerComplexity.Atlas.root._proof_1_2,
 IntegerComplexity.Atlas.root._proof_1_3,
 IntegerComplexity.Atlas.root._proof_1_4,
 IntegerComplexity.Atlas.root._proof_1_5,
 IntegerComplexity.Atlas.root._proof_1_6,
 IntegerComplexity.Atlas.root._proof_1_7,
 IntegerComplexity.Atlas.root._proof_1_8,
 IntegerComplexity.Atlas.root._proof_1_9,
 IntegerComplexity.Atlas.three_mul,
 IntegerComplexity.Atlas.three_mul._proof_1_1,
 IntegerComplexity.Atlas.three_mul._proof_1_2,
 IntegerComplexity.Atlas.three_mul._proof_1_3]
IntegerComplexity.Atlas.Exponential.R0399 uses from IntegerComplexity.Atlas2.Onset: [IntegerComplexity.Atlas.pow_conv,
 IntegerComplexity.Atlas.pow_conv._proof_1_1,
 IntegerComplexity.Atlas.pow_conv._proof_1_2,
 IntegerComplexity.Atlas.pow_conv._proof_1_3,
 IntegerComplexity.Atlas.uniform_star,
 IntegerComplexity.Atlas.uniform_star._proof_1_1,
 IntegerComplexity.Atlas.uniform_star._proof_1_2,
 IntegerComplexity.Atlas.uniform_star._proof_1_3,
 IntegerComplexity.Atlas.uniform_star._proof_1_4,
 IntegerComplexity.Atlas.uniform_star._proof_1_5,
 IntegerComplexity.Atlas.uniform_star._proof_1_6,
 IntegerComplexity.Atlas.uniform_star._proof_1_7]
```
