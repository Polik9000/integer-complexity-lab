# Jak předepsat poklesy celočíselné složitosti

Český průvodce k [anglickému rukopisu](../manuscript/main.pdf) pro vedoucího projektu. Stačí umět zacházet s mocninami, zbytky po dělení a nerovnostmi. Logaritmy, důkaz indukcí i trojkovou soustavu si připomeneme na místě. Čísla vět a rovnic v závorkách odkazují do rukopisu.

**Zkus si nejdřív tipnout.** Dejme tomu, že po prvním vynásobení třemi neušetříme nic, po druhém jednu jedničku, pak dvakrát nic, po pátém čtyři jedničky a dál už nikdy nic. Může takové číslo existovat? A kdybychom čtyřku změnili na čtyři miliony a posunuli ji o sto kroků?

Věta 1.1 odpovídá v obou případech ano. Těžká část je slovo **nikdy**. Nestačí předvést pár dobrých výrazů. Musíme vyloučit každý ještě levnější výraz, včetně těch, které by se mohly objevit po libovolně mnoha dalších násobeních.

## Jak s textem pracovat

- Při prvním čtení projdi krátká vysvětlení a části 1–3. Zkus vlastními slovy vysvětlit tabulku v části 2.
- Podruhé si vezmi papír na trojkové cifry. Části 4–7 vysvětlují, jak z nekonečně mnoha kroků a z libovolných výrazů dostaneme přesně popsané možnosti. Už tady zvládneš samostatný důkaz jednoho poklesu.
- Pak si zkus odvodit rovnici (16) podle částí 8–9. Teprve poté sestav podle částí 10–12 konkrétní předpis se dvěma poklesy. Na konci najdeš slovníček a v části 16 si vyzkoušíš, jak číst přesný výrok v Leanu.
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

První „pro každou“ se vztahuje na posloupnosti nezáporných celých čísel s konečným nosičem. Nosič je množina míst, kde je hodnota nenulová. Navíc musí $3\nmid b$, tedy trojka nedělí $b$. Zvolíš předpis, pak jednou provždy $a,b,k_0$. Index $k$ vybírá člena nekonečné rodiny. Index $j$ počítá násobení tohoto člena. Později přibude $i$, pořadí kroku při stavbě rodiny. Čísla etap tedy neudávají čas poklesů.

Budeme potřebovat ještě (4). Když začneme o $r$ kroků později, vynecháme konečný začátek a normalizujeme o $3r$ méně. Minima na konci se stále dočkáme. Proto $C_*(3^r n)=C_*(n)+3r$. Vynásobením dvou výrazů v jejich stabilních krocích a odečtením ceny všech trojek dostaneme $C_*(xy)\le C_*(x)+C_*(y)$.

## 4. Proč počítáme trojkové cifry (lemmata 2.1 a 2.2)

### Ciferný součet a jeho dvě meze

Číslo 9 má trojkový zápis $(100)_3$. Jeho ciferný součet je $s(9)=1$. Přesto potřebujeme šest jedniček, protože $9=3\cdot3$ a z velikostní meze víme, že levněji to nejde. Tedy $C(9)=6$. Cifra na pozici dvě představuje celou devítku. Při stavbě výrazu za tuhle mocninu musíme zaplatit.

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

Horní závorky zaokrouhlují nahoru, dolní dolů. $M(D)$ omezuje váhu cifer, $T(D)$ menšího sčítance a $B(D)$ počet míst postačujících pro $x-1$. Dokážeme

$$
K(n)\le V(D)=\lfloor D/e\rfloor\bigl(B(D)+\lfloor M(D)/2\rfloor\bigr).
$$

Předpokládej $K>0$ a vezmi první stabilní násobek $m=3^K n$. Případ $m=3$ odpovídá $n=1$ a $D\ge1$, takže mez stačí. U $m>3$ rozděl kterýkoli dosavadní činitel, pro který existuje optimální součin, na oba činitele tohoto součinu. Pokračuj, dokud můžeš. Oba noví činitelé jsou vždy menší než původní. Větev rozkladu proto musí skončit a žádná volba pořadí nevyžaduje jednoznačnost optimálního výrazu. Kdybychom v takovém rozkladu vytkli samostatnou trojku, po jejím odstranění by zbytek stál nejvýše $C(m)-3$. Minimum by nastalo o krok dřív. To odporuje volbě $K$.

Zbývající koncové faktory $w$ tedy nemohou být ani vyšší mocniny trojky, ty se dají optimálně rozdělit. Každý má defekt alespoň $e$, dohromady nejvýše $D$. Je jich nejvýše $\lfloor D/e\rfloor$. **Uvnitř činitele může být trojka stále skrytá.** Proto piš $w=x+y$ optimálně, $x\le y$. Máme $x\le T(D)$ a $s(y)\le M(D)$ z odhadu přírůstku defektu, u $w=2$ přímo.

Exponent $\nu_3(w)=v$ je počet trojek, které lze z čísla postupně vydělit beze zbytku. Je-li $v>B(D)$, končí $w$ alespoň $v$ nulami. Posledních $v$ cifer $y$ proto představuje $3^v-x$. Doplněk dá $M(D)\ge2v-2B(D)$. Pro menší $v$ mez platí rovnou. Sečti takto omezené exponenty všech faktorů a použij $K\le\nu_3(m)$. Přesně tím vzniká $V(D)$.

Chceme-li mez pouze z $n$, čteme jeho dvojkový zápis zleva. Začínáme jedničkou, každý další bit vyžaduje násobení dvojkou a případně přičtení jedné. Proto $\delta(n)\le D_n=1+3\lfloor\log_2 n\rfloor-3\log_3 n$. Odtud $K(n)\le V(D_n)$ a $\Delta(n)\le\lfloor D_n\rfloor$. Pro důkaz záleží na konečnosti mezí. Pro skutečný výpočet mohou být obrovské.

## 5. Úplný rozbor poslední operace (oddíl 3)

Pevně vyber $a,b\ge1$ a zkoumej $N=a3^k+b$. Výraz složený z těchto částí dá $\delta(N)\le D=C(a)+C(b)$ pro $k\ge1$. Pro velké $k$ se cifry $a$ a $b$ nepřekrývají. Například pro $a=5=(12)_3$, $b=4=(11)_3$ a $k=6$ máme $N=(12000011)_3$. S rostoucím $k$ přibývají mezi bloky nuly.

### Proč je menší sčítanec nejvýše $b$

Kdyby optimální součet měl $x>b$, větší část by byla $y=a3^k-(x-b)$. Posledních $k$ míst by představovalo $3^k-(x-b)$. Číslo $x$ je omezené pevným $T(D)$, takže doplněk potřebuje nejméně $2k-2B(D)$ jednotek ciferného součtu. Ten ale nemůže překročit pevné $M(D)$. Pro dost velké $k$ to nejde.

### Proč menší činitel musí dělit $b$

