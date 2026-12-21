# D1 · Závislosti a kvantifikátory

**Rozsah.** Předmětem je [Atlas C, PR 23](https://github.com/Polik9000/integer-complexity-lab/pull/23) v jediné revizi [48f5a47259b9461bbab543cc8df6df4474949af7](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). D1 vychází z `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. C se do D1 nepřebírá. Odkazy s čísly řádků míří do kontrolované verze. Evidence, záznam kontroly i bibliografie jsou lokální pro D1.

## Co je nutné k větě E

Každá šipka v tabulce značí nutný krok **v kontrolovaném důkazu**. Souběžné aplikace A nepatří do této posloupnosti. Stav analytických kroků je `PROVEN` v rozsahu [rekonstrukce](PROOF-RECONSTRUCTION.md).

| Krok | Vstup → výstup | Kde se kontroluje původní argument |
|---|---|---|
| A1 | Optimální podstromy, logaritmická mez, přenosy → mez ciferného součtu, kladný minimální nenulový defekt a mez malého sčítance | [RIGIDITY 7–23](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md#L7-L23) |
| A2 | A1 na prvním stabilním násobku, rozvinutí součinů a sčítání valuací → $K_P(n)\le V(D_0)$ | [RIGIDITY 25–36](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md#L25-L36) |
| A3 | A1 a omezená váha roznásobení → menší činitel dělí obě části, menší sčítanec je nejvýše $b$ | [RIGIDITY 38–49](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md#L38-L49) |
| A4 | A3 a indukce podle $b$ → přesné ceny i všechny optimální kořeny. Teprve A2 umožní přejít k minimu přes vnější exponent | [RIGIDITY 51–70](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md#L51-L70) |
| E1 | A3 pro omezenou přirážku ve stabilní ceně, A4 a subaditivita → (1), přenos rezervy (2), zdroj (3) | [PATTERNS 13–39](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L13-L39) |
| E2 | E1, A2 a A4 → jeden pokles a sousední rozdíly přímo. Pro tuto větev není třeba (4) | [PATTERNS 41–47](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L41-L47) |
| E3 | E1, A4, omezené váhy, velikost $a$ a stabilita $t$ → vynucení $y$, cena dřívějších odečtů, (4) pro pevné $j$. A2 → (4) pro všechna $j$ | [PATTERNS 49–96](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L49-L96) |
| E4 | (4) a průběžná minima běžných cen → přechod (5), plán a předem známá celková úspora (6) | [PATTERNS 98–112](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L98-L112) |
| E5 | Nízké číslice a (6) → formální (7)–(8) → oddělení poloh → skutečné váhy. A4 a A2 dávají stabilní $t_i$. E1 zajišťuje rezervy. E3 a E4 realizují seznam | [PATTERNS 114–165](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L114-L165) |
| E6 | Volný poslední exponent a periodičnost jednotek modulo mocniny prvočísel → libovolný pevný dolní limit počtu prvočíselných dělitelů | [PATTERNS 167–169](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md#L167-L169) |

## Pořadí voleb

| Výrok | Co je fixováno před prahem | Co je jednotné a co lze měnit |
|---|---|---|
| A2 | Gramatika $P$ a horní mez $D_0\ge0$ | Jedno $V$ pro všechna $n$ s defektem nejvýše $D_0$. Pro $a3^k+b$ je $V$ nezávislé na $k$. |
| A4 | $P,a,b$ | Běžná cena a kořeny od jednoho prahu v $k$ pro danou dvojici. Pro $b=0$ jen cena. Pro posun $j$ se používá dvojice $(a,3^j b)$ a exponent $k+j$. |
| (2) | $a,b,H$, kde $H\ge0$, $3\nmid b$, $b<a$, $\gamma(a)>H+s(b)$ | Závěr platí pro všechna dost velká $k$. Stačí maximum přes konečně mnoho dělitelů $b$. |
| (3) | $c>0$, $3\nmid c$, libovolná konečná rezerva | Všechna dost velká $\ell$. Při změně $c$ se smí změnit práh. |
| (4) | Kladné celé $h$, stabilní $t>0$, meze $W,S$ | Nejprve práh pro $a$. Pro každé vyhovující $a$ pak práh v $k$ závislý na $a,b$, nezávislý na $j$. Nežádá se jednotný práh v $k$ přes všechna $a$. |
| (5)–(8) | Konečný seznam a jeho délka $R$ | Nejprve jeden dost velký $m$, potom $\ell$, pak $k_1,\ldots,k_R$ postupně s již pevnými vstupy. Poslední exponent může běžet po celém konci posloupnosti přirozených čísel. |
| Prázdný seznam | Například $c=1$ | Volný je přímo exponent $\ell$ v (3). |

A2 je podstatná na dvou místech. Jednak opravňuje vyhodnotit stabilní cenu pomocí konečného minima, jednak dovoluje prokázat shodu dvou celých trajektorií z konečného úseku, pokud je znám také začátek konstantního konce na pravé straně. Pouhé bodové tvrzení „pro každé $j$ od jistého $k$“ by pro žádné z těchto použití nestačilo.

## Ostatní větve důkazu

| Předmět | Další vstup a druh důkazu |
|---|---|
| A a E včetně prázdného seznamu | Elementární důkazy. Žádné vypočtené optimum, existence stabilních prvočísel, věta o počtu prvočísel ani pokrytí pomocí low-defect polynomů. E6 navíc používá elementární Eulerovu kongruenci, pro kterou je zde i krátký důkaz. |
| B, C a neomezený rozdíl v D | A, čtvrtý moment číslic na všech řetězcích a dolní odhad počtu prvočísel v intervalu s pevným poměrem krajů. Stačí prvočíselná věta. Nikde se nepředpokládá nezávislost číslic prvočísel. |
| D pro 73 | A a malé přímo přezkoumatelné celočíselné kontroly. Bez použití tabulky A či stabilitní klasifikace do 106. |
| Kompakta $H,K$ | D plus identifikace stabilních cen s příslušnými funkcemi na kompaktech. V C je to výslovně podmíněná implikace. |
| [TRANSFER](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/TRANSFER.md) a [protipříklad k zesílení (4)](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/COUNTEREXAMPLES.md#L26-L32) | Obecný výrok pro stabilní prvočíslo je analytický. Konkrétní stability malých čísel včetně rodiny 230 používají Altmanovu větu 8.2 a malé přesné ceny. Maska v H-0003 je podmíněna rovností pro příslušné $j$. |
| Měření a protipříklady k extrapolacím | Konečné výpočty v uvedených mezích. Žádné měření nevstupuje do A ani E. Záznam přehrání a omezení jsou v [registru tvrzení](CLAIMS.md). |

Zdroje jsou rozebrány [samostatně](SOURCES.md). Označení $K$ pro kompaktum v literatuře nemá souvislost s indexem $K(n)$. Symbol $D_i$ v konstrukci je celočíselná úspora, kdežto $D(n)$ v A je reálný defekt.
