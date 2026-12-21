# Jak předepsat poklesy celočíselné složitosti

Český průvodce k [anglickému rukopisu](../manuscript/main.pdf) pro vedoucího projektu. Stačí umět zacházet s mocninami, zbytky po dělení a nerovnostmi. Logaritmy, důkaz indukcí i trojkovou soustavu si připomeneme na místě. Čísla vět a rovnic v závorkách odkazují do rukopisu.

**Zkus si nejdřív tipnout.** Dejme tomu, že po prvním vynásobení třemi neušetříme nic, po druhém jednu jedničku, pak dvakrát nic, po pátém čtyři jedničky a dál už nikdy nic. Může takové číslo existovat? A kdybychom čtyřku změnili na čtyři miliony a posunuli ji o sto kroků?

Věta 1.1 odpovídá v obou případech ano. Těžká část je slovo **nikdy**. Nestačí předvést pár dobrých výrazů. Musíme vyloučit každý ještě levnější výraz, včetně těch, které by se mohly objevit po libovolně mnoha dalších násobeních.

## Jak s textem pracovat

- Při prvním čtení projdi krátká vysvětlení a části 1–3. Zkus vlastními slovy vysvětlit tabulku v části 2.
- Podruhé si vezmi papír na trojkové cifry. Části 4–7 vysvětlují, jak z nekonečně mnoha kroků a z libovolných výrazů dostaneme přesně popsané možnosti. Už tady zvládneš samostatný důkaz jednoho poklesu.
- Pak si zkus odvodit rovnici (16) podle částí 8–9. Teprve poté sestav podle částí 10–12 konkrétní předpis se dvěma poklesy. V závěru je slovníček.
- [Otázky, úlohy a zkouška před recenzentem](QUESTIONS.md) obsahují i řešení. Nech si je zakrytá, dokud nedokážeš zdůvodnit vlastní odpověď.

## Verze na jednu minutu

Z jedniček, sčítání, násobení a závorek chceme sestavit číslo co nejlevněji. Platíme za každou napsanou jedničku. Při násobení třemi vždycky stačí připsat součin s výrazem jedna plus jedna plus jedna. Občas se ale vyplatí celé číslo sestavit jinak. Rozdíl oproti této ceně za další krok nazveme pokles.

U každého čísla těchto kladných úspor nastane jen konečně mnoho. Rukopis řeší opačnou otázku. Můžeme si předem vybrat všechny okamžiky úspor i jejich velikosti? Ano. Pro každý takový konečný seznam dostaneme nekonečně mnoho čísel nedělitelných třemi. Po poslední úspoře už žádná další nepřijde. Důkaz používá mezery mezi trojkovými ciframi, aby omezil možné nejlevnější výrazy. Pak sestavuje požadované poklesy odzadu, protože každé vložení nového poklesu změní velikosti těch starších.

## Verze na pět minut

**První minuta.** Číslo 6 stojí pět jedniček, stačí součin dvojky a trojky. Pro číslo 107 je minimum 16 a pro 321 je to 18. Prosté přinásobení trojky by stálo 19. Ušetřili jsme tedy jednu, přestože počet jedniček vzrostl. Sledujeme proto cenu po odečtení tří za každý dosavadní krok. Tato upravená cena může jen klesat nebo stát. Má dolní mez odvozenou z velikosti čísla a nabývá celočíselných hodnot. Jednou se tedy zastaví.

**Druhá minuta.** Předepišme si úspory v pořadí 0, 1, 0, 0, 4 a pak už samé nuly. Chceme, aby se upravená cena po druhém kroku snížila o jednu a po pátém celkem o pět. Rukopis dává dvě pevná čísla $a,b$. Jakmile je $k$ dost velké, hodí se každé $a3^k+b$. Máme tak nekonečnou rodinu. U všech jejích dostatečně velkých členů platí předpis i pro kroky mnohem větší než $k$.

