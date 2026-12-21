# F5 · Axiomy, zakázané konstrukce, sestavení a externí ověřovače (body 4, 5 a 8)

Všechny údaje pocházejí z běhu [`scripts/run-f5.sh`](scripts/run-f5.sh) v čistém adresáři ([log](logs/run-f5.log)). Příkazy a časy jsou v [REPRODUCE](REPRODUCE.md).

## 1. Skryté axiomy, `sorry`, `admit` a obcházení jádra (bod 4)

Kontrola probíhala ve čtyřech na sobě nezávislých vrstvách.

| Vrstva | Co dělá | Výsledek |
|---|---|---|
| Zdrojový sken [`lean_tokens.py`](scripts/lean_tokens.py) (vlastní) | odstraní komentáře a řetězce a hledá 35 klíčových slov: `sorry`, `admit`, `axiom`, `opaque`, `partial`, `unsafe`, `native_decide`, `+native`, `ofReduceBool`, `implemented_by`, `extern`, `csimp`, `macro`, `syntax`, `elab`, `notation`, `infix…`, `instance`, `attribute`, `deriving`, `set_option`, `#eval`, `#exit`, `run_cmd`, `initialize`, … a `import Lean`/`Lake` | celý modulový uzávěr věty (15 modulů `Atlas`, `PoC/Selfridge`, `Basic`, tj. 17 souborů): jediný nález `deriving Repr` u `Expr` v `Basic.lean` (soubor beze změny od `main`, instance jen pro tisk). Audit (5 souborů): nic. |
| `#print axioms` | výpis elaborátoru | všech 11 vět F5 závisí jen na `[propext, Classical.choice, Quot.sound]`. Běh skriptu autorů: 32 vět, tatáž trojice (starší PoC věty jen `propext, Quot.sound`) |
| Čtení exportu [`f5_scan.py`](scripts/f5_scan.py) (vlastní, bez kódu Leanu) | uzávěr závislostí ze surového exportu: axiomy, `unsafe`/`partial`, `opaque`, jména se `sorry` | uzávěr 3 547 deklarací: axiomy přesně tři standardní, žádná ne-`safe` deklarace, `opaque` jen `Lean.opaqueId` a `String.Internal.append` z knihovny `Init` |
| Externí kontroloři s politikou axiomů | nanoda (whitelist), con-leche a con-ron (odmítnou každý nestandardní axiom a každé použití `sorryAx`) | přijato (§3) |

**Negativní testy** (zdroje v [`audit/negative/`](audit/negative/), návratové kódy ze skriptu, krok 9):

| Test | Lean | `f5_scan` | nanoda | con-leche / con-ron | `leanchecker --from-export` |
|---|---|---|---|---|---|
| `SorryProof` (`TargetE := sorry`) | přeloží s varováním | odmítne (`sorryAx`) | odmítne | odmítnou (exit 2) | **přijme** |
| `AxiomCheat` (nový axiom `: TargetE`) | přeloží bez varování | odmítne | odmítne | odmítnou (exit 2) | **přijme** |
| `NativeDecide` | přeloží bez varování | odmítne | odmítne | odmítnou (exit 2) | **přijme** |
| `Vacuous` (vlastní `TargetE := True`) | přeloží | **odmítne jen otisk výroku** | přijme | přijmou | přijme |

Přehrání jádrem bez politiky axiomů přijme všechny čtyři. Axiomy kontroluje až `#print axioms` nebo whitelist. Proto `leanchecker` sám nikdy nestačí.

Poznatek k `native_decide`: Lean 4.35 nevkládá do důkazu `Lean.ofReduceBool`, ale pomocný axiom `F5Neg.bad._native.native_decide.ax_1_1`. Kontrola, která hledá v seznamu axiomů jméno `ofReduceBool`, by jej minula. Whitelist axiomů (F3 i F5) jej zachytí.

## 2. Čisté nezávislé sestavení a reprodukce (bod 5)

