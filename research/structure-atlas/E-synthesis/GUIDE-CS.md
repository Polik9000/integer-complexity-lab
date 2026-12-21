# Co přesně jsme zjistili o násobení třemi

Představ si, že si napřed napíšeš seznam přání. Při prvním násobení třemi nechceš nic ušetřit. Při druhém chceš ušetřit jednu jedničku. Pak dvakrát nic. Při pátém čtyři. A potom už nikdy ani jedinou.

**Věta E říká, že takové číslo existuje.** Dokonce existuje nekonečně mnoho takových čísel nedělitelných třemi. Velikost ani rozestupy úspor nemají žádné další omezení, pokud jde o nezáporná celá čísla a seznam nenulových úspor je konečný.

Nejtěžší část spočívá ve slově „přesně“. Když najdu levný zápis, vím, kolik jedniček určitě stačí. Ještě musím vyloučit všechny levnější zápisy, včetně těch, které by se objevily třeba až po miliontém ztrojnásobení.

## 1. Co se počítá

Smíš používat jedničky, závorky, sčítání a násobení. Cena je počet napsaných jedniček. $C(n)$ je nejnižší možná cena zápisu čísla $n$. Tomu se říká *integer complexity* neboli celočíselná složitost.

Například

$$
6=(1+1)(1+1+1).
$$

Stačí pět jedniček. Se čtyřmi lze získat nejvýše čtyřku, takže $C(6)=5$. Stejně tak $C(3)=3$ a $C(9)=6$. Pokud tutéž část zápisu použiješ dvakrát, zaplatíš ji dvakrát. Číslice jako 6 ve zkráceném matematickém zápisu vždy zastupuje celý příslušný výraz.

Proč má smysl zkoumat právě trojku? Ze tří jedniček vyrobíš trojku. Přidáním dalších tří lze tedy hodnotu výrazu ztrojnásobit. Tak dostaneš

$$
C(3n)\le C(n)+3.
$$

Někdy ale pro $3n$ existuje úplně jiný, levnější zápis.

## 2. Co znamená pokles

U čísla 107 známe $C(107)=16$. Při prostém vynásobení trojkou by stačilo 19 jedniček. Přesná cena 321 je jen 18. Úspora činí jednu, přestože počet jedniček narostl ze 16 na 18. Proto sledujeme cenu po odečtení tří jedniček za každý krok.

$$
L_j(n)=C(3^j n)-3j,\qquad d_j=L_{j-1}(n)-L_j(n).
$$

První hodnotu $L_0=C(n)$ zapíšeme ještě před prvním krokem. Každé $d_j$ je nezáporné celé číslo.

| Vstup | Ceny při dalších ztrojnásobeních včetně začátku | Po odečtení $3j$ | Začátek posloupnosti úspor |
|---|---|---|---|
| 107 | 16, 18, 21 | 16, 15, 15 | 1, 0 |
| 3 641 | 26, 29, 31, 34 | 26, 26, 25, 25 | 0, 1, 0 |
| 683 | 22, 23, 26 | 22, 20, 20 | 2, 0 |
| 4 721 323 | 50, 49, 52 | 50, 46, 46 | 4, 0 |

U posledního příkladu se při násobení třemi zmenší i skutečná cena. Místo očekávaných 53 stačí 49. Tabulka sama o sobě vypovídá jen o uvedených krocích. U prvních tří řádků víme navíc díky Altmanově větě o nejmenším defektu nestabilního čísla většího než jedna, že už žádná další úspora nenastane. Přesné porovnání je v [rozboru priority](PRIORITY.md).

## 3. Proč každé číslo nakonec přestane šetřit

Vzorec s $v$ jedničkami má hodnotu nejvýše $3^{v/3}$. Intuitivně jsou trojky mimořádně výhodné činitele. Důkaz postupuje podle poslední operace. Při násobení se horní meze vynásobí. Při sčítání čísel alespoň 2 nepřevyšuje součet jejich součin. Přičtení jedničky a malé hodnoty se zkontrolují zvlášť.

Po zlogaritmování vyjde $C(x)\ge3\log_3 x$. Dosadíme $x=3^j n$ a odečteme $3j$. Pro každý krok dostáváme stejnou dolní mez

$$
L_j(n)\ge3\log_3 n.
$$