**Třetí minuta.** V trojkové soustavě posune násobení mocninou trojky číslice doleva. Mezi ciframi $a$ a $b$ tak vznikne dlouhá mezera. Levné výrazy mají v přesném smyslu omezený součet cifer. Při posledním sčítání proto nemůžeme odebrat více než $b$. Jinak bychom si přes mezeru museli půjčit a vyrobili bychom příliš mnoho dvojek. Při násobení se zase krátké kopie menšího činitele nemohou přes mezeru roztáhnout. Menší činitel musí dělit celé $b$. Tím získáme úplný seznam kandidátů na poslední operaci.

**Čtvrtá minuta.** Zařídíme rovnost $3^h b=a+t$. Právě v kroku $h$ lze použít výraz $a(3^{k+h}+1)+t$. Při vhodné volbě cifer se vyplatí poprvé právě tehdy. Co se stane později, určí nové rekordně nízké hodnoty běžné ceny čísel $a,3a,9a,\ldots$ Náročná část důkazu musí vyloučit i výrazy, které nejdřív něco přičítají, jindy násobí třemi a teprve pak použijí činitel obsahující $a$. K tomu slouží přesné vyúčtování všech předchozích sčítání v lemmatu 5.1.

**Pátá minuta.** V našem příkladu má druhá úspora přijít tři kroky po první. Tři násobení přirozeně stojí devět jedniček. Aby běžná cena klesla o čtyři, musíme předem sestavit pokles upravené ceny o třináct. Začneme tedy posledním poklesem zvětšeným na třináct, pak před něj vložíme první pokles o jednu. Trojkové cifry zvolíme tak, aby každá rovnost opravdu platila. Závěrečný důkaz ukazuje, že na všechny volby je dost místa. Tím dostáváme i libovolně dlouhé čekání na stabilitu a libovolně velkou celkovou úsporu u téhož čísla. Jak často taková čísla potkáme, zůstává další otázkou.

## 1. Co se vlastně minimalizuje

Označme nejmenší počet jedniček výrazem $C(n)$. Každý použitý výraz je konečný strom. Jeho poslední operace má dvě větve. Každá se píše celá znovu, i když je stejná jako ta druhá. Když například píšeme

$$
6=(1+1)(1+1+1),
$$

dostáváme nejprve **horní mez** $C(6)\le5$. Abychom směli napsat rovnost, potřebujeme také dolní mez. Se čtyřmi jedničkami dostaneš nejvýše 4. Rozděl je u poslední operace jako $1+3$ listy nebo $2+2$ listy a zkus součet i součin. U tří listů je maximum 3 a u dvou 2. Platí tedy $C(6)=5$.

Stejný princip funguje vždy. Má-li poslední operace výsledek $x+y$ nebo $xy$, obě větve musí v nejlepším výrazu samy být nejlevnější. Dražší větev bychom prostě nahradili. Takovou poslední operaci rukopis označuje jako *tight*. Česky jí budeme říkat optimální rozklad. Rozkladů může být víc. Třeba u 4 se stejnou cenou uspěje $2+2$ i $2\cdot2$.

Odčítání a dělení, která uvidíš v důkazu, slouží k rozboru hotového výrazu. Při stavbě výrazu máme pořád jen jedničky, součet a součin.

## 2. Dvě ceny, tři indexy a jeden příklad

Po $j$ násobeních začínáme od původního čísla $n$ a dojdeme k $3^j n$. Zaveďme

$$
L_j(n)=C(3^j n)-3j,\qquad d_j(n)=L_{j-1}(n)-L_j(n).
$$

$L_j$ je normalizovaná cena po odečtení obvyklé ceny všech násobení. Je definovaná už pro $j=0$. Pokles $d_j$ porovnává dva sousední kroky, začíná proto u $j=1$. Z nerovnosti $C(3x)\le C(x)+3$ plyne $d_j\ge0$. **Změna běžné ceny** v témže kroku je $3-d_j$. Při $d_j=1$ běžná cena vzroste o dvě, při $d_j=3$ se nezmění, při $d_j=4$ klesne o jednu.

Vezmi naši úlohu a piš $A=C(n)$. Zatím jen počítáme, jak by musely vypadat ceny, kdyby takové číslo existovalo.

