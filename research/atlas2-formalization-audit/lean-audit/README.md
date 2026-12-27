# Nezávislá Lean reformulace hlavních vět PR #34 (`AtlasAudit`)

Součást oponentury PR #34 (větev `research/atlas2-exponential-lean`, head
`afaa260b3f3eb2186c1112396678a887c81560f2`). Lake projekt `AtlasAudit` vyslovuje obě hlavní věty
PR #34 **vlastními definicemi** a odvozuje je z formalizace PR #34.

Stav: všech 21 zmrazených výroků je dokázáno, bez `sorry`, sestavení bez varování, uzávěr axiomů
přesně `{propext, Classical.choice, Quot.sound}` (`FORMALLY VERIFIED` ve smyslu `CLAUDE.md`, oddíl 4,
pro výroky v podobě dané `AtlasAudit/Spec.lean` + `scripts/Pinned.lean`, s výhradou, že projekt leží mimo `lean/`;
viz `../POSUDEK.md`, oddíl 11). Žádný zmrazený výrok se
neukázal jako nedokazatelný ani chybně formulovaný.

## Soubory

| Soubor | Obsah | Kdo |
|---|---|---|
| `AtlasAudit/Imports.lean` | jediný vstup Mathlibu (`module`, veřejné importy) | zmrazeno předem |
| `AtlasAudit/Spec.lean` | vlastní definice `Tm`, `cx`, `Lj`, `cstar`, `kst`, `dst`, `adm`, `kmax`; importuje **jen** Mathlib | ZMRAZENO, SHA-256 `628efd7f…934d` |
| `scripts/Pinned.lean` | 21 výroků `example : <výrok> := <jméno>` + `#print axioms` | ZMRAZENO, SHA-256 `b76a0f79…2e2d` |
| `AtlasAudit/Bridge.lean` | ekvivalence definic s PR #34 (`Tm ↔ Expr`, `cx = C`, `Lj = L`, `cstar = star`, `kst = K`, `dst = stableDefect`, `kmax = Kmax`) | tato práce |
| `AtlasAudit/Main.lean` | všechny ostatní výroky (dolní mez, horní mez, maximum, semínka) | tato práce |
| `AtlasAudit.lean` | importuje `Spec`, `Bridge`, `Main` | tato práce |
| `scripts/Closure.lean` | uzávěr závislostí, přesná množina axiomů, kontroly nezávislosti, přehrání do prázdného jádra | tato práce (podle `lean-real/scripts/Closure.lean`) |
| `scripts/check.sh` | úplná kontrola (viz níže) | tato práce |

## Definice (`Spec.lean`, přímo podle matematického zadání)