- Auditovaný commit se rozbalí `git archive 3d8bf16` do prázdného adresáře. Repozitář se nemění a nic se nestaví na místě. Kontroluje se, že strom commitu je `e12120a409546b2a75ac19bb1dc109b144244c6f`.
- Toolchain: oficiální vydání Lean 4.35.0 (commit `eb6cafb7…`), bez Mathlibu, prázdný manifest závislostí. SHA-256 všech použitých binárek jsou v logu, krok 0.
- Sestavení F3 knihovny i auditu: 25 úloh bez jediného varování. Varování se považuje za chybu, protože `sorry` je v Leanu jen varování.
- Přehrání jádrem: `leanchecker` na modulech F5 a `leanchecker --fresh F5Audit`, tj. celý uzávěr včetně `Init` a všech 17 modulů F3 v novém prostředí (80–84 s).
- **Determinismus exportu.** Export F5 (450 705 řádků) měl ve třech nezávislých bězích z čistých adresářů tentýž SHA-256 `9ec24585…5c60`. Export autorů z jejich skriptu měl `8750cbb8…9810`, tedy přesně hodnotu uvedenou v F3 AXIOMS/REPRODUCE.
- **Skript autorů** (`F3PROTOCOL=1`, `FRESH=1 check-atlas.sh` na rozbalené kopii) prošel: 24 úloh, 32× tatáž trojice axiomů, AxiomCheck 42/42, 17 modulů přehráno, nanoda 3 918 deklarací, negativní kontrola, con-leche 3 606 deklarací, `--fresh`. Tím jsou čísla z F3 reprodukována, nikoli převzata.
- Celý protokol F5 včetně skriptu autorů trval 7 min 18 s, resp. 7 min 52 s ve dvou bězích (4 vCPU Intel Xeon 2,1 GHz, 15 GB RAM, Linux 6.18, Python 3.13.18).

## 3. Externí ověřovače: co skutečně dělají a nakolik jsou nezávislé (bod 8)

Všechny nástroje pocházejí z jednoho tarballu `lean-4.35.0-linux` (SHA-256 `7289597a…8f6d`). Autorství podle souboru `LICENSES` v distribuci: nanoda Chris Bailey, lean4lean Mario Carneiro, con-leche a con-ron Lean FRO. Zdrojové kódy kontrolorů v distribuci nejsou (je tam jen zdroj `LeanChecker.lean`).

| Nástroj | Co přesně kontroluje (podle vlastní dokumentace a mých běhů) | Nezávislost | Výsledek na exportu F5 |
|---|---|---|---|
| `leanchecker` | přehraje deklarace z `.olean` do jádra Leanu. Podle docstringu ve `src/lean/LeanChecker.lean`: *„This is not an external verifier, simply a tool to detect 'environment hacking'.“* | **žádná**, je to totéž C++ jádro jako `lean` | moduly F5 i `--fresh` prošly |
| `leanchecker --from-export` | přečte export parserem `LeanExport.Parse` a přehraje jej jádrem Leanu, **bez politiky axiomů** | stejné jádro. Ověřuje jen, že export, který čtou ostatní, je pro jádro Leanu týž | přijato. Přijímá i `AxiomCheat` a `sorry` (§4), což je doložené omezení |
| nanoda 0.4.19 | vlastní typová kontrola v Rustu, whitelist axiomů, rozšíření Nat/String zapnuta | nezávislá implementace a jiný autor. Sdílí exportér | `Checked 3637 declarations with no errors`. Bez Classical.choice ve whitelistu odmítnuto |
| con-leche (`--verified`) | vlastní kontrolor, instaluje všechny záznamy exportu včetně vlastní předehry (Eq, Nat, Empty, False, Quot, Bool, And). Rekursory si generuje sám. Nestandardní axiom nebo použití `sorryAx` znamená „declined“ (exit 2) | jiný návrh než jádro Leanu, ale od téže organizace. Sdílí exportér | `accepted 3337 declarations` |
| con-ron (`--verified`) | Rust dvojče con-leche: týž čistý kontrolor nad jiným úložištěm termů, s **pinovanými daty z con-leche** | **není nezávislý na con-leche** (týž návrh, tytéž piny). Je to jen jiná implementace | `accepted 3337 declarations` |
| lean4lean | — | nepoužitelný. Neumí číst `.olean` Leanu 4.35 (`incompatible header`, a to ani u vlastních `Lake/*.olean` distribuce) a nemá režim `--from-export` (cestu k souboru bere jako jméno modulu) | nepoužit. Potvrzuje F3 |

**Meta-věty con-leche a con-ron** (`ConLeche.no_False_declaration`, `ConLeche.model_exists`, `ConRon.Capstone.*`) znám jen z textu `--help`. Jejich důkazy jsem neviděl ani nekontroloval. Status: `UNVERIFIED` (tvrzení nástroje). Podle téhož textu režim `--verified` vynechává některé certifikáty beta-redexů u ne-Prop binderů. To je deklarované zúžení, ne chyba.