Posloupnost $L_j$ může zůstat stejná nebo klesnout o celé číslo. Pod tuto mez nemůže. Po konečně mnoha poklesech proto zůstane konstantní. Této konečné hodnotě říkáme **stabilní složitost** $C_*(n)$.

* $K(n)$ je číslo kroku, kdy se poprvé dostaneme na konečnou hodnotu. Pokud už na ní začínáme, je $K(n)=0$. Jinak jde o polohu poslední kladné úspory.
* $\Delta(n)=C(n)-C_*(n)$ je celková úspora. Dostaneš ji součtem všech $d_j$.
* Stabilní číslo má obě veličiny nulové. U čísla 1 je malá výjimka, na kterou je dobré myslet. Má cenu 1, ale $3^j$ stojí přesně $3j$ pro $j\ge1$. Proto $C_*(1)=0$, $K(1)=1$ a $\Delta(1)=1$.

U úvodního přání $(0,1,0,0,4,0,\ldots)$ tedy vyjde $K=5$ a $\Delta=5$. Stejnou dvojici by dalo i $(0,0,0,0,5,0,\ldots)$. Samotná dvojice neříká, co se stalo cestou.

### Proč nestačí dlouho sledovat nuly

Vezmi 38 249. Skutečné ceny začínají řadou $34,37,40,43,46,49,51$. Po odečtení příplatků dostaneš $34,34,34,34,34,34,33$. Prvních pět kroků by mohlo svádět k závěru, že číslo je stabilní. Šestý krok ho vyvrátí.

## 4. Na co se ptal Harry Altman

