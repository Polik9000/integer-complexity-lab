# Které otázky by Atlas C zodpověděl

Stav k 21. 12. 2026. Posuzuji [revizi C](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns) za předpokladu správnosti příslušných důkazů. „Zůstává“ zde znamená, že daná implikace z Atlasu C neplyne a v prověřených zdrojích jsem nenašel úplnou odpověď. Bibliografické údaje a verze jsou v [SOURCES.md](SOURCES.md).

## 1. Altmanova otázka má tři části

Přímý předchůdce je v [disertaci z roku 2014](https://hjaltman.github.io/thesis-FIXED.pdf#page=133), otázky 5.1.11 a 6.5.1 na tištěných stranách 121 a 183. Následují [arXiv:1606.03635v2, §2.4, otázka 2.5, s. 8](https://arxiv.org/pdf/1606.03635#page=8) a [Integers 18 (2018), A45, §2.4, otázka 2, s. 10](https://math.colgate.edu/~integers/s45/s45.pdf#page=10). Ve všech případech jde o celočíselnou složitost. Disertační otázka 6.5.2 se týká sčítacích řetězců a je jiná.

Položme $L_j=C(3^j n)-3j$, $C_*(n)=\min_{j\ge0} L_j$, $d_j=L_{j-1}-L_j$. Pak $K(n)=\min\{j:L_j=C_*(n)\}$ a $\Delta(n)=C(n)-C_*(n)$. Monotónnost a dolní mez dávají

$$
K(n)=\max(\{0\}\cup\{j:d_j>0\}),\qquad \Delta(n)=\sum_{j\ge1}d_j.
$$

| Část otázky | Odpověď za uvedeného předpokladu | Přesný dosah |
|---|---|---|
| Mohou obě veličiny libovolně růst? | Ano, i současně. Už věta B s prvním poklesem v kroku $h$ o nejméně $G$ dává $K\ge h$ a $\Delta\ge G$. | Věta E dává navíc každou kladnou dvojici přesně a dovoluje určit i rozložení úspor. Přesné dvojice ani obecné seznamy nejsou v otázce 2 výslovně požadovány. |
| Explicitní horní mez | Pro $K$ dává §2 RIGIDITY uzavřenou, velmi hrubou funkci defektu. Pro $\Delta$ existuje jednoduchá starší mez. | Doslovný požadavek mezí lze splnit. Optimální řád maxim do $x$ zůstává neurčený. |
| Přirozená hustota nestabilních čísel | Atlas ji neurčuje. | Není prokázána ani existence limity. Totéž platí pro hustotu jednotlivých vzorů. |

### Jak explicitní jsou meze

Označme $\delta(n)=C(n)-3\log_3 n$. Už Selfridgeova mez na každém násobku dává $0\le \Delta(n)\le\lfloor\delta(n)\rfloor$. Pro $n\ge2$ stačí dosadit $D_0=3\log_2 n-3\log_3 n$ díky binárnímu hornímu odhadu. Pro $n=1$ máme $K=\Delta=1$. Tím je odstraněna závislost na neznámém $C(n)$.

Pro stejné $D_0$ položme $e=2-3\log_3 2$, $M=\lceil 2^{D_0/e}\rceil$, $T=\lceil 2\cdot 3^{D_0/3}\rceil$. C dává

$$
K(n)\le \lfloor D_0/e\rfloor\,(\lceil\log_3 T\rceil+M+1).
$$

To je dokonce polynomiální mez v $n$ (nikoli v počtu číslic). Už starší pokrytí lídrů a odhad valuace dávají efektivní mez závislou na konečném seznamu polynomů. Rozdíl mezi těmito tvrzeními rozebírá [REPORT.md](REPORT.md). Pro opačný směr B uvádí současné dolní meze řádu $\log\log n$ na jedné nekonečné podposloupnosti. Z E bez kvantitativních prahů takový řád pro obecné vzory neplyne.

**Pozor na rozhodovací problém.** Na [s. 11 článku A45](https://math.colgate.edu/~integers/s45/s45.pdf#page=11) se po tabulce Altman ptá také na zařazení otázky $C_*(n)\le k$ do NP při binárním zápisu. Přímým svědkem kladné odpovědi je výraz pro $3^j n$ s nejvýše $k+3j$ jedničkami. Samotná polynomiální mez na $j$ v hodnotě $n$ nedává polynomiální délku rozvinutého výrazu v délce binárního zápisu. Zde uvedená hrubá horní mez proto tento problém neřeší.

## 2. Sousední hodnoty

[Arias de Reyna a van de Lune, §4.2, Conjecture 1, s. 9](https://arxiv.org/pdf/1404.1850#page=9) žádají nekonečné limsup rozdílu $C(m-1)-C(m)$. Tento závěr plyne už z pokrytí čísel omezeného defektu při $m=3^k$. Všechny jejich předchůdce $3^k-1$ mají trojkový ciferný součet $2k$, a tedy defekt jdoucí do nekonečna. C navíc dává konkrétní dolní odhad a v §2 PATTERNS **každou přesnou hodnotu od $-1$ výše nekonečněkrát**. To neudává první výskyt ani jeho řád. [A244743](https://oeis.org/A244743) hledá první výskyty pro nezáporné hodnoty.

## 3. Dva druhy složitosti a kompaktní množiny

[Arias de Reyna, Integers 24 (2024), A21, §4, s. 11](https://math.colgate.edu/~integers/y21/y21.pdf#page=11) se ptá na jednoznačnost aritmetického kompaktu s poměrem i modulem 3 a prvním prvkem 2. Jeho věta 2 pro standardní kompakt $\mathcal K$ dokazuje identifikaci jeho funkce se stabilní složitostí. V §4.2 popisuje Altmanův kandidát $\mathcal H$ pro pravidlo dovolující při sčítání jen inkrement a uvádí ekvivalenci rovnosti kompaktů s rovností stabilních cen.

* Věta D řeší aritmetickou otázku. Odděluje $I_*$ a $C_*$ a dává neomezený rozdíl. To je silnější než odlišnost běžných cen $I$ a $C$.
* Podle identifikace v §4.2 by z toho plynulo $\mathcal H\ne\mathcal K$. Samostatné tvrzení o nejednoznačnosti vyžaduje doložit pro $\mathcal H$ všechny axiomy, parametry, první prvek a identifikaci jeho funkce. C tuto prověrku neprovádí.
* Přesný začátek eventuality pro $73\cdot3^k+79$ ani stabilita při $k=21$ z asymptotické věty neplynou. V §4.2, Remark 2, s. 14 je pro tento vstup kontrola vnějších exponentů pouze od 0 do 54.

## 4. Prvočísla a další otevřené směry

1. **Hypotéza C19** žádá pro každý vzor nekonečně mnoho prvočíselných vstupů, včetně nulového vzoru. Už tento zvláštní případ žádá nekonečně mnoho stabilních prvočísel. Je třeba odlišit prvočíslo jako koeficient $p$ od prvočísla jako konečného $n$. Ani existence prvočísel v aritmetických posloupnostech neřeší exponenciální posloupnost $a3^k+b$. Pro některá $a,b$ mají dokonce všechny členy pevného dělitele. U nulového vzoru je jednoduchá rodina $3^k+1$ pro $k\ge1$ sudá.
2. **Konečné prefixy** jsou slabší. V [tabulce C](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/data/prime-prefix.csv) se na prvočíslech objevuje 29 z 30 sledovaných prefixů s posledním kladným členem. Chybí $(0,4)$, jehož jediný záznam je složený vstup 40 324 589. Toto nevylučuje pozdější poklesy ani prvočíselné svědky mimo rozsah.
3. **První výskyt, četnost a efektivita** jsou rozdílné cíle. Z E a Altmanova algoritmu 9 lze číselně prohledávat $3\nmid n$ a jednou skončit u nejmenšího svědka libovolného zadaného seznamu. To neposkytuje praktickou mez pro hledání. Jediná rodina s fixními $a,b$ dodá do $x$ jen $O(\log x)$ různých členů.
4. **Jiné problémy** zahrnují nekonečnost prvočísel vyžadujících při optimalizaci jiný součet než inkrement, strukturu stabilních prvočísel v daných třídách a obecnou hypotézu H-0003 o Fermatových součinech. Konstrukce složených svědků ani nutné podmínky na optimální dělitele tyto problémy neuzavírají.