* `Tm` — vlastní syntaxe výrazů z `1`, `+`, `*` (není to `IntegerComplexity.Expr`);
* `cx n = sInf {k | ∃ e : Tm, e.val = n ∧ e.ones = k}` (‖n‖; pro `n = 0` je množina prázdná, `sInf ∅ = 0`);
* `Lj m j = (cx (3^j m) : ℤ) − 3j` — **v `ℤ`**, bez useknutého odčítání (PR #34 má `L` v `ℕ` s useknutým odčítáním);
* `cstar m = ⨅ j, Lj m j` (infimum v `ℤ`), `kst m = sInf {j | Lj m j = cstar m}` (v `ℕ`);
* `dst m = cstar m − 3 log₃ m` (reálný logaritmus `Real.logb 3`);
* `adm D = {kst m | m > 0, dst m ≤ D}` a `kmax D = sSup ((↑) '' adm D)` (supremum v `ℝ`).

Hodnoty mimo definiční obor (`m = 0`, prázdné nebo neomezené množiny) žádný zmrazený výrok
nepoužívá: každý buď předpokládá `0 < m`, nebo sám dokazuje neprázdnost a omezenost
(`adm_nonempty`, `adm_bdd`). Pro `D < 0` je `adm D = ∅` (`adm_neg`) a `kmax D = sSup ∅ = 0` je
konvenční hodnota; obě hlavní věty mají předpoklad `D ≥ 0`, resp. `D ≥ 9`.

## 21 zmrazených výroků a jejich odvození

| Jméno | Výrok (zkráceně) | Z čeho je odvozen |
|---|---|---|
| `cx_eq_C` | `cx n = C n` pro všechna `n` | `expression_min`, překlad `Tm ↔ Expr` |
| `cstar_eq_star` | `cstar m = star m` (`m > 0`) | `price`, `star_le`, `attains`; `ciInf_le`, `le_ciInf` |
| `kst_eq_K` | `kst m = K m` (`m > 0`) | `attains`, `first`; `IsLeast.csInf_eq` |
| `dst_eq` | `dst m = stableDefect m` (`m > 0`) | `cstar_eq_star` |
| `kmax_eq` | `kmax D = Kmax D` pro všechna `D` | rovnost množin `(↑) '' adm D = indices D` — **jediný** výrok, který se dotýká `Kmax` |
| `small_values` | `cx 1 = 1`, `cstar 1 = 0`, `kst 1 = 1`, `dst 1 = 0` | `one`, `star_one`, `first`, `attains`, `cu` |
| `dst_nonneg` | `0 ≤ dst m` | vlastní důkaz z `cube` (Selfridge), ne `stableDefect_nonneg` |
| `dst_le_iff` | `dst m ≤ D ↔ 3^cstar ≤ 3^D m^3` (reálné mocniny) | vlastní reálná aritmetika |
| `kst_le_iff` | `kst m ≤ j ↔ ∀ t, cx(3^{j+t} m) = cx(3^j m) + 3t` | `stabilizes_iff` |
| `adm_neg`, `adm_nonempty` | `D < 0 → adm D = ∅`; `D ≥ 0 → adm D ≠ ∅` | `dst_nonneg`; `m = 1` |
| `adm_bdd` | `adm D` je shora omezená (každé reálné `D`) | **z `upper_all`** (ne z `indices_bounded`/`uniform_star`) |
| `lower_witnesses` | `D ≥ 9`, `∀ X ∃ m ≥ X, m > 1, dst m ≤ D, 3^(⌊D/3⌋−1) ≤ kst m` | `exponential_family` + vlastní práce s `⌊D/3⌋ : ℤ` |
| `main_lower` | `D ≥ 9 → 3^(⌊D/3⌋−1) ≤ kmax D` (`zpow`, celočíselné `⌊·⌋`) | `lower_witnesses`, `adm_bdd`, `le_csSup` |
| `main_lower_rpow` | `D ≥ 9 → 3^(D/3−2) ≤ kmax D` (reálný exponent) | `main_lower` |
| `upper_all` | `D ≥ 0, m > 0, dst m ≤ D → kst m ≤ 4096 (D+2)² 2^D` | `upper_integer` s rozpočtem `E = ⌈D⌉₊` + vlastní odhad `envelope_le` |
| `upper_point` | `kst m ≤ 4096 (dst m + 2)² 2^{dst m}` | `upper_all` s `D = dst m` |
| `main_upper` | `D ≥ 0 → kmax D ≤ 4096 (D+2)² 2^D` | `upper_all`, `adm_nonempty`, `csSup_le` |
| `kmax_attained` | `D ≥ 0`: maximum existuje, je dosaženo nějakým `m > 0` a rovná se `kmax D` | `Nat.sSup_mem`, `adm_bdd`, `adm_nonempty`, `IsGreatest.csSup_eq` |
| `kmax_attained_big` | totéž pro `D ≥ 9` s `m > 1` | `kmax_attained`, `lower_witnesses`, `kst 1 = 1` |
| `seeds` | `r ≥ 2` semínek `q : Fin r → ℕ`, `n > 0`: `∃ a > 1, b > 0, k₀`, `∀ k ≥ k₀`: `n ∏ q_i ≤ kst(3^k a + b)` a `dst(3^k a + b) ≤ q₀ + Σ q_i + n + 1` | `real_R` s `q = q 0`, `qs = List.ofFn (q ∘ succ)` |

## Proč je reformulace nezávislá

1. **Vlastní syntaxe a definice.** `Spec.lean` importuje jen Mathlib (kontroluje `check.sh`, krok 1).
   `cx` je infimum přes vlastní typ `Tm`, `cstar` je infimum v `ℤ`, `kst` infimum v `ℕ`, `kmax`
   supremum obrazu množiny přirozených čísel v `ℝ`. Žádná definice PR #34 (`Classical.choose`
   v `C`, `star`, `K`; `L` s useknutým odčítáním; `indices` jako množina reálných čísel) se nepřebírá.
   Shoda s PR #34 je dokázána zvlášť v `Bridge.lean`.