Vezmi $N=df$, $1<d\le f$. Potřebujeme pokrýt optimální součiny i součiny, jejichž součet stabilních cen překračuje stabilní cenu výsledku nejvýše o pevné $H\ge0$. V prvním případě se sečtou běžné defekty na $\delta(N)$. Ve druhém sečteme stabilní defekty na hodnotu nejvýše $\delta_*(N)+H$. Každý případ zvlášť dává $s(d)s(f)\le M'=M(D+H)$.

1. Rozepiš součin jako součet nejvýše $M'$ jednotlivých mocnin trojky. Dvojku počítej dvakrát. Každý přenos sloučí tři jednotky v jednu. Počet jednotek se sníží o dvě a alespoň jedna vždy zbude. Přenosů je tedy nejvýše $\lfloor(M'-1)/2\rfloor$. Když sleduješ osud jedné z nich, její exponent se může jen zvýšit, a to celkem nejvýše o $M'$.
2. Polož $l=\lfloor\log_3 b\rfloor$. Ve výsledku obsadíme jen místa nejvýše $l$ nebo nejméně $k$. Na začátku tedy mohla být obsazená jen místa nejvýše $l$ nebo nejméně $k-M'$. Při podmínce (9) nemůže žádná nízká jednotka dostoupat do vysokého bloku a žádná vysoká nemůže klesnout. Kdyby se nízká a vysoká jednotka v některém kroku spojily, musely by skončit ve stejné výsledné cifře. Jedna ale musí skončit dole a druhá nahoře. Přenosy zachovávají hodnotu sloučených jednotek. Součet počátečních nízkých jednotek je přesně $b$.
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

**Jak velké je „dost velké“?** Pro $a=1$, $b=17=(122)_3$ vyjde v části 6 konečná cena posunu $s(17)=5$. V kroku $k=3$ ale $3^3+17=44=4(2\cdot5+1)$ stojí nejvýše dvanáct jedniček. Odčti devět a zbývají nejvýše tři. Na tomto místě tedy ještě konečná cena neplatí. Na druhou stranu v podmínce (9) smíme pro $H=0$ použít $D=10$, protože $17=2^4+1$. Takto vypočtený postačující práh přesáhne $2^{91}$. To jsou dvě různé informace. Selhání u trojky dává malou dolní mez. Obrovský odhad v důkazu neříká, že skutečně musíš čekat tak dlouho.

## 6. Které větve mohou soutěžit (lemmata 4.1 a 4.2)

Sleduj od kořene vždy větev s velkým číslem. V tabulce rekurze to znamená zmenšovat posun $b$ odečítáním nebo dělením. Cestou sčítáš uvedené ceny a na konci přidáš stabilní cenu zbývajícího koeficientu.