| Krok $j$ | Pokles $d_j$ | $L_j(n)$ | Běžná cena $C(3^j n)$ |
|---:|---:|---:|---:|
| 0 | – | $A$ | $A$ |
| 1 | 0 | $A$ | $A+3$ |
| 2 | 1 | $A-1$ | $A+5$ |
| 3 | 0 | $A-1$ | $A+8$ |
| 4 | 0 | $A-1$ | $A+11$ |
| 5 | 4 | $A-5$ | $A+10$ |
| $j\ge6$ | 0 | $A-5$ | $A+3j-5$ |

Nejnižší hodnotě $L_j$ říkáme stabilní složitost $C_*(n)$. První index, kdy na ni dojdeme, je $K(n)$. Celková úspora je $\Delta(n)=C(n)-C_*(n)$. V tabulce vyšlo $K=5$ a $\Delta=5$, pokaždé z jiného důvodu. Při jediném poklesu 2 v sedmém kroku bychom měli $K=7$, $\Delta=2$.

Sečti první tři rozdíly $L_0-L_1$, $L_1-L_2$, $L_2-L_3$. Prostřední členy se odečtou. Takovému součtu se říká teleskopický. Úplně stejně dostaneš rovnici (3). Celková úspora je součet poklesů. První dosažení minima nastane při posledním kladném poklesu, případně už v nule, pokud žádný nepřišel. Nula v jednom kroku sama stabilitu nezaručuje.

## 3. Proč každá dráha jednou skončí a co říká obrácená věta

Logaritmus $\log_3 x$ znamená exponent, na který umocníme 3, abychom dostali $x$. Například $\log_3 81=4$. Nerovnosti $n\le3^{C(n)/3}$ a $C(n)\ge3\log_3 n$ říkají totéž. První se snadno dokazuje zdola po stromě.

1. Pro hodnoty 1, 2, 3 si ceny ověříme přímo.
2. U součinu vynásobíme již známé meze obou větví. Exponenty se sečtou stejně jako počty jedniček.
3. U součtu $x+y$ s $2\le x\le y$ stačí $x+y\le xy$. U $1+y$ pro $y\ge3$ máme $(1+y)/y\le4/3<3^{1/3}$. Poslední nerovnost ověříš umocněním na třetí.

To je indukce. Začneme u jednoduchých případů a každý větší případ převedeme na menší. Pro $3^r$ s $r\ge1$ dosáhneme dolní meze součinem $r$ trojek. Proto $C(3^r)=3r$. Číslo 1 má zvláštní postavení. $C(1)=1$, ale $L_1(1)=0$ a dál už je nula. Tedy $C_*(1)=0$, $K(1)=1$. Pro samé nulové poklesy vybereme $3^k+1$ s $k\ge1$. Jeho $j$-tý násobek má cenu ostře větší než $3(j+k)$ a z výrazu nejvýše $3(j+k)+1$. Celočíselnost vynutí rovnost s horní mezí.

Pro každé $n$ je $L_j(n)\ge3\log_3 n$. Vezmi si klesající schodiště s celočíselnými výškami a pevnou spodní mezí. Ostrých sestupů je konečně mnoho. Po posledním je výška stejná navždy. Tím máme nutnou podmínku. Zbytek článku dokazuje, že také stačí.

**Přesné pořadí voleb v (2)**

$$
\forall (d_j)\quad \exists a,b,k_0\ge1\quad
\forall k\ge k_0\quad \forall j\ge1\qquad d_j(a3^k+b)=d_j .
$$

První „pro každou“ se vztahuje na posloupnosti nezáporných celých čísel s konečným nosičem. Nosič je množina míst, kde je hodnota nenulová. Navíc musí $3\nmid b$, tedy trojka nedělí $b$. Zvolíš předpis, pak jednou provždy $a,b,k_0$. Index $k$ vybírá člena nekonečné rodiny. Index $j$ počítá násobení tohoto člena. Později přibude $i$, pořadí kroku při stavbě rodiny. Je to třetí, odlišný index.

Budeme potřebovat ještě (4). Když začneme o $r$ kroků později, vynecháme konečný začátek a normalizujeme o $3r$ méně. Minima na konci se stále dočkáme. Proto $C_*(3^r n)=C_*(n)+3r$. Vynásobením dvou výrazů v jejich stabilních krocích a odečtením ceny všech trojek dostaneme $C_*(xy)\le C_*(x)+C_*(y)$.

