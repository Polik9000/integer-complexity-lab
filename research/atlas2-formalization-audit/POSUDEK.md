# Atlas II D: nezávislá oponentura formalizace a nové horní meze (PR #34)

| | |
|---|---|
| Posuzovaný PR | #34, větev `research/atlas2-exponential-lean`, hlava `afaa260b3f3eb2186c1112396678a887c81560f2` |
| Srovnání | PR #32 `55a658676d225ed96fc865cfdc28e9222249f496` (opravený Atlas II), PR #33 `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` (matematická oponentura) |
| Oponent | Claude Code s týmem dílčích agentů (posudky v [`posudky/`](posudky/), protiověření v [`posudky/overeni/`](posudky/overeni/)) |
| Datum | 2026-12-26 až 2026-12-27 (UTC) |
| Prostředí | Lean 4.35.0 (`eb6cafb7`), Mathlib v4.35.0 (`56a00585`), 4 jádra Intel Xeon @ 2,30 GHz, 15 GB RAM, Linux 6.18.44 |

Nic jsem nemergoval a nikoho nekontaktoval. Soubory PR #34, PR #32 ani PR #33 jsem neměnil, stejně jako
`RESULTS.md`, `RESEARCH_LOG.md` a `BIBLIOGRAPHY.md`. Návrhy změn jsou v oddílech 11 a 14. Rozhodne o nich vedoucí
projektu.

## 0. Verdikt

1. **Obě hlavní věty PR #34 jsou správně formulovány a strojově dokázány.**
   - Dolní mez: $K^{\rm st}_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro všechna reálná $D\ge9$.
   - Horní mez: $K^{\rm st}_{\max}(D)\le4096(D+2)^2\,2^D$ pro všechna reálná $D\ge0$.

   Obě jsem vyslovil znovu ve vlastní Lean specifikaci, postavené jen na Mathlibu, a odvodil je z formalizace PR #34
   (21 výroků připnutých předem, oddíl 3). Důkazové termy PR #34 i mé reformulace přijalo jádro Lean
   (`leanchecker`, přehrání do prázdného prostředí) a čtyři další typové kontroly: `nanoda_lib`, `lean4lean`,
   `con-ron` a `con-leche`. Uzávěr axiomů je přesně `propext`, `Classical.choice`, `Quot.sound`. Doporučený status
   obou vět: **`FORMALLY VERIFIED`**. Pro reálné tvary (v `lean-real`) a pro reformulaci (v `lean-audit`) platí výhrada k umístění mimo `lean/`
   (oddíl 11).
2. **Nenašel jsem kritický ani závažný nález.** Nálezů je celkem 15: 11 drobných a 4 informativní (oddíl 10). Týkají se
   dokumentace, formulací pro článek a jednoho zděděného zastaralého řádku v `RESULTS.md`.
3. **Definice $C$, $K$, $\delta_{\rm st}$ a $K_{\max}$ v PR #34 odpovídají zadání.** Shodu jsem dokázal v Leanu: `cx = C`,
   `cstar = star`, `kst = K`, `dst = stableDefect`, `kmax = Kmax`. Technické hodnoty (nula, oříznuté odčítání, `sSup`
   prázdné nebo neomezené množiny) se do hlavních vět nedostanou.
4. **Důkaz horní meze je správný.** Text `UPPER.md` je ale jen zhuštěný průvodce formálním důkazem, ne samostatný
   důkaz pro recenzenta (oddíl 7).
5. **Horní mez opravdu nepoužívá klasifikační ani pokrývací věty.** To platí na úrovni konstant jádra (dvě nezávislé
   kontroly uzávěru). Bodová věta `upper_pointwise` a věta `attained_max` však zbytečně jdou přes starou hrubou mez
   `uniform_star` (není to klasifikační věta), což dokumentace neuvádí. Moje reformulace, i dosažení maxima pro **každé**
   $D\ge0$, se bez ní obejde.
6. **Původnost.**
   - Dolní mez a s ní neomezenost $K$ jsem v literatuře nenašel.
   - Explicitní horní mez pro $K$ v literatuře není. Altman ji uvádí jako otevřenou otázku.
   - Ze stroje Altmana (pokrývací věta a Lemma 6.1) však plyne **neexplicitní** mez $K\le G(\delta_{\rm st})$. Dva
     agenti to odvodili nezávisle na sobě.
   - Projekt měl už před PR #34 explicitní formální mez $K\le(3^{\lceil D\rceil+2})^{13}$ (`Atlas.uniform`, `uniform_star`) a
     explicitní meze tvaru $2^D$ krát polynom a logaritmus (R-0381/T0048, T0031), opřené o literaturu. Ty jsou pro
     $D\le60$ 34–315× menší než nová mez.

   Vůči publikované literatuře je tedy nová mez první explicitní. Vůči projektu nová není ani báze 2, ani explicitní
   konstanta. Novinkou PR #34 je mez bez dodatečného logaritmického činitele (asymptoticky o $\Theta(\log D)$ lepší,
   numericky až pro astronomická $D$), důkaz bez literatury a bez pokrývací věty, báze 2 místo dřívější formální
   $3^{13}$ a formalizace. Samotná existence omezení novinkou není (oddíl 8).
7. **PR #34 je s opravami PR #32 kompatibilní.** Technicky jde o čisté sloučení, plná kontrola sloučeného stromu
   prošla. Obsahově PR #34 už používá opravený koncový člen i reálný převod (oddíl 9).

## 1. Co bylo uděláno

| Část | Kde | Výsledek |
|---|---|---|
| Čisté sestavení a plná kontrola PR #34 v kopii `git archive afaa260` | oddíl 4 | `check.sh` exit 0 (60 s): 63 + 2115 úloh, 0 varování, 20/20 kontrol axiomů, 18 233 deklarací přehráno do prázdného jádra, `leanchecker` OK; log [`kontroly/jadro/vystupy/pr34-check-sh.txt`](kontroly/jadro/vystupy/pr34-check-sh.txt) |
| Nezávislá formulace obou vět v Leanu (vlastní definice, 21 předem připnutých výroků) | [`lean-audit/`](lean-audit/), oddíl 3 | vše dokázáno, `check.sh` exit 0 |
| Nezávislá jádra a negativní kontroly exportů | [`kontroly/jadro/`](kontroly/jadro/), oddíl 4 | 4 jádra přijala; všech 7 pozměněných exportů odmítlo každé jádro, na kterém byly spuštěny |
| Negativní kontroly ověřovacího řetězce PR #34 | [`kontroly/negativni/`](kontroly/negativni/), oddíl 5 | 6 podvržených variant, každou zachytí aspoň dvě vrstvy |
| Posudek vrstvy výroků dolní meze | [`posudky/dolni-definice.md`](posudky/dolni-definice.md) + [ověření](posudky/overeni/dolni-definice.md) | bez závady, nálezy F1–F3 drobné |
| Posudek aritmetického jádra dolní meze | [`posudky/dolni-jadro.md`](posudky/dolni-jadro.md) + [ověření](posudky/overeni/dolni-jadro.md) | bez závady; N2 drobný, N1 a N5–N7 formální, N3, N4, N8 informativní |
| Posudek horní meze a `UPPER.md`, numerika | [`posudky/horni-mez.md`](posudky/horni-mez.md) + [ověření](posudky/overeni/horni-mez.md), [`kontroly/horni/`](kontroly/horni/) | bez závady, 0 porušení na 160 374 965 optimálních součtech |
| Původnost a literatura | [`posudky/puvodnost.md`](posudky/puvodnost.md) + [ověření](posudky/overeni/puvodnost.md) | oddíl 8 |
| Kompatibilita s PR #32 | [`kontroly/pr32/`](kontroly/pr32/README.md) | čisté sloučení, plná kontrola sloučeného stromu prošla |