V disertaci z roku 2014 a později v [časopise Integers, otázka 2 na s. 10](https://math.colgate.edu/~integers/s45/s45.pdf#page=10) řeší tři související problémy. V [preprintu](https://arxiv.org/pdf/1606.03635#page=8) má otázka číslo 2.5.

| Problém | Co z naší práce plyne |
|---|---|
| Mohou být $K$ a $\Delta$ libovolně velké? | Ano. Dokonce současně na témže čísle. Libovolně velká úspora může nastat v jediném předem určeném kroku. |
| Lze je předem omezit podle velikosti vstupu? | Ano. Pro $\Delta$ stačí starší jednoduché odhady. Pro $K$ máme přímo napsaný, ale velmi vysoký odhad. Už starší věty dovolují vypočítat jinou mez pomocí konečného souboru polynomů. |
| Jaká část všech čísel je nestabilní, když hranici počítání posíláme do nekonečna? | Nevíme ani to, zda se tento podíl ustálí. |

První dvě odpovědi se nevylučují. Nemáme jednu konstantu platnou pro všechna čísla. Pro konkrétní vstup ale známe mez, která s jeho velikostí roste. Přirozená hustota je jiná otázka. Například mocnin trojky je nekonečně mnoho a přitom jejich podíl mezi čísly do $X$ míří k nule.

Altman už znal pojem posloupnosti poklesů i postup, jak konkrétní vstup vyšetřit. Zde otáčíme zadání. Zadané jsou poklesy a hledáme vstup, který je bude mít.

## 5. Jak se dá vyřadit nekonečně mnoho jiných zápisů

Hlavní trik je vybrat číslo zvláštního tvaru

$$
N=a3^k+b.
$$

Nejdřív určíme $a,b$. Teprve pak zvětšujeme $k$. V trojkové soustavě tím oddalujeme číslice čísla $a$ od číslic čísla $b$. Například pro $a=5=(12)_3$, $b=4=(11)_3$ a $k=5$ dostaneme $(1200011)_3$. Příklad ukazuje rozložení číslic. Potřebná velikost $k$ se určuje zvlášť.

### Defekt a součet číslic

Rozdíl $\delta(n)=C(n)-3\log_3 n$ měří vzdálenost od teoretické dolní meze. Defekt může být neceločíselný. Úspora $\Delta$ je celočíselná. Jejich rozdíl je $C_*(n)-3\log_3 n$, který nemusí být nulový.

Označme $s(x)$ součet číslic v trojkové soustavě. Například $8=(22)_3$ má váhu 4. Při přenosu z jednoho místa na vyšší nahradíme tři jednotky jedinou. Váha tím klesne o dvě. Z toho vychází jednoduchý vztah mezi váhou součtu, součinu a vahami vstupů.

V důkazu odvodíme, že omezený defekt vynucuje omezený součet číslic. Defekt celé rodiny $a3^k+b$ je při pevných $a,b$ omezený. Zápis pomocí $a$, triviálního násobení a přičtení $b$ totiž stojí nejvýše $C(a)+3k+C(b)$, zatímco dolní mez roste také o $3k$.

### Pomocná věta A

Každý zápis většího čísla končí součtem nebo součinem. Pro dost velké $k$ platí o každém optimálním zápisu dvě omezení.

1. Při součtu nemůže být menší sčítanec větší než $b$. Jinak bychom si při odečítání museli vypůjčit přes dlouhou řadu nul. Vzniklo by příliš mnoho trojkových dvojek.
2. Při součinu musí menší činitel dělit jak $b$, tak $a3^k$. Rozepiš oba činitele na jednotkové mocniny trojky a roznásob je. Omezený počet jednotek dovolí jen omezený počet přenosů. Každá posunutá kopie menšího činitele je navíc příliš krátká, aby zasáhla dolní i horní skupinu číslic. Celá dolní část $b$ se proto složí z jeho násobků.

Zbývá konečně mnoho možností. Každá vede k úloze s menším zbytkem. Když zbytek zmizí, cena $a3^k$ je pro velká $k$ přesně $3k+C_*(a)$. Tím získáme rekurenci pro přesnou cenu včetně všech shodně dobrých posledních operací.

Proč to pomůže i za libovolně mnoha dalšími kroky? Zvláštní lemma dává pro čísla s omezeným defektem jednu společnou horní mez $V$ pro $K$. Stačí tedy společně vyřešit konečně mnoho kroků od 0 do $V$. Větší indexy už mají stejnou normalizovanou cenu. Bez tohoto lemmatu by věta o každém pevně zvoleném kroku zvlášť nechala otevřenou možnost pozdějšího poklesu.

## 6. Jak vynutit jediný pokles

Začněme skutečným malým příkladem. Zvolíme $a=71$, $b=8$ a čekání $h=2$. Důvodem je jednoduchá rovnost $9\cdot8=71+1$. Číslo 71 je stabilní prvočíslo s cenou 14.

| Krok | Dolní část čísla po ztrojnásobeních | Co je možné |
|---|---|---|
| 0 | 8 | Je menší než 71. |
| 1 | 24 | Pořád je menší než 71. |
| 2 | 72 | Stačí odečíst 1 a můžeme vytknout 71. |

Před druhým krokem stojí práce s dolní částí přesně $s(8)=4$ jedničky nad cenu horního koeficientu a mocniny trojky, jakmile je $k$ dostatečně velké. Ve druhém kroku máme

$$
9(71\cdot3^k+8)=71(3^{k+2}+1)+1.
$$

Teď stačí dvě jedničky navíc. Jedna je uvnitř závorky a druhá vně. Proč nestačí jen jedna? Před vytknutím 71 se musí něco odečíst, protože 71 nedělí $8\cdot3^j$. A po vytknutí zbývá kladný zbytek, za který je třeba zaplatit alespoň jednu jedničku. Když 71 vůbec nevytkneme, zůstává dražší cena čtyři. Jiný vlastní netriviální dělitel prvočísla 71 neexistuje.

Pro všechna dost velká $k$ je tedy jedinou úsporou dvojka ve druhém kroku. Pro ilustraci u $k=10$ dává databáze pro $n=4\,192\,487$ normalizované ceny $48,48,46,46,46$. Výpočet potvrzuje tento úsek. Nemáme zde důkaz, že konkrétně desítka už překročila obecný práh.

### Co když chci úsporu milion v přesně tisícím kroku?

Nebylo by rozumné předpokládat, že vždy najdeme vhodné stabilní prvočíslo. Místo toho vyrobíme koeficient $a$, u něhož je každý rozklad na dva vlastní činitele příliš drahý. Pro jistotu porovnáváme stabilní ceny obou činitelů. Nejmenší přirážku ze všech takových rozkladů měří číslo $\gamma(a)$. U prvočísla bereme $+\infty$.

Pro požadovanou velikost $G$ a polohu $h$ vybereme

$$
B=1+3+\cdots+3^G,\qquad
a=3^\ell+3^h B-1,\qquad b=3^{\ell-h}+B.
$$

Když je $\ell$ dostatečně velké, věta A a důkaz oddělení činitelů zaručí stabilitu $a$ i přirážku větší než $G+2$. Platí $3^h b=a+1$ a $s(b)=G+2$. Před krokem $h$ zaplatíme za dolní část $G+2$, od kroku $h$ přesně dvě. Rozdíl je $G$. Nakonec zvětšujeme $k$ v čísle $a3^k+b$. Máme nekonečně mnoho možností. Výsledek dokazuje existenci i pro obrovské požadavky. Nejmenší takové číslo neznáme.

## 7. Jak přidat událost před již hotový seznam

Pro více událostí se mění dvě věci. Koeficient $a$ už sám může obsahovat dříve sestavený vzor. A místo $3^h b=a+1$ použijeme $3^h b=a+t$ s pomocným **stabilním** číslem $t$.

Při dodržení podmínek velikosti a drahých vlastních rozkladů dokazuje [vzorec (4)](PROOF.md) následující pravidlo. Odečteme ještě společnou cenu $3k$. Dostaneme menší ze dvou hodnot.

| Možnost | Cena po odečtení $3(k+j)$ |
|---|---|
| Dosavadní způsob bez vytknutí celého koeficientu | $C_*(a)+s(b)$ |
| Od kroku $h$ je k dispozici i nový způsob | $1+C(t)+\min_{0\le v\le j-h}C(3^v a)$ |

Druhá možnost vzniká z identity

$$
3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t .
$$

Jakmile ji jednou umíme, můžeme ji v dalších krocích vždy ztrojnásobit. Proto si pamatujeme nejlepší dosavadní cenu. Důležité je, že uvnitř minima je **běžná** cena $C(3^v a)$. Kdybychom ještě jednou odečetli $3v$, přiznali bychom sobě samým neoprávněnou slevu.

### Proč tyto dvě možnosti stačí

Pomocná věta A umožní sledovat všechny možné posloupnosti posledních operací. Před prvním vytknutím celého koeficientu může zápis střídat odečty a dělení mocninami tří. Vlastní netriviální část koeficientu už předem vyloučila velká přirážka $\gamma(a)$.

Po přepočtení všech odečtů na stejnou úroveň dostaneme rovnici $(a+t)3^u=ay+w$. Zde $y$ je zbytek, který ještě budeme muset vytvořit, a $w$ je souhrn předchozích odečtů přepočtený po dělení. Tři kontroly jsou podstatné.

1. $w$ je celé díky levé straně a členu $ay$. Je kladné, protože $3\nmid a$ a $0<t<a$. Kdyby bylo nulové, muselo by $a$ dělit $t$.
2. Pokud údajně levný zápis vede na $y=3^u+z$ s $z>0$, musí platit $az=t3^u-w$. Zprava by vznikla dlouhá řada dvojek. Zleva mají oba činitelé omezený součet číslic. Při správné volbě velikosti $a$ se tyto dvě podmínky vylučují. Proto $z=0$.
3. Všechny odečty lze složit zpátky do zápisu násobku $t$. Protože $t$ je stabilní, víme, kolik takový zápis minimálně stojí. Tím se započítá i cena trojek, které jsou součástí vytýkaného činitele. Důsledkem je právě běžná cena uvnitř minima.

Tato část je nejcitlivějším místem matematické recenze. V úplném důkazu je rozepsané i to, proč potřebná velikost koeficientu nezávisí na tom, jak daleko do budoucnosti se díváme.

## 8. Proč plánujeme odzadu

Mezi dvěma poklesy běžná cena roste o tři za krok. Po čekání $q$ a úspoře $f$ se tak proti předchozímu bodu změní o $3q-f$. Nové průběžné minimum vznikne pouze při $f>3q$. V další úrovni konstrukce pak uvidíme pokles $f-3q$.

Vraťme se k přání $(0,1,0,0,4,0,\ldots)$. První událost má čekání dva a velikost jedna. Druhá má čekání tři a velikost čtyři.

1. Nejdřív si připravíme poslední událost. Protože před ni budeme jednou vkládat další, potřebujeme při čekání tři velikost $4+3\cdot3=13$.
2. U takového koeficientu se běžná cena vzhledem ke startu vyvíjí jako $0,3,6,-4,-1,2,\ldots$. Záporné číslo je rozdíl proti začátku. Průběžné minimum se změní až po třech krocích, a to o čtyři.
3. Před tento průběh vložíme první pokles o jednu po dvou krocích. Nová nejnižší cena se pak po dalších třech krocích zlepší o čtyři. Přesně tím vzniknou i obě požadované vnitřní nuly.

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 a dále |
|---|---:|---:|---:|---:|---:|---:|---:|
| $L_j-L_0$ výsledného čísla | 0 | 0 | −1 | −1 | −1 | −5 | −5 |
| $d_j$ | — | 0 | 1 | 0 | 0 | 4 | 0 |

Obecně každé pozdější vložení odebere události $3q$. Stačí jí předem přidat $3q$ tolikrát, kolik vložení ji ještě čeká. Díky tomu je před každým přenesením dost velká a v posledním seznamu má přesně požadovanou hodnotu. Pokud bychom ji nechali přesně na hranici $3q$, úplně by zmizela.

## 9. Jak víme, že všechny parametry lze opravdu nastavit

Velikost nového prvního poklesu musí být

$$
g=s(b)-1-C(t)-\Delta(a).
$$

Je tedy nutné současně trefit správný zbytek při dělení $3^h$, správnou cenu $t$ i správný součet číslic $b$. Právě zde pomáhá trojkový zápis.

* **Nejnižší číslice** mají jednotkovou číslici 2 a nad ní jedničky. Pro čekání $h$ přičteme dole $h$ jedniček. Například při $h=3$ se $(112)_3+(111)_3$ rovná $(1000)_3$. Nastanou tři přenosy a tři spodní nuly dovolí vydělit číslo 27.
* **Malá úprava výš** přičte k trojkovým jedničkám jednu z hodnot $0,2,8$. Poslední možnost má zápis $(22)_3$. Vznikne nula, jeden nebo dva přenosy. Tři možnosti dovolují vybrat správný zbytek modulo tři, aniž bychom změnili cílovou váhu $b$.
* **Jedna vzdálená jednička** v poloze $z$ přidá k ceně pomocného čísla přesně $3z$ nad cenu danou spodními číslicemi, jakmile je $z$ dost velké. To zaručí případ věty A s koeficientem 1. Tak nastavíme zbytek požadované úspory.
* **Horní skupina jedniček** poskytne dostatečnou váhu pro všechny etapy. Mezi skupinami zůstávají volná místa. Přesné nerovnosti v §8 důkazu zaručí, že do další volné pozice nedorazí stará číslice.

Nejdřív spočítáme plán všech událostí a potřebných vah. Potom najednou zvolíme dostatečně velkou délku horní skupiny a tím všechna pomocná $t_i$. Až pak vytvoříme první koeficient. Při každém dalším vložení známe použitý koeficient dřív, než zvolíme nový exponent. Přirážku proti vlastním činitelům si na začátku zajistíme větší než součet všech budoucích potřebných vah. Po jednom kroku se může zmenšit nejvýše o právě použitou váhu.

Po vydělení má dolní část opět jednotkovou číslici 2. Výsledek tedy není dělitelný třemi. V posledním kroku smíme vzít libovolně velký exponent nad jedním prahem, což dává nekonečně mnoho různých čísel. Pro prázdný vzor žádné vkládání nepotřebujeme. U $3^k+1$ pro $k\ge1$ už zaokrouhlení dolní meze vynutí přesnou cenu v každém kroku.

## 10. Co bylo potřeba spočítat a co je dokázáno obecně

Věta E nepotřebuje žádnou konkrétní hodnotu z databáze. Její důkaz používá nerovnosti, celočíselnost, vlastnosti číslic a indukci. U příkladů jako 107 se naproti tomu opíráme o přesné malé ceny a o publikovanou matematickou větu s výpočetními vstupy. A výrok o počtu výjimek do milionu vznikl úplným průchodem konečného rozsahu.

Proč takové rozlišování pomáhá, ukazuje chyba z oponentury D1. Číslo 3 772 má jediný optimální součin $46\cdot82$ o ceně 25. Jeho optimální dělitelé po přidání krajních hodnot jsou $1,46,82,3772$. Největší společný dělitel 46 a 82 je 2, který v seznamu chybí. Ani odpovídající nejmenší společný násobek 1 886 tam není.

Původní postup tuto možnost u jediného součinu přeskočil. Pro jediný součin $xy$ s $x\le y$ je správné pravidlo jednoduché. Buď jsou činitelé nesoudělní, nebo $x$ dělí $y$. Právě tehdy je množina uzavřená. Po opravě přibylo do milionu 1 113 selhání. Důkaz poklesů žádné takové pravidlo nepoužívá. Prochází všechny přípustné činitele a pro každý dokládá jeho cenu.

## 11. Co je pravděpodobným přínosem a co ještě chybí

Za nejzajímavější výsledek považuji možnost předepsat předem **celý průběh**. Už před tímto výzkumem byly známé stabilizace, některé konkrétní vzory i důležité rodiny čísel tvaru $a3^k+b$. U ceny $C(73\cdot3^k+79)=3k+19$ pro velká $k$ máme dokonce výslovný starší odkaz na připravovanou práci Altmana a Ariase de Reyny. Tuto rovnost nelze vydávat za vlastní objev.

Plný text avizované práce se nepodařilo získat. Zůstává tedy možnost, že pokrývá část metody nebo i více. Matematická správnost a vědecká původnost jsou dvě odlišné věci. První se ověřuje kontrolou důkazu, druhá srovnáním se staršími výsledky. Ani několik souhlasných odpovědí AI nenahrazuje nezávislou lidskou recenzi.

Zůstává otevřeno, zda každý vzor nastává nekonečně často i na prvočíslech. Umíme naopak zajistit libovolně mnoho různých prvočíselných dělitelů. Také neznáme hustotu nestabilních čísel, nejlepší možný růst $K$ a $\Delta$ ani rozumnou velikost nejmenšího svědka libovolného vzoru.

## 12. Otázky, které může položit matematik

**Jak bys jednou větou popsal výsledek?**

Po odečtení ceny tří jedniček za každé ztrojnásobení vznikne klesající nebo konstantní celočíselná posloupnost a libovolný konečný předpis jejích poklesů se realizuje včetně všech následných nul.

**Zaručujete pro každý krok jiné číslo, nebo jedno číslo pro všechny kroky?**

Jedna pevná dvojice $a,b$ funguje pro celý vzor. Každé dost velké $k$ určí jedno číslo $a3^k+b$, které splní současně všechny kroky.

**Proč nelze z několika nul vyvodit stabilitu?**

U 38 249 se první úspora objeví až v šestém kroku. K prokázání celého konce potřebujeme buď dostatečnou obecnou mez, nebo jiný důkaz, který všechny pozdější úspory vyloučí.

**Stačí znát jednu optimální faktorizaci?**

Při vytváření horní meze stačí jediný zápis. Pro dolní mez je třeba pokrýt všechny potenciálně levnější zápisy. Při dalším vkládání kontrolujeme dokonce i ty rozklady, které jsou jen o trochu dražší ve stabilních cenách.

**Proč nová událost zmenší starší pokles o $3q$?**

Nová posloupnost sleduje dosud nejnižší běžnou cenu koeficientu. Před další událostí přibyla cena $3q$ za $q$ ztrojnásobení. Z úspory $f$ tak nový rekord využije jen přebytek nad $3q$.

**Kde se může důkaz pokazit při zjednodušování?**

Například pokud dovolíme, aby koeficient rostl zároveň s posledním exponentem, mohou se objevit levnější faktorizace. Pokud zanedbáme velikost koeficientu vůči $t$, příklad $a=79,t=53,h=1$ dává ve druhém kroku cenu o dvě nižší, než by tvrdila nesprávná verze pravidla. [Přehled protipříkladů](BOUNDARIES.md) ukazuje přesné výpočty.

**Je Altmanova otázka vyřešená celá?**

Ne. Neomezenost je podle důkazu vyřešena i současně a jsou k dispozici výslovné horní odhady. Hustota zůstává otevřená. [Podrobný rozbor](ALTMAN-QUESTION.md) odděluje doslovnou odpověď od možného nového přínosu.

**Má už výsledek lidské potvrzení?**

Tato syntéza ho nedokládá. Smyslem současného balíčku je umožnit matematikovi projít samostatně [úplný důkaz](PROOF.md), zejména jeho části 3, 6 a 8, a přesně ukázat případnou mezeru.