2. **Celočíselné dolní celé.** Exponent dolní meze je `⌊D/3⌋ − 1 : ℤ` se `zpow`, nikoli
   `⌊D/3⌋₊ − 1` v `ℕ` s useknutým odčítáním jako v `R0399`. Dolní mez se neodvozuje z
   `real_witnesses`, ale přímo z celočíselné `exponential_family`.
3. **Formy bez suprema.** `lower_witnesses`, `upper_all`, `upper_point` (a `seeds`) jsou
   bodová tvrzení bez `sSup`; teprve z nich a z vlastní omezenosti/neprázdnosti se dokazují věty
   o `kmax` (`le_csSup`, `csSup_le`, `Nat.sSup_mem`).
4. **Vlastní omezenost.** `adm_bdd` plyne z `upper_all`, tj. z nové horní meze, ne z hrubého
   odhadu `uniform_star`/`pow_conv`, který používají `indices_bounded` a `attained_max` PR #34.
5. **Vlastní reálná aritmetika.** `dst_le_iff`, `dst_le_nat_iff` (přesná ekvivalence
   `dst m ≤ E ↔ 3^{C_*} ≤ 3^E m³` pro celé `E`), `dst_nonneg` a odhad `envelope_le`
   (`envelope ⌈D⌉₊ ≤ 4096 (D+2)² 2^D`) jsou dokázány zde; `defect_iff`, `envelope_bound`,
   `upper_ceil`, `upper_real` a `stableDefect_nonneg` PR #34 se nepoužívají.
6. **Mechanicky ověřeno.** `scripts/Closure.lean` na zkompilovaném uzávěru ověřuje, že žádný
   zmrazený výrok kromě `kmax_eq` nedosáhne (ani nepřímo) konstant `Kmax`, `indices`,
   `indices_bounded`, `R0399`, `continuous_lower`, `attained_max`, `real_witnesses`, `upper_ceil`,
   `envelope_bound`, `upper_real`, `upper_pointwise`, `stableDefect_nonneg`, `uniform_star`,
   `pow_conv` ani našeho `kmax_eq`; že kromě `seeds` (uvnitř `real_R`) nikdo nedosáhne `defect_iff`;
   že lokální část uzávěru (konstanty z modulů `AtlasAudit`) výroků bez suprema neobsahuje žádnou
   konstantu se jménem obsahujícím `sSup`/`iSup` ani `kmax`/`adm`; a pozitivně, že `upper_all`
   používá `upper_integer` a `envelope`, `lower_witnesses` používá `exponential_family`, `seeds`
   používá `real_R`, `adm_bdd` používá `upper_all` atd.

## Hranice nezávislosti (co se nepřebírá znovu)

* Těžká aritmetika je **převzata z PR #34 a znovu se nedokazuje**: `exponential_family`
  (a přes ni `theorem_R`, konstrukce rodin), `real_R`, `upper_integer` (a přes ni `estimate`,
  `Pack`, `weight_and_valuation`), `stabilizes_iff`, `cube` (Selfridge) a základní lemmata
  `price`, `attains`, `first`, `star_le`, `expression_min`. Nezávislost se týká vrstvy výroků,
  definic, reálné aritmetiky a suprema, ne kombinatorického jádra.
* Důvěřujeme jádru Lean 4.35.0, definicím Mathlibu v4.35.0 (`Real.logb`, `Real.rpow`, `sSup`,
  `Int.floor`, `Nat.ceil`) a třem standardním axiomům.
* `seeds` pokrývá `r ≥ 2` semínek, stejně jako `theorem_R`/`real_R` PR #34 (`qs ≠ []`). Případ
  jediného semínka (`r = 1`) není vysloven ani v PR #34, ani zde.

## Jak spustit

```bash
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=2
cd research/atlas2-formalization-audit/lean-audit
lake exe cache get           # jen při prvním použití (Mathlib v4.35.0)
lake build && lake env lean scripts/Pinned.lean
bash scripts/check.sh        # úplná kontrola, lze spustit z libovolného adresáře
lake env leanchecker --fresh AtlasAudit   # volitelně: přehrání všeho od nuly
```