Každý dílčí posudek protiověřil samostatný agent. Ten nálezy zkoušel vyvrátit, a to vlastními skripty a vlastním
čtením zdrojů. Žádný nález nevyvrátil. U některých změnil závažnost nebo upřesnil čísla (oddíl 10). Hlavní výsledky,
tedy sestavení, `check.sh` obou projektů, externí jádra a numeriku horní meze, jsem po agentech spustil znovu sám.

## 2. Kontrolní seznam zadání

| # | Bod zadání | Verdikt | Opora |
|---|---|---|---|
| 1 | Shoda skutečných definic $C$, $K$, stabilního defektu a $K_{\max}$ se zadáním | **ano** | Lean: `cx_eq_C`, `cstar_eq_star`, `kst_eq_K`, `dst_eq`, `kmax_eq` (oddíl 3); `dolni-definice.md` bod 1. Konvence: $K^{\rm st}_{\max}$ v PR #34 i v auditu zahrnuje $m=1$ ($K(1)=1$), T0048 bere $n\ne1$. Na hlavní věty to vliv nemá: horní mez platí pro větší množinu, tedy i pro menší, a dolní mez má svědky $m>1$ (`lower_witnesses`, `kmax_attained_big`) |
| 2 | Kvantifikátory a neprázdnost předpokladů | **ano** | `real_R`, `theorem_R`, `exponential_family` mají $\exists a,b,k_0$ před $\forall k$. Předpoklady jsou splnitelné (konkrétní instance). `R0399` není prázdný, protože sám implikuje neprázdnost a omezenost množiny indexů. Pinned `adm_nonempty`, `adm_bdd` |
| 3 | Výrok pro libovolný počet semínek | **ano**, pro $r\ge2$ | `theorem_R`/`real_R` pro libovolný neprázdný seznam `qs` (opakování a nesoudělnost se nevyžadují); pinned `seeds` pro `q : Fin r → ℕ`, $r\ge2$. Případ $r=1$ nevyslovuje PR #34 ani audit |
| 4 | Přenosy, výpůjčky, opravený koncový člen | **ano** | žádný předpoklad o absenci přenosů. `no_carry` a `borrow` se dokazují z rozpočtu. Koncový člen počítá $s(y_p)$ i pro prázdný zbytek (`DChain.last`, `loss [] = 0`). Regrese kóduje protipříklad PR #33 ($5<6\le7$) a jádrem ověřená instance splňuje i `Separated` (`dolni-jadro.md`, ověření) |
| 5 | Existence a dosažení maxima | **ano**, silněji | PR #34 `attained_max` pro $D\ge9$ (přes `uniform_star`). Audit `kmax_attained`: maximum existuje a je dosaženo pro **každé** $D\ge0$, omezenost plyne z nové horní meze. `kmax_attained_big` dává maximizér $m>1$ pro $D\ge9$ |
| 6 | Důkaz nové horní meze pomocí optimálních výrazů | **správný** | `horni-mez.md` oddíl 2 krok po kroku. Numerika: 0 porušení `gains`, `tight_sum_small`, `sum_bridge`, `large_addition` na všech optimálních součtech $\le3^{18}$. Přehrání indukce pro $n\le2\cdot10^5$ |
| 7 | Nezávislost horní meze na dřívějších klasifikačních větách | **ano**, s výhradou | uzávěr `upper_integer`: 2182 konstant, z toho 275 v `IntegerComplexity`, z 11 modulů. Žádný modul dolní meze ani katalogů (T0031/T0048, AZ, Altman). Výhrada: `upper_pointwise` a `attained_max` jdou přes `uniform_star` (nález A2) |
| 8 | Kompatibilita s opravami PR #32 | **ano** | `kontroly/pr32/README.md`: čistá aplikace na `55a6586`, `check.sh` a `leanchecker --fresh` na sloučeném stromu prošly, pytest 241 passed |
| 9 | Vlastní nezávislá formulace v Leanu a odvození z PR #34 | **hotovo** | `lean-audit/`, 21 výroků, oddíl 3 |
| 10 | Čisté sestavení `lean` a `lean-real` | **prošlo** | oddíl 4 |
| 11 | Audit uzávěru axiomů | **prošlo** | přesně 3 standardní axiomy (PR #34: 20 cílů + `final_step_chain` s přesně dvěma; audit: 21/21) |
| 12 | Kontrola jádrem | **prošlo** | `leanchecker`, `leanchecker --fresh`, přehrání do prázdného prostředí (18 233 a 18 585 deklarací) |
| 13 | Negativní kontroly | **prošlo** | oddíl 5 |
| 14 | Nezávislé ověřovače důkazových termů | **použity** | `nanoda_lib`, `lean4lean` (obojí přeloženo z připnutých zdrojů), `con-ron`, `con-leche` |
| 15 | Matematický důkaz v `UPPER.md` | **správný, neúplný jako text** | oddíl 7 |
| 16 | Originalita nového přístupu | **střední** | oddíl 8 |
| 17 | Samostatná větev a PR s českým posudkem, kontrolním kódem a doporučením pro článek; nic nemergovat, nikoho nekontaktovat, neměnit původní výzkum | **ano** | větev `research/atlas2-formalization-audit`, samostatný PR proti `research/atlas2-exponential-lean` (nemerguji); doporučení pro článek v oddílu 12; mimo `research/atlas2-formalization-audit/` se nemění žádný soubor (`git diff --name-only afaa260 HEAD` mimo tento adresář je prázdný) |

## 3. Nezávislá formulace v Leanu (`lean-audit/`)

**Postup.** Nejdřív jsem napsal vlastní definice a znění 21 výroků. Commit `93fbdbe` obsahuje z Lean zdrojů jen
`Spec.lean`, `Imports.lean` (importuje jen Mathlib) a `Pinned.lean`, dále konfiguraci projektu. Vznikl dřív než
jakýkoli důkaz. Zmrazeny jsou `Spec.lean` a `Pinned.lean` (SHA-256 kontroluje `check.sh`). Důkazy (`Bridge.lean`, `Main.lean`) vznikly až potom. Žádný zmrazený výrok nebylo nutné měnit.

**Definice** (`AtlasAudit/Spec.lean`, importuje jen Mathlib):
- vlastní syntax `Tm` z `1`, `+`, `*`;
- $\mathrm{cx}(n)=\inf\{k:\exists e,\ \mathrm{val}(e)=n,\ \mathrm{ones}(e)=k\}$;
- $L_j(m)=\mathrm{cx}(3^jm)-3j$ v $\mathbb Z$, bez oříznutého odčítání;
- $C_*(m)=\inf_jL_j(m)$ v $\mathbb Z$;
- $K(m)=\min\{j:L_j(m)=C_*(m)\}$;
- $\delta_{\rm st}(m)=C_*(m)-3\log_3m$ (`Real.logb`);
- $K_{\max}(D)=\sup\{K(m):m>0,\ \delta_{\rm st}(m)\le D\}$ jako `sSup` v $\mathbb R$.

Z PR #34 se nepřebírá nic: ani `Classical.choose` v `C`, ani $L$ v $\mathbb N$, ani `indices` jako množina reálných čísel.

**Hlavní připnuté výroky** (doslova z `scripts/Pinned.lean`):

```lean
-- dolní mez, celočíselné dolní celé ⌊D/3⌋ : ℤ a zpow (bez oříznutého odčítání)
example : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ kmax D := main_lower
example : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (D / 3 - 2) ≤ kmax D := main_lower_rpow
example : ∀ D : ℝ, 9 ≤ D → ∀ X : ℕ, ∃ m : ℕ, X ≤ m ∧ 1 < m ∧ dst m ≤ D ∧
    (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ (kst m : ℝ) := lower_witnesses
-- horní mez, bodově (bez suprema) i pro supremum
example : ∀ D : ℝ, 0 ≤ D → ∀ m : ℕ, 0 < m → dst m ≤ D →
    (kst m : ℝ) ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := upper_all
example : ∀ m : ℕ, 0 < m →
    (kst m : ℝ) ≤ 4096 * (dst m + 2) ^ 2 * (2 : ℝ) ^ (dst m) := upper_point
example : ∀ D : ℝ, 0 ≤ D → kmax D ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := main_upper
-- maximum existuje a je dosaženo pro každé D ≥ 0
example : ∀ D : ℝ, 0 ≤ D → ∃ m : ℕ, 0 < m ∧ dst m ≤ D ∧
    (∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m) ∧ kmax D = (kst m : ℝ) := kmax_attained
-- libovolný počet r ≥ 2 semínek
example : ∀ (r : ℕ) (hr : 2 ≤ r) (n : ℕ), 0 < n → ∀ q : Fin r → ℕ, (∀ i, 0 < q i) →
    ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k : ℕ, k₀ ≤ k →
      n * ∏ i, q i ≤ kst (3 ^ k * a + b) ∧
      dst (3 ^ k * a + b) ≤ (q ⟨0, by omega⟩ : ℝ) + ∑ i, (q i : ℝ) + n + 1 := seeds
```

Dále jsou připnuty ekvivalence definic s PR #34 a kontroly smysluplnosti: `small_values` ($\mathrm{cx}(1)=1$,
$C_*(1)=0$, $K(1)=1$, $\delta_{\rm st}(1)=0$), `dst_nonneg`, `dst_le_iff`, `kst_le_iff`, `adm_neg`, `adm_nonempty` a
`adm_bdd`.