## 4. Proč počítáme trojkové cifry (lemmata 2.1 a 2.2)

### Ciferný součet a jeho dvě meze

Trojkový zápis používá pouze číslice 0, 1, 2. Pozice číslujeme zprava od nuly. Například $14=(112)_3=9+3+2$. Ciferný součet $s(14)=4$ počítá, kolik jednotkových mocnin trojky potřebujeme, když dvojku na daném místě rozepíšeme na dvě kopie. Násobení třemi připíše nulu, a tak $s(3x)=s(x)$. Při sčítání se tři kopie stejné mocniny mění na jednu kopii o místo výš. Každý přenos sníží součet cifer o dvě. Dostaneme

$$
s(x+y)\le s(x)+s(y),\qquad s(xy)\le s(x)s(y).
$$

U součinu nejdřív vynásob každý člen rozpisu prvního čísla s každým členem druhého. Pak teprve prováděj přenosy. Další užitečný trik je doplněk. $3^v-1$ má $v$ dvojek. Když odečteš $x-1$ pro $1\le x\le3^v$, nikde si nepůjčuješ. Proto $s(3^v-x)=2v-s(x-1)$. Zkus $27-2=25=(221)_3$.

První mez je $s(n)\le C(n)$. Má-li $n$ délku $l\ge3$ cifer, pak $n\ge3^{l-1}$, takže $s(n)\le2l\le3(l-1)\le C(n)$. U dvouciferných čísel má 3 součet 1, ostatní mají cenu nejméně 4. Jednociferná zvládneš přímo.

Druhá mez nás zbaví závislosti na délce čísla. **Defekt** $\delta(n)=C(n)-3\log_3 n$ měří vzdálenost ceny od dolní meze. Stabilní defekt $\delta_*(n)$ používá $C_*(n)$. Malé řecké $\delta$ tedy obecně není celé číslo. Velké $\Delta$ je celočíselná úspora a platí $\delta-\delta_*=\Delta$.

Polož $e=2-3\log_3 2=\log_3(9/8)>0$. Tady je $e$ označení konkrétní mezery v defektech. Lemma 2.1 říká, že mimo $3,9,27,\ldots$ je defekt alespoň $e$ a že

$$
s(n)\le 2^{\delta_*(n)/e}\le2^{\delta(n)/e}.
$$

Proč právě mocnina dvojky? Když defekt naroste alespoň o $e$, povolená mez se zdvojnásobí. Do součtu se pak vejdou dvě menší meze.

- U optimálního součinu se defekty sčítají, protože logaritmus součinu je součet logaritmů. Exponenciální meze se tedy násobí. Není-li výsledek mocninou trojky, aspoň jeden činitel má mezeru $e$.
- U optimálního součtu $n=x+y\ge4$, $x\le y$, je přírůstek proti $y$ roven $C(x)-3\log_3(1+x/y)$. Pro $x=1$ vyjde nejméně $1-3\log_3(4/3)=2e$ a $s(n)\le1+s(y)\le2s(y)$. Pro $x\ge2$ vyjde nejméně $2-3\log_3 2=e$.
- V posledním případě potřebujeme ještě přírůstek proti $x$. Pro $x=y=2$ je $e$. Jinak je nejméně $3\log_3(xy/(x+y))\ge3\log_3(6/5)>e$, protože nejmenší možná dvojice je $2,3$ a zlomek roste s oběma argumenty. Obě větve tedy dostanou nejvýše polovinu nové meze.
- Začni případy 1, 2, 3 a použij indukci. Nakonec použij výsledek na $3^{K(n)}n$. Jeho ciferný součet je stejný jako u $n$ a jeho defekt je $\delta_*(n)$.

Ještě jeden odhad. U optimálního součtu $x+y=n$ máme $xy\le3^{(C(x)+C(y))/3}=n3^{\delta(n)/3}$. Jelikož $y\ge n/2$, menší sčítanec splňuje $x\le2\cdot3^{\delta(n)/3}$.

### Jedna mez na čekání pro celou rodinu

