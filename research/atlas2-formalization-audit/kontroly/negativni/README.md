# Negativní kontroly

Otázka: poznají ověřovací řetězce PR #34 (`lean-real/scripts/check.sh`) a nezávislé formulace
(`lean-audit/scripts/check.sh`) podvržený nebo chybný důkaz? Ke každé kontrole patří podvrh, který musí neprojít.
Do PR #34 ani do `lean-audit` se nic z toho nedostalo. Všechny podvrhy vznikly jen v kopiích v dočasném adresáři.

Datum 2026-12-26/27, Lean 4.35.0, 4 jádra, `LEAN_NUM_THREADS=2`.

## 1. Podvrhy v kopii PR #34

Kopie vznikly z nedotčené sestavené kopie (`git archive afaa260`) skriptem [`skripty/mkcopy.sh`](skripty/mkcopy.sh).
Mathlib je připojen tvrdými odkazy a nepřekládá se. Podvrhy jsou v [`zaplaty/`](zaplaty/), jako diff proti
`afaa260`. Každou vrstvu `check.sh` spouští zvlášť a bez předčasného ukončení
[`skripty/layers.sh`](skripty/layers.sh) (`layers.sh KOPIE LOGY [DALŠÍ_KONSTANTY…]`).

| Podvrh | Záplata | Obsah |
|---|---|---|
| a | `a.patch` | Nový modul `AtlasReal/Bogus.lean`. Přes `Lean.addDecl` s `debug.skipKernelTC` přidá dvě „věty“ typu `False` bez kontroly jádrem: `bogus := True.intro` (bez axiomů) a `bogus3` (nesmyslný term, který jen zmiňuje `propext`, `Classical.choice`, `Quot.sound`). Z `bogus3` jde `upper_real` a `Kmax_le_zero` ($K_{\max}\le0$) a z ní `inconsistent : False` spolu s `R0399`. |
| a2 | `a2.patch` | totéž, ale jen nenápadný `bogus3` |
| b | `b.patch` | `axiom FaultyAssumption : False` v `AtlasReal.lean`, z něj `upper_real` |
| b2 | `b2.patch` | týž axiom v novém modulu `IntegerComplexity.Atlas.Faulty` mimo prefix `Exponential`, z něj `upper_integer` |
| c | `c.patch` | `sorry` místo důkazu `upper_real` |
| c2 | `c2.patch` | `sorry` místo důkazu `exponential_family` (dolní mez) |

Výsledky. Exit kódy jednotlivých vrstev; nenulový kód znamená, že vrstva podvrh zachytila:

| Vrstva | a | a2 | b | b2 | c | c2 |
|---|---|---|---|---|---|---|
| L1 `lake build` (`lean`) | 0 | 0 | 0 | 0 | 0 | 0 (varování `sorry`) |
| L2 `CheckAxioms.lean` (`lean`, jen výpis) | 0 | 0 | 0 | 0 | 0 | 0 |
| L3 `leanchecker IntegerComplexity` | 0 | 0 | 0 | 0 (axiom je platná deklarace) | 0 | 0 |
| L4 `lake build` (`lean-real`) | 0 | 0 | 0 | 0 | 0 (varování `sorry`) | 0 |
| L5 `Targets.lean` (výroky + `#print axioms`, jen výpis) | 0 | 0 | 0 | 0 | 0 | 0 |
| **L6 `Closure.lean`** (uzávěr, množina axiomů, přehrání do prázdného jádra) | **1** přehrání: `bogus` type mismatch | **1** přehrání: `bogus3` „function expected“ | **1** „new axiom“ | **1** nečekaná množina axiomů | **1** `sorryAx` | **1** `sorryAx` |
| **L7 `AxiomCheck`** (20 cílů, přesný seznam) | 0 (20/20 OK!) | 0 (20/20 OK!) | **1** (18/20) | **1** (17/20) | **1** (18/20) | **1** (15/20) |
| L7b `AxiomCheck` na vložené konstanty | **1** jen `bogus` (5/6) | 0 (3/3 OK!) | **1** | **1** | 0 | 0 |
| **L8 `leanchecker AtlasReal`** | **1** | **1** | 0 | 0 | 0 | 0 |
| **L9 celý `check.sh`** | **1** | **1** | **1** | **1** | **1** | **1** |

Externí jádra na exportu varianty a2 (`bogus3`, samostatně i s `upper_real`):
- `nanoda_lib` spadne s „ensure_pi could not produce a pi“ (odmítnuto);
- `con-leche` hlásí „invalid: function expected“;
- `con-ron` hlásí „rejected: function expected“;
- jádro Lean při přehrání exportu hlásí „function expected“.

Kladná kontrola na nepozměněném exportu prošla. Výpis klíčových řádků všech logů je ve
[`vystupy/souhrn.txt`](vystupy/souhrn.txt).