**Návrh nezávislosti.** Ověřuje ho mechanicky `scripts/Closure.lean` na úplném uzávěru každého výroku.
- `upper_all` plyne z celočíselné `upper_integer` (rozpočet $E=\lceil D\rceil$) a z vlastní reálné aritmetiky.
- Omezenost `adm_bdd` plyne z `upper_all`.
- Věty o supremu plynou z vlastních bodových vět přes `le_csSup`, `csSup_le` a `Nat.sSup_mem`.
- Žádný výrok kromě `kmax_eq` nedosáhne `Kmax`, `indices`, `indices_bounded`, `R0399`, `attained_max`,
  `upper_real`, `upper_pointwise`, `uniform_star` ani `pow_conv`.
- Těžkou kombinatoriku (`exponential_family`, `real_R`, `upper_integer`, `stabilizes_iff`) audit přebírá a znovu
  nedokazuje. Nezávislost se týká vrstvy definic, výroků, reálné aritmetiky a suprema.

**Výsledek** (`bash lean-audit/scripts/check.sh`, 2026-12-27, exit 0, 75 s): `check.sh` prošel všemi kroky.

1. SHA-256 zmrazených souborů sedí.
2. Zakázané konstrukce ve zdrojích se nenašly.
3. Sestavení má 2121 úloh a 0 varování.
4. Všech 21 výroků má přesně `[propext, Classical.choice, Quot.sound]`.
5. Výsledky uzávěru:
   - 5 modulů, 88 vět, 18 585 dosažitelných konstant;
   - kontroly nezávislosti 21/21;
   - přehrání do prázdného jádra: 18 585 deklarací souhlasí.
6. `AxiomCheck` hlásí 21/21 OK.
7. Čtyři pozměněné výroky byly odmítnuty, každý právě jednou chybou „type mismatch“: 4095 místo 4096,
   $\lfloor D/3\rfloor$ místo $\lfloor D/3\rfloor-1$, $K+1$, báze $3/2$.
8. `leanchecker` prošel.

Replikace z čistého stromu (`git archive` commitu `e1adcd5` do prázdného adresáře, `lake exe cache get`, `check.sh`) prošla
stejně, za 92 s, viz `lean-audit/logy/replikace-e1adcd5.txt`. Externí jádra viz oddíl 4, záměny definic viz oddíl 5.

## 4. Sestavení, axiomy a kontrola jádrem

| Kontrola | PR #34 (`git archive afaa260`) | `lean-audit` |
|---|---|---|
| Sestavení | `lean` 63 úloh, `lean-real` 2115 úloh, 0 varování | 2121 úloh, 0 varování |
| `#print axioms` / `AxiomCheck` s přesným seznamem | 20/20 + `final_step_chain` přesně `[propext, Quot.sound]` | 21/21 |
| Uzávěr a přehrání do prázdného jádra | 16 modulů, 482 vět, 18 233 konstant, vše souhlasí | 5 modulů, 88 vět, 18 585 konstant, vše souhlasí |
| `leanchecker` | OK; `--fresh IntegerComplexity` OK na sloučeném stromu s PR #32 (124 s) | OK; `--fresh AtlasAudit` OK (222 s) |
| `nanoda_lib` (Rust, připnutý zdroj) | 18 600 deklarací přijato | 19 009 přijato |
| `lean4lean` (Lean, připnutý zdroj) | 17 357 přijato | 17 759 přijato |
| `con-ron`, `con-leche` (distribuce toolchainu) | 17 360 přijato | 17 762 přijato |
| Pozměněné exporty (důkaz → `Sort 0`, literál 9→10, prohozené `≤`) | odmítnuty všemi čtyřmi jádry | odmítnuty všemi čtyřmi jádry |

Hashe stromů PR #34 souhlasí s `VERIFICATION.md`. Strom `lean` je `4823826c…`, blob `AxiomCheck` je `3b12f520…`.
Podrobnosti a příkazy jsou v [`kontroly/jadro/README.md`](kontroly/jadro/README.md). Exporty mají asi 90 MB a do
repozitáře se nedávají (SHA-256 viz výstupy).

## 5. Negativní kontroly

**Ověřovací řetězec PR #34** ([`kontroly/negativni/`](kontroly/negativni/README.md)). Do kopií PR #34 jsem podvrhl
šest chyb a spustil každou vrstvu `lean-real/scripts/check.sh` zvlášť:

