# Atlas F3 · Formální důkaz věty E

**Stav k 21. prosinci 2026 — věta E je v Lean 4 dokázána v plném znění s pevnou rodinou.** Pro každou konečně podporovanou posloupnost nezáporných celých čísel existují kladná $a,b,k_0$, kde $3\nmid b$, taková, že pro všechna $k\ge k_0$ a všechna $j\ge1$ současně platí

$$
C(3^{j-1}(a3^k+b))+3=C(3^j(a3^k+b))+d_j.
$$

Přesný výrok je [`fixed_family`](../../../lean/IntegerComplexity/Atlas/Construction.lean). Jeho jediným předpokladem o posloupnosti `d : Nat → Nat` je existence meze, nad kterou jsou všechny hodnoty nulové. [`tree_family`](../../../lean/IntegerComplexity/Atlas/Results.lean) vyjadřuje tentýž závěr přímo pomocí výrazů a jejich počtů jedniček.

**Podklady.** [PR #27](https://github.com/Polik9000/integer-complexity-lab/pull/27), [přesná revize 6dfb0af](https://github.com/Polik9000/integer-complexity-lab/tree/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis), zejména PROOF, CLAIMS, DEPENDENCIES a REPORT. Větev `research/structure-atlas-f3-lean` vychází z `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. Vstupní výzkum a rukopisy zůstaly beze změny.

## Co ověřit při čtení

1. [Basic.lean](../../../lean/IntegerComplexity/Basic.lean) zůstává jedinou definicí výrazů. List má hodnotu i cenu 1. Uzly sčítají nebo násobí hodnoty a v obou případech sčítají náklady. Každé opakování se počítá. [Selfridge.lean](../../../lean/IntegerComplexity/PoC/Selfridge.lean) poskytuje $n^3\le3^{C(n)}$. Oba původní soubory prošly novým překladem a přehráním důkazů. Výpočetní certifikáty nejsou v závislostech výsledku.
2. [Spec.lean](../../../lean/IntegerComplexity/Atlas/Spec.lean) zavádí `C` z dokázané existence minima. `expression_min` dává optimální strom i nerovnost proti každému jinému stromu. `complexity_iff` dokazuje pro $n>0$ přesně `HasComplexity n k ↔ C n = k`. Pomocná hodnota `C 0 = 0` slouží k totalizaci, například při prázdném součtu odečtů. Žádný výraz nemá hodnotu nula.
3. [Stable.lean](../../../lean/IntegerComplexity/Atlas/Stable.lean) dokazuje $3j\le C(3^jn)$ a rovnici `price`, takže normalizace v přirozených číslech je přesná. `anti` obdobně zdůvodňuje nezápornost poklesů. V hlavním tvrzení se ceny vůbec neodečítají. Index $j-1$ je chráněn podmínkou $j\ge1$.
4. `Realizes` používá kroky $i\mapsto i+1$ pro všechna $i\ge0$. Hodnota $d_0$ je libovolná. `specification` dokazuje ekvivalenci s doslovným zadáním. `theoremE : TheoremE` dokazuje tuto propozici bez dodatečných vstupů. Pořadí je $\forall d\;\exists a,b,k_0\;\forall k\ge k_0\;\forall j\ge1$. Pro $k\ge1$ je také $3\nmid a3^k+b$.
5. [`trajectory`](../../../lean/IntegerComplexity/Atlas/Affine.lean) a [`rich_step`](../../../lean/IntegerComplexity/Atlas/Construction.lean) řeší dvě různá rizika. První věta sjednocuje práh pro všechny sloupce i nekonečný stabilní konec. Druhá dokazuje existenci celé rodiny s parametry volenými ve správném pořadí.

## Další uzavřené výsledky

| Výsledek | Deklarace |
|---|---|
| Nutnost konečného nosiče a realizovatelnost každého přípustného vzoru na libovolně velkých vstupech nedělitelných třemi | `necessary`, `characterization` |
| Přesné ceny a všechny optimální kořenové operace včetně remíz pro běžnou složitost, věta A | `affine`, `roots`, `trajectory` |
| Jediný pokles velikosti $G$ v kroku $h$, bez jediného pozdějšího poklesu | `single_prices`, `single` |
| Každá kladná dvojice $(K,\Delta)$, také $(0,0)$, žádné další dvojice | `pairs`, `pair_iff` |
| Současná neomezenost $K,\Delta$ na témže vstupu, už z důkazu §5 | `unbounded` |
| Přesná cena vložení a plán realizace libovolně mnoha událostí | `insertion`, `records`, `prepend`, `construction` |
| Libovolně velká řešení s alespoň $r$ různými prvočíselnými děliteli pro každé $r$ | `many_primes` |

## Rozdíly a omezení

Důkaz probíhá ve stávajícím projektu `lean/` bez nové knihovny. Pro uniformitu používá hrubší celočíselnou mez. Pro oddělení součinů využívá zbytek po dělení a pro §8 indukci s volnou polohou vysokého bloku. Tyto změny zachovávají všechny kvantifikátory. Při formalizaci jsem nenašel matematickou chybu ohrožující větu E. Každá alternativa má vlastní formální důkaz. Ověření závěru necertifikuje každou mez a větu v původním textu ani vědeckou prioritu.

## Kontroly

Čistý Lean 4.35.0 dokončil 24 úloh. Kontrola 32 vybraných vět vrátila pouze `propext`, `Classical.choice` a `Quot.sound`. Samostatný audit včetně otisků a typu prošel 42/42, následovalo přehrání 17 projektových modulů i všech importů v novém prostředí. Export přijaly Nanoda a `con-leche`. Nanoda měla chybu při tisku axiomů. Samostatný sken exportu ověřil jejich přesný seznam. Volitelný `lean4lean` měl nekompatibilní vstupní formát. Python testy základní větve prošly 222/222 s jedním upozorněním na budoucí změnu pytestu v doplňku AnyIO.

- [Mapa důkazů a srovnání s rukopisem](FORMALIZATION-MAP.md)
- [Axiomy, důvěryhodná základna a přepis kontrol](AXIOMS.md)
- [Reprodukce v čistém prostředí](REPRODUCE.md)
- [Přesné hranice a zadání nezávislých kontrol](REMAINING.md)