V rukopisu si stav zapisujeme jako $(A,B',p)$. První dvě čísla jsou nynější koeficient a posun. Třetí je celkový počet odebraných trojek v dosavadních děleních. Začni v $(a,b,0)$. Odebíráš-li $x$, odečti ho od $B'$ a započítej $C(x)$. Dělíš-li podle povoleného řádku (10) číslem $d=3^r u$, dostaneš $(A/u,B'/d,p+r)$ a připočteš $C(d)-3r$. Skončíš při $B'=0$ přičtením $C_*(A)$. Když všechny cesty seskupíš podle první operace, nejlevnější pokračování v každé skupině je právě příslušné menší $F$. Tím je zdůvodněno, že minimum cen cest je $F(a,b)$. Odečítání a dělení pouze obrací postup stavby.

- Každá cesta stojí aspoň $C_*(a)$. U součinu použij $C(3^r u)-3r\ge C_*(u)$ a $C_*(u)+C_*(a/u)\ge C_*(a)$. Sčítání stojí další jedničky.
- Použiješ-li jako násobitele jen mocniny trojky, jejich cena po odečtení je nula a ciferný součet posunu se dělením nemění. Odečtení $x$ ho sníží nejvýše o $s(x)\le C(x)$. Taková cesta tedy stojí aspoň $C_*(a)+s(b)$. Této ceny lze dosáhnout. Odebírej jednotky do dělitelnosti třemi, vyděl třemi, pokud je posun kladný, a pokračuj. Například $14,13,12,4,3,1,0$ vyžaduje čtyři odebrání. U $a=1$ jiné násobitele nemáme, tedy $F(1,b)=s(b)$.

Co když se v některém násobiteli skrývá vlastní dělitel $a$? Zavedeme nejmenší příplatek za rozdělení koeficientu,

$$
\gamma(a)=\min_{d\mid a,\ 1<d<a}\big(C_*(d)+C_*(a/d)-C_*(a)\big).
$$

Minimum prázdné množiny pokládáme za $+\infty$, takže u prvočísla je automaticky dost velké. Pokud první násobitel, který není mocninou trojky, má tvar $3^v d$ s vlastním dělitelem $1<d<a$ nesoudělným s trojkou, pak celý zbytek cesty včetně tohoto kroku stojí nejméně $C_*(d)+C_*(a/d)$. Předchozí kroky mají nezápornou cenu. Když $\gamma(a)>s(b)$, je to příliš drahé. Při $3\nmid a$ tak vedle cest s pouhými mocninami trojky zbývá zkoumat první takový násobitel $3^v a$.

**Odkud vezmeme velké $\gamma$?** Pro pevné $c>0$ je $3^\ell+c$ při dost velkém $\ell$ stabilní s cenou $3\ell+s(c)$, protože $F(1,3^j c)=s(c)$ pro všechna $j$. Pokud $3\nmid c$, rozklad s libovolně předem omezeným příplatkem by podle oddělení bloků vyžadoval společný činitel větší než jedna u $3^\ell$ a $c$. Takový činitel není. Proto $\gamma(3^\ell+c)$ překoná každou pevnou mez.

**Jak výhodu udržet?** Jestliže $0<b<a$, $3\nmid b$ a $\gamma(a)>H+s(b)$, pak pro velká $k$ platí $\gamma(a3^k+b)>H$. Případný levný rozklad by měl menšího činitele $d$ dělícího $b$ i $a3^k$. Trojka nedělí $b$, tedy $d\mid a$ a $d\le b<a$. Pro všechna tato konečně mnohá $d$ dá (11) a (12) stabilní cenu podílu aspoň $3k+C_*(a/d)$ a celku nejvýše $3k+C_*(a)+s(b)$. Rozdíl po přidání $C_*(d)$ je nejméně $\gamma(a)-s(b)>H$. Spor. Stačí tak přidělit každé budoucí etapě rezervu $s(b)$. Není třeba předpokládat, že $a,b$ nemají společného dělitele.

## 7. Jeden pokles od začátku do konce (tvrzení 4.3)

Chceme jedinou úsporu $G\ge1$ v kroku $h\ge1$. Vyber

$$
B_0=1+3+\cdots+3^G,\quad c=3^hB_0-1,\quad
a=3^\ell+c,\quad b=(a+1)/3^h=3^{\ell-h}+B_0 .
$$

Číslo $c$ končí trojkovou dvojkou. Zvol $\ell>h+G$ tak velké, že $a$ je stabilní a $\gamma(a)>G+2$. Váha $b$ je $G+2$ díky oddělené horní jedničce a $G+1$ dolním jedničkám. Trojka nedělí ani $a$, ani $b$. Zafixuj je a uvažuj $N=a3^k+b$ pro všechna dost velká $k$.

1. Cesty s pouhými mocninami trojky jako násobiteli mají nejlepší cenu $C(a)+G+2$ po odečtení $3k$ od $L_j(N)$. Vlastní dělitel $a$ je příliš drahý.
2. Pro $j<h$ je i výchozí posun $3^j b\le(a+1)/3<a$. V průběhu cesty se posun jen zmenšuje. Dělení násobkem $a$ tedy nepřipadá v úvahu.
3. Pro $j\ge h$ je posun $3^{j-h}(a+1)$. Každý společný dělitel $a,b$ by dělil $3^h b-a=1$. Tedy $\gcd(a,b)=1$. Protože $a>1$ a $3\nmid a$, nemůže $a$ dělit žádné $3^j b$. Ani čisté dělení trojkami to nezmění. Před násobitelem $a3^v$ musí být aspoň jedno odečtení s cenou nejméně jedna. Sám násobitel po odečtení $3v$ stojí $C(a)$ díky stabilitě. Kladný posun po dělení při koeficientu 1 stojí ještě aspoň jednu. Dostáváme dolní mez $C(a)+2$.
4. Od kroku $h$ této meze dosáhneme. Použij $3^hN=a(3^{k+h}+1)+1$ a pak násob třemi. Důsledek 3.3 platí pro celou dráhu současně. Rozdíl obou cen je přesně $G$.

Pro $h=G=2$ vyjde $B_0=13=(111)_3$, $c=116=(11022)_3$, $s(c)=6$ a $b=3^{\ell-2}+13$. Pro velké $\ell$ je $C(a)=3\ell+6$. Po odečtení $3(k+\ell)$ od normalizovaných cen zbude řada $10,10,8,8,\ldots$ První levnější výraz je $9N=a(3^{k+2}+1)+1$.

Tahle část už dává všechny kladné dvojice $(K,\Delta)=(h,G)$. Je nezávislá na dalším lemmatu. Všimni si zejména jedničky na konci výrazu. Jednička není stabilní, takže do dalšího lemmatu bychom ji na místo $t$ dosadit nesměli.

## 8. Jak přidat pokles před ostatní (lemma 5.1)

Pro více poklesů potřebujeme, aby si koeficient $a$ mohl přinést vlastní průběh. Tedy připouštíme i nestabilní $a$. Místo jedničky vezmeme kladné stabilní číslo $t$. Předpoklady (15) si rozděl podle funkce.

| Co potřebujeme | K čemu to slouží |
|---|---|
| $3^h b=a+t$ s kladnými celými $h,a,b$ | V kroku $h$ můžeme přepsat výraz. |
| $3\nmid a$, $\gamma(a)>S$ | Vyloučíme vlastní faktory a později i nulový zbytek. |
| $s(a)\le W$, $s(b)=S$ s kladnými celými $W,S$ | Omezíme počet cifer dostupných pro konkurenční výrazy. |
| $\beta=\lceil S/3\rceil$, $a>3^\beta$, $a\ge t3^{\beta+\lfloor WS/2\rfloor}$ | Zbytek je menší než $a$ a chybný podíl by měl příliš velkou váhu. Z $S\ge1$ plyne $\beta\ge1$, tedy $a\ge3t$, $t<a$ a $a+t<2a$. |

Pro pevná taková data platí od jediného dostatečně velkého $k$ pro všechna $j\ge0$ přesný vzorec

$$
L_j(a3^k+b)-3k=
\min\left\{ C_*(a)+S,\quad
1+C(t)+\min_{0\le v\le j-h}C(3^v a)\right\}. \tag{16}
$$

Pro $j<h$ je vnitřní minimum prázdné a druhá možnost se neuplatní. Od $j=h$ sledujeme nejnižší dosud dosaženou **běžnou** cenu mezi $C(a),C(3a),\ldots,C(3^{j-h}a)$. V kroku $j$ můžeme využít i úsporu objevenou dřív a zbytek doplnit trojkami.

### Horní mez

První možnost známe z cest s čistými mocninami trojky. U druhé si označ $N=a3^k+b$. Pro každé $v\ge0$ roznásob

$$
3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t .
$$

Zaplatíme nejvýše $C(3^v a)+3(k+h)+1+C(t)+3v$. Odečti $3(k+h+v)$ a pokračuj podle potřeby násobením třemi. Dostaneš přesně požadovanou horní mez. Teď zbývá nejtěžší otázka. Nemůže jiný postup vyjít ještě levněji?

## 9. Proč ani složitější cesta nevyhraje (rovnice 18–20)

### A. Vrať všechny předchozí operace

Pracujeme v $F(a,3^j b)$. Stačí rozebrat cestu s cenou nejvýše $C_*(a)+S$, protože takovou už máme. Pokud použije jiný násobitel než mocninu trojky, první takový musí být $a3^v$. Před $h$ to nejde, neboť $3^j b\le(a+t)/3<a$.

Při čtení cesty od kořene jsou násobitele děleními posunu. Piš $r$ pro celkový počet odstraněných trojek až po dělení $a3^v$ **včetně**. Předtím jsme postupně odečítali kladná $x_i$. Před odečtením $x_i$ už bylo odstraněno $r_i$ trojek. Proto $0\le r_i\le r-v$. Po dělení $a3^v$ zůstane kladný celý posun $y$.

Vyzkoušej si samotné účetnictví na posunu 75. Odečti 3, vyděl 3, odečti 3 a vyděl 21. Dostaneš $75,72,24,21,1$. Tady $a=7$, $v=1$, $r=2$, $r_1=0$, $r_2=1$, $y=1$. Zpátky to je $75=7\cdot3^2\cdot1+3+3\cdot3$. Příklad ilustruje obracení operací, nepředpokládáme u něj hypotézy lemmatu.

Pro důkaz se zastav kdekoli **před** dělením číslem $a3^v$. Při dosavadním posunu $B'$ a počtu odebraných trojek $p$ musí platit

$$
3^j b=3^p B'+\sum_{\text{dosavadní }i}3^{r_i}x_i .
$$

Na začátku je součet prázdný. Při odečtení $x_i$ první člen klesne o $3^p x_i$ a právě tolik přibude v součtu, protože $r_i=p$. Při dělení mocninou $3^d$ nahradíš $B'$ podílem a $p$ zvýšíš o $d$. Součin $3^pB'$ zůstane stejný. To je úplná indukce po délce dosavadní cesty. Těsně před rozhodujícím dělením platí $p=r-v$ a $B'=a3^v y$. Dosaď a použij $3^h b=a+t$. Dostaneš

$$
3^{j-h}(a+t)=a3^r y+\sum_i3^{r_i}x_i .
$$

Protože $a+t<2a$ a $y\ge1$, nemůže být $r>j-h$, neboť by už první člen vpravo byl příliš velký. Polož $u=j-h-r\ge0$. Vydělením rovnosti číslem $3^r$ dostaneme

$$
w=(a+t)3^u-ay=\sum_i 3^{r_i-r}x_i.
$$

Levá podoba ukazuje celočíselnost $w$, pravá nezápornost. Jednotlivé členy vpravo nemusejí být celé. Kdyby $w=0$, dělilo by $a$ součin $3^u t$, a tedy i $t$, což odporuje $0<t<a$. Proto je aspoň jedno $x_i$.

### B. Omez zbytek

Násobitel spotřeboval aspoň $C_*(a)$, zbylá cesta stojí při koeficientu 1 aspoň $s(y)$. Na odečtení tedy máme $\sum_i C(x_i)\le S-s(y)$. Dále

$$
1\le w\le\sum_i x_i\le3^{(\sum_i C(x_i))/3}
\le3^{(S-s(y))/3}\le3^\beta<a .
$$

Prostřední nerovnost si odvoď pečlivě. Sečti výrazy pro všechna $x_i$ do jediného výrazu. Má počet listů $\sum_i C(x_i)$. Na jeho hodnotu aplikuj mez z části 3. Použití zvláštní meze na každý člen a následné sečtení by samo tento výsledek nedalo.

### C. Vynuť jediný možný podíl

Teď je $w$ skutečný zbytek po dělení $(a+t)3^u$ číslem $a$. Podíl má tvar $y=3^u+z$, $0\le z<3^u$, protože $0<t<a$. Ukažme, že $z=0$.

Předpokládej opak. Z $t3^u=az+w>a$ vyjde $u>\beta+\lfloor WS/2\rfloor$ podle velikosti $a$. Proto $w<3^u$. Jediná horní jednička v $y$ se nepřekrývá se $z$, takže $s(z)=s(y)-1$. Vezmi jednu celou mocninu $3^u$ z horní části. Jelikož $0<w<3^u$, spodní část se vejde do $u$ míst a nemůže zasáhnout horní část.

$$
az=(t-1)3^u+(3^u-w),\qquad 3^u-w=(3^u-1)-(w-1).
$$

Ve druhé rovnosti odečítáš po cifrách od samých dvojek. Tak dostaneš přesnou rovnost

$$
s(az)=s(t-1)+2u-s(w-1).
$$

Zkus samotný rozklad pro $t=4,u=3,w=2$. Číslo $4\cdot27-2=106=(10221)_3$ má horní část $(10)_3$ a spodní $(221)_3$, tedy váhu $1+6-1=6$. Pro důkaz stačí vynechat nezápornou váhu horní části. Protože $w-1<3^\beta$, má $w-1$ nejvýše $\beta$ cifer, případně je nulové. Získáme dvě neslučitelné meze

$$
s(az)\le s(a)s(z)\le WS,\qquad
s(az)\ge2u-s(w-1)\ge2u-2\beta>WS .
$$

V posledním kroku je $u$ celé. I kdyby $WS=2m+1$, vyšlo by $2u-2\beta\ge2m+2$. Spor vylučuje $z>0$. Zbylo $y=3^u$ a $w=t3^u$.

### D. Spočítej cenu všech odečtení

Po dosazení zpět dostaneme $t3^{u+r}=\sum_i3^{r_i}x_i$. Jak drahé je sestavit pravou stranu? Spoj členy u stejných mocnin a sestupuj od nejvyšší obsazené pozice k nule. V každém kroku vynásob třemi a přičti skupinu, pokud tam nějaká je. To je Hornerovo schéma. Třeba $3^3A+3B$ napíšeme jako $((A\cdot3)\cdot3+B)\cdot3$. Poslední trojku nesmíme ztratit. Nulu nemusíme vyrábět.

Obecně označ $X_d$ součet všech $x_i$ s $r_i=d$ a $m_0$ nejvyšší obsazenou pozici. Ta existuje díky $w>0$. Začni hodnotou $Y_{m_0}=X_{m_0}$ a pro $d=m_0-1,\ldots,0$ sestav $Y_d=3Y_{d+1}+X_d$. Při prázdné skupině jen násob. Při $m_0=0$ už nic neděláš. Přesně $m_0$ násobení třemi stojí navíc $3m_0\le3(r-v)$ jedniček.

Nejvyšší pozice je nejvýše $r-v$. Proto díky stabilitě $t$ platí

$$
C(t)+3(u+r)=C(t3^{u+r})\le3(r-v)+\sum_i C(x_i).
$$

Odečtení tedy stojí dohromady nejméně $C(t)+3u+3v$. Přidej cenu násobitele $C(3^v a)-3v$ a zbývající cenu aspoň $s(y)=1$. Členy $+3v$ a $-3v$ se zruší. Vyjde nejméně

$$
1+C(t)+C(3^v a)+3u .
$$

Protože $0\le v\le j-h$ a $u\ge0$, cesta druhou možnost v (16) nepřekoná. Máme i dolní mez. Právě zde rozhoduje, proč se ve vzorci objeví běžná cena. Od $v=K(a)$ už běžné ceny rostou po třech. Nejpozději od $j=h+K(a)$ proto další rekord nepřijde.

## 10. Postav posloupnost odzadu (oddíl 6)

Dvojice $(q,f)$ bude znamenat čekání $q$ kroků a následný pokles $f$. Mezi dvěma kladnými poklesy leží $q-1$ nul. První čekání měříme od kroku 0. Třeba předpis $0,1,0,0,4,0,\ldots$ zapisujeme chronologicky jako $(2,1),(3,4)$.

Na začátku v (16) platí první cena $C_*(a)+S$. V kroku $h$ se nabídne druhá za $1+C(t)+C(a)$. Rozdíl je

$$
g=S-1-C(t)-\Delta(a).
$$

Je-li $g>0$, máme nový první pokles o $g$ a druhá možnost už zůstane levnější. Co se stane s poklesy původního $a$? Od jednoho kladného poklesu k dalšímu s dvojicí $(q,f)$ se běžná cena změní o $3q-f$. Mezitím roste po třech. Pokud má **každá přebíraná** dvojice $f>3q$, její konec je nový přísný rekord směrem dolů. Pokles v novém seznamu bude $f-3q$. Při rovnosti by rekord nevznikl.

V našem příkladu potřebujeme po třech dalších krocích pokles o čtyři. Proto začneme dvojicí $(3,13)$. Sleduj hodnoty vztažené k počáteční ceně $C(a)$.

| $v$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $L_v(a)-C(a)$ | 0 | 0 | 0 | −13 | −13 |
| $C(3^v a)-C(a)$ | 0 | 3 | 6 | −4 | −1 |
| Dosavadní minimum druhého řádku | 0 | 0 | 0 | −4 | −4 |

Pokud bychom začali jen poklesem 4, běžná cena by v kroku 3 byla proti počátku o 5 vyšší. Po vložení první dvojice by druhá zmizela.

### Obecný plán

Počet požadovaných kladných poklesů označ $R$. Přiděl jim indexy **odzadu**. V časovém pořadí tedy čteš $(h_R,G_R),\ldots,(h_1,G_1)$. Na začátku máme stabilní $a_0$. V etapě $i$ stavíme nový první pokles. Ještě $R-i$ budoucích vložení ho vždy zmenší o $3h_i$, proto si připrav

$$
g_i=G_i+3(R-i)h_i,\qquad
D_i=\sum_{\lambda=1}^{i}\bigl(G_\lambda+3(R-i)h_\lambda\bigr),\quad D_0=0 .
$$

Číslo $D_i$ je celková úspora **po této etapě**. Není to součet historických $g_\lambda$. V příkladu vyjde $D_1=13$, ale $D_2=5$.

Předpokládej, že na začátku etapy $i$ máme správný předchozí seznam a $\Delta(a_{i-1})=D_{i-1}$. Každý přebíraný pokles má velikost $G_\lambda+3(R-i+1)h_\lambda>3h_\lambda$. Použijeme lemma 6.1. Každý z nich ztratí $3h_\lambda$, nový získá velikost $g_i$, pokud zařídíme

$$
S_i-1-C(t_i)-D_{i-1}=g_i . \tag{23}
$$

Součet nového seznamu je přesně $D_i$. Z prázdného seznamu tedy indukcí dojdeme k cíli, pokud splníme (23) a všechny předpoklady lemmatu 5.1. To je poslední část důkazu.

## 11. Jak vybrat cifry, aby se současně splnily všechny rovnosti (oddíl 7)

Zatím předpokládej $R>0$. Potřebujeme měnit cenu $t_i$, aniž by nám nežádoucí přenosy změnily cenu první možnosti. Využijeme toho, že přesun jediné jedničky do vyšší polohy mění velikost čísla, ale zachovává ciferný součet.

### A. Naplánuj pozice a váhy

Piš $U_q=(3^q-1)/2=1+3+\cdots+3^{q-1}$. Je to blok $q$ jedniček. $U_q+1$ končí dvojkou a ostatní cifry jsou jedničky. Takhle bude vypadat spodek každého $a_i$.

- $J_i=\sum_{\lambda=1}^i h_\lambda$ je součet čekání během prvních $i$ etap stavby. Platí $J_0=0$ a $J=J_R$ je největší celkový posun doprava při děleních.
- Zvol $Q_R=1$ a postupuj zpátky podle $Q_{i-1}=h_i+Q_i+3$. Spotřebujeme $h_i$ míst, zachováme $Q_i$ míst a tři místa necháme na opravu zbytku po dělení třemi.
- Prozatím nech celé $m>0$ volné. Vysoký blok $m$ jedniček začne na místě $P=(2^R+2)m$. Počáteční váha bude $W_0=m+Q_0+2$.
- V etapě $i$ chceme $s(b_i)=S_i=W_{i-1}+1-h_i$ a $s(a_i)=W_i=W_{i-1}+S_i$. Korekce začne na místě $p_i=h_i+Q_i$.

### B. Nastav cenu stabilního čísla $t_i$

Navrhni

$$
\rho_i=U_{h_i}+(3^{\varepsilon_i}-1)3^{p_i},\quad
t_i=3^{z_i}+\rho_i,\quad
z_i=\frac{W_{i-1}-D_{i-1}-g_i-2h_i-2\varepsilon_i}{3}.
$$

Z trojice $\varepsilon_i=0,1,2$ zvol jedinou možnost, pro niž je $z_i$ celé. Hodnoty $2\varepsilon_i$ dávají zbytky 0, 2, 1. Přičítaná oprava $3^{\varepsilon_i}-1$ je postupně $0,2,8$. Trojkově jde o žádnou dvojku, jednu dvojku nebo dvě dvojky. Proto $s(\rho_i)=h_i+2\varepsilon_i$.

Odkud přišel vzorec pro $z_i$? Pro velkou polohu $z_i$ očekáváme z lemmatu 4.2 stabilitu a $C(t_i)=3z_i+h_i+2\varepsilon_i$. Dosaď tuto cenu a plánované $S_i$ do (23) a vyřeš rovnici pro $z_i$. Dostaneš přesně uvedený zlomek.

Je nutné ověřit, že cena opravdu platí. Pro pevný předpis platí $W_i=2^i m+O(1)$, protože $W_i=2W_{i-1}+1-h_i$. Zápis $O(1)$ zde znamená chybu omezenou konstantou nezávislou na $m$. Pak $z_i=2^{i-1}m/3+O(1)$. S rostoucím $m$ se sousední polohy vzdalují. Můžeme požadovat

$$
Q_0+J<z_1<\cdots<z_R<P-J .
$$

Ačkoli se $\varepsilon_i$ může s $m$ měnit, existují pro každé $i$ jen tři možné nízké části $\rho_i$. Pro každou se uplatní lemma 4.2 od jistého konečného prahu. Vezmeme všechny tyto konečně mnohé podmínky současně, zvolíme dost velké $m$ a od této chvíle ho neměníme. Čísla $t_i$ už jsou stabilní a všechny ceny i požadované váhy jsou pevné.

### C. Postav skutečná čísla a spočítej přenosy

Začneme

$$
c=U_{Q_0}+1+3^P U_m,\qquad a_0=3^\ell+c,\qquad \ell>P+m.
$$

Tři části mají dohromady váhu $(Q_0+1)+m+1=W_0$. Potom postupně stavíme

$$
b_i=(a_{i-1}+t_i)/3^{h_i},\qquad a_i=a_{i-1}3^{k_i}+b_i,
\qquad k_i>P+J,\quad 3^{k_i}>b_i .
$$

Ověřme jeden krok. Piš $h=h_i$, $p=p_i$. Spodních $h$ cifer $a_{i-1}$ představuje $U_h+1$. Přidáme $U_h$ a dostaneme $2U_h+1=3^h$. Například $(112)_3+(111)_3=(1000)_3$. Nastalo přesně $h$ přenosů. Na pozici $h$ už předtím byla jednička. Změní se na dvojku a přenos skončí.

Oprava začíná až na místě $p=h+Q_i>h$. Všechna tři místa $p,p+1,p+2$ obsahují jedničky. Pozor, tabulka je čte **od nižšího místa k vyššímu**, tedy v opačném pořadí než obvyklý zápis čísla.

| $\varepsilon_i$ | Přídavek na místě $p$ | Nové cifry na $p,p+1,p+2$ | Přenosy navíc |
|---:|---:|---|---:|
| 0 | 0 | 1, 1, 1 | 0 |
| 1 | 2 | 0, 2, 1 | 1 |
| 2 | $8=(22)_3$ | 0, 1, 2 | 2 |

U posledního řádku spočti $1+2=3$, pak $1+2+1=4$, pak $1+1=2$. Žádný přenos nejde dál. Poslední použité místo je $p+2=Q_{i-1}-1$. Funguje to i při $h=1$ a $Q_i=1$.

Zbývá prostřední jednička na pozici $z_i$. Proč je tam před přičtením nula?

1. Změny na spodku zůstávají pod $Q_0$.
2. Vysoký blok a všechny kopie posunuté doleva o některé $k_j$ zůstávají nejméně na $P-J$, i kdybychom využili všechny posuny doprava.
3. Dřívější prostřední jedničky, které se nedostaly do posunutých kopií, začínaly na menší pozici $z_j<z_i$. Dělení je posouvá jen k nižším pozicím. Zůstanou nad $Q_0$, protože celkový posun je nejvýše $J$.

Teď si stejný argument zapiš přesně. Po etapě $i$ jsou v intervalu pozic $[Q_0,P-J_i)$ jen jedničky na místech

$$
z_\lambda-(J_i-J_{\lambda-1}),\qquad 1\le\lambda\le i .
$$

Hranatá závorka vlevo znamená, že místo $Q_0$ počítáme do intervalu. Pravý kraj do něj nepatří. Při $i=0$ je interval samá nula. Před etapou $i$ jsou všechny starší jednotky pod $z_i$ a platí $Q_0<z_i<P-J\le P-J_{i-1}$. Proto je na $z_i$ nula. Po přidání jedničky a dělení posuneme stará i nové místo o $h_i$ dolů. Vzorec se tím obnoví pro $i$. Rozdíl sousedních pozic je $z_{\lambda+1}-z_\lambda+h_\lambda>0$. Vysoké cifry zůstanou alespoň na $P-J_i$ a kopie posunutá o $k_i$ leží ještě výš. Tuto vlastnost zachovanou při každém kroku nazýváme **invariant**.

Nová jednička tudíž nezpůsobí žádný přenos. Přesně $h$ nul dole dovolí vydělit číslo $3^h$. Dvojka z místa $h$ se dostane na místo nula. Dalších $Q_i-1$ míst jsou jedničky. Oprava začíná v podílu až na místě $Q_i$. To současně dokazuje celočíselnost $b_i$, nedělitelnost třemi a zachování potřebného spodního bloku.

Každý přenos ubral dvě z váhy. Přepočítej

$$
s(b_i)=W_{i-1}+1+h+2\varepsilon_i-2(h+\varepsilon_i)
       =W_{i-1}+1-h=S_i.
$$

Závislost na opravě zmizela. Protože $3^{k_i}>b_i$, v $a_i$ se obě části nepřekrývají, takže $s(a_i)=W_i$ a dole zůstane potřebný blok. Tohle je skutečná indukce o cifrách, platná při každém dalším zvětšení povolených exponentů.

## 12. Proč nejsou volby v kruhu a jak vyjde příklad

**Pořadí voleb je poslední logický krok.** Nejprve cílový seznam, potom společné $m$, pak $\ell$ a teprve poté $k_1,\ldots,k_R$.

1. Už známe $t_i,W_{i-1},S_i$ pro každou etapu. Obě velikostní podmínky v (15) jsou tak předem určené dolní meze pro vstupní koeficient. Protože $3\nmid c$, zvolíme $\ell$ dost velké na stabilitu $a_0$, velikost pro první etapu a $\gamma(a_0)>\sum_{\lambda=1}^R S_\lambda$.
2. Na začátku etapy $i$ předpokládáme požadovanou velikost, správnou posloupnost a $\gamma(a_{i-1})>\sum_{\lambda=i}^R S_\lambda$. Část 11 dává všechny váhy a dělitelnosti. Jelikož $a_{i-1}>t_i$, platí $0<b_i<a_{i-1}$.
3. Právě teď jsou $a_{i-1},b_i$ pevné. Lze zvolit $k_i$ dost velké pro vložení, oddělení bloků a přenos meze na $\gamma$ s rezervou $\sum_{\lambda>i}S_\lambda$. Když následuje další etapa, zvětšíme $k_i$ také kvůli předem známé velikosti příštího koeficientu. Nepředbíháme výpočet prahu budoucího vložení.
4. Výsledek etapy má podle části 10 přesně naplánovaný seznam. Na konci $i=R$ zmizí všechny přirážky $3(R-i)h_\lambda$. Funguje každý dost velký poslední exponent $k_R$. V zápisu hlavní věty je $a=a_{R-1}$, $b=b_R$ a $k=k_R$. Čísla rostou s $k$, jsou navzájem různá a trojka žádné nedělí.

### Kompletní výpočet pro dvě úspory

Pro chronologické $(2,1),(3,4)$ máme v pořadí stavby $(h_1,G_1)=(3,4)$ a $(h_2,G_2)=(2,1)$. Tedy $J=5$, $Q_2=1$, $Q_1=6$, $Q_0=12$. Vezmi $m=3d$ pro dost velké celé $d$, takže $W_0=3d+14$ a $P=18d$. Písmeno $d$ tu vybírá velikost bloku.

| Etapa | $g_i$ | $D_i$ | $S_i$ | $W_i$ | $\varepsilon_i$ | $z_i$ | $C(t_i)$ |
|---:|---:|---:|---|---|---:|---|---|
| 1 | 13 | 13 | $3d+12$ | $6d+26$ | 2 | $d-3$ | $3d-2$ |
| 2 | 1 | 5 | $6d+25$ | $12d+51$ | 1 | $2d+2$ | $6d+10$ |

První čitatel pro $z_1$ je $3d+14-13-6-4=3d-9$, druhý pro $z_2$ je $6d+26-13-1-4-2=6d+6$. Vyjdou

$$
t_1=3^{d-3}+13+8\cdot3^9,\qquad t_2=3^{2d+2}+4+2\cdot3^3 .
$$

První nová úspora je $(3d+12)-1-(3d-2)=13$. Ve druhé etapě je to $(6d+25)-1-(6d+10)-13=1$. Z původních 13 zbude $13-3\cdot3=4$. V kroku 2 tedy ušetříme jednu a v kroku 5 další čtyři. Přesně jsme odvodili tabulku z části 2. Hodnota $d$ musí stačit i na stabilitu obou $t_i$. Samotná správnost výpočtu cifer pro malé $d$ by ji neprokázala.

## 13. Co z výsledku plyne a kam už důkaz nesahá

Pro libovolná kladná celá čísla $h,G$ existuje nekonečně mnoho čísel s $K=h$ a $\Delta=G$. Stačí jediný pokles velikosti $G$ v kroku $h$. Volbou $h=G$ rostou obě veličiny současně. Buď jsou obě nulové, nebo jsou obě kladné. Volbou $h=1$ dostaneš i $C(n)-C(3n)=G-3$. Pro velké $G$ tedy může být sestavení trojnásobku výrazně levnější než sestavení původního čísla.

**Proč lze chtít i mnoho různých prvočinitelů?** Vezmi libovolnou nekonečnou aritmetickou posloupnost dost velkých exponentů, tedy $k', k'+q,k'+2q,\ldots$ s $q>0$. Kdyby všechny členy rodiny na těchto místech měly dohromady jen konečně mnoho prvočinitelů, vezmi pro každý z nich $p$ jeho exponent $e_p$ v prvním členu $n_{k'}$. Může být i nula. Protože $p\ne3$, mocniny trojky se modulo $p^{e_p+1}$ opakují a můžeme je krátit. Některá kladná mocnina tedy dává zbytek 1. Zvětši krok posloupnosti na společný násobek původního kroku a všech takových period. Čísla $n_k=a3^k+b$ pak mají pro každé $p$ stejný zbytek jako první člen modulo $p^{e_p+1}$. Tím je určen přesný exponent každého možného prvočinitele. Všechna čísla by byla stejná, ale rostou. Spor.

Na každé takové posloupnosti tedy můžeme vybrat dosud nepoužité prvočíslo dělící jeden člen. Dalším zúžením na aritmetickou posloupnost od tohoto členu zachováme dělitelnost vybraným prvočíslem. Opakuj tolikrát, kolik prvočinitelů požaduješ. Důsledek 8.1 dává „alespoň“, nikoli přesný počet.

**Co můžeš poctivě říct o původnosti.** Altmanova publikovaná otázka 2 z roku 2018 se mimo jiné ptá na neomezenost $K$ a $\Delta$. V preprintu má číslo 2.5. Odpověď na tuto část vyplývá už z jednoho poklesu. Rukopis navíc dává hrubé horní meze. Neřeší hustotu nestabilních čísel. Konkrétní cena $C(73\cdot3^k+79)=3k+19$ pro velká $k$ byla oznámena dříve. Rozsah společné práce Altmana a Ariase de Reyny o $q3^k+r$ se nepodařilo plně porovnat. Přesné prameny najdeš v [přehledu literatury](../PRIORITY.md). Samostatný důkaz ještě sám o sobě nezakládá historickou prioritu.

U jedné rodiny je do $X$ jen řádově nejvýše $\log X$ členů, protože $3^k$ roste exponenciálně. Z toho neodvodíš podíl všech nestabilních čísel do $X$. Otevřené pro tento rukopis zůstávají i prvočíselné realizace, malé příklady a ostrý růst největších dosažitelných hodnot obou veličin.

## 14. Slovníček při čtení anglického textu

| Zápis nebo termín | Význam |
|---|---|
| $\mathbb Z_{>0}$, $\ge$, $\le$, $\ne$ | Kladná celá čísla, větší nebo rovno, menší nebo rovno, nerovná se. |
| $\forall$, $\exists$, $\in$, $\cup$ | Pro každé, existuje, je prvkem, sjednocení množin. |
| $d\mid n$, $3\nmid n$, $n\bmod m$ | $d$ dělí $n$ beze zbytku, trojka nedělí $n$, nezáporný zbytek po dělení $m$. |
| $\min$, $\max$, $\sum$, $+\infty$ | Nejmenší, největší, součet, kladné nekonečno použité u prázdného minima. Prázdný součet je nula. |
| $\lfloor x\rfloor$, $\lceil x\rceil$, $\log_b x$ | Zaokrouhlení dolů a nahoru, exponent pro základ $b$. |
| *Eventually*, *finite support*, *tail* | Pro každou hodnotu indexu od určité meze, jen konečně mnoho nenulových míst, celý zbývající konec posloupnosti. |
| *Formula*, *leaf*, *root*, *tight*, *tie* | Výraz, jeho jednička, poslední operace, rozklad dosahující minima, shoda několika minim. |
| $n,N,n_k$, $a,b,k,k_0,j$ | Vstup, často $N=n_k=a3^k+b$. Koeficient, posun, volný exponent rodiny, jeho práh a počet dalších násobení. |
| $C,C_*,L_j,d_j,K,\Delta$ | Běžná a stabilní složitost, upravená cena, pokles, první dosažení minima, celková úspora. |
| $s,\nu_p,\delta,\delta_*,e$ | Trojkový ciferný součet, exponent prvočísla $p$, běžný a stabilní defekt, kladná mezera $\log_3(9/8)$. |
| $D,D_n,T(D),M(D),B(D),V(D)$ | Mez na defekt, mez odvozená ze vstupu, meze na menší sčítanec, váhu, délku doplňované části a index stabilizace. |
| $x,y,d,f,r,u,l,M'$ v oddílu 3 | Sčítance, činitelé, rozklad $d=3^r u$ s $3\nmid u$, nejvyšší pozice $b$ a mez na počet jednotek v součinu. |
| $F(a,b)$, *offset*, *path*, $\gamma(a)$ | Cena po odečtení $3k$ při velkém $k$, posun $b$, cesta rekurzí, nejmenší příplatek za vlastní rozklad. |
| $h,G,B_0,c,\ell$ v jednom poklesu | Čas a velikost poklesu, blok $G+1$ jedniček, nízká část koeficientu a exponent jeho vysoké jedničky. |
| $t,W,S,\beta$ v lemmatu 5.1 | Stabilní přídavek, mez na váhu $a$, přesná váha $b$ a zaokrouhlené $S/3$ nahoru. |
| $v,r,r_i,x_i,y,u,w,z$ v lemmatu 5.1 | Trojky v rozhodujícím násobiteli, celkem odstraněné trojky, jejich počet před odečtením $x_i$, odečítané číslo, podíl, $j-h-r$, zbytek a odchylka podílu od $3^u$. |
| $(q,f),R,i,\lambda,h_i,G_i,g_i,D_i$ | Čekání a úspora, počet poklesů, etapa, sčítací index, čekání v etapě, cílová velikost, vkládaná velikost a současná celková úspora. |
| $J_i,J,Q_i,U_q,m,P,W_i,S_i$ v oddílu 7 | Průběžný a celkový součet čekání, délka spodního bloku, blok jedniček, volná délka vysokého bloku, jeho počáteční pozice a váhy $a_i,b_i$. |
| $p_i,\varepsilon_i,\rho_i,z_i,t_i$ | Pozice opravy, volba ze tří zbytků, nízká část přídavku, pozice prostřední jedničky a celý stabilní přídavek. |
| $a_0,a_i,b_i,k_i$ | Počáteční stabilní číslo, výsledek etapy, posun dané etapy, její exponent. |
| $O(1)$, $O(\log X)$, *natural density* | Omezená odchylka, nejvýše konstantní násobek logaritmu pro velké $X$, limita podílu počtu vybraných čísel do $X$ a všech kladných celých čísel do $X$, pokud existuje. |

Písmena mají místní význam. Například $H$ je v oddílu 3 povolený příplatek a $J$ v oddílu 7 součet čekání. Proměnná $z$ v důkazu o podílu je nakonec nula. Pozice $z_i$ v konstrukci naopak musí být velké.

## 15. Chyby, které při vysvětlování mění matematické tvrzení

- „Číslo je po vynásobení levnější o $d_j$.“ Oprav na „ušetřím $d_j$ proti ceně předchozího čísla zvýšené o tři“.
- „Po několika nulách už se nic nestane.“ Uveď skutečný argument o prvním minimu nebo přesnou rovnici (16).
- „Stačí najít levný výraz.“ Ten dává horní mez. Dolní mez vyžaduje rozbor všech cest včetně alternativních rozkladů.
- „Prahy pro jednotlivá $j$ vezmu všechny najednou.“ Nejprve odvoď rovnost konstant pro $j>V$, potom vezmi konečné maximum.
- „Pracujeme s prvočísly.“ Používáme velký příplatek za rozdělení, který může mít i složené číslo.
- „Když je $a$ nestabilní, dosadím do vnitřního minima stabilní cenu.“ Tím by zmizely potřebné rekordy. Zkontroluj člen $3v$ v části 9.
- „Čekání je číslo kroku.“ Jen u prvního poklesu. Další čekání je rozdíl dvou sousedních časů.
- „Vyřešili jsme celou Altmanovu otázku a je to světové prvenství.“ Omez tvrzení na doložené části a přiznej otevřené srovnání literatury.
- „Projektové vedení je totéž co osobní autorství důkazu.“ Při představování popiš skutečné rozdělení práce podle [záznamu o využití AI](../AI-USE.md). Rukopis zatím nemá určeného autora ani uzavřenou lidskou oponenturu.
- „Lean dokázal každou větu v tomto PDF.“ Ukaž, co se skutečně kontrolovalo, a uveď aspoň jeden rozdíl mezi důkazy.

## 16. Jak si přečíst formální důkaz bez znalosti programování

Začni u [samostatného výroku F5](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/audit/F5Audit/Target.lean). V prvním čtení stačí porozumět definicím. Teprve pak má smysl studovat, jak se podařilo cíl dokázat.

### A. Kde ve zdrojovém textu najdeš matematický problém

| Zápis | Jak ho číst |
|---|---|
| `Nat`, `Int`, `Prop` | Nezáporná celá čísla, všechna celá čísla, matematické tvrzení. |
| `∀`, `∃`, `∧`, `¬`, `→` | Pro každé, existuje, a zároveň, neplatí, z předpokladu plyne závěr. Mezi typy značí šipka funkci. |
| `Fm`, `Fm.val`, `Fm.size` | Výraz ve tvaru stromu, jeho hodnota, počet listů. Pro součin se hodnoty násobí a počty listů sčítají. |
| `IsCx n c` | Existuje výraz o hodnotě $n$ s právě $c$ listy a každý výraz této hodnoty má nejméně $c$ listů. |

Zkus vypustit druhou polovinu poslední definice. Pro šestku můžeš sestavit součet šesti jedniček, i když minimum je pět. Takto oslabená definice by připustila obě ceny. Proto je potřeba zkontrolovat význam výroku dříve, než začneš hodnotit jeho důkaz.

### B. Přečti čtyři části `TargetE`

1. `TargetCx` říká, že každé kladné číslo má právě jednu minimální cenu a nula nemá žádnou. Může existovat více optimálních výrazů se stejnou cenou.
2. `TargetSuff` je konstrukční část. Nejdřív dostaneš předpis $d$, potom vybereš $a,b,k_0$ a až poté smí druhá strana zvolit libovolně veliké $k$ a $j$. Hodnota `d 0` se nepoužívá. Není to cena prvního čísla.
3. `TargetNec` ukazuje, že skutečné poklesy jsou nezáporné a jen konečně mnoho jich je kladných.
4. `TargetInf` dovoluje předem zadat jakoukoli mez $N$ a žádá realizaci $n>N$ nedělitelnou třemi. Kdyby realizací bylo konečně mnoho, zvolil bys $N$ rovné největší z nich.

F3 zapisuje například $16+3=18+1$ místo $16+3-18=1$. To je bezpečné, protože v typu `Nat` by záporný rozdíl skončil na nule. F5 odečítá v `Int`, kde jsou i záporná čísla. Obě definice výrazu a ceny propojuje důkaz. Audit sestavil cíl samostatně a k jeho důkazu používá F3. Nejde o dvě nezávislá vyřešení problému.

### C. Co bys měl umět vysvětlit recenzentovi

Lean 4.35.0 zde pracuje se základní knihovnou bez Mathlibu. V kontrolovaných důkazech se objevují tři standardní axiomy. `propext` umožňuje ztotožnit logicky ekvivalentní tvrzení. `Classical.choice` umožňuje vybrat prvek z neprázdného typu. `Quot.sound` říká, že ekvivalentní prvky mají v podílu stejný obraz. Samy o sobě neobsahují tvrzení o cenách čísel.

Například pro $3^k\le n$ a $C(n)\le3k+D$ s celým $D\ge0$ dokazuje Lean mez $K(n)\le(3^D)^{13}$. V části 4 jsme použili jinou mez $V(D)$ s jinými předpoklady. K přechodu na konečně mnoho kroků postačí obě, pokud je každá použita za svých předpokladů. Ověření cíle v Leanu tedy ještě nepotvrzuje každou konstantu na papíře.

Kontrolor zkoumá, zda dodaný důkaz odpovídá zadanému výroku. Záměrně zkus nahradit celou větu tvrzením „pravda“. To má snadný správný důkaz, ale nevypovídá nic o číslech. Proto audit porovnával i otisk definice cíle. Změnu proti uloženému cíli lze takto odhalit. Člověk musí zkontrolovat, jestli byl původně uložen správný cíl.

`leanchecker` používá jádro Leanu. Exportované důkazy dále četly dva jiné návrhy kontrolorů, `nanoda` a `con-leche`. `con-ron` sdílí návrh a pevná data s `con-leche`. Všechny pocházejí ze stejné distribuce. Detaily a příkazy jsou v [mapě formalizace](../FORMALIZATION.md). O tom, zda už někdo stejný výsledek odvodil dříve, tyto kontroly vůbec nerozhodují.

Při popisu projektu odliš vedení a zadávání směru od tvorby argumentů. V etapách A–E, při psaní F2, formalizaci F3 a integraci G byl využit ChatGPT s Astrou. Claude provedl matematickou oponenturu F1 a audit formalizace F5. O dodatečné oponentuře Gemini F4 a její revizi máme sdělení vedoucího projektu. Lidské posouzení matematického obsahu zůstává samostatným krokem.

Teď si zakryj průvodce a zkus [kontrolní otázky](QUESTIONS.md). Nejužitečnější zkouškou je odvodit vlastními slovy přechod od rovnice (18) k obyčejné ceně v (16).