| Podvrh | Kde | Zachytí |
|---|---|---|
| (a) teorém `False` přidaný s `debug.skipKernelTC` (`bogus` bez axiomů, `bogus3` s „vypůjčenými“ axiomy), z něj `upper_real` a spor s `R0399` | `lean-real` | přehrání v `Closure.lean`, `leanchecker`, `check.sh`, `AxiomCheck` jen u `bogus` |
| (a2) totéž, jen nenápadný `bogus3` | `lean-real` | přehrání v `Closure.lean`, `leanchecker`, `check.sh`, `nanoda_lib`, `con-ron`, `con-leche`; **`AxiomCheck` ne** |
| (b) nový `axiom FaultyAssumption : False` použitý v `upper_real` | `lean-real` | `Closure.lean` (nový axiom), `AxiomCheck`, `check.sh` |
| (b2) totéž v modulu mimo prefix `Exponential`, použito v `upper_integer` | `lean` | `Closure.lean` (množina axiomů), `AxiomCheck`, `check.sh` |
| (c) `sorry` v `upper_real` | `lean-real` | `Closure.lean`, `AxiomCheck`, `check.sh` |
| (c2) `sorry` v `exponential_family` | `lean` | `Closure.lean`, `AxiomCheck` (5 cílů), `check.sh` |

Poučení:
- Samotné `#print axioms` a seznam povolených axiomů **nestačí** proti deklaracím vloženým bez kontroly jádrem,
  jejichž term jen zmiňuje povolené axiomy (varianta a2). Proti nim pomáhá jen přehrání jádrem (`Closure.lean`,
  `leanchecker`) nebo externí jádro.
- `leanchecker` naopak deklarované axiomy a `sorryAx` přijme, protože jsou to platné deklarace. Ty zachytí jen
  kontrola množiny axiomů.

Řetězec PR #34 kombinuje obojí a zachytil všech šest podvrhů. Statický zákaz `set_option`/`debug.`/`skipKernelTC`
(jako v `lean-audit/scripts/check.sh`, krok 2) by byl levná třetí vrstva.

**Připnutí výroků a definic.**
- 4 mutace výroků v `Pinned.lean` (`check.sh` auditu) byly odmítnuty. Dále bylo odmítnuto 6 + 5 mutací výroků
  PR #34 (`Targets.lean`) v posudku `dolni-definice.md` a v jeho ověření.
- Čtyři záměny definic ve `Spec.lean` rozbijí sestavení `Bridge.lean`: cena násobení $+1$, $L_j$ bez $-3j$,
  $K_{\max}$ podle velikosti $m\le D$ místo defektu, $\log_2$ místo $\log_3$. Ekvivalence tedy na definicích
  skutečně závisí.
- Důkaz přes `native_decide` přidá pomocný axiom `…native_decide.ax_1_1`, který zachytí každá kontrola s přesným
  seznamem axiomů.

**Externí jádra.**
- Pozměněné exporty `R0399` a `main_lower` odmítla všechna čtyři jádra. Pozměněnou hodnotu v `cx_eq_C` odmítly
  `nanoda_lib` a `lean4lean`, na kterých byla spuštěna.
- Teorém přidaný s `skipKernelTC` odmítnou `leanchecker`, `nanoda_lib` i `lean4lean`.
- Export s nepovoleným axiomem (`AxiomCtl.myAx`) a `sorryAx` odmítne `nanoda_lib`, který ohlásí první nepovolený
  axiom (`myAx`). Skript vypíše oba.

## 6. Dolní mez R-0399

Oba dílčí posudky a jejich protiověření se shodují: **vrstva výroků i aritmetické jádro jsou v pořádku.**

- *Definice a převod na reálné $D$.*
  - Přirozené dolní celé a oříznuté odčítání v `R0399` ($3^{\lfloor D/3\rfloor_+-1}$) se pro $D\ge9$ rovná
    $3^{\lfloor D/3\rfloor-1}$. Audit to dokazuje i nezávisle se `zpow`.
  - `continuous_lower` dává $3^{D/3-2}$, tedy převod opravený podle PR #33.
  - Vyvrácený tvar $2^{0{,}528D-2{,}65}$ v Leanu selže pro $D=11{,}9$.
- *Libovolný počet semínek.*
  - `Seed` vyžaduje jen $0<k$, $3\nmid c$ a minimum z Lemmatu R.
  - `Part` dělí pozice v seznamu, takže povoluje opakované hodnoty.
  - `constants_eq` dokazuje shodu konstant s článkem pro obecné $r$.
  - Rozpočet $2q_1+\sum_{k\ge2}q_k+n+1$ i $h=nq_1\prod q_k$ odpovídají HLAVY.md.
- *Koncový člen, přenosy, výpůjčky.* Viz bod 4 kontrolního seznamu. Protiověření ověřilo regresi pro 4664 dvojic
  úrovní. Napsalo také vlastní větu kontrolovanou jádrem: při úrovních $(4488,1496)$ platí všechny předpoklady
  `N_recurrence` včetně `Separated`, a zkrácená varianta přesto selže ($5<6$).
- *Konstanty.* $\Gamma_0=1001$, $5107$ a $41128$ souhlasí s textovými vzorci ZAROVNANI. Jádro hodnoty ověřilo přes
  `decide +kernel` a pozměněné odmítlo.
- *Rozdíl formální a ruční cesty* (nálezy A4, A5). Hlavní věta jde cestou CC → `Route` → `Flow` → `theorem_N` →
  `theorem_Z`. Rozhraní v řeči článku (`N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows`) jsou z ní odvozené
  důsledky a v uzávěru `R0399` (17 219 konstant) neleží. Kroky 3, 5, 6 ručního důkazu a Věta C′ formalizovány
  nejsou. Jádro tedy ověřilo výroky se stejnými konstantami, ne mezikroky ručního důkazu.

## 7. Horní mez a `UPPER.md`

**Formální výsledek.**
- `upper_integer` (Packing.lean:186): $n>0$, $3^{C_*(n)}\le3^Dn^3$, $D\in\mathbb N$ $\Rightarrow$
  $K(n)\le\mathrm{envelope}(D)=2^{D+1}\cdot2(24(D+2)\cdot12D+1)$.
- `envelope_bound`: $\mathrm{envelope}(\lceil D\rceil)\le4096(D+2)^2\,2^D$.

Protiověření nerovnost přepočítalo přesně v racionálních číslech pro všechny limity $D\to(k-1)^+$, $k\le3000$.
Supremum podílu je $0{,}5625$, rezerva je tedy aspoň $1{,}78$. Audit tuto aritmetiku dokazuje znovu vlastní větou
`envelope_le`.

**Matematický důkaz.** Krok po kroku ho prošli agent posudku a nezávisle agent protiověření (záznamy v
`posudky/horni-mez.md` a v ověření). Jejich závěry jsem kontroloval proti zdrojům Lean a `UPPER.md`. Žádná
nepravdivá věta v `UPPER.md` není. Klíčové kroky:
1. Nerovnost `gains` $9n^3\le8\cdot3^{C(x)}y^3$ pro $0<x\le y$, $x+y\ge4$. Optimalitu nepotřebuje a $9/8$ je ostré
   v $n=4=2+2$.
2. Odhad $(9/8)^6\ge2$, tedy $531441\ge524288$.
3. `large_addition` s prahem $y\ge12d$, kde $d=D+2$.
4. Z cen plyne $j\le D+1$ (ve skutečnosti dokonce $j\le D$) a $t\le12D$.
5. Strom `Pack` dává $s(n)\le2^j\cdot2(L+1)$.
6. Odhad dělitelnosti redukovaného $n$ přes výpůjčku `sum_bridge`.
7. Redukovanost $3^{K(m)}m$ plyne z minimality $K$.

