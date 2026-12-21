# Důvěryhodná základna a protokol kontroly

**Úplná kontrola 21. prosince 2026 prošla.** Zdrojové kódy matematiky odpovídají stromu `lean/IntegerComplexity/Atlas` s Git ID `738da82eb78d163a5305e8b10f422450c0e65cab`. Reprodukční skripty jsou v [této revizi](https://github.com/Polik9000/integer-complexity-lab/commit/824d59ad51ae108f42365a4e72baf1c655656555).

## Logické předpoklady

Všech 32 kontrolovaných vět v [CheckAtlas.lean](../../../lean/scripts/CheckAtlas.lean), včetně `theoremE`, `fixed_family`, `tree_family`, `pairs`, `insertion` a `many_primes`, má v tranzitivním uzávěru právě následující tři axiomy.

| Axiom | Význam |
|---|---|
| `propext` | Ekvivalentní výroky jsou si rovny. |
| `Classical.choice` | Z neprázdnosti lze zvolit prvek. Používá se mimo jiné při zavedení funkcí vybírajících dokázané minimum. |
| `Quot.sound` | Ekvivalentní reprezentanti dávají shodnou třídu v kvocientu. |

Definice `C`, `L`, `star`, `K`, `Delta` a `F` jsou označeny `noncomputable`. Existence minim je dokázána před použitím výběru. Na kladném oboru se neargumentuje hodnotou z neúplné numerické tabulky. `omega`, `grind`, `decide` a ostatní použité taktiky vytvářejí důkazové termy. Závěry nepoužívají `native_decide`, skryté předpoklady o prvočíslech, externí výpočetní certifikát, vlastní axiom ani díru v důkazu.

## Co kontroluje který nástroj

| Vrstva | Výsledek a meze kontroly |
|---|---|
| Čistý překlad | `lake clean` a `lake build` dokončily všech 24 úloh bez varování. Překlad kontroluje zdrojové soubory včetně původních modulů. |
| Typ a význam | `#check` ukazuje přímo závěr. Druhá věta `tree_family` neobsahuje v typu ani symbol `C`. Další příklad kontroluje přesný závěr přes původní `HasComplexity`. |
| `#print axioms` | Stejná trojice ve všech 32 případech. Samotnému výpisu by mohl vadit změněný elaborátor, proto následuje samostatný průchod. |
| [AxiomCheck](../../../lean-cert/scripts/AxiomCheck.lean) | 42/42. Přímo ze zkompilovaného prostředí se prochází 32 závislostních uzávěrů, znovu se kontroluje přesný typ `theoremE : TheoremE` a devět strukturálních otisků. Kontrola odmítá dostupné `unsafe` konstanty. Otisk kontroluje stálost kódu vůči přečtené verzi, sám matematickou správnost nezaručuje. |
| [ModClosure](../../../lean-cert/scripts/ModClosure.lean) a `leanchecker` | Z hlaviček se načetlo 15 nových modulů, `IntegerComplexity.Basic` a `IntegerComplexity.PoC.Selfridge`. Všech 17 prošlo přehráním. Také `--fresh IntegerComplexity.Atlas.Results` úspěšně opakovalo kontrolu všech importů v novém prostředí. Stále se používá jádro Leanu. |
| [scan_export](../../../lean-cert/scripts/scan_export.py) | Python přečetl export 32 vět, ověřil přesnou množinu axiomů a nenašel žádnou deklaraci označenou jako nebezpečnou. |
| Nanoda | 3 918 deklarací, nula chyb typové kontroly, návratový kód 0. Tiskárna nahlásila `Unable to print axioms`. Seznam axiomů je doložen jinými kontrolami. Negativní běh se stejným exportem a zakázaným `Classical.choice` skončil očekávaným odmítnutím právě tohoto axiomu. |
| `con-leche` | Přijetí exportu, `accepted 3606 declarations (--verified)`, návratový kód 0. Jde o výpis jiného kontroloru s vlastním počítáním deklarací. |
| Volitelný pokus s `lean4lean` | Přímé čtení `.olean` nástrojem z téže distribuce skončilo chybou `incompatible header`. Ani režim `--from-export` v této binárce nesloužil k načtení daného souboru. Tento kontrolor se nezapočítává do úspěšných ověření. |

Vlastní důkaz je podmíněn korektností pravidel Leanu, standardními axiomy a věrností formulace matematickému záměru. Při běžném sestavení důvěřujeme také distribuovaným binárkám, čtení importovaných souborů a prostředí běhu. Nezávislé kontroly exportu snižují závislost na implementaci konkrétního jádra. Sdílejí ale exportér a nedokazují, že byl zvolen správný matematický problém. Proto je zásadní přečíst `Expr`, `eval`, `ones` a typ `tree_family`.

## Protokol vybraných příkazů

Následují skutečné výstupy čistého běhu. Řádek s odmítnutím axiomu patří výhradně záměrné negativní kontrole.

```text
Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)
Build completed successfully (24 jobs).
'IntegerComplexity.Atlas.expression_min' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.complexity_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.specification' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.necessary' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.saving' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.defect' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.sep_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.sep_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.roots' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.trajectory' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.seed' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.single' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.unbounded' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.full_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.insertion' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.records' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.prepend' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.encode' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.digits' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.targets' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.rich_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.construction' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.theoremE' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.fixed_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.tree_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.characterization' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.pair_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'IntegerComplexity.Atlas.many_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
axiom check: 42/42 OK
axioms in export: ['Classical.choice', 'Quot.sound', 'propext']
scan: OK
Checked 3918 declarations with no typechecker errors, 1 pretty printer errors: [
    "Unable to print axioms",
]
Error: export file declares unpermitted axiom "Classical.choice"
Negative control passed.
con-leche: accepted 3606 declarations (--verified)
replaying IntegerComplexity.Atlas.Results with --fresh
Atlas checks passed.
```