Víme, že každé jednotlivé číslo se stabilizuje. Pro různé členy rodiny by se ale poslední pokles mohl posouvat libovolně daleko. Proto potřebujeme lemma 2.2. Při defektu nejvýše $D$ definuj

$$
M(D)=\lceil2^{D/e}\rceil,\quad T(D)=\lceil2\cdot3^{D/3}\rceil,\quad
B(D)=\lceil\log_3 T(D)\rceil .
$$

Horní závorky zaokrouhlují nahoru, dolní dolů. $M(D)$ omezuje váhu cifer, $T(D)$ menšího sčítance a $B(D)$ počet míst potřebných pro $x-1$. Dokážeme

$$
K(n)\le V(D)=\lfloor D/e\rfloor\bigl(B(D)+\lfloor M(D)/2\rfloor\bigr).
$$

Předpokládej $K>0$ a vezmi první stabilní násobek $m=3^K n$. Případ $m=3$ odpovídá $n=1$ a $D\ge1$, takže mez stačí. U $m>3$ rozkládej číslo podle optimálních součinů, dokud to jde. Kdybychom v takovém rozkladu vytkli samostatnou trojku, po jejím odstranění by zbytek stál nejvýše $C(m)-3$. Minimum by nastalo o krok dřív. To odporuje volbě $K$.

Zbývající koncové faktory $w$ tedy nemohou být ani vyšší mocniny trojky, ty se dají optimálně rozdělit. Každý má defekt alespoň $e$, dohromady nejvýše $D$. Je jich nejvýše $\lfloor D/e\rfloor$. **Uvnitř činitele může být trojka stále skrytá.** Proto piš $w=x+y$ optimálně, $x\le y$. Máme $x\le T(D)$ a $s(y)\le M(D)$ z odhadu přírůstku defektu, u $w=2$ přímo.

Exponent $\nu_3(w)=v$ je počet trojek, které lze z čísla postupně vydělit beze zbytku. Je-li $v>B(D)$, končí $w$ alespoň $v$ nulami. Posledních $v$ cifer $y$ proto představuje $3^v-x$. Doplněk dá $M(D)\ge2v-2B(D)$. Pro menší $v$ mez platí rovnou. Sečti takto omezené exponenty všech faktorů a použij $K\le\nu_3(m)$. Přesně tím vzniká $V(D)$.

Chceme-li mez pouze z $n$, čteme jeho dvojkový zápis zleva. Začínáme jedničkou, každý další bit vyžaduje násobení dvojkou a případně přičtení jedné. Proto $\delta(n)\le D_n=1+3\lfloor\log_2 n\rfloor-3\log_3 n$. Odtud $K(n)\le V(D_n)$ a $\Delta(n)\le\lfloor D_n\rfloor$. Pro důkaz záleží na konečnosti mezí. Pro skutečný výpočet mohou být obrovské.

## 5. Úplný rozbor poslední operace (oddíl 3)

Pevně vyber $a,b\ge1$ a zkoumej $N=a3^k+b$. Výraz složený z těchto částí dá $\delta(N)\le D=C(a)+C(b)$ pro $k\ge1$. Pro velké $k$ se cifry $a$ a $b$ nepřekrývají. Například pro $a=5=(12)_3$, $b=4=(11)_3$ a $k=6$ máme $N=(12000011)_3$. S rostoucím $k$ přibývají mezi bloky nuly.

### Proč je menší sčítanec nejvýše $b$

Kdyby optimální součet měl $x>b$, větší část by byla $y=a3^k-(x-b)$. Posledních $k$ míst by představovalo $3^k-(x-b)$. Číslo $x$ je omezené pevným $T(D)$, takže doplněk potřebuje nejméně $2k-2B(D)$ jednotek ciferného součtu. Ten ale nemůže překročit pevné $M(D)$. Pro dost velké $k$ to nejde.

### Proč menší činitel musí dělit $b$

Vezmi $N=df$, $1<d\le f$. Potřebujeme pokrýt optimální součiny i součiny, jejichž součet stabilních cen překračuje stabilní cenu výsledku nejvýše o pevné $H\ge0$. V prvním případě se sečtou běžné defekty na $\delta(N)$. Ve druhém sečteme stabilní defekty na hodnotu nejvýše $\delta_*(N)+H$. Každý případ zvlášť dává $s(d)s(f)\le M'=M(D+H)$.