Numericky prošlo bez jediného porušení:
- všech 160 374 965 optimálních součtů $n=x+y\le3^{18}$;
- přehrání indukce `estimate` pro $n\le2\cdot10^5$ dvěma politikami rozkladu (362 433 a 320 291 dvojic).

Samotnou horní mez numericky testovat nelze: celočíselná obálka je pro $m\ne3^k$ aspoň $\mathrm{envelope}(1)=6920$
a reálná mez je vždy aspoň $4096\cdot2^2=16\,384$, kdežto tabulka do $3^{18}$ vidí jen $K_{\rm obs}\le6$.

**Hodnocení textu.** Jako průvodce kontrolovanou formalizací je text dobrý. Jako samostatný důkaz pro článek ne.
Chybí:
- znění hlavního lemmatu `Estimate` (čtyři položky, předpoklad `DefectLe n D`);
- důkazy `gains`, `tight_sum_small` a výpůjčky;
- zdůvodnění, proč činitel redukovaného součinu není 3;
- vysvětlení, že $j$ počítá velké součty v celém stromu, nikoli hloubku výrazu;
- přesné předpoklady (které kroky optimalitu nepotřebují).

Text také tvrdí, že důkaz je ve dvou souborech, ale uzávěr zasahuje 11 modulů. Odhad rozsahu doplněného důkazu
je 3–4 strany. Riziko je v čitelnosti, ne ve správnosti. Status textu: po doplnění `PROVEN`. Výsledek je už nyní
`FORMALLY VERIFIED`.

**Postavení meze** (opravená čísla z protiověření, podle `research/atlas2/T0048-K-upper/README.md:133,188` a
`RESULTS.md:133`):

| Srovnání | Poměr nové meze ke staré | Nová mez menší až pro |
|---|---|---|
| T0048 Věta 1 (R-0381): $P(D)(2^D+10{,}1D)+15{,}7D$ | 240 pro $D=0$; 34,5–165 pro celá $1\le D\le60$ (minimum 33,6 pro $D\approx1{,}58$) | $\log_2(D+2)>1613$ |
| zostřená T0048: $0{,}525P(D)(2^D+10{,}1D)+77{,}1D$ | 458 pro $D=0$; 63–315 pro celá $1\le D\le60$ (minimum 61,1 pro $D\approx1{,}50$) | $\log_2(D+2)>3078$ |
| T0031 Důsledek 3: $\approx9{,}33D\,2^DP(D)$ | menší | od $D\approx18$ |

Mez je tedy numericky slabší než meze opřené o literaturu (T0048) a asymptoticky o činitel $\Theta(\log D)$ silnější.
Na rozdíl od nich je bez literatury a formálně ověřená. Konstantu lze uvnitř téže metody snížit:
- činitel 2 z $j\le D$;
- činitel 1,26 z $t\le\lfloor6D\log_23\rfloor$;
- asymptoticky asi 72 z užší šířky listu (neověřený ruční odhad).

Řád $(D+2)^2\,2^D$ se tím nezmění. Mezera k dolní mezi zůstává v bázi: $2$ proti $3^{1/3}\approx1{,}442$.

## 8. Původnost

Podklady: [`posudky/puvodnost.md`](posudky/puvodnost.md) a jeho protiověření. Agent protiověření sám otevřel
arXiv:1606.03635v2, 1310.2894v2, 1207.4841v1, 2111.00671v6 a 2611.37265v1 a zkontroloval 18 citovaných míst (seznam v
ověření, O-7). Všechna sedí.

- **Dolní mez (D).** Exponenciální dolní mez, ani pouhou neomezenost $K$, jsem v literatuře nenašel. Altman se na
  neomezenost výslovně ptá (arXiv:1606.03635v2, Question 2.5; Integers 18 (2018) A45, Question 2). Rodiny
  z práce Altmana a Ariase de Reyny (arXiv:2111.00671v6, Cor. 5.4, 5.5) mají $K(N)\le K(b)$, velké $K$ tedy nedávají.
  Výsledek se **jeví jako nový**. Je to výsledek hledání, `OBSERVATION`: nejbližší status podle CLAUDE.md §4, kde
  daty jsou výsledky rešerše. Dílčí posudky tu místy píší `UNVERIFIED`; sjednocuji na `OBSERVATION`.
  - *Riziko priority:* Altman a Arias de Reyna ohlašují práci „The Complexity of $q3^k+r$“ (in preparation,
    2111.00671v6, s. 38). Svědci R-0399 mají přesně tvar $3^kA+b$. Ke dni 2026-12-27 tato práce na arXivu není.
- **Horní mez (H).** Explicitní horní mez $K$ v literatuře není. Altman (1606.03635v2, s. 8): „Although we have now
  given a means to compute K(n), we have not provided any explicit upper bound on it.“ Následuje Question 2.5:
  „What is an explicit upper bound on K(n), or on ∆(n)?“ Disertace 2014 obsahuje Question 5.1.11 a 6.5.1.
  - **Neexplicitní stejnoměrná mez ale plyne z Altmana.** Pro $K(n)>0$ je $3^{K}n$ vůdce a
    $\delta(3^Kn)=\delta_{\rm st}(n)$. Leží tedy v $B_r$ pro $r>\delta_{\rm st}(n)$ a reprezentuje ho některé $f$
    z konečného pokrytí $S_r$ (1310.2894v2, Thm 4.10). Lemma 6.1 (1606.03635v2, s. 22) pak dává
    $K(n)\le v_3(3^Kn)\le V(f)\le\max_{S_r}V$.
  - Mez je vyčíslitelná, ale neexplicitní: koeficienty v $S_r$ Altman neomezuje. Odvození je v `puvodnost.md` §3.2.
    Agent protiověření ho zopakoval z vlastního čtení důkazů a zjednodušil: algoritmus 8 není potřeba. Návrh
    statusu: `PROVEN` vůči `LITERATURE` (Thm 4.10, Lemma 6.1), až vedoucí argument přijme do výzkumných záznamů a
    kontrola obou míst bude zapsána v `BIBLIOGRAPHY.md` (pravidlo 6). `puvodnost.md` ho zatím vede jako `UNVERIFIED`.
  - **V projektu** existovala už před PR #34 explicitní formální mez. `Atlas.uniform` (`Atlas/Defect.lean:241`,
    commit `ca3e592`, 2026-12-23) dává $K(n)\le(3^D)^{13}$ za předpokladu $3^k\le n$, $C(n)\le3k+D$, tedy pro
    obyčejnou složitost. `uniform_star` (`Atlas2/Onset.lean:61`, commit `5b2f4a7`, 2026-12-23) dává totéž s $C_*(n)$
    místo $C(n)$. V proměnné reálného $\delta_{\rm st}\le D$ z toho plyne $K\le(3^{\lceil D\rceil+2})^{13}$
    (`indices_bounded`, `lean-real/AtlasReal/Lower.lean:70`), tedy zhruba $2^{20{,}6(D+3)}$. Obě věty používají
    stejnou kostru indukce přes optimální výraz a jsou bez klasifikací.
  - Skutečná novost (H): vůči literatuře explicitní tvar vůbec. Vůči projektu mez bez logaritmického činitele navíc
    (R-0381/T0048 a T0031 mají také tvar $2^D$ krát polynom a logaritmus s explicitními konstantami), důkaz bez
    literatury, pokrývací věty a katalogů, báze 2 místo formální $3^{13}$ a formalizace.
    Novým prvkem metody jsou dvě oddělené ceny (`Score` s exponenty $D+2$ a $6$) a
    strom `Pack`. Je to bodová, induktivní varianta Altmanovy metody nízkodefektních polynomů (multilineární
    polynomy stupně $\le\lfloor r\rfloor$ mají nejvýše $2^{\lfloor r\rfloor}$ monomů). Tvar
    $2^{\delta+O(\log\delta)}$ se tedy dal čekat. Projekt ho už měl v R-0356/R-0358, opřený o literaturu.
  - Originalitu přístupu hodnotím jako **střední**. Je to čistá, elementární a formalizovatelná metoda, ne nové
    paradigma.
  - *Souvislost:* P. Masierak, arXiv:2611.37265v1 (2026) dokazuje efektivní stabilizaci nejkratších adičních
    řetězců při zdvojování. Používá stejnou myšlenku rozvinutí do $\le2^f$ listů a mezi pro přenosy. Mez tam ale
    závisí na $\log n$ a týká se adičních řetězců, ne složitosti s násobením.