`check.sh` (bash, `set -euo pipefail`): (1) SHA-256 obou zmrazených souborů a importy `Spec.lean`
(jen `AtlasAudit.Imports`, ten jen Mathlib); (2) zákaz `sorry`, `admit`, `native_decide`, `axiom`,
`unsafe`, `implemented_by`, `extern`, `opaque`, `set_option`, `decide := true` ve zdrojích;
(3) `lake clean AtlasAudit` a nové sestavení, log nesmí obsahovat `warning`/`error`; (4) `Pinned.lean`
bez varování a 21 řádků s přesně `[propext, Classical.choice, Quot.sound]`; (5) `Closure.lean`;
(6) repozitářový `lean-cert/scripts/AxiomCheck.lean` na 21 jmen (musí hlásit `21/21 OK`);
(7) negativní kontroly: čtyři pozměněné kopie `Pinned.lean` (konstanta 4095 místo 4096, exponent
`⌊D/3⌋` místo `⌊D/3⌋−1`, `K m + 1` místo `K m`, základ `3/2` místo `2`) musí selhat právě jednou
chybou „type mismatch“; (8) `lake env leanchecker -v AtlasAudit`. Logy jsou v `.lake/check/`
(neverzováno).

## Výsledky (2026-12-26, UTC)

Prostředí: x86_64, 4 jádra Intel Xeon @ 2.30GHz, 15 GB RAM (sdíleno s dalšími agenty),
Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), Lake 5.0.0, Mathlib v4.35.0
(`56a005855ea17e0b0958f73ec801ae140b0a1679`), `LEAN_NUM_THREADS=2`. Zdroj PR #34: pracovní kopie
na commitu `93fbdbef1aa29666ca39b1398a0534d7c903d78d` (= `afaa260` + zmrazené výroky).

Závislosti (`lake build AtlasReal` z tohoto projektu, poprvé): `Build completed successfully (2115 jobs)`,
1 min 27 s.

`bash scripts/check.sh` — výstup `== ALL CHECKS PASSED (total 100s)`, exit 0:

```
AtlasAudit/Spec.lean: OK
scripts/Pinned.lean: OK
✔ [2116/2121] Built AtlasAudit.Imports … ✔ [2120/2121] Built AtlasAudit
Build completed successfully (2121 jobs).          (bez varování)
'AtlasAudit.<jméno>' depends on axioms: [propext, Classical.choice, Quot.sound]   ×21
AtlasAudit.Imports: 0 theorem declarations
AtlasAudit.Spec: 9 theorem declarations
AtlasAudit.Bridge: 43 theorem declarations
AtlasAudit.Main: 36 theorem declarations
AtlasAudit: 0 theorem declarations
reachable axioms [Classical.choice, Quot.sound, propext]
5 modules, 88 theorem declarations, 135 roots, 18585 reachable constants
OK   AtlasAudit.<jméno>: … independence checks passed   ×21
empty kernel replay: 18585 declarations match
axiom check: 21/21 OK
OK   mutation upper4095 rejected (exactly one error: type mismatch)
OK   mutation lowerNoMinusOne rejected (exactly one error: type mismatch)
OK   mutation kstPlusOne rejected (exactly one error: type mismatch)
OK   mutation upperBase3 rejected (exactly one error: type mismatch)
replaying AtlasAudit / AtlasAudit.Bridge / AtlasAudit.Imports / AtlasAudit.Spec / AtlasAudit.Main
```

Časy kroků: sestavení ~11 s, `Pinned.lean` ~3 s, `Closure.lean` ~41 s (včetně přehrání 18 585
deklarací do prázdného jádra), `AxiomCheck` ~19 s, mutace ~15 s, `leanchecker -v` ~11 s.

`lake env leanchecker --fresh AtlasAudit` (2026-12-27, kontrola celého prostředí včetně Mathlib a `lean-real` od nuly): exit 0, bez výstupu, 222 s.

Informativní výstup `Closure.lean` (k tvrzení PR #34 o nezávislosti horní meze na dřívějších
klasifikačních větách): uzávěr `upper_all` zasahuje 11 modulů `IntegerComplexity`
(`Basic`, `PoC.Selfridge`, `Atlas.Spec`, `Atlas.Stable`, `Atlas.Defect`, `Atlas.Digits`,
`Atlas2.Width`, `Atlas2.Onset`, `Atlas2.Bridge`, `Atlas2.Exponential.Accounting`,
`Atlas2.Exponential.Packing`) a z dřívějších modulů Atlas/Atlas2 používá 31 pojmenovaných konstant:
definici `DefectLe` a lemmata `DefectLe.sum`, `DefectLe.prod`, `pow_cancel` (`Atlas2.Onset`),
`len3` a jeho lemmata (`Atlas2.Width`), `sum_bridge` a `tight_sum_small` (`Atlas2.Bridge`, T0041),
ternární číslice `digit`, `s`, `borrow`, `blocks`, … (`Atlas.Digits`) a `Reduced`, `root`, `gains`,
`three_mul`, `reduced_factor`, … (`Atlas.Defect`). **Nepoužívá** `uniform_star` ani `pow_conv`.
Uzávěry `lower_witnesses` a `seeds` zasahují 22 modulů a 92 pojmenovaných konstant starších modulů.