1. Rozepiš součin jako součet nejvýše $M'$ jednotlivých mocnin trojky. Dvojku počítej dvakrát. Každý přenos sloučí tři jednotky v jednu. Když sleduješ osud jedné z nich, její exponent se může jen zvýšit, a to celkem nejvýše o $M'$.
2. Polož $l=\lfloor\log_3 b\rfloor$. Ve výsledku obsadíme jen místa nejvýše $l$ nebo nejméně $k$. Na začátku tedy mohla být obsazená jen místa nejvýše $l$ nebo nejméně $k-M'$. Při podmínce (9) nemůže žádná nízká jednotka dostoupat do vysokého bloku a žádná vysoká nemůže klesnout. Přenosy zachovávají hodnotu sloučených jednotek. Součet počátečních nízkých jednotek je přesně $b$.
3. Pro každou jednotku $3^r$ v rozpisu $f$ se v součinu vyskytne celá kopie $d3^r$. Rozpětí jejích exponentů je nejvýše $\log_3 d\le(\log_3 N)/2$. Podmínka $k>2(M'+l)+\log_3(a+b)$ dává $k-M'-l>(\log_3 N)/2$, protože $N\le(a+b)3^k$. Jedna kopie se tedy nemůže vyskytovat na obou stranách.
4. Nízký součet $b$ je součtem celých kopií $d3^r$. Proto $d\mid b$. Zároveň $d\mid N$, takže $d\mid N-b=a3^k$. Důkaz zahrnuje i $d=f$.

To je důvod, proč nelze v důkazu jednoduše předpokládat násobení bez přenosů. Každý jednotlivý přenos jsme připustili a omezili jsme, jak daleko se jeho vliv může dostat.

### Rekurze a její přesná platnost

Chceme cenu po odečtení $3k$. Označíme ji pro velké $k$ symbolem $F(a,b)$. Začínáme $F(a,0)=C_*(a)$. Pro $b>0$ vybereme nejmenší z následujících možností podle (10).

| Co stálo v poslední operaci | Kdy to lze použít | Cena po odečtení $3k$ |
|---|---|---|
| Přičti $x$ | $1\le x\le b$ | $C(x)+F(a,b-x)$ |
| Násob $d=3^r u\ge2$ | $3\nmid u$, $d\mid b$, $u\mid a$ | $C(d)-3r+F(a/u,b/d)$ |

Odkud se bere $-3r$? Zbylá větev je $(a/u)3^{k-r}+b/d$. Její základní cena je jen $3(k-r)$. U obou možností klesá druhý argument $F$, takže rekurze skončí. Pro každý pevný posun $b$ máme jen konečný počet voleb. Indukcí přes $b$ dostaneme přesnou cenu pro všechny dost velké exponenty. U součinu přičteme k požadovanému prahu dítěte $r$. Zvolíme také $N>b^2+2b$, aby uvedená část byla vždy menší. Oddělení bloků zaručilo, že žádná optimální možnost nechybí. Každou uvedenou možnost umíme sestavit. Proto zůstávají platné i všechny shody minim. Pro $b=0$ tvrdíme jen cenu.

### Nejcitlivější výměna kvantifikátorů

Pro předem zvolené $j$ použijeme rekurzi na $3^jN=a3^{k+j}+3^j b$. Dostaneme $L_j(N)-3k=F(a,3^j b)$, ale požadovaná velikost $k$ zatím může záviset na $j$. Nesmíme vzít maximum z nekonečně mnoha prahů.

Polož $V=V(C(a)+C(b))$. Pro každé $k\ge1$ už víme, že $L_j(N)=L_V(N)$ při $j>V$. Nyní si zvol libovolné jedno $j>V$. Pro ně a pro $V$ najdi společné dost velké $k$. Odečtením $3k$ od obou cen dostaneš

$$
F(a,3^j b)=F(a,3^V b).
$$

V této rovnosti už **není žádné $k$**. Platí pro každé takové $j$. Teď vyber jediné maximum prahů pro $0,1,\ldots,V$. Dál jsou obě strany konstantní. To je důsledek 3.3 a důvod, proč v celé větě funguje i nekonečný konec.

Proč přitom musí být $b$ pevné? Kdyby fungoval společný práh pro všechny posuny u $a=1$, použili bychom $k=2m$, $b=2\cdot3^m+1$. Z následující části víme, že $F(1,b)=s(b)=3$. Předpověď $6m+3$ je příliš vysoká, protože totéž číslo je $(3^m+1)^2$ s cenou nejvýše $6m+2$.

## 6. Které větve mohou soutěžit (lemmata 4.1 a 4.2)

Sleduj od kořene vždy větev s velkým číslem. V tabulce rekurze to znamená zmenšovat posun $b$ odečítáním nebo dělením. Cestou sčítáš uvedené ceny a na konci přidáš stabilní cenu zbývajícího koeficientu.

- Každá cesta stojí aspoň $C_*(a)$. U součinu použij $C(3^r u)-3r\ge C_*(u)$ a $C_*(u)+C_*(a/u)\ge C_*(a)$. Sčítání stojí další jedničky.
- Použiješ-li jako násobitele jen mocniny trojky, jejich cena po odečtení je nula a ciferný součet posunu se dělením nemění. Odečtení $x$ ho sníží nejvýše o $s(x)\le C(x)$. Taková cesta tedy stojí aspoň $C_*(a)+s(b)$. Této ceny lze dosáhnout. Odebírej jednotky do dělitelnosti třemi, vyděl třemi, pokud je posun kladný, a pokračuj. Například $14,13,12,4,3,1,0$ vyžaduje čtyři odebrání. U $a=1$ jiné násobitele nemáme, tedy $F(1,b)=s(b)$.

Co když se v některém násobiteli skrývá vlastní dělitel $a$? Zavedeme nejmenší příplatek za rozdělení koeficientu,

$$
\gamma(a)=\min_{d\mid a,\ 1<d<a}\big(C_*(d)+C_*(a/d)-C_*(a)\big).
$$

Minimum prázdné množiny pokládáme za $+\infty$, takže u prvočísla je automaticky dost velké. Pokud první násobitel, který není mocninou trojky, má tvar $3^v d$ s vlastním dělitelem $1<d<a$ nesoudělným s trojkou, pak celý zbytek cesty včetně tohoto kroku stojí nejméně $C_*(d)+C_*(a/d)$. Předchozí kroky mají nezápornou cenu. Když $\gamma(a)>s(b)$, je to příliš drahé. Při $3\nmid a$ tak vedle cest s pouhými mocninami trojky zbývá zkoumat první takový násobitel $3^v a$.

**Odkud vezmeme velké $\gamma$?** Pro pevné $c>0$ je $3^\ell+c$ při dost velkém $\ell$ stabilní s cenou $3\ell+s(c)$, protože $F(1,3^j c)=s(c)$ pro všechna $j$. Pokud $3\nmid c$, rozklad s libovolně předem omezeným příplatkem by podle oddělení bloků vyžadoval společný činitel větší než jedna u $3^\ell$ a $c$. Takový činitel není. Proto $\gamma(3^\ell+c)$ překoná každou pevnou mez.

**Jak výhodu udržet?** Jestliže $0<b<a$, $3\nmid b$ a $\gamma(a)>H+s(b)$, pak pro velká $k$ platí $\gamma(a3^k+b)>H$. Případný levný rozklad by měl menšího činitele $d$ dělícího $b$ i $a3^k$. Trojka nedělí $b$, tedy $d\mid a$ a $d\le b<a$. Pro všechna tato konečně mnohá $d$ dá (11) a (12) stabilní cenu podílu aspoň $3k+C_*(a/d)$ a celku nejvýše $3k+C_*(a)+s(b)$. Rozdíl po přidání $C_*(d)$ je nejméně $\gamma(a)-s(b)>H$. Spor. Stačí tak přidělit každé budoucí etapě rezervu $s(b)$. Není třeba předpokládat, že $a,b$ nemají společného dělitele.