- **Formalizace.** Dřívější formalizace složitosti celých čísel (Lean) pokrývají jen základy. Stabilizaci a $K$
  neformalizuje žádná nalezená práce. Pro článek doporučuji formulaci „první nám známá formalizace výsledků o délce
  stabilizace“. Neformulovat ji jako „první explicitní mez pro $K$ v Leanu“, protože ta je v projektu starší.
- **Meze rešerše.** Zdroje: arXiv API, OpenAlex a web. Semantic Scholar vracel 429, zbMATH 502, Google Scholar ani
  MathSciNet nebyly k dispozici. Číslování vět v časopiseckých verzích není ověřeno. Závěr „nenalezeno“ má sílu jen
  výsledku hledání.

## 9. Kompatibilita s PR #32 a PR #33

Podle [`kontroly/pr32/README.md`](kontroly/pr32/README.md):
- Diff `lean*` z PR #34 se čistě aplikuje na `55a6586`. `git merge-tree` je bez konfliktu, množiny souborů jsou
  disjunktní.
- `check.sh` na sloučeném stromu prošel: 63 + 2115 úloh, 0 varování, 20/20, 18 233 přehraných deklarací.
  `leanchecker --fresh IntegerComplexity` prošel za 124 s, pytest 241 passed.
- Ze změn Lean v PR #32 leží v importním uzávěru jen `Cubic.lean`, a ten má změněné jen komentáře.
- Obsah sedí: koncový člen $p+1$ s `loss [] = 0`, regrese odpovídá protipříkladu PR #33, $\Gamma_0=1001$,
  celočíselné dolní celé, `Kmax` $=K^{\rm st}_{\max}$.

Otevřené zůstávají jen evidenční body:
- zastaralý řádek `RESULTS.md` (A3);
- značení $K_{\max}$ proti $K^{\rm st}_{\max}$ (A12);
- pořadí sloučení. PR #34 míří do `research/loop`, tedy do větve PR #32, a ta míří do `main`.

## 10. Nálezy

Závažnost: kritická (hlavní tvrzení neplatí) / závažná (chybné dokumentované tvrzení, hlavní výsledky platí) /
drobná / info. **Kritické a závažné: žádné.** Sloupec „Zdroj, ověření“ uvádí verdikt protiověření.

Závažnosti dílčích posudků (minor, nit, info) převádím jednotně: **drobná** znamená, že doporučuji změnit dokumentaci
nebo text článku; **info** znamená, že změna je volitelná nebo jen kosmetická. Proto se u A4, A8, A9 a A12 označení
liší od dílčích posudků; původní označení je uvedeno v posledním sloupci.

