# Proč musí optimální zápis M₆₇ končit přičtením jedničky

Výzkumná zpráva ICL · 18. prosince 2026 · [EXP-0009 a reprodukce](../experiments/EXP-0009-mersenne-rank/) · [evidence a její úrovně](../CLAUDE.md#4-evidence-statuses)

## Výsledek ve dvou minutách

Doporučená kapitola knihy Michala Křížka, Lawrence Somera a Aleny Šolcové pomohla určit, **jak musí vypadat poslední krok optimálního výrazu**. Z rovnosti $M_{67}=193707721\cdot761838257287$ samotné délku nejkratšího zápisu nevyčteme. Když však známe ceny obou činitelů, můžeme určit nejnižší možnou cenu mezi zápisy končícími netriviálním násobením. Zbývají jen součty. Ty lze po skupinách vyloučit.

| Výrok | Stav | Co lze doložit |
|---|---|---|
| $C(193707721)=58$, $C(761838257287)=84$ | `COMPUTATIONALLY VERIFIED` | Dvě sady dolních certifikátů, kontrola upravených kopií a konkrétní výrazy pro horní meze. |
| $130\le C(M_{67})\le140$ | `FORMALLY VERIFIED` | Obě nerovnosti samostatně v Lean 4. Dolní mez nepotřebuje faktorizační algoritmus ani databázi složitostí. |
| $C(M_{67})=140$ | `COMPUTATIONALLY VERIFIED` | Potvrzení R-0203 jiným certifikátem. Původní hodnota se nemění. |
| Každý optimální strom pro $M_{67}$ má v kořeni $1+(M_{67}-1)$ až na pořadí | `COMPUTATIONALLY VERIFIED` | Všechny ostatní součty stojí alespoň 141, netriviální součin 142. Tvar zbytku nemusí být jednoznačný. |
| $C(M_{68})=141$, $C(M_{69})=144$ | `COMPUTATIONALLY VERIFIED` | Nové dolní certifikáty doplňují výrazy a shodu obou řešičů z EXP-0008. |
| Přímý Zeckendorfův součet pro $M_{67}$ stojí nejméně 1 488 | `COMPUTATIONALLY VERIFIED` | Sečtení 24 samostatných celočíselných dolních mezí. Cena jednoho konkrétního výrazu je 1 725. |
| Exponenty, na nichž je binární mez Balodise přesná, mají přirozenou hustotu nula | `CONJECTURE` do nezávislé kontroly | V §7 odvozuji i silnější odhad $O(X^{299/300})$ pro počet takových exponentů do $X$. Jde o výrok o exponentech, nikoli o náhodných celých číslech. |

**Pro středoškoláka.** Představ si, že za každou napsanou jedničku platíš korunu. Dvojka stojí dvě koruny. Když stejné číslo potřebuješ ve dvou závorkách, platíš obě kopie. Například $15=(1+1+1)(1+1+1+1+1)$ stojí osm. Při hledání nejlevnějšího zápisu stačí začít u poslední operace. U našeho čísla už máš účtenku na 140 korun. Coleovo násobení má nejlevnější možnou účtenku na 142. U součtů zbývá zjistit, zda by stačilo 140 korun, kdyby obě strany byly větší než jedna. Výpočet vyloučil všechny takové možnosti. Každý, kdo získá stejnou cenu 140, tedy musí na konci přičíst právě jedničku.

**Jak si vyložit obecný výsledek.** Pro exponent $k$ máme jednoduchý návod založený na jeho dvojkovém zápisu. Třeba u $k=67$ dává nejkratší možný výraz. U $k=70$ už známe lepší. V §7 zkoumám, jak často může být tento konkrétní návod nejlepší. Navržený důkaz říká, že mezi prvními $X$ exponenty se bude podíl takových případů blížit k nule. I tak jich může být nekonečně mnoho.

### Co přesně počítáme

$C(n)=\lVert n\rVert$ je minimum počtu listů stromu s listy 1 a vnitřními operacemi $+$ nebo $\times$. Žádné dělení, záporné členy, mocnění jako operace, slepování číslic ani společné podvýrazy. Mocniny a rozdíly v identitách popisují hodnoty. Každý vydaný horní svědek prochází [striktním parserem](../algorithms/expression.py). U symbolických konstrukcí výslovně účtujeme každý výskyt. Paměť výsledků při hledání šetří čas programu, nikoli jedničky.

V dalším textu je $M_k=2^k-1$ pro **všechna** $k\ge1$, $A(k)=C(M_k)-2k$, $H$ počet jedniček ve dvojkovém zápisu a $B(k)=\lfloor\log_2 k\rfloor+H(k)-3$ pro $k\ge2$. Odkazy [KSS], [I], [AZ], [A], [He], [AV], [KO] jsou rozvedeny na konci. Údaje z pramenů mají status `LITERATURE`, čísla z EXP-0009 `COMPUTATIONALLY VERIFIED`, porovnání výkonu `OBSERVATION`. U nových obecných odvození bez nezávislé revize používám konzervativní `CONJECTURE` i tam, kde předkládám úplný argument. Přesná tvrzení ověřená jádrem mají vlastní označení.

## 1. Kde začínalo ICL

Výchozí [hlavní větev 3a50dea](https://github.com/Polik9000/integer-complexity-lab/tree/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8) včetně PR [#12](https://github.com/Polik9000/integer-complexity-lab/pull/12). Obsah [#10](https://github.com/Polik9000/integer-complexity-lab/pull/10) se na hlavní větev dostal přes [#11](https://github.com/Polik9000/integer-complexity-lab/pull/11). Žádný z předchozích dvanácti PR nebyl při průzkumu otevřený.

| Už existovalo | Dopad na tuto práci |
|---|---|
| [EXP-0001](../experiments/EXP-0001-m61-benchmark-reproduction/), [slepé cesty](failed-approaches.md) | Rozklady $n=dm+r$ s malými parametry dávaly u M61 cenu 127 až 129. Rozšiřování heuristiky samo nedává dolní mez. |
| [PR #2](https://github.com/Polik9000/integer-complexity-lab/pull/2), [důkaz vyhledávání](proof-exact-search.md), [EXP-0003](../experiments/EXP-0003-independent-verification/) | Rozpočtová rekurze, Selfridge, všechny dělitele z faktorizace a druhý program Q. He. Oba řešiče sdílejí matematickou myšlenku. |
| [PR #3](https://github.com/Polik9000/integer-complexity-lab/pull/3), [#4](https://github.com/Polik9000/integer-complexity-lab/pull/4), [#5](https://github.com/Polik9000/integer-complexity-lab/pull/5), [#6](https://github.com/Polik9000/integer-complexity-lab/pull/6) | Dolní certifikáty, Prattovy doklady prvočíselnosti, omezení důvěry na $C(1)=1$, zpevnění validace. Záměna typu čísla nebo cíle už v minulosti představovala skutečné riziko. |
| [PR #7](https://github.com/Polik9000/integer-complexity-lab/pull/7), [#8](https://github.com/Polik9000/integer-complexity-lab/pull/8), [připravenost K61](EXP-0007-kpilot-hardening/k61-readiness-assessment.md) | Formální kontrola rozdělená do částí do $k=40$. U M61 zůstává historická kontrola přes `native_decide` výpočetní. Tato práce nemění `lean-cert/`. |
| [PR #9](https://github.com/Polik9000/integer-complexity-lab/pull/9), [EXP-0008](../experiments/EXP-0008-mersenne-k62plus/), [H-0003](../hypotheses/H-0003-iraids-observation2-all-j.md) | $k=40,\ldots,67$ mělo certifikáty, pro 68 a 69 chyběla dolní část. H-0001 a H-0002 řeší M61, H-0003 zůstává otevřená i po této práci. |

Rozhodnutí B-6 vyžaduje při prořezávání přijatý výraz, dolní certifikát s pevně určeným cílem a odmítnutou upravenou kopii. Není dovoleno odvozovat přesnou hodnotu ze shody dvou řešičů. Nové výsledky držím odděleně od historických měření a od přísnějšího historického ukazatele EXP-0008, který jmenoval konkrétní původní kontrolory.

## 2. Co skutečně poskytuje monografie

Pracuji s vydáním 2021 [KSS]. Všechny stránky níže jsou **tištěné**. Strana 83 je v použitém PDF na pozici 96 a strana 166 na pozici 178. V knize jsou Mersennova čísla v §4.1 definována jen pro prvočíselné exponenty. To je zásadní už u věty 4.2. Doporučené pasáže posuzuji jako zdroj otázek. Autorům nepřipisuji žádné z odvození ICL.

### Všech deset vět §4.1

| Věta a strana | Matematický obsah vlastními slovy | Hodnota pro ICL a verdikt |
|---|---|---|
| 4.1, s. 81 | Je-li $M_k$ prvočíslo, je prvočíslem i $k$. V důkazu (4.1) stojí rozklad $M_{ab}=M_a R_{2^a}(b)$, kde $R_z(b)=1+z+\cdots+z^{b-1}$. | **GO** pro konstrukce. Známé zdvojení a ztrojení už používá [I]. Zkouším jejich volbu podle číslic exponentu. |
| 4.2, s. 83 | Jedno prvočíslo nemůže dělit dvě různá $M_p$ s prvočíselnými exponenty. | **NO-GO** jako obecný filtr ICL. Například 3 dělí $M_2$ i $M_4$. |
| 4.3, s. 83–84 | $\gcd(M_m,M_n)=M_{\gcd(m,n)}$ podle (4.3). Zejména nesoudělnost odpovídá nesoudělným indexům. | **CONDITIONAL GO** pro opakované faktorizace. Lze sdílet výpočet dělitelů, cena výrazů zůstává součtem. |
| 4.4, s. 84 | Lucasův–Lehmerův test pro liché prvočíselné $p$ začíná čtyřkou, po $p-2$ krocích $y\mapsto y^2-2$ zkouší nulu modulo $M_p$. | **GO** pro kontrolu prvočíselnosti. **NO-GO** pro cenu. Odčítání v testu do výrazu nesmí. |
| 4.5, s. 85 | Každý prvočinitel $q$ čísla $M_p$ pro liché prvočíslo $p$ je $1\bmod 2p$. Řád dvojky je $p$ a $q-1$ je sudé. | **GO** pro specializovaný výběr dělitelů, také pro krátký důkaz níže. Podmínka je nutná, nepostačuje. |
| 4.6, s. 85 | Pro tytéž exponenty je každý dělitel $\pm1\bmod 8$. Pro prvočinitele plyne z kvadratického charakteru dvojky, pro součiny z uzavřenosti znamének. | **GO** v kombinaci s 4.5. Pro dělitele $M_p-x$ tvrzení neplatí obecně. |
| 4.7, s. 86 | Z prvočísla $M_p$ vznikne sudé dokonalé číslo $2^{p-1}M_p$. | **CONDITIONAL GO** pro jinou rodinu, $C(2^{p-1}M_p)\le2(p-1)+C(M_p)$. Tato nerovnost platí i bez dokonalosti. |
| 4.8, s. 86–87 | Každé sudé dokonalé číslo se takto získá. | **NO-GO** pro omezení poslední operace M67. Jde o klasifikaci hodnot a $M_{67}$ je složené. |
| 4.9, s. 87 | Opakovaný desetinný ciferný součet sudého dokonalého čísla většího než 6 dává 1. | **NO-GO** jako samostatná dolní mez. $1,10,19$ mají stejný digitální kořen a různé ceny. Skutečná maxima tříd zbytků zkouším v §5. |
| 4.10, s. 88 | Pro $p>2$ má sudé dokonalé číslo rozklad na prvních $2^{(p-1)/2}$ lichých krychlí. | **NO-GO** pro přímou konstrukci ve velkém. Již počet kladných členů je exponenciální v $p$, standardní součin stojí $O(p)$. |

Na s. 82–83 je příběh Coleovy faktorizace z roku 1903 a samotná rovnost. Historické vyprávění nepotřebujeme k ověření součinu. Část o tehdejších rekordech je časově vázaná na vydání knihy.

### Další místa, která mění volbu postupu

* **§4.2, s. 90–96, §4.6, věta 4.24 na s. 103 a §4.9, (4.33) na s. 114.** Fermatovy faktory vysvětlují $M_{2^j}=\prod_{i=0}^{j-1}(2^{2^i}+1)$. Jednotlivé ceny nelze sčítat jako dolní mez. Pro prvočíslo $p\equiv3\bmod4$ je $2p+1$ dělitelem $M_p$ právě při prvočíselnosti $2p+1$. U $p=67$ vypadne 135. Desetinné repunity motivují zobecnění v §7. **GO** pro repunity.
* **§7.3–7.5, s. 160–167.** Píšu $F_i$ místo knižního $K_i$, $F_0=0,F_1=1$, $L_0=2,L_1=1$. Obě posloupnosti sčítají dva předchůdce. Věta 7.1 na s. 166 dává právě jeden součet různých $F_i$, $i\ge2$, bez sousedních indexů. Věta 7.2 zaručuje existenci součtu různých Lucasových čísel, bez stejného tvrzení o jednoznačnosti. Například $3=L_2=L_0+L_1$. **GO** pro testy transformací, **NO-GO** jako princip optimálnosti.
* **7.3–7.5, s. 167.** $\gcd(F_m,F_n)=F_{\gcd(m,n)}$. Pro $m\ne2$ odpovídá dělitelnost Fibonacciho čísel dělitelnosti indexů, u $L_m$ pro $m>1$ musí být podíl indexů lichý. Pro součin $F_mF_n$ ve $F_{mn}$ je kritériem $\gcd(m,n)\in\{1,2,5\}$, u Lucasových čísel pro $m,n>1$ lichost a nesoudělnost obou. **CONDITIONAL GO** pro návrh součinů. Dělitelnost neudává cenu podílu.
* **7.6–7.8, s. 167.** Poslední dvě číslice $F_{p^2}$, Lamého počet dělení a Haltonovo pravidlo pro zbytek či jeho doplněk dávají jiné informace než cenu stromu. Z Haltonovy identity lze po kontrole znaménka odvodit kladné párování v §3. **GO** jen pro tuto transformaci.
* **7.9–7.14, s. 168–171.** Kritéria prvočinitelů, perioda modulo $m$ a primitivní dělitelé mohou urychlit faktorizaci konkrétních členů. V 7.10 jde o $M_p\mid L_{2^{p-1}}$ pro Mersennovo prvočíslo a $p\equiv3\bmod4$. Hypotéza pro 67 chybí. Ani znalost násobku nedovoluje bezplatné dělení. **NO-GO** pro přenos dolní meze na M67.
* **§7.10–7.13, s. 173–178.** U polynomu (7.14) mohou být záporné koeficienty. Naopak 7.15 převádí deset po sobě jdoucích členů Fibonacciho rekurence na $11f_7$ a může poskytnout skutečné zkrácení. Věty 7.16–7.17 propojují Lucasův–Lehmerův test se zobecněnou Lucasovou posloupností, odlišnou od $L_i$ výše. Věty 7.18–7.19 o řádu výskytu prvočinitelů pomáhají hlavně při faktorizaci. **CONDITIONAL GO** pro kladné bloky.
* **§7.14–7.16, s. 179–181 a §8.2, s. 195–199.** Pokrytí tříd zbytků vybranou posloupností v 7.20–7.22 je jiné než pokrytí všemi výrazy na daný rozpočet. V 7.23–7.24 vylučuje součet dvou nesoudělných čtverců prvočinitele $3\bmod4$ u lichého indexu. Dokonalost, trojúhelníkový tvar v 8.21 ani tyto místní filtry se nepřenášejí na libovolné sčítance. **NO-GO** jako univerzální pravidlo prořezávání.

## 3. Zeckendorfův rozklad a kladná algebra

Položme $N=M_{67}=147573952589676412927$. Bereme vždy největší přípustné Fibonacciho číslo. Po odebrání $F_j$ je zbytek menší než $F_{j-1}$, jinak bychom rovnou mohli vzít $F_{j+1}$. Tím vysvětlujeme vynechání sousedního indexu. Jednoznačnost lze vidět indukcí. Největší povolený součet s indexy menšími než $j$ je $F_j-1$. Pro $j=3$ máme 1 a pro další krok zvolíme největší člen a pokračujeme ob index. Největší odlišný člen dvou zápisů se tedy menšími členy nedá nahradit.

**Výpočetně ověřený seznam indexů** v konvenci $F_2=1$ je

$$
\begin{aligned}
&98,93,82,78,74,71,68,61,59,57,53,49,\\
&46,43,36,34,32,27,25,21,17,15,13,10.
\end{aligned}
$$

Jejich součet hodnot je přesně $N$. Číslo 24 měří počet sčítanců. Pro listy stromu je určující jiné číslo. Označme $\lambda(v)=\min\{j\ge0:v^3\le3^j\}$. Ze Selfridgeovy meze plyne pro každou přímou realizaci s oddělenými členy

$$
\sum_i C(F_i)\ \ge\ \sum_i\max(1,\lambda(F_i))=1488.
$$

Už $F_{98}$ a $F_{93}$ vyžadují dohromady nejméně $127+121=248$. Nepotřebujeme přesné hodnoty ani pro tyto dva členy. Žádné takové omezení neplatí pro cenu celého $N$ po neomezené přestavbě výrazu.

### Co se stalo po skutečném vytknutí

Z Binetových vztahů [KSS, (7.5)–(7.6)] nebo přímo indukcí podle rekurence vyjdou pro $m>d\ge1$ identity

$$
F_m L_d=F_{m+d}+(-1)^d F_{m-d},\qquad
L_m F_d=F_{m+d}-(-1)^d F_{m-d}.
$$

Proto lze každou dvojici **stejné parity indexů** nahradit kladným součinem. Pro sudé $d$ použijeme první identitu, pro liché druhou. Například $F_6+F_4=8+3=L_5 F_1=11$. Ve vzorci může vyjít faktor 1. Kód ho poctivě počítá, pokud zvolí tento kandidát. Obecně jej lze vypustit. Totéž odvození poskytuje $F_{2m}=F_mL_m$, $F_{2m+1}=F_m^2+F_{m+1}^2$ a pro liché $m$ také $L_{2m}=L_m^2+2$. Každý čtverec obsahuje dvě kopie.

Program vyzkoušel 3 130 kandidátů pro jednotlivé členy. Kombinuje přesnou tabulku do 10 000, binární zápis a kladně přepsané identity. Potom dynamickým programováním hledá nejlepší rozdělení každého seznamu jedné parity na jednotlivé členy a dvojice sousední **v seřazeném seznamu té parity**. U M67 šlo o 22 kandidátů na pár. Není to optimum přes všechna párování. U Lucasových čísel jde o jednu sestupnou volbu.

| $k$ | Dolní mez přímého součtu $F$ | Nalezený přímý $F$ | Po párování $F$ | Přímý $L$ | $C(M_k)$ |
|---:|---:|---:|---:|---:|---:|
| 40 | 614 | 705 | 393 | 1 012 | 82 |
| 50 | 867 | 999 | 571 | 843 | 103 |
| 61 | 1 581 | 1 836 | 1 015 | 1 961 | 127 |
| 67 | 1 488 | 1 725 | 974 | 2 142 | 140 |
| 68 | 1 937 | 2 243 | 1 195 | 2 559 | 141 |
| 69 | 2 002 | 2 328 | 1 255 | 2 541 | 144 |

Na rozsahu $2\le k\le69$ zlepšilo párování přímý výraz v 65 z 68 případů. Ceny ICL dosáhlo jen pro $k=2,4,6$. Při zachování oddělených skupin podle parity platí i po **libovolném** zjednodušení uvnitř obou skupin dolní mez 248, protože každá obsahuje jeden z největších dvou členů. Ještě silnější závěr dá §4. Žádný neprázdný vlastní podsoučet seznamu není 1, neboť nejmenší člen je $F_{10}=55$. Optimální strom M67 tedy nemůže v kořeni sečíst dvě neprázdné skupiny původních členů. Tato překážka mizí, pokud transformace poruší rozdělení nebo vytvoří jednotkový zbytek. **NO-GO** pro pokračování v pouhém párování, **CONDITIONAL GO** pro identitu s levným zbytkem a novým rozkladem velkého členu.

## 4. Coleův součin a poslední operace

Označme $p=193707721$ a $q=761838257287$. Kontrolní dělení všemi celými čísly od 2 do 13 917, respektive 872 833 včetně, ověřilo prvočíselnost. Kontrola celého součinu dává $pq=N$. Tato kontrola nepoužívá Millerův–Rabinův test řešiče. Další nezávislou evidencí jsou Prattovy záznamy uvnitř dolního certifikátu pro $N$. Lucasův–Lehmerův test dal po 65 krocích zbytek 44 350 645 312 365 507 266, tedy složenost bez určení činitelů.

### Co zrychlují kongruence

Podle 4.5–4.6 je každý prvočinitel $r=134h+1$ a $r\equiv\pm1\bmod8$. To je přesně $h\equiv0,1\bmod4$, tedy $r\equiv1,135\bmod536$. Do $\lfloor\sqrt{N}\rfloor=12148001999$ zbývá pro $h\ge1$ celkem 45 328 365 možností před kontrolou prvočíselnosti. Jde o výpočet počtu kandidátů, ne o časový rekord faktorizace. Třídy dávají i ruční vyloučení dělitelů 2 až 256. Jediným kandidátem na **prvočinitel** je 135, což je násobek pěti.

Slepé přenesení tříd na $N-1$ je chybné už kvůli děliteli 2. U $M_{68}$ je chybné i v kořeni, neboť $3\mid M_{68}$. Obecná rekurze proto ponechává úplnou faktorizaci každé zkoumané hodnoty.

### Co vyloučí certifikát

1. **Násobení.** V optimu nemá smysl násobit jedničkou. Jediný zbývající typ součinu je $p\cdot q$. Jeho minimum je přesně $58+84=142$. Dolní nerovnost platí pro oba podstromy odděleně, horní dává jejich spojení. Plyne z toho též konkrétní ztráta dvou jedniček proti neomezenému optimu.
2. **Velké součty.** Pro $x\le N/2$ je $x(N-x)$ rostoucí. Je-li $x+(N-x)$ realizovatelné na 140 jedničkách, musí $[x(N-x)]^3\le3^{140}$. Pro $x=124$ ještě test projde, pro 125 už ne.
3. **Zbylé součty kromě jedničky.** Po kontrole všech záznamů označme dolní meze $L$. Ověření všech $123$ dvojic dává $\min_{2\le x\le124}(L(x)+L(N-x))=141$. Tuto dodatečnou povinnost je nutné opravdu ověřit. Certifikát pouze pro $C(N)>139$ by nevyloučil rovnost 140 u jiného rozkladu. [Řádek m67](../experiments/EXP-0009-mersenne-rank/rank.jsonl) ukládá i jednotlivá skóre v pořadí podle $x$. Druhá kontrola je počítá znovu.
4. **Jednička.** $M_{67}=1+2 M_{66}$ dává cenu $1+2+137=140$. Vlastní svědek jde postupně přes exponenty $2,4,8,16,32,33,66,67$. Výraz před posledním přičtením má cenu 139. Kdyby šel zkrátit, zkrátilo by se i $N$.

**Důsledek pro $T=N-1$.** Platí $C(T)=139$ a v terminologii [AZ, Def. 3.1] je $T$ solidní, tedy aditivně nerozložitelné v optimu. Kdyby $T=a+b$ mělo optimální cenu a $a\le b$, pak $b\ge2$ a $(a+1)+b$ by byl optimální zápis $N$ se dvěma členy většími než jedna. To jsme vyloučili. Závěr má stejný výpočetní status jako audit kořene. Neříká, že uvnitř $T$ je jediným možným násobením $2M_{66}$.

**Přenositelné kritérium.** Pro cílové $n$ a cenu $u$ stačí svědek $1+(n-1)$ na $u$ jedničkách, vyloučení cen $\le u$ u všech netriviálních součinů a součtů s oběma částmi většími než jedna a dolní mez $C(n-1)\ge u-1$. Pak je $C(n)=u$, přičtení jedničky je povinné a pro $n\ge4$ je předchůdce solidní. Důkaz je ve čtyřech krocích výše. Obecnou formu nepoužíváme jako filtr před ověřením jejích předpokladů.

## 5. Krátká dolní mez 130 bez prohledání stromů

**`FORMALLY VERIFIED`.** [M67Short.lean](../lean/IntegerComplexity/Bounds/M67Short.lean) dokazuje $C(T)\ge129$ a $C(N)\ge130$ v jádře Lean. Obejde se bez Coleových činitelů, tabulky složitostí, seznamů nejvyšších hodnot i `native_decide`. Následuje čitelný důkaz.

Nechť $E(k)$ je největší číslo sestavitelné z $k$ jedniček. $E(1)=1$ a pro $k\ge2$ použijeme

$$
 E(3j)=3^j,\qquad E(3j+1)=4\cdot3^{j-1},\qquad E(3j+2)=2\cdot3^j.
$$

Pro prázdný součin položíme pomocně $E(0)=1$. Platí $E(i)E(j)\le E(i+j)$. Rozdíly od indexu 1 jsou neklesající, jak plyne z prvních členů a násobení třemi po každých třech krocích. Při pevném součtu rozpočtů má tedy největší možný součet co nejnerovnoměrnější rozdělení. Má-li každá strana nejméně $s$ listů, součet nepřevýší $E(s)+E(k-s)$. Využijeme $s=1,2$.

### Nejdřív předchůdce

Víme, že $4,5,27$ nedělí $T$ a $\gcd(18^2,T)=18$. Rozbalme na vrcholu optimálního stromu všechna násobení až po sčítání. Každý takový sčítací blok hodnoty $x$ dělí $T$. Bloky dělící 18 nazveme pro tento důkaz malé. Jejich společný součin $u$ dělí 18. Pokud už část součinu dělí 18 a přidáme další malý faktor, nový součin dělí jak $18^2$, tak $T$, tedy opět 18.

Blok, který nedělí 18, s cenou $i$ splňuje $x\le(4/5)E(i)$. Pro $i\le5$ je $x\le5$ a hodnoty 4 a 5 jsou vyloučeny. Pro $i=6,7,8$ je maximum sčítacího bloku $7,10,13$ a 10 je vyloučeno. Porovnej s $E(i)=9,12,18$. Pro $i\ge9$ stačí $E(i-1)\le3E(i)/4$ a $E(i)\ge27$, protože blok má hodnotu nejvýše $1+E(i-1)$.

Předpokládejme cenu nejvýše 128. Pokud zbývají aspoň dva velké bloky, dostáváme $T\le(16/25)E(128)<T$. Pokud nezbývá žádný, bylo by $T\le18$. Pro jediný velký blok na $i$ listech dostaneme

$$
T\le u(1+E(i-1))\le18+E(127)<T,
$$

protože $u$ vzniklo na zbylých nejvýše $128-i$ listech. Všechny možnosti vedou ke sporu.

### Potom M67

Při rozpočtu 129 nejde sčítat dvě části na alespoň dvou listech, protože $2+E(127)<N$. Jednotková část zanechá pro $T$ jen 128 listů, což jsme vyloučili.

Při násobení rozbalme opět nejvyšší součiny. Každý ze zbývajících alespoň dvou sčítacích bloků $x>1$ dělí $N$, tedy $x\ge257$. To jsme ukázali kongruencemi. Lean nezávisle zkouší jen dělitele do 256. Z $x\le1+E(i-1)$ plyne $256x\le257E(i-1)$. Na dva bloky použijeme tuto ztrátu, na ostatní obyčejný odhad. Pak

$$
N\le(257/256)^2 E(127)<N,\qquad E(127)=145891985508683145612.
$$

Tím je dolní mez hotová. Pro cenu 130 už samotný test na součet se dvěma dvoulistovými stranami dovoluje $2+E(128)>N$. Argument tedy nepřidává dalších deset jednotek automaticky. V tomto místě má smysl hledat ostřejší popisy čísel blízko maxima.

### Samostatný pokus s kongruencemi

Pro modul $m$ uchováváme $U_{k,r}$, největší hodnotu s $k$ listy ve třídě $r$. Začínáme jedinou jedničkou. Pro každé rozdělení $i+j=k$ a dvě obsazené třídy vezmeme součet i součin jejich maxim a aktualizujeme cílové třídy. Výsledek je přesný indukcí. Nahrazení čísla větším ve stejné třídě zachová cílovou třídu a nezmenší výsledek. Každé takto získané maximum je samo realizovatelné. Násobení jedničkou dovoluje přejít z méně listů na přesný rozpočet. Test $n>U_{k,n\bmod m}$ vylučuje celý rozpočet. Opačný test nedokazuje dosažitelnost.

| Modul | $p$ | $q$ | M61 | M67 | M68 | M69 | CPU pro všechny řádky do 144 v s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 53 | 75 | 116 | 128 | 129 | 131 | 0,002 |
| 8 | 54 | 77 | 118 | 128 | 131 | 132 | 0,048 |
| 9 | 54 | 76 | 117 | 129 | 130 | 133 | 0,061 |
| 27 | 54 | 77 | 118 | 129 | 131 | 133 | 0,642 |
| 72 | 54 | 77 | 118 | 129 | 131 | 133 | 3,818 |
| 134 | 54 | 77 | 118 | 129 | 131 | 133 | 12,560 |

V tabulce jsou **dolní meze**, nikoli ceny. Modul 1 používá přesné maximum $E(k)$, které je ostřejší než samotné $n^3\le3^k$. Pro M67 dává posledně jmenovaná nerovnost pouze 127. Velký modul 134 měl pro konkrétní cíl stejnou sílu jako 9. **CONDITIONAL GO** pro levné doplňkové filtry, **NO-GO** pro prosté zvětšování modulu.

## 6. Jak zmenšit dolní certifikát

### Nejvyšších K různých hodnot

[A, definice 1.11 a věta 1.12] studuje $E_r(b)$, tedy hodnotu na pozici $r+1$ v sestupném pořadí dosažitelných hodnot při rozpočtu $b$, a její stabilní tvar pro velká $b$ při pevném $r$ a třídě modulo 3. **Samotný pojem není nový.** Níže se nepoužívá asymptotický vzorec ani předpoklad, že už platí. Do ICL zavádím přesnou konečnou rekurzi, její použití při vydávání dolních certifikátů a dva způsoby jejich kontroly.

**Lemma o nahrazení.** Nechť $S_b$ je množina hodnot výrazů s přesně $b$ listy a $T_b$ jejích $K$ největších různých prvků, případně všech prvků, je-li jich méně. $S_b$ obsahuje všechny předchozí hodnoty díky násobení jedničkou. Pro $b>1$ stačí pro $T_b$ vzít největších $K$ různých výsledků všech $x+y$ a $xy$ s $x\in T_i,y\in T_{b-i}$.

*Odvození.* Kdyby vyřazený operand $x$ byl v nejvyšších $K$ výsledcích využit, existovalo by na stejném rozpočtu alespoň $K$ různých hodnot větších než $x$. Dosazením místo $x$ vznikne $K$ různých větších výsledků. Pro součin je zásadní kladnost druhého operandu. To je spor. Záleží na počtu **různých hodnot**, takže pouhé počítání stromů by bylo chybné.

**Praktický příklad.** Pro šest listů jsou dvě nejvyšší hodnoty 9 a 8. Pět listů stačí nejvýše na 6. Pro číslo 7 ze seznamu délky 2 nevyčteme, zda šest listů stačí, protože 7 leží pod koncem seznamu. Naopak u osmi listů jsou dvě největší čísla 18 a 16. Nepřítomnost 17 uvnitř tohoto intervalu už dokazuje $C(17)>8$. První číslo pod hranicí nikdy slepě nezamítáme.

**Varianta generátoru.** V [leading.py](../algorithms/leading.py) se rozloží vrcholový součin na faktory. Jeden faktor je jednička nebo má sčítací kořen. Zbylé faktory znovu seskupíme beze změny ceny. Argument nahrazením platí i po přeskupení, takže právě vybraný faktor patří do svého horního seznamu. Stačí tak na jedné straně násobit sčítacími výsledky nebo jedničkou. Jsou-li na straně $j$ už $K$ různých hodnot, jejich násobením maximem strany $i$ získáme $K$ různých svědků. Vše menší než nejmenší z nich lze při stavbě řádku přeskočit. Rovnost zachováváme.

Pro vyhledávání se ukládá první výskyt a dolní okraj každého plného seznamu. Zvětšením rozpočtu nemůže hodnota po vypadnutí zdola znovu vstoupit. Je-li $x$ poprvé uvedeno na řádku $b$, nemohlo být předtím skryto pod vyšším okrajem. Není-li uvedeno vůbec, vracíme **první rozpočet, kde už mohlo být skryto**, případně jeden nad posledním kontrolovaným. Vyhledávání i kontrolory mají konečnou hranici 144. Při překročení hranice se nedosažitelnost do nekonečna nepředpokládá.

### Co přesně se kontroluje

Pro hodnoty do 1 000 používá generátor pomocnou tabulku. Kontrolor ji nepřebírá. Potřebná tvrzení se buď odvodí z řádků, nebo se uloží jako běžné záznamy. Hledání zkouší rozpočet $v-1$, protože horní svědek už máme. Pro součty stačí zkoušet $x$ do první ostré nerovnosti $[x(n-x)]^3>3^{v-1}$. Při nižším průběžném rozpočtu se mez příslušně zmenší. U součinu $ab$ musí mít levá strana cenu nejvýše $j-L(b)$, jinak je celková cena nad $j$. Po zjištění přesné levé ceny se pravá zkouší jen se zbytkem. Při nedostatečné pomocné tabulce generátor vyvolá chybu. Neukončí tiše větev jako nemožnou.

Stejnou hodnotu nemusíme vypisovat při každém zpřesnění meze. Nejsilnější tvrzení o ní zapíšeme jednou a seřadíme záznamy vzestupně podle hodnoty. Každý netriviální rozklad odkazuje jen na menší hodnoty. Chybná faktorizace generátoru nemá autoritu. Kontrolují se prvočíselné doklady i celý součin a dle nich všechny dvojice dělitelů.

1. [RankChecker](../certificates/lower/check_rank.py) přebírá pravidla a přísné zpracování vstupu v2. Přidává nově spočítané $T_b$ z obecné binární rekurze, bez zkratky se sčítacími faktory. Při zkoušce rozpočtu se řádek pod svou hranicí považuje za neprůkazný. Na počátku běhu se navíc porovnaly obě tabulky přes první výskyty a hranice.
2. [Cover](../certificates/lower/check_cover.py) má vlastní validaci, ověřování řádu modulárních svědků, generování dělitelů a sčítací test. Dostane od generátoru **nedůvěryhodné** řádky. Místo přesnosti pořadí vyžaduje jen to, aby řádek pokrýval všechny dosažitelné hodnoty. Každý řádek znamená $[1,f_b]\cup T_b$, kde $f_b$ je o jedna menší než poslední prvek plného seznamu, u neplného je nula. Pro každou dvojici řádků ověří všechny explicitní součty a součiny nad skrytou částí. Pro skrytý operand stačí ověřit $f_i+\max T_j\le f_{i+j}$ a $f_i\max T_j\le f_{i+j}$, je-li $f_i>0$, i opačnou orientaci. Indukcí od $T_1=\{1\}$ je skutečná množina podmnožinou pokrytí. Falešné hodnoty navíc mohou dolní mez jen oslabit. Tento argument nevyžaduje správnost lemmatu o nejvyšších $K$ ani důvěru ve způsob vytvoření řádků. Druhý program přijímá pouze seřazené certifikáty v rozsahu tohoto experimentu.

Oba kontrolory začínají s $C(1)=1$, jsou napsány v Pythonu v rámci téže práce a sdílejí matematickou definici rozkladu. Nemáme nezávislou externí recenzi. Formát těla zachovává záznamy ICL, ale původní v2 sám nové zkrácené certifikáty obecně nepřijme. Důkaz o korektnosti dřívějšího kontroloru v Lean se na tyto změny automaticky nevztahuje.

### Měřený dopad

Použito $K=16384$, rozpočty 1 až 144. Celkem 1 935 517 explicitních položek a 1 822 157 různých hodnot. Samostatná příprava generátoru 3,55 CPU s, sestavení v prvním kontroloru 9,15 CPU s. Další program kontroluje pokrytí včetně dodání řádků přibližně za 13 až 14 CPU s na dávku. Špička společného procesu při porovnání tabulek byla 436 468 KiB. Je nevýhodné platit tuto režii pro jeden malý příklad.

| Cíl | Původní záznamy | Nové záznamy | Původní gzip v B | Nový gzip v B | Poměr velikostí |
|---|---:|---:|---:|---:|---:|
| $p$ | 2 397 | 22 | 18 308 | 592 | 30,93 |
| $q$ | 34 747 | 546 | 316 924 | 6 496 | 48,79 |
| M61 | 3 068 111 | 78 652 | 31 187 686 | 1 100 092 | 28,35 |
| M67 | 6 957 631 | 173 209 | 76 850 127 | 2 571 252 | 29,89 |

U faktorů je zdrojem srovnání nový běh starého algoritmu, u M61 a M67 historický [EXP-0008](../experiments/EXP-0008-mersenne-k62plus/results.jsonl). U M67 nový postup navíc kontroluje alternativní kořeny. Záznamy zahrnují i doklady prvočíselnosti. Zmenšení souboru je skutečné. Neznamená stejné zmenšení celé práce v případné formalizaci. V Lean by se musela ověřit i nová tabulka nebo její pokrytí. Starší generátor navíc hledal při $v$, ukládal i opakovaná tvrzení a znovu faktorizoval. **Nelze celou úsporu připsat pořadí hodnot.**

U M67 se při základní otázce rozvinulo 183 369 volání a 126 234 různých hodnot. Kontrola tvaru kořene zvýšila počet různých hodnot na 134 408. Generace dohromady zabrala 77,18 CPU s, první kontrola 130,22 s, druhá 27,37 s. Časy odmítnutí upravených kopií vykazujeme zvlášť v [protokolu](../experiments/EXP-0009-mersenne-rank/README.md). Přesnou rychlost oproti jinému stroji z těchto čísel neodvozujeme.

## 7. Dva obecné výsledky k revizi

### 7.1 Délka repunitu a cena mocnin mají stejnou směrnici

**Návrh důkazu, `CONJECTURE` do externí revize.** Pro pevné celé $b\ge2$ položme $P(n)=C(b^n)$, $R_b(n)=1+b+\dots+b^{n-1}$, $V(n)=C(R_b(n))$ a $\rho_b=\inf_{d\ge1}P(d)/d$. Potom

$$
\lim_{n\to\infty}\frac{V(n)}n
=\lim_{n\to\infty}\frac{P(n)}n=\rho_b.
$$

*Odvození s konečnými mezemi.* $P(n+m)\le P(n)+P(m)$ spojením stromů součinem. Pro každé pevné $d$ napišme $n=qd+r$ a realizujme $q$ kopií $b^d$ a při $r>0$ ještě $b^r$. Tím $P(n)\le\alpha n+C_d$, kde $\alpha=P(d)/d$ a $C_d=\max(\{0\}\cup\{P(r):1\le r<d\})$. Po vydělení a infimu přes $d$ máme druhou limitu. Identita $b^n=(b-1)R_b(n)+1$ dává $V(n)\ge P(n)-C(b-1)-1$. Pro $b=2$ lze zbytečný faktor vynechat, tedy $C(M_n)\ge P(n)-1$.

Na druhou stranu $R_b(2m)=R_b(m)(1+b^m)$ a $R_b(2m+1)=bR_b(2m)+1$. Odtud

$$
V(n)\le V(\lfloor n/2\rfloor)+P(\lfloor n/2\rfloor)+C(b)+2,\quad n\ge2.
$$

Po nejvýše $\lfloor\log_2 n\rfloor$ krocích jsme u $V(1)=1$. Součet všech zmenšených indexů je nejvýše $n$, takže

$$
V(n)\le 1+\alpha n+(C_d+C(b)+2)\lfloor\log_2 n\rfloor.
$$

Infimum přes pevná $d$ po limitním přechodu uzavírá důkaz. Všechny mocniny v konstrukci používají samostatné kopie.

**Dopad na H-0003.** Jakákoli jediná úspora $C(2^d)<2d$ by vynutila $A(n)\le-n/d+O_d(\log n)$ pro všechna dost velká $n$. Tím by H-0003 selhala ve všech dost velkých případech. Naopak platnost H-0003 i na nekonečné podposloupnosti by vynutila $C(2^d)=2d$ pro každé $d$. Z přesnosti všech mocnin plyne tímto argumentem $A(n)\ge-1$, což ještě nestačí na H-0003. Už obecná dolní mez $A(n)\ge-1$ pro všechna $n$ by tedy vyřešila problém mocnin dvojky. Toto vysvětluje obtížnost otázky RQ-9.

### 7.2 Kdy vůbec může být binární mez přesná

[I, Thm. 6 a Cor. 2 v arXiv] dává

$$
 A(2n)\le A(n)+1,\quad A(3n)\le A(n)+2,\quad A(n+1)\le A(n)+1.
$$

U ztrojení zaplatíme za $M_n(1+2^n(1+2^n))$ obě kopie $2^n$. Z knihy (4.1) dostáváme stejný rozklad. Následující extrapolace a volba pořadí jsou vlastní aplikace pro ICL. V označení původního článku přitom používáme triviální nerovnost $C(2^n+1)-2n\le1$.

**Přenos přísnosti.** Pro $n\ge2$ a $r=0,1$ platí $B(2n+r)=B(n)+1+r$. Jakákoli doložená úspora proti $B(n)$ tedy přežije připojení libovolných bitů zprava. Pro $35\le n\le63$ jsou známé výrazy přísně pod mezí. Následkem je celá nekonečná rodina intervalů

$$
35\cdot 2^j\le k <64\cdot2^j,\qquad j\ge0,
$$

kde mez nemůže být těsná. Platí to zejména pro všech 58 exponentů od 70 do 127. Neznamená to, že jsme určili jejich přesné ceny. Například $M_{127}$ má svědka na 259 jedničkách ztrojením indexu $42$ a přechodem $126\to127$ ($86+2\cdot84+2+3$), zatímco binární mez je 264. Pro $M_{128}$ obě konstrukce dávají 261. Přesnost této hodnoty zůstává otevřená.

**Dynamické programování.** Pro známou horní cenu $G$ přebytku bereme minimum z přechodů $G(k-1)+1$, $G(k/2)+1$ při sudém $k$ a $G(k/3)+2$ při $3\mid k$. Začínáme $G(1)=G(2)=-1$. Druhá varianta navíc připouští skutečné výrazy pro $20\le k\le69$. Pro první část byly rekonstruovány a zkontrolovány, zbylé převzaty a znovu parsovány. Měříme zlepšení proti $B$, nikoli překonání všech dřívějších konstrukcí.

| Rozsah exponentů | Počet | Zlepšení bez vložených svědků | Zlepšení se svědky |
|---|---:|---:|---:|
| 40–69 | 30 | 8 | 24 |
| 70–127 | 58 | 23 | 58 |
| 128–1 023 | 896 | 461 | 863 |
| 1 024–262 143 | 261 120 | 196 812 | 258 457 |

Úplný strom byl v obou variantách zkontrolován pro každý $2\le k\le128$ a pro $200,257,511,512,997,1024,2026,4095$. Ve zbytku rozsahu ukládáme cenu konstrukce podle rekurence. U $4095$ je přebytek postupně 20, 15 a 12. Příklady jsou v [structures.json](../experiments/EXP-0009-mersenne-rank/structures.json).

### 7.3 Důkaz řídkosti těsných exponentů

**`CONJECTURE` do nezávislé kontroly, [H-0004](../hypotheses/H-0004-rare-tight-exponents.md).** Pro každé $\varepsilon>0$ a pro všechna $k$ až na množinu přirozené hustoty nula navrhuji mez

$$
 A(k)\le(c_D+\varepsilon)\log_2 k,\qquad
 c_D=\frac{\sum_{r=0}^{D-1}w_D(r)}{D\log_2 D}.
$$

Zde $D=2^a3^b>1$ je pevný základ pro **exponent**. Položme $w_1(0)=0$ a

$$
 w_D(r)=\min_{p\in\{2,3\},\ p\mid D}
 \left(p-1+(r\bmod p)+w_{D/p}(\lfloor r/p\rfloor)\right).
$$

Vezměme $k=Dq+r$ s $q\ge1$. Dělení exponentu číslem $p$ se zbytkem snižuje index na $(D/p)q+\lfloor r/p\rfloor$. Z výše uvedených tří pravidel indukcí dostaneme $A(Dq+r)\le A(q)+w_D(r)$. Každá cifra může pořadí dělení volit sama. Není zapotřebí nezávislost číslic mezi dvěma různými základy.

| $D$ | Součet cen | $c_D$ přibližně |
|---:|---:|---:|
| 96 | 945 | 1,49488323 |
| 192 | 2 161 | 1,48388451 |
| 9 216 | 176 545 | 1,45455335 |
| 1 769 472 | 52 526 047 | 1,43024566 |

**Malý ručně reprodukovatelný případ.** Pro $96=2^5\cdot3$ existuje šest pozic trojky mezi pěti dvojkami. Pro $0\le r<96$ lze cenu přepsat jako

$$
w_{96}(r)=7+\min_{0\le i\le5}
\left[H(r\bmod 2^i)+(\lfloor r/2^i\rfloor\bmod3)
+ H(\lfloor r/(3\cdot2^i)\rfloor)\right].
$$

Počty výskytů cen $7,8,\ldots,14$ jsou $1,11,28,30,17,7,1,1$. Součet je 945. V testu je tabulka ověřena druhou cestou přes všech šest pořadí. Nerovnost $c_{96}<3/2$ je ekvivalentní $2^{105}<96^{16}$, tedy jde zkontrolovat celými čísly.

**Hustota.** Pro rovnoměrné celé číslo s právě $t$ ciframi v základu $D$ je posledních $t-1$ cifer nezávislých a rovnoměrných. První cifra stojí nejvýše konstantu závislou na $D$. Součet cen posledních cifer má střední hodnotu $(t-1)\sum w_D(r)/D$ a rozptyl $O_D(t)$, protože jde o pevný konečný seznam. Čebyševova nerovnost ukazuje, že podíl odchylek větších než libovolný pevný násobek $t$ jde k nule. Jelikož $\log_2 k=(t-1)\log_2 D+O_D(1)$, plyne tvrzení v celé délkové vrstvě. Pro libovolné $X$ stačí dokončit poslední vrstvu do $D^t\le DX$. Po sečtení odchylek přes vrstvy zůstává $o(X)$, protože konečný začátek je zanedbatelný a podíl v každé další vrstvě je libovolně malý.

Stejný argument pro binární cifry dává $B(k)/\log_2 k\to3/2$ v hustotě. Vyberme dvě konstanty mezi $c_{96}$ a $3/2$ v rostoucím pořadí. Mimo sjednocení dvou množin hustoty nula je $A(k)/\log_2 k$ pod první a $B(k)/\log_2 k$ nad druhou. Rovnost je tam nemožná. Toto odvození nespoléhá na správnost dosavadních hodnot ICL. Neřeší mocniny dvojky, protože samy mají hustotu nula. Neřeší ani omezenost $A(k)$.

Jde o aplikaci číslicové metody [AV, s. 16, (9)–(10)] na jiný náklad. [KO, §2] pracuje s obecnými čísly a umí za dalších podmínek odstranit výjimky pro tamní úlohu. Jejich závěrečný krok by zde vyžadoval levný převod libovolného $k=mq+r$ z ceny $A(q)$. Naše konstrukce má takový převod pro použité hladké základy. Pro libovolné $m$ ho z těchto identit nemáme. Ani věta [KO, Thm. 2] o téměř všech celých číslech nedává automaticky dolní mez na řídké posloupnosti $M_k$.

### 7.4 Kvantitativní verze s přesnými racionálními čísly

**Návrh důkazu, `CONJECTURE`.** Označme $T(X)=\#\{2\le k\le X:A(k)=B(k)\}$. Lze jít dál než k nulové hustotě. Navrhuji

$$
T(X)=O\!\left(X^{299/300}\right).
$$

Tento odhad už používá větší konečnou tabulku. Její kontrola má status `COMPUTATIONALLY VERIFIED`. Cílem je odhadnout dvě výjimečné množiny zvlášť. Těsný exponent musí pro $c=293/200$ splňovat alespoň jednu z nerovností $A(k)\ge c\log_2 k$ nebo $B(k)\le c\log_2 k$.

**První výjimka.** Vezměme $D=2^{16}3^3$, $z=6/5$ a $M=D^{-1}\sum_{r<D}z^{w_D(r)}$. Přesné kontroly dávají

$$
D^{293}>2^{6080},\qquad D M^{300}<z^{9120}.
$$

Proto $c\log_2 D>152/5$. Číslo v intervalu $[D^t,D^{t+1})$ má po vedoucí cifře ještě $t$ cifer. Příspěvek vedoucí cifry k hornímu odhadu je nejvýše pevná konstanta $C_0=\max_{1\le j<D} A(j)$. U první výjimky musí být součet $S$ cen ostatních cifer alespoň $152t/5-C_0$. Každá přípustná posloupnost přispěje tedy do součtu $z^S$ alespoň $z^{152t/5-C_0}$. Přes všechny posloupnosti je součet přesně $(DM)^t$ roznásobením závorek. Počet výjimek v této vrstvě je nejvýše

$$
(D-1) z^{C_0}(DM z^{-152/5})^t\ \le\ O(D^{299t/300}).
$$

**Druhá výjimka.** Pro $2^t\le k<2^{t+1}$ platí $B(k)=t+h-2$, kde $h$ je počet jedniček v posledních $t$ bitech. Nutně $h\le 93t/200+c+2$. Tentokrát použijeme $u=7/8<1$. Každá výjimka přidává alespoň $u^{93t/200+c+2}$ do součtu $(1+u)^t$. Přímým umocněním vyjde

$$
4(15/16)^{600} < (7/8)^{279}.
$$

To je právě $((1+u)/2)\,u^{-93/200}<2^{-1/300}$. Výjimek v binární vrstvě je tedy $O(2^{299t/300})$. Obě geometrické řady sečteme po poslední vrstvu zasahující do $[1,X]$, každou ve vlastním základu. Tím dostaneme navrženou mez. Nezávislost soustavy o základu $D$ na binární soustavě není potřeba.

**Jak zkontrolovat čísla.** [structures.py](../experiments/EXP-0009-mersenne-rank/structures.py) počítá cenu každého zbytku zpětně přes možná poslední dělení. [density.py](../experiments/EXP-0009-mersenne-rank/density.py) jde od prázdného bloku dopředu, připojuje cifry a porovnává histogramy. Všechny tři ostré nerovnosti kontroluje přesnými mocninami celých čísel a racionálních zlomků. [density.json](../experiments/EXP-0009-mersenne-rank/density.json) obsahuje zlomek $M$, počty a otisk vektoru. Reálné logaritmy slouží v kódu jen pro zobrazení přibližných konstant.

**Jak to číst.** Tvrzení se týká počtu případů, kdy hotový binární návod už nelze zlepšit. Neříká, o kolik jedniček se konkrétní číslo zkrátí. Mocnina $299/300$ je velmi blízko jedné a skrytá konstanta může být velká. Pro předpověď na dalších sto exponentech je užitečnější konkrétní interval z §7.2. Pro obecnou matematiku je podstatné, že mocnina je ostře menší než jedna.

## 8. Přímý test hypotézy H-0003 přes Fermatova čísla

Fermatovo číslo označme $G_i=2^{2^i}+1$, aby se nepletlo s Fibonacciho číslem. Pro kladnou celočíselnou masku $m$ definujme

$$
P_m=\prod_{i:\,\text{bit }i\text{ v }m\text{ je }1}G_i,\qquad
U_m=2m+H(m).
$$

Každému vybranému faktoru odpovídá $2\cdot2^i+1$ listů. Celková cena tohoto výrazu je $U_m$. Roznásobením dostaneme jinou kontrolu téže hodnoty. $P_m$ má jedničky v binárním zápisu právě na pozicích, jejichž maska je podmnožinou bitů $m$. Vždy totiž volíme z každé závorky 1 nebo příslušnou mocninu dvojky a žádné dva výběry nedají stejný exponent.

**Ekvivalence k revizi.** H-0003 je ekvivalentní tvrzení $C(P_m)=U_m$ pro všechny kladné masky $m$. Pro plnou masku $m=2^j-1$ je podle opakovaného rozdílu čtverců $P_m=M_{2^j}$ a $U_m=2^{j+1}+j-2$. To dává jeden směr. Naopak libovolnou masku doplníme do plné pomocí zbývajících faktorů. Pokud by jedna podmnožina ušetřila jedničku, po vynásobení výrazem pro doplněk by ušetřila jedničku i plná maska. Je-li doplněk prázdný, nic nepřidáváme. Jde o princip optimálního podvýrazu, srov. [AZ, §3.2]. Jedna jediná úspora vyvrací rovnost pro **všechny** větší plné masky.

**Konečný test.** Z ověřeného $C(M_{64})=132$ ihned plynou přesné ceny pro všech 63 neprázdných podmnožin prvních šesti faktorů. Těchto 63 závěrů stojí na jednom společném dolním certifikátu R-0203. Dalších šest masek jsme zkoušeli přímo. Pro všech šest přijaly oba programy dolní certifikát, odmítly zvýšené tvrzení a Lean ověřil horní výraz. Přesné ceny tak mají stav `COMPUTATIONALLY VERIFIED`. Podklady jsou v [první kontrole](../experiments/EXP-0009-mersenne-rank/fermat.jsonl) a [druhé kontrole](../experiments/EXP-0009-mersenne-rank/cover-f.jsonl). Číslo v názvu `f64` je maska, tedy $P_{64}=G_6$, nikoli Fermatovo číslo s indexem 64.

| Maska | Součin | Počet jedniček |
|---:|---|---:|
| 64 | $G_6$ | 129 |
| 65 | $3G_6$ | 132 |
| 66 | $5G_6$ | 134 |
| 67 | $15G_6$ | 137 |
| 68 | $17G_6$ | 138 |
| 69 | $51G_6$ | 141 |

Také při hledání protipříkladu k H-0003 nasměruje kniha pozornost k menším konkrétním číslům. Případ $j=7$ znamená plnou masku 127. Stačí najít úsporu na některé z masek 64 až 127. Kladné výsledky pro několik masek však nedovolují odvodit přesnou cenu plné masky.

Z $C(G_6)=129$ plyne $C(2^{64})=128$ přičtením jedničky a z toho $C(2^i)=2i$ pro $1\le i\le64$ doplněním chybějících dvojek. Toto není rekord. [He, dodatek A.1] už zkoušel mocniny do exponentu 126 i čísla $2^i+1$ do exponentu 121. [Altman 2018, věta 1.6] zahrnuje i všechny násobky mocninami tří pro $i\le48$ s výjimkou obou nulových exponentů. Zde získáváme konkrétní kontrolovatelnou cestu přes jeden z faktorů.

## 9. Doporučení pro ICL

| Směr | Verdikt | Podklad a navazující test |
|---|---|---|
| Coleova faktorizace jako nejlepší výraz | **NO-GO** | Stojí 142. Její výzkumná hodnota spočívá ve vyloučení všech součinů v kořeni. |
| Určování poslední operace a solidních předchůdců | **GO** | Pro M67 je přičtení 1 povinné. U dalších cílů vyžadovat spodní meze všech alternativ při plné ceně svědka. |
| Přímé Zeckendorfovy a Lucasovy součty | **NO-GO** | Samostatné Fibonacciho členy stojí nejméně 1 488. U Lucasových čísel jde jen o výsledek pro jednu konstrukci. |
| Přeskupení podle parity a párování | **NO-GO** pro M67 | Ani libovolná optimalizace uvnitř obou parit nemůže sestoupit pod 248. |
| Identity s přechodem přes více skupin | **CONDITIONAL GO** | Má smysl jen se skutečně levným násobkem a zbytkem. U M67 musí vzniknout závěrečné $+1$. |
| Moduly a filtry dělitelů | **CONDITIONAL GO** | Prvočíselné exponenty a jednotlivé rozpočty. U M67 modul 9 dosáhl stejné meze jako 134. |
| Krátké důkazy přes sčítací bloky | **GO** | V Lean vznikla dolní mez 130. Další krok je rozlišit hodnoty bloků ve třídách blízko maxima. |
| Menší dolní certifikáty | **GO** | Přibližně třicetkrát menší gzip u M67. Dvě kontroly, celkem čtrnáct nově přehrávaných cílů včetně kontrolních hodnot. |
| Přechod nového kontroloru do Lean | **CONDITIONAL GO** | Nejdříve ověřit cenu kontroly pokrytí v jádře na malém příkladu. Velikost souboru sama neříká, jak dlouho poběží důkaz. |
| Velké série přesných hodnot nad 69 | **CONDITIONAL GO** | Odhadovat po jednotlivých cílech. Ani po zrychlení není doložena jednotná cena. Původní rozhodnutí B-5 zůstává otevřené. |
| Repunity, Fermatovy součiny a smíšené číslice exponentu | **GO** | Samostatné návrhy obecných tvrzení k revizi. Pro test přesnosti binární meze není potřeba provádět exaktní hledání na 70 až 127. |
| Použít nulovou hustotu k rozhodnutí H-0003 | **NO-GO** | Výjimečná množina může obsahovat všechny mocniny dvojky. |

**Pořadí práce.** Začal bych nezávislou kontrolou §7.3–7.4. Čtenář si může nejdřív ověřit šest možných umístění trojky v bloku 96. Tím získá kvalitativní závěr i bez velkého výpočtu. Druhou prioritou je matematické ověření pravidla pokrytí v Lean a měření celých nákladů včetně tabulky na M40. Pokud bude nákladnější než existující postup, ponechal bych ho jako kontrolu v Pythonu. Pro H-0003 bych souběžně hledal krátký horní výraz pro dosud nepokryté Fermatovy součiny. K vyvrácení by stačil jediný zkontrolovaný strom.

**Co doporučení přineslo.** Největší posun pro konkrétní číslo přineslo spojení prvočinitelů s rozborem poslední operace. Zeckendorfova věta dala přesně specifikovanou, měřitelnou třídu neúspěšných konstrukcí. Fermatova čísla a rozklad z věty 4.1 otevřely testy pro celé rodiny. Metoda zmenšování certifikátů vyšla především z porovnání ICL s Altmanovými pořadovými hodnotami. Nepřipisuji ji monografii. Novostí zde rozumím změnu vůči výchozímu ICL. Světové prvenství by vyžadovalo samostatnou rešerši a vnější kontrolu.

## Prameny a dohledatelnost

* **[KSS]** M. Křížek, L. Somer, A. Šolcová, *From Great Discoveries in Number Theory to Applications*, Springer, 2021, [DOI knihy](https://doi.org/10.1007/978-3-030-83899-7). [Kapitola 4](https://doi.org/10.1007/978-3-030-83899-7_4), s. 81–88, 90–96, 103 a 114. [Kapitola 7](https://doi.org/10.1007/978-3-030-83899-7_7), s. 160–181, zejména s. 166–168. [Kapitola 8](https://doi.org/10.1007/978-3-030-83899-7_8), s. 195–199. Vazby na čísla jednotlivých vět jsou v §2.
* **[I]** J. Iraids a kol., [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/pdf/1203.6462), 2012, §3.1, věta 6, důsledky 2–3, tabulka 3 a pozorování 2. V časopise je stejná věta č. 8. [Poznámka ICL](lit-Iraids2012.md) vysvětluje drobnosti v číslování a krajní případ. V článku značí $B(n)$ cenu $2^n+1$ po odečtení $2n$. V této zprávě je $B$ vždy binární mez pro $A$.
* **[AZ]** H. Altman, J. Zelinsky, [Numbers with Integer Complexity Close to the Lower Bound](https://arxiv.org/pdf/1207.4841), 2012, §3.1, definice 3.1 a §3.2, definice 3.2 a tvrzení 3.3–3.4.
* **[A]** H. Altman, [Integer complexity: the integer defect](https://arxiv.org/pdf/1804.07446), 2019, §1.2, definice 1.11, věta 1.12 a tabulky 1–3. Dále [Integer complexity: algorithms and computational results](https://arxiv.org/pdf/1606.03635), 2018, věta 1.6 a §8.
* **[He]** Q. He, [Improved Algorithms for Integer Complexity](https://arxiv.org/pdf/2308.10301), SOSA 2024, algoritmus 2, věta 8 a dodatek A.1. Asymptotická mez z věty 8 je pro tamní algoritmus. EXP-0009 měří skutečnou cenu vybraných dotazů, nepředkládá novou asymptotickou složitost exaktního hledání.
* **[AV]** J. Arias de Reyna a J. van de Lune, [Algorithms for Determining Integer Complexity](https://arxiv.org/pdf/1404.2183), 2014, s. 16, (9)–(10) a tvrzení 8. Srov. K. Amano, [Integer Complexity and Mixed Binary-Ternary Representation](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29), 2022, §2, (4)–(5). Smíšený zápis hodnoty $n$ účtuje cifru a násobitel. Zde při změně **exponentu** $q\mapsto pq+r$ účtujeme k přebytku $p-1+r$.
* **[KO]** S. Konyagin a K. Oganesyan, [Upper and lower estimates for integer complexity](https://arxiv.org/pdf/2603.20876), 2026, věty 1–2 a §2. Rozlišení typického čísla, všech čísel a konkrétní řídké posloupnosti je podstatné v §7.3.

[Protokol EXP-0009](../experiments/EXP-0009-mersenne-rank/README.md) obsahuje příkazy, upřesnění měřené paměti, časy, kontrolní součty a odkazy na kód. [RESULTS.md](../RESULTS.md) rozlišuje přesně, které nerovnosti jsou ověřené formálně.