## Opakovaný běh a další kontroly (2026-12-27, UTC)

- `bash scripts/check.sh` (koordinátor, `LEAN_NUM_THREADS=4`): `ALL CHECKS PASSED (total 75s)`, exit 0. Výsledky jsou
  stejné jako výše: 18 585 konstant, 21/21, 4 mutace odmítnuty.
- **Replikace z čistého stromu:** `git archive e1adcd5 lean lean-real lean-cert research/atlas2-formalization-audit/lean-audit`
  do prázdného adresáře, pak `lake exe cache get` (72 s) a `bash scripts/check.sh`: `ALL CHECKS PASSED (total 92s)`,
  exit 0. Moduly `lean`, `lean-real` a `lean-audit` se přeložily od nuly, Mathlib se vzal z cache. Log je v
  [`logy/replikace-e1adcd5.txt`](logy/replikace-e1adcd5.txt).
- Nezávislá jádra (`../kontroly/jadro/`): export 21 vět (19 009 deklarací, 91 MB) přijaly `nanoda_lib`, `lean4lean`,
  `con-ron` i `con-leche`. Pozměněné exporty `main_lower` (důkaz → `Sort 0`, literál 9→10, prohozené `≤`) odmítla
  všechna čtyři jádra, pozměněnou hodnotu v `cx_eq_C` `nanoda_lib` a `lean4lean` (jen na nich byla spuštěna).
- Záměny definic ve `Spec.lean` (`../kontroly/negativni/skripty/spec-mutace.sh`) rozbijí sestavení `Bridge.lean`.
  Šlo o cenu násobení $+1$, $L_j$ bez $-3j$, $K_{\max}$ podle velikosti a $\log_2$. Důkaz přes `native_decide`
  přidává axiom, který zachytí kontrola s přesným seznamem.

## Nálezy pro posudek

1. Všech 21 zmrazených výroků (formulovaných před důkazy) je dokázáno; ekvivalence definic je
   úplná: `cx = C` (všechna `n`), `cstar = star`, `kst = K`, `dst = stableDefect` (`m > 0`),
   `kmax = Kmax` (všechna reálná `D`).
2. Obě hlavní věty platí i v nezávislé formulaci: `main_lower` s celočíselným `⌊D/3⌋` (pro
   `D ≥ 9` se shoduje s `⌊D/3⌋₊ − 1` PR #34) a `main_upper`; navíc v bodové formě bez suprema.
3. Supremum je pro `D ≥ 0` maximem a je dosaženo (`kmax_attained`), pro `D ≥ 9` číslem `m > 1`
   (`kmax_attained_big`); omezenost zde plyne z nové horní meze, nikoli z `uniform_star`.
4. Horní mez nezávisí na `uniform_star`/`pow_conv`, ale opírá se o pomocná lemmata starších modulů
   (`tight_sum_small`, `sum_bridge`, `DefectLe.*`, ternární číslice). Matematická oponentura
   (`../posudky/horni-mez.md`, oddíl 4, a její protiověření) potvrdila, že jde o elementární lemmata, ne o
   klasifikační nebo pokrývací věty (souhrn v `../POSUDEK.md`, oddíl 7).
5. `seeds` (a `theorem_R`) pokrývá `r ≥ 2` semínek; `r = 1` vysloveno není.

## Reprodukovatelnost

Finální SHA-256 zmrazených souborů (ověřeno po dokončení práce):

```
628efd7f02788deaaa144ac49585e22abe45b0c2b177221d32ddbd3eda26934d  AtlasAudit/Spec.lean
b76a0f7978d66f02e10fbddfa4bfc370372ef3be42a6fd57660aca97bdca2e2d  scripts/Pinned.lean
```

Velké výstupy se neukládají; logy `check.sh` vzniknou znovu v `.lake/check/`.