| ID | Závažnost | Nález | Doporučení | Zdroj, ověření |
|---|---|---|---|---|
| A1 | drobná | `Targets.lean:23-25` připíná horní mez jen ve tvaru `Kmax D ≤ …`. Pro neomezenou množinu by platil prázdně (`sSup` = 0). Bodový tvar se 4096 není připnut, existuje jen `upper_pointwise` v log-tvaru. Obsah je dokázán (`csSup_le` potřebuje mez pro každý prvek). | Připnout a v článku vyslovit bodově: $\delta_{\rm st}(m)\le D\Rightarrow K(m)\le4096(D+2)^22^D$. Audit to dělá (`upper_all`, `upper_point`). | F1, H2; potvrzeno |
| A2 | drobná | `upper_pointwise` a `attained_max` jdou přes `indices_bounded` → `uniform_star` (stará mez $3^{13(\lceil D\rceil+2)}$). `UPPER.md` to zmiňuje jen u dolní meze. Není to klasifikace a nezávislost na dolní mezi zůstává. | Doplnit větu do `UPPER.md`, nebo převzít přímý důkaz: `kontroly/horni/UpperPointwiseDirect.lean`, resp. `adm_bdd`/`kmax_attained` v auditu, kde je maximum dosaženo pro každé $D\ge0$. | F2, H8; potvrzeno |
| A3 | drobná | `RESULTS.md` na `afaa260` (zděděno z `ec0eee3`, PR #34 ho nemění) má na ř. 137 (R-0385) a 151 (R-0399) vyvrácený převod $2^{0{,}528D-2{,}65}$ a na ř. 151 „r ≥ 3 not formalized“. | Při sloučení převzít znění R-0385 a R-0399 z PR #32 (ř. 140 a 154) a status aktualizovat podle oddílu 11, až to vedoucí schválí. | F3; potvrzeno |
| A4 | drobná (podle ověření jen formální) | Rozhraní `N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows`, `unshift` a regresní věty nejsou v uzávěru `R0399`. Hlavní věta stojí na silnějším `theorem_N`/`theorem_Z`. REPORT ř. 174 to částečně říká. | V článku a REPORT výslovně uvést, že rozhraní jsou ověřené důsledky v notaci článku. | N1 (ověření: nit); potvrzeno |
| A5 | drobná | Formální důkaz Věty Z a (N\*) nesleduje kroky 3, 5, 6 ručního důkazu (atomy, shluky, Lemma B, C) ani Větu C′. | V článku buď podat formální cestu (řez s rozpočtem $<2v$, `addend`, `compare_windows`, `gain*`), nebo mezikroky ručního důkazu označit jako ručně kontrolované. | N2; potvrzeno |
| A6 | drobná | `UPPER.md` není samostatný důkaz, chybějící části viz oddíl 7. Tvrdí „dva soubory“, uzávěr má 11 modulů. Neuvádí, které kroky optimalitu nepotřebují. | Pro článek sepsat úplný důkaz `Estimate` (3–4 strany). | H10; potvrzeno |
| A7 | drobná | Srovnání se staršími mezemi je v `UPPER.md` jen „může být větší“. Ve skutečnosti je nová mez 34–165× větší než T0048 Věta 1 pro $1\le D\le60$ (240× pro $D=0$) a 63–315× větší než zostřená T0048. Průsečíky jsou $\log_2(D+2)\approx1613$, resp. 3078. | Uvést tabulku z oddílu 7. | H9 + ověření (čísla opravena) |
| A8 | info | Z cen plyne přímo $j\le D$, Lean používá $j\le D+1$. Dále $t\le\lfloor6D\log_23\rfloor$ místo $12D$. Konstanta 4096 jde snížit. | Volitelné zlepšení konstanty. | H5 (ověření: minor); potvrzeno, změna je volitelná |
| A9 | drobná | Neexplicitní stejnoměrná mez $K\le G(\delta_{\rm st})$ plyne z Altmana 2018 (pokrytí + vůdce + Lemma 6.1). `UPPER.md` ani REPORT necitují Lemma 6.1 ani Question 2.5. | V článku přiznat kvalitativní mez Altmanovu stroji. Za nové prohlásit explicitní tvar, důkaz bez pokrytí a formalizaci. Doplnit citace. | O-2 (info); potvrzeno, vyžaduje změnu textu článku |
| A10 | drobná | Explicitní formální mez $K\le(3^D)^{13}$ existovala v projektu už před PR #34 (`Atlas.uniform`, `ca3e592`; v proměnné $\delta_{\rm st}$ `uniform_star`, `5b2f4a7`). | Netvrdit, že PR #34 dává první explicitní nebo formální mez $K$ v projektu. Novinkou proti formální mezi je báze 2, proti mezím T0048/T0031 chybějící logaritmický činitel a nezávislost na literatuře. | ověření O-8 (přehlédnuto v posudku) |
| A11 | drobná | Riziko priority: ohlášená práce Altman–Arias de Reyna o $q3^k+r$. | Zmínit v článku. Případný dotaz autorům je rozhodnutí vedoucího (CLAUDE.md pravidlo 10). | O-4, O-5; potvrzeno |
| A12 | drobná | Značení: PR #34 píše $K_{\max}$/`Kmax`, PR #32 a #33 doporučují $K^{\rm st}_{\max}$. Význam je v PR #34 správný. | V článku a `RESULTS.md` používat $K^{\rm st}_{\max}$. | N7 (nit), I7 (info); potvrzeno, vyžaduje změnu značení |
| A13 | info | `theorem_R` je existenční v úrovních, HLAVY formuluje Větu R pro každou volbu splňující (L1)–(L3). Univerzální verzi dává `R_at` s předpoklady. Ověření dodává, že (L1) má v HLAVY explicitní práh, neexplicitní jsou jen (L2) a $k$. | V článku formulovat Větu R jako existenci úrovní, nebo citovat `R_at`. | I5; potvrzeno s upřesněním |
| A14 | info | Logická nezávislost horní meze platí na úrovni jádra, ne souborů. `AtlasReal` importuje `AtlasReal.Lower`, a tím celou dolní mez. Import `Packing` táhne 26 modulů. | Kosmetika: oddělit `stableDefect`/`Kmax`/`defect_iff` a `sum_bridge`/`tight_sum_small` do malých modulů. | horni-mez 4.4; potvrzeno |
| A15 | info | Ověřovací řetězec: `AxiomCheck` sám nepozná deklaraci vloženou se `skipKernelTC`, jejíž term zmiňuje povolené axiomy. Zachytí ji jen přehrání jádrem. | Ve `VERIFICATION.md` výslovně uvést, že přehrání je nezbytná vrstva. Přidat statický zákaz `set_option`/`debug.`. | oddíl 5 |

Vedlejší postřehy k samotnému auditu, opravené nebo vyjasněné během protiověření:
- Posudek jádra počítal uzávěr z `integer_budget`, ne z `R0399`. Závěr platí i pro `R0399`, protiověření to ověřilo
  přímo.
- Posudek horní meze odkazoval na chybějící `kontroly/horni/README.md`. Doplnil jsem ho a běh zopakoval.
- Tvrzení „6 z 6 chybných přeformulování“ dokazuje citlivost připnutí, nepravdivost mutací ne.

## 11. Doporučené statusy (návrh, `RESULTS.md` neměním)

| Tvrzení | Navržený status | Opora |
|---|---|---|
| R-0399: $K^{\rm st}_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$, reálné $D\ge9$; Věta R pro libovolných $r\ge2$ semínek | `FORMALLY VERIFIED` (`lean`: `theorem_R`, `exponential_family`; `lean-real`: `R0399`, `real_R`, `continuous_lower`, viz výhrada níže); nezávisle přeformulováno v `lean-audit` | oddíly 3–6 |
| Nová horní mez, celočíselný tvar `upper_integer`: $3^{C_*(n)}\le3^Dn^3\Rightarrow K(n)\le\mathrm{envelope}(D)$ | `FORMALLY VERIFIED` (`lean/`) | oddíly 4, 7 |
| Nová horní mez, reálný tvar: $K^{\rm st}_{\max}(D)\le4096(D+2)^22^D$ a bodově $K(m)\le4096(\delta_{\rm st}+2)^22^{\delta_{\rm st}}$ | `FORMALLY VERIFIED` v `lean-real` (Mathlib); viz výhrada níže | oddíly 3, 4, 7 |
| Maximum $K^{\rm st}_{\max}(D)$ je dosaženo pro každé $D\ge0$ | `FORMALLY VERIFIED` v `lean-audit` (`kmax_attained`, mimo `lean/`, viz výhrada níže); PR #34 jen pro $D\ge9$ | oddíl 3 |
| Text `UPPER.md` jako lidský důkaz | po doplnění podle A6 `PROVEN` | oddíl 7 |
| Neexplicitní stejnoměrná mez $K\le G(\delta_{\rm st})$ z Altmana 2018 | návrh: `PROVEN` vůči `LITERATURE` (argument v `puvodnost.md` §3.2 a v ověření O-2), po přijetí vedoucím a záznamu v `BIBLIOGRAPHY.md`; dosud `UNVERIFIED` | oddíl 8 |
| Důsledek $K(n)\le4096(1{,}1073\log_2n+2)^2n^{1{,}1073}$, $n>1$ (z $C(n)\le3\log_2n$) | po sepsání krátkého důkazu `PROVEN`. Slabší než R-0358 ($n^{0{,}3503+o(1)}$), ale bez literatury | `puvodnost.md` O-9, ověření |
| „Explicitní mez $K$ ani exponenciální dolní mez nejsou v literatuře“ | `OBSERVATION` (výsledek hledání) | oddíl 8 |

**Výhrada k `lean-real`.** CLAUDE.md §4 vyžaduje pro `FORMALLY VERIFIED` Lean soubor v `lean/`. Celočíselné tvary obou
vět (`exponential_family`, `upper_integer`) tam jsou. Reálné tvary a supremum jsou v samostatném projektu `lean-real`
s Mathlibem, nezávislá reformulace v `lean-audit`. Obojí leží mimo `lean/`. Uznání těchto projektů jako místa
formalizace, případně úpravu CLAUDE.md, musí rozhodnout vedoucí projektu. Do té doby platí `FORMALLY VERIFIED` u
reálných tvarů s touto výhradou.

## 12. Doporučení pro odborný článek

1. **Formulace vět.**
   - Obě hlavní věty uvést bodově i pro supremum. Používat $K^{\rm st}_{\max}(D)$ a přesně definovat $\delta_{\rm st}$.
   - Uvést, že maximum je dosaženo pro každé $D\ge0$.
   - U dolní meze citovat tvar s explicitními $A$ a $b$ (`theorem_R`), ne jen `real_R`. Úrovně kvantifikovat
     existenčně, nebo citovat `R_at` s jeho předpoklady.
   - Věty (N\*) a Z podat v obecnosti, kterou Lean skutečně dokazuje. Ta je silnější než text.
2. **Důkazy.**
   - U dolní meze rozhodnout, zda článek podá formální cestu (Route/Flow, řez s rozpočtem $<2v$) nebo ruční důkaz.
     U ručního důkazu mezikroky 3, 5, 6 a Větu C′ označit jako ručně kontrolované.
   - U horní meze sepsat úplný důkaz lemmatu `Estimate` (3–4 strany): `gains`, `large_addition`, `tight_sum_small`,
     výpůjčku, strom `Pack`, redukovanost a vysvětlení parametru $j$.
   - Uvést zlepšení $j\le D$ a vyslovit vedlejší odhad ciferného součtu $s(n)\le4096(\delta+2)^22^\delta$.
3. **Postavení výsledků.**
   - Horní mez je explicitní a formálně ověřená, tvaru $2^{D+2\log_2(D+2)+12}$.
   - Numericky je slabší než meze T0048 opřené o literaturu, asymptoticky o $\Theta(\log D)$ silnější. Uvést tabulku
     poměrů z oddílu 7.
   - Mezera mezi bázemi $3^{1/3}$ a $2$ je hlavní otevřený problém.
4. **Původnost a citace.**
   - Citovat Altmanovy otázky přesně: disertace Q 5.1.11 a 6.5.1, arXiv:1606.03635v2 Q 2.5, Integers 18 A45 Q 2.
   - Dolní mez prezentovat jako kladnou odpověď na otázku neomezenosti, horní mez jako první explicitní odpověď
     v publikované literatuře (vůči dřívějším mezím projektu viz oddíl 7).
   - Kvalitativní omezení přiznat Altmanovu stroji (Thm 4.10 z 1310.2894v2 a Lemma 6.1 z 1606.03635v2).
   - Zmínit ohlášenou práci Altman–Arias de Reyna o $q3^k+r$ a paralelu Masierak 2026 pro adiční řetězce.
   - Novost formulovat „podle našeho nejlepšího vědomí“.
   - Připnout verze arXivu: 1310.2894v2, 1207.4841v1, 1606.03635v2, 2111.00671v6.
   - Před odesláním zopakovat rešerši (Google Scholar, MathSciNet, citace Altmanových prací) a ověřit číslování vět
     v časopiseckých verzích.
5. **Formalizace v článku.**
   - Uvést verze (Lean 4.35.0, Mathlib v4.35.0), přesnou množinu axiomů, připnutá znění (`Targets.lean`, a pro
     nezávislost i `lean-audit/scripts/Pinned.lean`) a nezávislá jádra.
   - Přiložit skripty `check.sh` jako artefakt.
   - Netvrdit „první formalizace meze $K$“, protože starší `Atlas.uniform` je v projektu. Tvrdit nanejvýš „první nám
     známá formalizace výsledků o délce stabilizace“ a citovat dřívější formalizace základů.
6. **Nepovinné.** Konstantu 4096 zlepšit uvnitř metody (činitel 2 z $j\le D$, dále užší šířka listu). Případně vyslovit
   důsledek v proměnné $n$ (oddíl 11), s poznámkou, že je slabší než R-0358.

## 13. Meze auditu

- Těžkou kombinatoriku PR #34 (Věty R, N, Z, Lemma P, F, `estimate`) jsem znovu nedokazoval. Spoléhám na kontrolu
  jádrem: Lean a čtyři externí jádra. Lidsky jsme četli výroky a důkazy, ruční odvození kroků Věty Z jsme
  neopakovali.
- Důvěřuji definicím Mathlibu (`Real.logb`, `Real.rpow`, `sSup`, `Int.floor`) a třem standardním axiomům.
- Nezávislost `con-ron`/`con-leche` na jádru Lean jsem neposuzoval. Rozhodující externí svědci jsou
  `nanoda_lib` a `lean4lean`.
- Skutečné hodnoty $K(m)$ jsme numericky neurčovali (Altmanův algoritmus). Data dávají jen dolní odhady.
- Rešerše je neúplná (oddíl 8). Připravovaná (nepublikovaná) práce Altmana a Ariase de Reyny nebyla dostupná.
- Sloučený strom PR #32 + PR #34 je ověřen z `git merge-tree`/aplikace diffu, ne ze skutečného merge commitu na
  GitHubu.
- Logy a exporty větší než desítky kB nejsou v repozitáři. Kontrolní součty a příkazy pro obnovení jsou
  v README jednotlivých kontrol.

## 14. Návrh zápisů pro vedoucího projektu (neaplikováno)

**`RESEARCH_LOG.md`** (návrh záznamu):

> **2026-12-27 · Atlas II D: nezávislá oponentura PR #34.** Obě hlavní věty PR #34 jsou správně formulovány a
> formálně ověřeny: $K^{\rm st}_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro $D\ge9$ a $K^{\rm st}_{\max}(D)\le4096(D+2)^22^D$
> pro $D\ge0$. Reálné tvary leží v `lean-real` mimo `lean/` (výhrada
> v oddílu 11 posudku). Ověření zahrnuje čisté sestavení, přesný audit axiomů, přehrání jádrem, čtyři externí jádra a
> nezávislou Lean reformulaci s 21 předem připnutými výroky. Kritické ani závažné nálezy nejsou, je 15 drobných nebo
> informativních. Zjištěno: neexplicitní stejnoměrná mez $K\le G(\delta_{\rm st})$ plyne z Altmana 2018 a projekt měl
> už dříve explicitní formální mez $(3^{D})^{13}$ (`Atlas.uniform`, `uniform_star`) a explicitní meze T0048/T0031
> opřené o literaturu. Novinkou (H) je mez bez logaritmického činitele, důkaz bez literatury a bez pokrytí a
> formalizace; vůči publikované literatuře je to první explicitní mez. Maximum je dosaženo pro každé $D\ge0$
> (formálně v `lean-audit`). Podklady: `research/atlas2-formalization-audit/`.

**`BIBLIOGRAPHY.md`** (návrh doplnění, ověřeno čtením PDF v tomto auditu):
- Altman 2018 (arXiv:1606.03635v2): Lemma 6.1 (s. 22–23), Algoritmy 6–8 se správností (s. 21–26), Question 2.5 a věta
  o chybějící explicitní mezi (s. 8), Thm 3.23 (s. 16).
- Altman (arXiv:1310.2894v2): Prop. 4.2 (s. 10), Thm 4.10 (s. 13).
- Altman–Arias de Reyna (arXiv:2111.00671v6): Cor. 5.4 (s. 32), Cor. 5.5 (s. 36), ohlášené práce [8], [9] (s. 38).
- P. Masierak, „Effective Stabilization of Shortest Addition Chains under Repeated Doubling“, arXiv:2611.37265v1
  (27. 11. 2026), Thm 3.1 (s. 3). Související práce.

**Rozhodnutí, která patří vedoucímu:**
1. uznat `lean-real` jako místo formalizace podle CLAUDE.md §4, nebo CLAUDE.md upravit;
2. pořadí sloučení PR #32 a PR #34 a aktualizaci `RESULTS.md` (A3);
3. značení $K^{\rm st}_{\max}$;
4. zda a jak se obrátit na autory kvůli prioritě (A11).