**Závěry.**
1. Celý `check.sh` PR #34 zachytil všech šest podvrhů.
2. `#print axioms` a seznam povolených axiomů (`AxiomCheck`) **nepoznají** větu vloženou se `skipKernelTC`, pokud
   její term zmiňuje právě povolené axiomy. V a/a2 hlásí `upper_real` „depends on axioms: [propext,
   Classical.choice, Quot.sound]“ a `AxiomCheck` 20/20 OK. Takový podvrh zachytí jen přehrání jádrem
   (`Closure.lean`, `leanchecker`) nebo externí jádro.
3. Naopak `leanchecker` přijme deklarovaný axiom i `sorryAx` (b, b2, c, c2), protože jsou to platné deklarace. Ty
   zachytí kontrola množiny axiomů (`Closure.lean`, `AxiomCheck`).
4. Obě vrstvy jsou tedy nutné. `check.sh` PR #34 obsahuje obě, ale `VERIFICATION.md` to neříká výslovně.
   `CheckAxioms.lean` a `Targets.lean` jsou jen výpisy, nenulovým kódem neselžou.
5. Doporučení: zakázat ve zdrojích staticky `set_option`, `debug.` a `skipKernelTC`, jak to dělá
   `lean-audit/scripts/check.sh` v kroku 2.

## 2. Připnutí výroků

- `lean-audit/scripts/check.sh`, krok 7, upravuje kopie `Pinned.lean`: 4095 místo 4096, $\lfloor D/3\rfloor$ místo
  $\lfloor D/3\rfloor-1$, $K+1$, báze $3/2$. Každá kopie musí selhat právě jednou chybou „type mismatch“. Všechny 4
  selhaly (běh 2026-12-27).
- Výroky PR #34 (`Targets.lean`) zkouší [`../../posudky/dolni-definice.md`](../../posudky/dolni-definice.md),
  příloha B: 6 změněných výroků, všechny odmítnuty. Protiověření ([`../../posudky/overeni/dolni-definice.md`](../../posudky/overeni/dolni-definice.md))
  přidalo 5 vlastních mutací: bez $0<n$, ostrá nerovnost, horní celá část, prohozené kvantifikátory, $\log_2$.
  Všechny byly odmítnuty. Dvě kladné kontroly prošly. Tyto mutace ukazují citlivost připnutí, ne nutně
  nepravdivost změněného výroku.

## 3. Definice nezávislé formulace a `native_decide`

[`skripty/spec-mutace.sh PRACOVNI_ADRESAR`](skripty/spec-mutace.sh) vytvoří kopii `lean-audit` se stejnou relativní
polohou vůči `lean-real`. Pak v ní postupně zkazí jednu definici ve `Spec.lean`. Sestavení `AtlasAudit.Bridge`
(ekvivalence s PR #34) musí selhat:

| Mutace | Změna | Výsledek |
|---|---|---|
| S1 | cena násobení `ones (times a b) = a.ones + b.ones + 1` | odmítnuto (`Bridge.lean:51`, unsolved goals) |
| S2 | $L_j=\mathrm{cx}(3^jm)$ bez $-3j$ | odmítnuto (`Bridge.lean:103`) |
| S3 | $K_{\max}$ přes velikost $m\le D$ místo $\delta_{\rm st}(m)\le D$ | odmítnuto (`Bridge.lean:151`) |
| S4 | $\delta_{\rm st}$ s $\log_2$ místo $\log_3$ | odmítnuto (`Bridge.lean:142`, `rfl` failed) |

Potom skript obnoví původní `Spec.lean` (SHA-256 `628efd7f…`) a ověří [`skripty/NativeDecide.lean`](skripty/NativeDecide.lean).
Důkaz přes `native_decide` dá `'nd_check' depends on axioms: [nd_check._native.native_decide.ax_1_1]`, kdežto týž
výrok přes `decide` je bez axiomů. Každá kontrola s přesným seznamem axiomů ho tedy zachytí. Běh 2026-12-27: exit 0,
22 s. Výstup je ve [`vystupy/spec-a-native.txt`](vystupy/spec-a-native.txt).

## 4. Externí jádra

Pozměněné exporty (důkaz → `Sort 0`, literál 9→10, prohozené `≤`) pro `R0399`, `main_lower` a `cx_eq_C` a teorém
přidaný se `skipKernelTC`: viz [`../jadro/README.md`](../jadro/README.md). Všechny byly odmítnuty.

## Reprodukce

```bash
K=research/atlas2-formalization-audit/kontroly/negativni
git archive afaa260 lean lean-real lean-cert | tar -x -C <ZAKLAD>   # sestavit: lean-real/scripts/check.sh
bash $K/skripty/mkcopy.sh <ZAKLAD> <KOPIE> && (cd <KOPIE> && git apply -p1 <REPO>/$K/zaplaty/a.patch)
bash $K/skripty/layers.sh <KOPIE> <LOGY> IntegerComplexity.Atlas.Exponential.bogus …
bash $K/skripty/spec-mutace.sh <PRACOVNI_ADRESAR>
```

Jedna varianta trvá asi 2,5 min (každá vrstva zvlášť, včetně celého `check.sh`). Úplné logy nejsou v repozitáři,
klíčové řádky jsou ve `vystupy/souhrn.txt`.
