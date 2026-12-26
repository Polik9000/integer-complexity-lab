# Reprodukce a rozsah kontroly

**Ověřený kód** je [9d509bc2a931bf2f70eaa13a088469bb74a894c5](https://github.com/Polik9000/integer-complexity-lab/commit/9d509bc2a931bf2f70eaa13a088469bb74a894c5) v samostatném [PR #34](https://github.com/Polik9000/integer-complexity-lab/pull/34). Následující dokumentační změny nemění ověřené zdrojové soubory, manifesty ani skripty. [audit.txt](audit.txt) obsahuje vybrané řádky z běhu nad touto verzí, včetně výsledků jednotlivých kontrol.

| Položka | Hodnota |
|---|---|
| Výchozí revize #32 | `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4` |
| Oponentura #33 | `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` |
| Platforma | Linux x86-64, Lean 4.35.0 Release, `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` |
| Mathlib | `v4.35.0`, `56a005855ea17e0b0958f73ec801ae140b0a1679`, další závislosti v [manifestu](../../lean-real/lake-manifest.json) |
| Kód projektu `lean` | objekt stromu `4823826c0f398a1353767ae9e8e628ee70efa2b0` |
| Projekt `lean-real` před přidáním README | objekt stromu `5073c87ded6228d47545458754ca611c0aaeb9c4` |
| Převzatý samostatný kontrolní skript | [AxiomCheck.lean](../../lean-cert/scripts/AxiomCheck.lean), objekt souboru `3b12f520184c2dff7d3ebacb539380cbf883ff43` |

## Čistý běh

Z čisté pracovní kopie v kořeni repozitáře, s nástroji uvedenými v [README](../../lean-real/README.md), jsou příkazy

```bash
export LEAN_NUM_THREADS=2
(
  cd lean-real
  lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Base Mathlib.Algebra.Order.Archimedean.Real.Basic
)
bash lean-real/scripts/check.sh
(
  cd lean
  lake env leanchecker -v --fresh IntegerComplexity
)
```

Pro vlastní kontrolu vznikla nová kopie z objektů Gitu pro `lean`, `lean-real` a `lean-cert/scripts/AxiomCheck.lean`. Před startem neexistovaly žádné sestavené moduly vlastního projektu v žádném z obou adresářů. Převzaté byly pouze připnuté externí balíčky a jejich mezipaměť. Pro základní projekt proběhl ještě zvláštní běh `--fresh` se stejným kódem.

| Test | Výsledek |
|---|---|
| `lake build` v `lean` | 63 úloh úspěšně, bez varování. Projekt zůstává bez závislosti na Mathlibu. |
| `lake build` v `lean-real` | 2 115 úloh včetně závislostí, bez varování. |
| Výchozí kontrola `lean/scripts/CheckAxioms.lean` a [Targets.lean](../../lean-real/scripts/Targets.lean) | Prošly. Druhý skript kontroluje i tři typy s rozepsaným supremem, obecnou rodinou a explicitním součinem v horní mezi. |
| Samostatné čtení zkompilovaných deklarací | 20 z 20 přesných kontrol tří axiomů. Navíc jedna přesná kontrola dvou axiomů pro regresní důkaz. |
| [Closure.lean](../../lean-real/scripts/Closure.lean) | 16 nových modulů, 482 deklarací typu `thmInfo` včetně soukromých a generovaných, 18 233 různých dosažitelných deklarací. |
| Opakovaná kontrola v prázdném jádře | Všech 18 233 deklarací souhlasí po přehrání včetně dosažitelných závislostí z Mathlibu. |
| `leanchecker -v` | Úspěch pro 61 modulů `IntegerComplexity` a 3 moduly `AtlasReal` nad jejich importy. |
| `leanchecker -v --fresh IntegerComplexity` | Návratový kód 0 pro základní projekt včetně jeho importů v novém prostředí. |

Počty úloh Lake, modulů, deklarací a matematicky pojmenovaných výsledků jsou různé veličiny. Standardní workflow repozitáře sestavuje `lean` a `lean-cert`. Samostatnou kontrolu `lean-real` a společné přehrání závislostí spouští výše uvedený [check.sh](../../lean-real/scripts/check.sh).

## Axiomy a důvěra

- `R0399`, `real_R`, `theorem_R`, `lemma_P`, `lemma_F`, `theorem_Z`, `Z_cut`, `Z_recurrence`, `theorem_N`, `N_recurrence`, `upper_integer`, `upper_real`, `upper_pointwise` a další cíle vyjmenované v [audit.txt](audit.txt) mají právě `propext`, `Classical.choice` a `Quot.sound`. AxiomCheck ověřuje přesnou množinu a odmítá závislost na nebezpečné deklaraci. Načítá výslovně také modul s regresí a přímou rekurencí.
- `final_step_chain` používá jen `propext` a `Quot.sound`. Přesnou dvojici kontroluje `Closure.lean`. Požadovat u této věty také použití výběru by dalo falešné selhání.
- Doplňková kontrola začíná u všech bezpečných a úplných deklarací ve 13 modulech `IntegerComplexity.Atlas2.Exponential` a 3 modulech `AtlasReal`, včetně neveřejných vět. V nových modulech odmítá přímo deklarovaný axiom. Prochází typy i těla, konstruktory a vzájemně definované typy. Z dosažených deklarací odmítne `unsafe` i `partial`. Pomocný strojový kód kompilátoru označený těmito příznaky se samostatně nepovažuje za důkaz.
- Množina všech dosažitelných axiomů byla přesně výše uvedená trojice. Nejsou použity `sorryAx`, nedokázané pomocné axiomy ani důkaz závislý na nativním výpočtu. Nové zdrojové moduly důkazu neobsahují `sorry`, `admit` ani `native_decide`.
- `Kernel.Environment.replay` přehraje nalezený uzávěr do `mkEmptyEnvironment`. Kvocient se registruje jednou, včetně svých standardních operací. Následuje porovnání každé původní deklarace s nově získanou. Tato kontrola používá jádro Leanu a čte soubory `.olean`. Nejde o druhou implementaci jádra. Nepřehrávali jsme všechny nepoužité části Mathlibu.
- Dvě negativní kontroly proběhly v oddělených dočasných kopiích modulu `AtlasReal`. Přidaný vlastní axiom vedl k chybě `new axiom FaultyAssumption`. Nedokončená věta vedla k odmítnutí kvůli `sorryAx` v uzávěru. Oba běhy skončily nenulovým kódem a testovací kopie nejsou v repozitáři.

## Soužití s opravami z PR #32

Pro kontrolu kompatibility byla do samostatného adresáře rozbalena také revize [55a6586](https://github.com/Polik9000/integer-complexity-lab/commit/55a658676d225ed96fc865cfdc28e9222249f496) větve `research/loop`. Rozdíl projektu `lean` vůči připnutému základu prošel `git apply --check`. Po aplikaci rozdílu a doplnění nového projektu `lean-real` prošel stejný `check.sh` s návratovým kódem 0. Také zde se čistě sestavily oba projekty, prošly kontroly 20 + 1 cílů a jádro potvrdilo shodu všech 18 233 dosažitelných deklarací. Oba základní stromy zůstaly oddělené. Žádné sloučení nebylo provedeno.

V původních zdrojích jsou kromě nových importů v `IntegerComplexity.lean` jen dvě lokální úpravy důkazů kvůli varováním. `Bridge.lean` vynechává nadbytečný argument taktiky `simp` a `SuperCount.lean` používá již existující nerovnost přímo. Definice složitosti, stabilizace, optimální cesty i znění dřívějších vět zůstávají beze změny.
