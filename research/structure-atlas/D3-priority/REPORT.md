# Atlas D3 • Co je na předepisování poklesů nové

**Nezávislá rešerše priority k 21. 12. 2026.** Posuzovaný text je [Atlas C, PR 23](https://github.com/Polik9000/integer-complexity-lab/pull/23), výhradně [48f5a47259b9461bbab543cc8df6df4474949af7](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). Nečetl jsem souběžné oponentury. Posuzuji přínos **za předpokladu správnosti důkazů**. Níže uvedená vlastní odvození slouží k posouzení závislosti na starších výsledcích. Jejich vznik při této rešerši není dokladem dřívějšího zveřejnění.

## 1. Verdikt

Nejsilnější obhajitelný kandidát na původní výsledek je **předepsání celé posloupnosti včetně všech nul, libovolně mnoha poklesů a nekonečného stabilního konce, s nekonečně mnoha vstupy nesoudělnými se třemi**. Ve zpřístupněné literatuře jsem nenašel takovou větu ani postup, který by ji dával bez nové konstrukce. Zejména v ní nevidím pravidlo vkládání poklesu před již hotový seznam, jehož další velikosti lze předem kompenzovat. To je podstatnější přínos než izolované překonání dřívějších výpočetních rekordů.

* Už slabší věta B by rozhodla otázku o neomezenosti v [A18], včetně současného růstu. Její kvantitativní část má vlastní hodnotu. Přesná věta E jde podstatně dál. Hustota zůstává otevřená.
* Historie otázky sahá v doložených zdrojích nejméně do roku 2014. Známé jsou pojem vzoru, konkrétní příklady, výpočet celé dráhy ze vstupu i určité nekonečné rodiny. V §4 níže zkonstruuji dvě rodiny s přesně určeným nenulovým vzorem jen ze starších vět a malého výpočtu.
* Největší nejistotou je [Q], ohlášená práce o $q3^k+r$. Doloženo je skutečné překrytí v **konkrétní ceně**. Podle předmětu je riziko vysoké i pro obecnou větu A. Překryv s univerzalitou se mi nepodařilo doložit ani vyloučit.
* U sousedů je nutné oddělit neomezenost, která plyne krátce z [W], od všech přesných hodnot nekonečněkrát. Pro silnější výsledek uvádím v §7 i jiné odvození s jediným vedoucím koeficientem 2. U levnějších násobků jsou zásadním případem právě mocniny tří.

[Matice A–K a C0–C22](PRIORITY-MATRIX.md) • [Otázky a meze](OPEN-QUESTIONS.md) • [Prameny s místy v textu](SOURCES.md) • [Rešeršní protokol](SEARCH-LOG.md) • [Publikační doporučení](PUBLICATION-ASSESSMENT.md)

## 2. Přesné tvrzení a význam kvantifikátorů

$C(n)$ je minimum počtu jedniček ve výrazu z jedniček, sčítání a násobení, bez sdílení podvýrazů. Pro $j\ge0$ položme

$$
L_j(n)=C(3^j n)-3j,\qquad C_*(n)=\min_{j\ge0} L_j(n),\qquad \delta(n)=C(n)-3\log_3 n.
$$

Píšeme $K$ pro první index minima, $\Delta=C-C_*$ a $d_j=L_{j-1}-L_j$ pro $j\ge1$. Z [AZ] plyne, že $L_j$ je celočíselná, nerostoucí a zdola omezená. Nutné podmínky jsou tedy $d_j\in\mathbb Z_{\ge0}$ a konečný nosič. Platí

$$
K=\max(\{0\}\cup\{j:d_j>0\}),\quad
\Delta=\sum_{j\ge1}d_j,\quad
C(3^j n)-C(3^{j-1}n)=3-d_j.
$$

Běžná cena klesá až při $d_j>3$. Jediná rovnost $L_i=L_{i+1}$ nezaručuje stabilitu. Věta E obrací nutné podmínky, se současnou platností pro **všechna** $j$. Libovolně dlouhý prefix na různých vstupech by nestačil. Nulový seznam dává $(0,0)$, ostatní seznamy dávají právě kladné dvojice. Dvojice obecně neurčuje seznam. Při $(2,2)$ jsou možné například $(0,2)$ i $(1,1)$, vždy s nulovým pokračováním. Posun začátku dráhy dokáže z neomezenosti $K$ vyrobit každé menší $K$, obvykle ale přidá faktor 3 a neposkytne kontrolu $\Delta$. Dvě samostatné neomezenosti logicky nezaručují společný růst.

## 3. Co skutečně existuje k práci o afinní rodině

Nejdůležitější stopu podává **sám spoluautor**. V [AR23, §5.2, s. 11](https://arxiv.org/pdf/2302.06224#page=11) připisuje odkazu [12] důkaz, že pro dostatečně velké $k$

$$
C(73(3^k+1)+6)=C(73\cdot3^k+79)=3k+19.
$$

Bibliografie [12] uvádí Altmana a Ariase de Reynu a přesně název [Q]. Podobná věta v [časopisecké verzi §4.2](https://math.colgate.edu/~integers/y21/y21.pdf#page=13) zůstala s porušeným odkazem. Změnu názvu z *Complexity of natural numbers and arithmetic compact sets* na *Arithmetical Self-Similar Compact Sets* lze identifikovat podle autora a obsahu. Obě verze jsou prací **jediného** autora, odkazující k výsledku dvou autorů. Pro ztotožnění této práce s [Q] jsem nenašel podklad.

[SS, §1.3.2, s. 6–7](https://arxiv.org/pdf/2111.00671#page=6) spojuje plánovanou práci s obecnějším případem stupně jedna. Bibliografický odkaz na ni jsem dohledal ve všech šesti verzích [SS]. Už [v1 ze dne 1. 11. 2021, s. 6 a 37](https://arxiv.org/pdf/2111.00671v1#page=37) a pak v2–v4 ji vedou jako [9], v5–v6 jako [8]. V [bibliografii vydavatele](https://www.worldscientific.com/doi/10.1142/S1793042126500697) z roku 2026 je položkou [7], stále ve stavu přípravy. [Přehled verzí](SOURCES.md) odlišuje datovanou zmínku od zveřejnění důkazu. Práce o podstatných polynomech je samostatná položka. V disertaci [D14] i dřívějším draftu [AZ] jsou předchůdci metody. Autorův veřejný program počítá ceny a poklesy pro daný vstup. Nenalezl jsem tam text [Q]. Výsledek kontroly názvů, obou profilů, databází, citací, programů a konferencí je v [protokolu](SEARCH-LOG.md). Údaj v bibliografii může být starší než datum vydání časopisu.

Rozhodující jsou čtyři odlišné úrovně překryvu.

1. Jedna dříve ohlášená hodnota ceny pro všechny velké exponenty už vylučuje tvrzení, že jde o první oznámení této hodnoty.
2. Obecný výsledek o ceně pro pevné $q,r$ by se dotýkal části C2. Cena sama nevypisuje všechny optimální rozklady. Muselo by se porovnat i to, zda jsou prahy efektivní a zda výsledek platí pro gramatiku s pouhým inkrementem.
3. I při znalosti všech takových cen je třeba zdůvodnit souběh přes neomezené vnější mocniny tří. Pro běžnou cenu lze doplnit starší argument z §5 níže. Zatím jde stále o výpočet následků dané volby koeficientů.
4. Výběr těchto koeficientů pro každý předem zadaný vzor je další matematický krok. Rozsah [Q] v tomto směru je neznámý. Stejná výhrada platí pro nezpřístupněné novější práce.

## 4. Jak daleko lze dojít přímo ze starších vět

### 4.1 Přenos každého už existujícího vzoru o celkové úspoře nejvýše jedna

**Odvození D3 z [SS], Corollaries 5.4(3) a 5.5(1).** Je-li $x>1$ a $\Delta(x)\le1$, pak pro všechna dost velká $k$ a současně všechna $j\ge0$

$$
L_j\big(x(3^k+1)\big)=L_j(x)+3k+1.
$$

Pro $j<K(x)$ zbývá přesně jednotková úspora. Při $a=1$, $b=3^j x$ máme $C_*(1)=0$, $b\ne1$ a $C_*(a)+C(b)=C_*(ab)+1$. Proto 5.5(1) dává $C(b(3^k+1))=C(b)+3k+1$. Těchto $j$ je jen konečně mnoho. Pro celý ocas použijeme jedinou instanci 5.4(3) s $a=1,b=x,\ell=j$. Zde $C_*(1)+C_*(x)=C_*(x)$ a $j\ge K(x)$. Dostáváme $C_*(x)+3j+3k+1$, jak bylo třeba. Vezmeme maximum konečně mnoha prahů. Pro stabilní vstup stačí samotný ocas.

Tím se každý takový známý vzor opakuje nekonečněkrát se zachováním podmínky $3\nmid x$, pokud ji vstup splňuje. Krok nevytvoří první příklad s libovolnou čekací dobou. Pro zbývající úsporu dva a více hypotéza 5.5(1) chybí. Zaměnit v ní běžnou cenu $b$ za stabilní by změnilo tvrzení i výsledek.

### 4.2 Přesné příklady včetně ocasu

Malá kontrola pomocí úplné rekurence z [SEARCH-LOG.md](SEARCH-LOG.md) a věty 9(1)–(2) [A18] dává následující tabulku. $L_j$ uvádím až do prvního minima. Vzory mají za poslední pozicí samé nuly.

| $x$ | $C(x),C(3x),\ldots$ | $L_0,L_1,\ldots$ | Vzor | Závěr §4.1 |
|---|---|---|---|---|
| 107 | 16, 18 | 16, 15 | $(1)$ | nekonečně mnoho |
| 3641 | 26, 29, 31 | 26, 26, 25 | $(0,1)$ | nekonečně mnoho |
| 683 | 22, 23 | 22, 20 | $(2)$ | jediný ověřený vstup tímto postupem |

U 321 klesl defekt pod $\delta(107)$. U 32769 je to totéž díky $3^9\cdot107^3=24\,112\,521\,369<48\,268\,303\,721=3641^3$, u 2049 díky $3^4\cdot107^3<683^3$. Všechna tato čísla jsou větší než jedna. [A18] tedy vylučuje další pokles. Prvočíselné vstupy 107 a 683 nic neříkají o nekonečnosti v prvočíslech. Starší explicitní tabulky jsou v [D14] a [A18]. Důkaz o celém ocasu je nutné odlišit od pozorování do konečné meze.

### 4.3 Proč nestačí jiné přirozené kombinace

* [A18], algoritmus 9, vrací úplný vzor pro dané $n$. Vyhledávání inverzního obrazu by bez věty o existenci nemuselo skončit. [KO] odhaduje velikost samotné ceny pro skoro všechna čísla. I velký defekt může zůstat po všech násobeních stejný. Pro každý pevný koeficient $a$ je dost velký násobek $3^j a$ stabilní.
* Uzávěr a derivace defektů v [SS] kontrolují množiny hodnot. Defekt výrazu může být vyšší než defekt čísla, které vyjadřuje. Ani výskyt několika hodnot v uzávěru nezaručuje, že jsou to optimální ceny po sobě jdoucích násobků téhož vstupu. Výjimečná množina menšího typu může obsahovat celou zvolenou řídkou rodinu.
* Corollary 5.4(1) dává celou stabilní dráhu $a3^k+1$ pro každý pevný koeficient. Tato silná známá specializace sama žádný nenulový vzor nevytváří. U $b(a3^k+1)$ záleží na vztahu mezi třemi cenami. Původní neomezená verze této představy z [AR00] dokonce má v [SS] protipříklad.

## 5. Zátěžový test původnosti pomocné věty A

Následuje alternativní kvalitativní důkaz. Jako starší vstup stačí **[W], věta 4.15**, standardní meze a pro pohodlnou rovnoměrnost běžné ceny [A18]. Důkaz používá výběr podposloupnosti namísto odhadu délky přenosů. Ukazuje malou závislost na novější literatuře. Nevypovídá o tom, zda totožný argument už někdo napsal.

### 5.1 Omezený defekt a rovnoměrný konec dráhy

Označme $s=s_3$ trojkový ciferný součet a $P$ buď $C$, nebo $I$, kde každý součet musí mít operand 1. Při omezeném $\delta(n)$ stačí podle [W] konečně mnoho polynomů s nezápornými koeficienty vyhodnocených v mocninách tří, s možnou další mocninou tří před celým výrazem. Pro každý takový polynom je $s$ hodnoty nejvýše součet $s$ jeho koeficientů. Platí totiž $s(x+y)\le s(x)+s(y)$ a $s(3^r x)=s(x)$. Zvolíme mez defektu ostře větší než potřeba. Závěr platí i při omezeném $I(n)-3\log_3 n$, protože $C\le I$, a také při omezeném $P_*(n)-3\log_3 n$, protože můžeme vzít minimalizující násobek.

Pro $C$ navíc již [A18] dává následující **efektivní odvozenou mez**. Zvolme $r>D_0\ge\delta(n)$ a konečné dobré pokrytí lídrů pro $r$ podle věty 6. Při $K>0$ je $3^K n$ lídr, neboť v kroku $K$ musí nastat ostrý pokles. Jeho defekt je nejvýše $D_0$. Lídr je zachycen přímo polynomem $f$ s nenulovým konstantním členem, bez libovolné přidané vnější mocniny. Podle lemmatu 1 tamtéž

$$
K\le v_3(3^K n)\le\max_f\left(\sum_{c>0\ \text{koeficient }f}(\lfloor\log_3 c\rfloor+1)-1\right).
$$

Koeficienty se počítají po monomech. Pro $K=0$ stačí triviální mez. Tento postup omezí najednou celou třídu vstupů podle defektu. C1 se vyhne konstrukci seznamu polynomů a uvádí konkrétní funkci defektu i pro $I$.

Pro $I$ lze kvalitativní rovnoměrnost doplnit přímo. Pro $K_I>0$ rozložme $m=3^{K_I}n>3$ v optimálním stromě podle všech součinů od kořene po první součty. Faktor 3 by po přeskupení dával stejně nízkou normalizovanou cenu o krok dříve. Zbývající koncové faktory jsou 2 nebo $w=y+1\ge4$. Jeden list 1 v součinu nemůže být optimální. Defekty faktorů se sčítají a každý je alespoň $e=2-3\log_3 2>0$, u $w\ge4$ už přírůstek vůči $y$ činí aspoň $1-3\log_3(4/3)=2e$. Počet faktorů je omezený a defekt každého $y$ je omezený. Pokud $3^v\mid w$, končí $y$ alespoň $v$ dvojkami, takže $2v\le s(y)$. Předchozí odstavec o ciferném součtu nyní omezuje i součet valuací a tím $K_I$. Při $m=3$ stačí $K_I=1$.

### 5.2 Všechny poslední operace z omezeného ciferného součtu

Fixujme $a,b>0$ a $N=a3^k+b$. Výraz přidávající $b$ po jedničkách dává $P(N)\le3k+P(a)+b$, tedy omezený defekt nezávisle na $k$.

**Součet.** U optimálního $N=x+y$, $x\le y$, je $xy\le3^{P(N)/3}=O(N)$ a $y\ge N/2$. Proto je $x$ omezené a defekt $y$ též. Pokud by $x>b$ pro nekonečně mnoho $k$, mohli bychom po výběru fixovat $x$. Pak $s(y)\ge2k-s(x-b-1)$ z posledních $k$ číslic, což odporuje §5.1. Zbývá $1\le x\le b$, u $I$ jen $x=1$.

**Součin.** U optimálního $N=uv$ jsou oba defekty omezené. Totéž platí pro stabilní defekty při pevně omezeném přebytku $P_*(u)+P_*(v)-P_*(N)\le H$. V obou případech jsou $s(u),s(v)$ omezené. Předpokládejme nekonečně mnoho výjimek k závěru, že menší faktor dělí současně $b$ a $a3^k$. Na podposloupnosti zafixujme počty jednotkových mocnin tří v zápisech obou faktorů, s opakováním pozic pro cifru 2.

Roznásobením dostaneme pevný počet členů $3^z$, kde $z=i+j$ pro pozice $i,j$ v obou faktorech. Konečně mnoha výběry dosáhneme současně pro všechny pozice i páry následujícího. Každý exponent je konstantní nebo roste k nekonečnu. Každý rozdíl $z-k$, shora omezený, je konstantní nebo jde k $-\infty$.

1. Součet členů s pevným $z$ je přesně $b$. Pro každé pevné $M$ to platí modulo $3^M$ od jistého místa, a tento součet i $b$ jsou konstanty.
2. Součet členů s pevným $z-k$ je přesně $a3^k$. Po dělení $3^k$ je jejich součet konstantní a všichni ostatní přispívají v limitě nulou.
3. Pro mezilehlé členy už nezbývá žádné místo, všechny členy jsou kladné. Protože $b>0$, mají oba faktory pevnou pozici. Kdyby oba měly i rostoucí pozici, vynutilo by její spárování s pevnou pozicí druhého faktoru velikost $k+O(1)$ pro každou takovou rostoucí pozici. Jejich vzájemný součet by přesáhl $k+O(1)$.

Jeden faktor je tedy pevný. Vynásobením jeho hodnoty pevnou částí druhého faktoru dostaneme $b$ a jeho rostoucí částí $a3^k$. To je slíbená dělitelnost, spor s nekonečnou posloupností výjimek. Závěr zahrnuje **všechny** optimální součiny včetně shodných cen a platí i s rezervou $H$.

### 5.3 Rekurence

Položme $F_P(a,0)=P_*(a)$. Pro $b>0$ vezmeme minimum označených cen

$$
\begin{aligned}
+\,x&:\quad P(x)+F_P(a,b-x), &&1\le x\le b,\quad x=1\ \text{pro }I,\\
\times d&:\quad P(d)-3r+F_P(a/u,b/d), &&d=3^r u\ge2,\quad 3\nmid u,\ d\mid b,\ u\mid a.
\end{aligned}
$$

Druhý potomek součinu je $(a/u)3^{k-r}+b/d$. Oba přechody snižují druhý argument. Indukce od stabilizace pro $b=0$ a maximum konečně mnoha prahů dávají $P(N)=3k+F_P(a,b)$ pro všechna dost velká $k$. Všechny povolené operace jsou od určitého místa realizovatelné a předchozí důkaz žádnou optimální operaci nevyřadil. Minimalizující značky tak přesně udávají všechny neuspořádané optimální kořeny. Při $b=0$ se tvrdí jen cena.

Pro každý pevný $j$ je odpovídající normalizovaná cena $3k+F_P(a,3^j b)$. Díky §5.1 lze pro stabilní minimum projít jen konečně mnoho $j$ s mezí závislou na $a,b$. Bez tohoto kroku by přechod od pevného $j$ k celé dráze nebyl oprávněný.

**Dopad na prioritu.** To dává kvalitativní větu A a variantu pro stabilní součiny s omezeným přebytkem jako netriviální odvození po doplnění vlastního argumentu. [W] ani [R] tento důkaz o všech kořenech ve svém tvrzení neobsahují. C navíc dává přímé odhady prahů pro jednotlivé kroky a nepotřebuje pokrytí. Rozsah dřívější [Q] zde může hodnocení podstatně změnit.

## 6. Co k afinní větě přidává Atlas C

### 6.1 Přesně jeden pokles

Zde rekonstruuji logickou vzdálenost od §5. **Výběr parametrů přebírám z [PATTERNS §§1–2](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md)**. Proto jej nezapočítávám mezi dříve známé výsledky. Uvažujme $F=F_C$ a

$$
\gamma(a)=\min_{d\mid a,\ 1<d<a}\big(C_*(d)+C_*(a/d)-C_*(a)\big),
$$

s prázdným minimem $+\infty$. Stabilní ceny jsou subaditivní při násobení, stačí zkombinovat minimalizující násobky. Cesta rekurzí pouze se součty a děleními mocninami tří stojí v minimu $C_*(a)+s(b)$. Dolní odhad plyne z $C(x)\ge s(x)$ a subaditivity $s$, horní ze střídání odčítání jedniček s dělením třemi. Nerovnost $C(x)\ge s(x)$ plyne pro trojkovou délku $l\ge3$ z $3(l-1)\ge2l$ a pro menší čísla přímou kontrolou. Jakákoli cesta stojí aspoň $C_*(a)$ indukcí podle $b$. První dělení s netriviální netrojkovou částí, jež je vlastním dělitelem $a$, tedy stojí i se zbytkem aspoň $C_*(a)+\gamma(a)$.

Pro pevné kladné $c$ nesoudělné se třemi a $a=3^\ell+c$ máme $\gamma(a)\to\infty$ podle §5.2 s libovolnou pevnou rezervou. Menší faktor by musel dělit $3^\ell$ i $c$. Současně $F(1,3^j c)=s(c)$ a §5.1 dávají eventualitu stability $a$ s cenou $3\ell+s(c)$.

Nyní pro požadované $h,G\ge1$ zvolme

$$
B=(3^{G+1}-1)/2,\quad c=3^h B-1,\quad a=3^\ell+c,\quad b=(a+1)/3^h.
$$

Nejdříve vezměme $\ell$ tak velké, že $a$ je stabilní, $\gamma(a)>G+2$ a $b=3^{\ell-h}+B$ má $s(b)=G+2$, $3\nmid b$. Teprve poté zvětšujme $k$ v $N=a3^k+b$. U $F(a,3^j b)$ jsou vlastní dělitelé příliš drazí. Pro $j<h$ je počáteční posun menší než $a$. Pro $j\ge h$ potřebuje dělení celým $a$ (případně s mocninou tří) alespoň jedno předchozí odečtení, protože $a\nmid3^j b$. Zaplatíme aspoň jednotku za něj, $C(a)$ za dělitele po normalizaci a nejméně jednotku za kladný zbytek při koeficientu 1. V kroku $h$ přesně stačí $a(3^{k+h}+1)+1$. Další ztrojení cenu po normalizaci nezvýší.

Po sjednocení prahů dle §5.1 jsou tedy hodnoty $L_j(N)-3k$ přesně $C(a)+G+2$ před $h$ a $C(a)+2$ od $h$ včetně. Toto vysvětluje, proč dokonce i **případ jediného poklesu** vyžaduje oproti obecnému vyčíslování afinních cen nápad, jak ošetřit všechny vlastní dělitele. Není zapotřebí domněnka o rozložení stabilních prvočísel.

### 6.2 Více poklesů

Rozhodující nová kandidátní formule [C, PATTERNS (4)] pro stabilní $t$, dost velké $a$ vůči pevným $h,t,W,S$ s $3\nmid a$, $s(a)\le W$, $b=(a+t)/3^h$ celým, $s(b)=S$ a $\gamma(a)>S$ zní pro všechna dost velká $k$ a současně všechna $j\ge0$

$$
L_j(a3^k+b)-3k
=\min\left(C_*(a)+S,\ 1+C(t)+\min_{0\le v\le j-h} C(3^v a)\right).
$$

Prázdné minimum je nekonečno. Vnitřní minimum je z **běžných** cen. Pokud předchozí seznam čeká $q$ kroků na pokles $f>3q$, běžná cena se při dalším rekordu sníží o $f-3q$. Tuto ztrátu je možné započítat předem a vkládat požadované poklesy odzadu. První velikost vzniká jako $S-1-C(t)-\Delta(a)$. Pro vzor s poklesem 1 v kroku 2 a poklesem 4 v kroku 5 je tak mezicílem jediný pokles 13 v kroku 3. Pouhé násobení dvou čísel s danými průběhy by nedávalo dolní mez na cenu jejich součinu.

V [C] k tomu navíc slouží zachování rezervy $\gamma$ i při společných dělitelích, vynucení jediného přípustného zbytku v cestě rekurzí, úhrada vnějších trojek druhého sčítance a řízené přenosy pro přesné $S$. Volí se nejprve seznam, potom společný parametr počtu číslic, až poté postupně velké exponenty. Ani případná obecná existence $F$ sama tyto souběžné podmínky neřeší. Varování dává $a=79,t=53,h=1,b=44$. V kroku 2 je $396=79\cdot5+1$. Lze zaplatit pouze $1+s(5)=4$ nad $C(79)$, zatímco vypuštění podmínky velikosti by předpovědělo 6.

### 6.3 Nekonečnost a počet prvočíselných dělitelů

Dokáže-li konstrukce dát **všechny** dost velké exponenty poslední rodiny $a3^k+b$, $3\nmid b$, plyne závěr H elementárně. V každé nekonečné aritmetické posloupnosti indexů se v jejích členech dohromady vyskytuje nekonečně mnoho prvočísel. Jinak u jednoho indexu $k_0$ fixujme valuace $v_p$ u všech těchto konečně mnoha prvočísel a vyberme užší posloupnost procházející $k_0$ s krokem dělitelným všemi $\varphi(p^{v_p+1})$. Žádné $p$ není 3. Všechny valuace zůstanou stejné, což odporuje růstu. Nového dělitele vždy zachováme na další podposloupnosti omezením indexu modulo $p-1$. Konečně mnoha kroky dostaneme libovolně mnoho různých dělitelů současně a nekonečně mnoho členů. Stejný argument platí už pro rodiny z §4.1 při $3\nmid x$ a pro nulový vzor $3^k+1$.

Z abstraktní existence nekonečně mnoha vstupů by toto neplynulo. Skutečná konstrukce poskytuje volný poslední exponent. Požadavek na **prvočíslo** jde opačným směrem a žádný zde citovaný argument jej neřeší.

## 7. Sousední rozdíly a levnější násobky

### 7.1 Domněnka [VL] a přesné hodnoty

U $m=3^k$ máme $s(m-1)=2k$, a tak podle [W] musí $\delta(m-1)\to\infty$. Přitom $\delta(m)=0$ a logaritmický rozdíl jde k nule. To přímo dává dokonce limitu $+\infty$ na této podposloupnosti a tím Conjecture 1 z [VL]. Kvantitativně C1 dává $e\log_2(2k)-3\log_3(3^k/(3^k-1))$ jako dolní mez rozdílu. Žádná z těchto úvah sama nezaručuje průchod všemi celými hodnotami.

**Alternativní odvození D3 pro všechny přesné mezery.** Z §5 stačí koeficienty 1 a 2. Pro $c\in\{1,2\}$ a každé pevné $b\ge0$ ukážeme

$$
F_C(c,b)\ \ge\ C_*(c)+s(b)/c.
$$

Báze je rovnost při $b=0$. U součtu použijeme $C(x)\ge s(x)$ a $s(b)\le s(x)+s(b-x)$. U součinu $d=3^r t$ s $t\mid c$ platí

$$
C(d)-3r+C_*(c/t)=C_*(c),\qquad s(b)\le t\,s(b/d).
$$

První rovnost plyne z $C_*(1)=0$, $C_*(2)=2$, $C(3^r)=3r$ pro $r>0$ a $C(2\cdot3^r)=3r+2$ podle maxima [AZ]. Druhá vyjadřuje posun číslic a nejvýše zdvojení. S indukcí pro $F_C(c/t,b/d)$ dostáváme požadovaný odhad.

Zvolme $g\ge0$, $h=g+1$, $u=k+h$ a

$$
m=3^h(2\cdot3^k+1)=2\cdot3^u+3^h.
$$

Maximum $E(3u+2)=2\cdot3^u$ a napsaný výraz dávají $C(m)=3u+3$. Na druhé straně $m-1=2\cdot3^u+(3^h-1)$ a $s(3^h-1)=2h$. Pro všechna dost velká $k$ máme proto $C(m-1)\ge3u+2+h$. Rovnosti dosáhneme přes

$$
m-1=2\left(3^u+\frac{3^h-1}{2}\right).
$$

Uvnitř začneme číslem $3^k$, provedeme $h$ kroků „vynásob třemi a přičti jedna“ a nakonec vynásobíme dvěma. Cena je $3k+4h+2=3u+h+2$. Rozdíl tedy činí $h-1=g$. Při $m=3^k+1$ je rozdíl $-1$ a nižší hodnota je nemožná kvůli inkrementu. Eventualitu nelze obecně nahradit každým $k\ge1$. Pro $h=3,k=2$ vychází $m=513$ a $C(512)=C(513)=18$.

Toto je po znalosti cíle nově odvozená kratší cesta k C18, bez $\gamma$, bez přesných poklesů dráhy i bez výběru prvočísel. Přesné nekonečné opakování jsem jako publikované tvrzení nenašel. Zvláště je třeba ověřit, zda jej nepokrývá [Q]. Pro OEIS A244743 jde o existenci všech hledaných minim, bez vzorce pro jejich velikost.

### 7.2 Pevný násobitel

Rozložme $d=3^r q$, $3\nmid q$. Pro $q>1$ položme $L=\operatorname{ord}_q(3)$, $A=(3^L-1)/q$ a

$$
n_t=\frac{3^{tL}+q-1}{q}=1+A\sum_{i=0}^{t-1}3^{iL}.
$$

Z $1\le A$ a $A+1<3^L$ plyne $s(n_t)=s(A+1)+(t-1)s(A)\to\infty$. Podle [W] tedy $\delta(n_t)\to\infty$. Naproti tomu $dn_t=3^r(3^{tL}+q-1)$ má cenu nejvýše $3(tL+r)+C(q-1)$ a omezený defekt. Tedy

$$
C(n_t)-C(dn_t)=\delta(n_t)-\delta(dn_t)-3\log_3 d\ \longrightarrow\ +\infty.
$$

Již $q=2,r=0$ odpovídá kladně na otázku nekonečnosti u A380464. To je nezávislé odvození ze staršího pokrytí. Bez plného [CAM] nelze určit, kolik toho už článek dokázal.

Pro $q=1,r\ge1$ předešlá konstrukce nefunguje. Zde přesně platí $C(n)-C(3^r n)=\sum_{j=1}^r d_j-3r$. Libovolně velký první pokles dává závěr pro všechna pevná $r$. Opačně, neomezený rozdíl pro jedno pevné $r$ vyžaduje neomezený jednotlivý pokles na některých vstupech $3^{j-1}n$. Tím se obecně ztratí podmínka nesoudělnosti. Neomezenost celé $\Delta$ sama by nestačila, kdyby se úspora mohla skládat z mnoha malých poklesů.

### 7.3 Vedlejší otázka o rozkladu na prvočíselné mocniny

[VL, §4.2] se také ptá na velikost $\mathrm{AddExc}(n)=\sum_{p^v\parallel n}C(p^v)-C(n)$, kde se bere jedna mocnina za každý prvočíselný faktor. Pro $3\nmid n$ a $j\ge1$ platí

$$
\mathrm{AddExc}(3^j n)-\mathrm{AddExc}(n)=\sum_{i=1}^{j}d_i.
$$

Věta E by tedy předepsala všechny přírůstky. Samotnou neomezenost lze dostat už z $3^k+1$. Čísla mají defekt menší než jedna, jsou nesoudělná se třemi a podle §6.3 mohou mít libovolně mnoho různých prvočíselných dělitelů. Defekt každé z jejich prvočíselných mocnin je kladný a zdola omezený společnou kladnou konstantou podle dobrého uspořádání [W] a charakterizace nulového defektu [AZ]. Po odečtení logaritmů závěr plyne. Tím není určeno přesné tempo růstu maxim přebytku.

## 8. Další kontrola přenositelnosti výsledků C

**Jediný optimální sčítanec.** Nutnost aditivní nerozložitelnosti je známá redukce [AZ, ALG]. Pokud $t=x+y$ optimálně, přeskupení dá menší první sčítanec. Pro obrácený směr lze po znalosti C použít §5 i bez počítání prvočísel. Zvolme pevné $c>0$ s $3\nmid c$ a $s(c+t)>1+C(t)$, stačí zvolit $c+t$ s mnoha vysokými jedničkami a jednotkovou cifrou různou od $t\bmod3$. Vezměme $a=3^\ell+c$ tak velké, že $a>t$, je stabilní a $\gamma(a)>1+C(t)$. U $a3^k+(a+t)$ jsou cesty bez netrojkového dělitele příliš drahé díky $s(a+t)$, cesty s vlastním dělitelem také. Před dělením celým $a$ nesmí proběhnout dělení třemi, neboť $a+t<2a$. Musí se v součtu odečíst přesně $t$. Proto možné první optimální sčítance tvoří $t$ a právě ty $0<x<t$, pro které $C(x)+C(t-x)=C(t)$. Nekonečně mnoho složených hodnot dostaneme zachováním jednoho prvočíselného dělitele odlišného od 3 na podposloupnosti. Takový dělitel existuje pro nějaký velký člen, protože $v_3(a3^k+a+t)=v_3(a+t)$ je nakonec konstantní. Toto doplnění neřeší speciální prvočíselný výběr koeficientu původní věty C.

**Stabilní ceny a dvě gramatiky.** Známá cena u 73 sama neposkytuje jedinečnost posledního součtu, stabilitu ani cenu v gramatice $I$. Dokonce odlišnost běžných cen u jednoho indexu je slučitelná s rovností stabilních cen. V [AR24] se rozlišuje konečná kontrola konkrétního vstupu a obecná otázka. Neomezenou separaci stabilních cen bych hodnotil odděleně od případu 73 a odděleně od podmíněného topologického závěru. Viz [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

**Optimální dělitelé.** Z [A18] a malých cen plyne příklad $230\cdot3^j$ bez obecné rekurence. Máme $17=2+15=5+12<7+11$ pro řezy s 2, 5 a 10 v čísle 230. Čísla 23 a 230 jsou stabilní, u druhého díky $3\cdot107^3<230^3$. Řezy 2 a 5 tedy zůstávají optimální, řez 10 zůstává o jednotku dražší. Chybí nejmenší společný násobek a komplementací řezu i největší společný dělitel. Příklad 4838 z [AZ] již varoval před společným zjemněním několika řezů. Jde o odlišnou vlastnost.

**Hranice posudku.** Úplné rozlišení výpočetních panelů, podmíněných přenosů a hypotéz je v [matici](PRIORITY-MATRIX.md). U odvození v tomto reportu rozlišuji dostupnost starých nástrojů a doložené dřívější řešení. I velmi krátký dodatečný důkaz může být původní. Obráceně ani dlouhý nezávislý důkaz nezakládá prioritu výsledku, který už byl zveřejněn.
