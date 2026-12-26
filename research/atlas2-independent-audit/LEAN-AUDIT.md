# Lean 4 · nezávislá kontrola

Auditovaný strom `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Cesty níže začínají v `lean/IntegerComplexity/`. Pro adresář Atlas2 a jeho importy používám distribuci Lean 4.35.0, eb6cafb7290e8bd5f2937522d8d804f58f02bafc. Projekt používá základní knihovnu. V čistém checkoutu bez .lake prošel výchozí build (50 úloh). Dvě varování se týkají nevyhodnocení mocniny v SuperCount 46 a nepoužitého pravidla simp v Bridge 263. Prošel i příkaz `lake env leanchecker IntegerComplexity`. Samostatné cíle se překládají nad tímto stromem. Jde o kontrolu projektu lean/, bez tvrzení o jiných projektech.

Vlastní skript axioms.py zkontroloval přes #print axioms 243 pojmenovaných vět v 26 souborech Atlas2. Sjednocení uzávěrů je {propext, Classical.choice, Quot.sound}. Žádný sorryAx, vlastní axiom ani důvěra v překlad nativního kódu. Textové hledání v IntegerComplexity našlo native_decide jen ve vysvětlujícím komentáři ShiftPrime 10. Cíle v Audit.lean a obě opravené implikace mají stejnou trojici. To samo neověřuje význam formulace.

## Co znamenají definice

Atlas/Spec 17–40 váže C(n) pro n>0 na skutečné minimum počtu listů výrazu. Atlas/Stable 31–76 nejprve dokazuje spodní mez 3j, takže odčítání v přirozených číslech při definici L nic neusekne. star je dosažené minimum a K první index jeho dosažení. Monotónnost z něj dělá začátek konstantního konce. C(0)=0 se nesmí zaměnit se vstupem problému. Pro n=1 je C=1, star=0. Atlas/Affine 7–14,125 definuje F přes cesty od nulového posunu s kladným přičítáním a skutečným násobením. Násobení vyžaduje kladný zbylý posun. Target 15–20 a Runs 15–21 vyžadují kladné n.

## R-0359 má nemožnou premisu

**MAJOR GAP** při interpretaci jako formalizace ruční redukce. Reduction 24–27,168–180,202–205. Pro každé G a libovolnou funkci P je L1StarAt G P nepravdivé. Důkaz Audit.impossible se přeložil. Vezmu es=[], ℓ=0. Asc i GapsGe pro jednoprvkový seznam jsou splněny. Podle Family 143–150,177–182 je a=12, b=4 a k=P(0,1). Platí

$$C(12·3^k+4) = C(4(3^{k+1}+1)) \le 3k+8 < 3k+C(12)+3.$$

Už C(12)≥6 stačí. Důkaz obou implikací je korektní logika. Původní hypotéza v Leanu však není otevřená. Česká rodina vyžaduje ℓ≥3. Protipříklad nic neříká o mocninné dolní mezi samotné.

**Oprava ověřena.** repair.py generuje samostatný soubor nad nezměněným importem. Přidává 3≤ℓ do domény, předá ji v jediném místě volání (tam je ℓ=G(3+2n)+1≥4) a přejmenuje deklarace. domain_count i domain_power prošly. Jde o důkaz implikace, existence vhodných prahů zůstává otevřená. SubCount 15–24,34–39 a Dichotomy 35–42 dovolují filtr, takže lze vybrat jen ℓ≥3, případně ℓ≥7. Filtr stále true v SubCount vrací stejnou vadu. goodBlk_all počítá délku bez důkazu premisy. Při filtru stále false je odhad prázdný. Pro netriviální použití je nutný odhad počtu vybraných prvků.

## Překlad do nezávislých cílů

| Výsledek | Co ověření dává | Hranice |
|---|---|---|
| R-0331,0351 | Count 157–194 a SuperCount 13–30 dávají seznam bez duplicit pod X. Audit.count vyžaduje pro každý prvek skutečný pokles C(3^j n) pro j>0. | Umocněná délka seznamu je na druhou. Koeficient v přirozených logaritmech je asymptoticky 1/(120 ln 3), nikoli 0,1547. |
| R-0352,0355 | Runs 113,171,275–287. Audit.progressions a stableAP žádají M≥ρ, přímou nerovnost pro nějaké j nebo rovnost pro všechna j. | Pro každé q>0. Bez analytického odhadu velikosti prvního intervalu. |
| R-0308 | Onset 292–306 ověřuje i všechny sloupce při celočíselném DefectLe a prahu (3^(D+4))^13 + 2 len3 b + len3 a. | Neověřuje ostřejší κ ani κ_W. |
| R-0356,0404 | Weight 11–39 a DefectMono 14–26 dokazují součty a monotónnost. | Pokrytí, koeficienty, přesné konstanty i konečný výpočet jsou mimo tyto věty. |
| R-0372–377,0393 | Quadratic 333, Cubic 623–626,712–740, StableLower 88,175,292–295. Audit.cubic dává pro t≥1 skutečný poslední přísný pokles v j≥2t²(2t+1) a rozpočet 6t+2, s rovným koncem po j. | Velký horní parametr D sám nestačí na růst skutečného defektu. V cubic_t2_two je i dolní certifikát 3^(4t+1)n³≤2·3^star. |
| R-0398–399 | Audit.nine přeložil pro každé X existenci n≥X s posledním poklesem v j≥9 a δ_st≤9. Používá (3,1,3). | Cubic 621–626 má v komentáři 3q₁+1, kód požaduje 2q₁+1≤q₂≤2q₁n−1. Ani volné dva faktory, ani r≥3, Z, N* či exponenciální výsledek pro všechna D nejsou takto formalizované. |
| R-0394–396 | PlusCost 41,104,138,163 omezuje cesty a specializuje r=1,2. | Nedává stabilitu všech hlav ani úplnost expsolve. |

Nezaměňovat symbol „FORMALLY VERIFIED“ u pomocné věty s důkazem celého textového řádku. Další mosty, podmíněné redukce a jejich vstupy rozlišuje CLAIMS.md. Příkazy uvádí README.md.
## Rozšíření nad rámec kontrolované revize

`AllHeads.lean` generalizuje R-0394. Pro $a=27t+11,\ t>0$ je $b=9t+4$, takže $b-1$ je větší než 6 a má valuaci přesně 1. Nemůže to být $3^r u$ pro $u\le2$. Vlastní `Audit.residue` tím z `Path.plus_three` odvozuje $C_*(a)+3\le F(a,(a+1)/3)$. `Audit.allHeads` převádí výsledek na libovolný seznam rodiny při $\ell\ge3$, bez dalších mezer. `Audit.dichotomy` má v závěru přímo $C(3N)<C(N)+3$ pro všechna dost velká $k$, pokud není nestabilní už hlava. Všechny tři uzávěry mají jen výše popsané axiomy. Jde o výsledek auditu nad importovaným projektem, do počtu 243 ho nezahrnuji. Nezaměnit délku seznamu v této rodině za počet semínek v R-0399.

## Co dále ověřovat

1. Převzít opravenou doménu R-0359 a vyloučit slepé případy filtrů. Místo hypotézy pro všechny seznamy lze přímo kvantifikovat výstup konstrukce seznamů.
2. Pro T0049 nejprve definovat rozdělení indexů s povinným koncovým krokem a ověřit příklad s prázdným zbytkem. Potom lemmata o podepsaných koeficientech, přenosech, zarovnání a skládání. Nakonec současná indukce o ceně a rozkladech, rozšířená cesta a výběr konečného maxima prahů. Klíčový cíl má kvantifikovat každé $r\ge2$ i pořadí rozkladu.
3. Pro W oddělit obecné věty o pokrytí od konečného generátoru. Začít důkazem indukční meze pro $f(\mathbf1)$ a valuace. Pak zapsat ověřovač konečného stromu specializací pro $c_4$ a $c_5$. Za předpokladu úplnosti pokrytí lze ověřovat numerické listy jen celočíselnými nerovnostmi.