**Počty deklarací** se liší jednotkou, ne obsahem. Vlastní sčítání exportu F5 dává 3 337 záznamů (1 999 + 7 `thm`, 1 194 `def`, 128 `inductive`, 4 `quot`, 3 `axiom`, 2 `opaque`). To je přesně počet con-leche a con-ron, kteří podle `--help` počítají záznamy. Nanoda počítá konstanty, u induktivních bloků typy, konstruktory a rekursory zvlášť: 3 337 − 128 + 428 = 3 637. Totéž vysvětluje dvojici 3 918 / 3 606 u exportu F3.

**Hláška nanody `Unable to print axioms`** je chyba tiskárny, která se objeví, když konfigurace nemá `pp_declars`. S nastaveným tiskem nanoda bez chyby vytiskne `audit_E : TargetE`, definice `TargetE`, `TargetCx`, …, `IsCx` i seznam tří axiomů (krok 7 logu). F5 tento nezávislý tisk používá jako druhé čtení výroku vedle `f5_scan --show`. Explicitní tisk (`explicit: true`) potvrzuje, že odčítání v `TargetSuff` je `@HSub.hSub @Int @Int @Int`.

**Způsob odmítnutí.** nanoda hlásí typové chyby paniku (exit 101, např. `assertion failed: self.def_eq(u, v)`). con-leche a con-ron rozlišují `invalid`/`rejected` (exit 1) a `declined` (exit 2, „not implemented yet: non-standard axiom“). Skripty proto musí kontrolovat nenulový návratový kód. Skript autorů to pod `set -e` dělá, F5 také.

## 4. Regresní testy na úrovni exportu

[`scripts/mutate_export.py`](scripts/mutate_export.py) vyrobí z exportu F5 pozměněné kopie. Zachovává pravidla formátu, která nanoda vyžaduje: souvislé číslování a žádné duplicitní záznamy (bez toho by nanoda odmítala na úrovni parseru a test by nic neříkal). [`scripts/check_mutants.sh`](scripts/check_mutants.sh) pustí na každou kopii všech pět kontrol. Skutečný výsledek z posledního běhu:

| Mutace | nanoda | con-leche | con-ron | leanchecker `--from-export` | f5_scan | Očekáváno |
|---|---|---|---|---|---|---|
| `identity` (bajtově shodná kopie) | 0 | 0 | 0 | 0 | 0 | vše přijme ✔ |
| `swap-proof` (důkaz jiné věty) | 101 | 1 | 1 | 1 | 0 | kontroloři odmítnou. f5_scan důkazy nekontroluje ✔ |
| `retype` (typ `audit_E` := `TargetCx`) | 101 | 1 | 1 | 1 | 1 | vše odmítne ✔ |
| `drop-lemma` (smazán `isCx_iff`) | 101 | 1 | 1 | 1 | 1 | vše odmítne ✔ |
| `size-two` (list stojí 2 jedničky) | 101 | 1 | 1 | 1 | 1 | vše odmítne. f5_scan přes otisk ✔ |
| `axiom-cheat` | 1 | 2 | 2 | **0** | 1 | jádro bez politiky přijme, ostatní odmítnou ✔ |
| `sorry` | 1 | 2 | 2 | **0** | 1 | dtto ✔ |

Na úrovni zdrojů: čtyři pozměněné kopie `Target.lean` (`TargetSizeMul`, `TargetNoMin` bez minimality, `TargetOneK` s `∃ k` místo `∀ k`, `TargetMod3` bez `3 ∤ b`) a `Vacuous` odmítne otisk `F5Audit.TargetE = 99259911…c70a`. Nezměněná kopie pod jiným jménem modulu jej projde.

## 5. Co z toho plyne

1. Důkaz nepoužívá žádný axiom mimo `propext`, `Classical.choice` a `Quot.sound`, žádné `sorry`, `native_decide` ani jiné obejití jádra. To potvrdily čtyři vrstvy a tři implementace typové kontroly.
2. **Externí kontroloři ověřují odvoditelnost, ne význam.** Test `Vacuous` přijmou všichni. Spojení „to, co prošlo kontrolou, je věta E“ stojí na (a) lidském přečtení 76 řádků `Target.lean`, které importují jen `Init`, a (b) otisku, který váže kontrolovaný export právě k tomuto textu.
3. Skutečně nezávislé na jádru Leanu jsou dvě linie: nanoda a návrh con-leche (s implementací con-ron). Obě sdílí exportér `lean4export` a distribuci. Chyba exportéru, která by změnila výrok i důkaz konzistentně, by tímto uspořádáním prošla. Proti tomu stojí shodný tisk výroku v nanoda a v `f5_scan`. Ten je ovšem také přes export.
