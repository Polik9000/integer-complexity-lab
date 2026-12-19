# Dva testy starších konstrukcí

[Posudek](REPORT.md) · [Prameny a odvození](SOURCES.md) · [Výpočet](check_priority.py) · [Výstup](replay.txt) · [Testy](../../../tests/test_sparse_priority.py)

**Rozsah.** Prověřuji, zda by stačilo vzít už popsanou volbu dělitelů a přepočítat cenu podle [§1 a §3 důkazu E](../E-synthesis/PROOF.md). Dva níže odvozené testy G nejsou tvrzeními citovaných autorů. Matematické implikace v tomto souboru mají status `PROVEN`, konečné nerovnosti a počty `COMPUTATIONALLY VERIFIED`. Nikde se nedokazuje dolní mez na skutečnou celočíselnou složitost.

## 1. Kterou cenu lze přenést

Označme $A(k)=C(2^k-1)-2k$. Pro prvočísla $p=2,3,5,7,11$ použijme po řadě $a_p=1,2,3,4,5$. Poslední hodnotu přidávám kvůli modulům Bevanova a Amanova pravidla. Pro $R_m(X)=1+X+\dots+X^{m-1}$ máme

$$
R_{2u}=R_u(1+X^u),\qquad R_{2u+1}=1+XR_{2u}.
$$

Začneme přímo stromem $R_2=1+X$ a vynecháme tak násobení jedničkou. Dostaneme například $R_{11}=1+XR_5(1+X^5)$ s deseti kopiemi $X$ a pěti dalšími jedničkami. Do stromu vložíme každé $X=2^q$ samostatně za $2q$ listů. Vynásobíme $2^q-1$ výrazem $R_p(2^q)$ a $d$-krát použijeme $Y\mapsto2Y+1$. Pro $q\ge1$ a $0\le d<p$ tedy

$$
 A(pq+d)\le A(q)+a_p+d.
$$

Testuji právě tento účet. Je realizovatelný, i když některé jiné stromy mohou být levnější. Zejména výrok „cena je příliš vysoká“ níže znamená neúspěch konkrétního postačujícího kritéria z [ARTICLE.md](../E-synthesis/ARTICLE.md).

## 2. Všechna rozhodnutí podle zbytku na třech modulech

**Výsledek G1.** Nechť $M\in\{6,2310,27720\}$. V každém stavu $0\le x<M$ můžeme zvolit libovolné prvočíslo $p\mid M$. Cena je $a_p+(x\bmod p)$ a následníkem je

$$
 y_j(x,p)=\left\lfloor\frac{x+Mj}{p}\right\rfloor,\qquad
 j\ \text{rovnoměrné na }\{0,\ldots,p-1\}.
$$

Ve stacionárním režimu je poměr očekávané ceny k očekávanému $\log_2p$ **ostře nad $4/3$ pro každou takovou volbu**. Rozhodnutí lze randomizovat. Postačí, aby $j$ bylo podmíněně rovnoměrné až po volbě $p$. Nepředpokládáme jednoznačnost stacionárního rozdělení.

### Konečný svědek

Položme $S=10000$ a

$$
 L_p=1+\left\lfloor\frac{\lfloor\log_2(p^{4S})\rfloor}{3}\right\rfloor
 > \frac43 S\log_2p.
$$

Hodnoty jsou $13334,21133,30960,37432,46126$. Stačí bitová délka celého čísla. Z $h_0=0$ opakujeme 32krát

$$
 h_{i+1}(x)=\min_{p\mid M,\ p\ {\rm prvočíslo}}
 \left(S(a_p+(x\bmod p))-L_p+
 \left\lfloor p^{-1}\sum_{j=0}^{p-1}h_i(y_j(x,p))\right\rfloor\right).
$$

Výběr $h=h_{32}$ pouze navrhuje svědka. Ověřujeme pro **všechna** $x,p$ minimum čísla

$$
 S(a_p+(x\bmod p))-L_p-h(x)
 +\left\lfloor p^{-1}\sum_{j=0}^{p-1} h(y_j(x,p))\right\rfloor.
$$

| $M$ | Počet dvojic | Rozpětí $h$ | Minimum $m_M$ | Jedna dvojice $(x,p)$ |
|---:|---:|---:|---:|---:|
| 6 | 12 | 13 876 | 1 020 | $(0,2)$ |
| 2 310 | 11 550 | 16 192 | 731 | $(0,2)$ |
| 27 720 | 138 600 | 42 174 | 94 | $(15632,2)$ |

Při návrhu se průměruje po indexech $\lfloor x/p\rfloor+jM/p$. Kontrola vychází přímo z dividend $x+Mj$. Není potřebné tvrzení o konvergenci iterací. Znaménko i kvantifikátor se liší od svědka v E, kde se hledá jedna úspěšná volba v každém stavu.

### Důkaz důsledku

Odstranění podlahy může levou stranu jen zvětšit. Pro $V=h/S$ tedy v každém kroku podmíněně na dosavadní historii a volbě $p$ platí

$$
 a_p+(x\bmod p)-\tfrac43\log_2p+
 \mathbb E[V(X_{i+1})\mid\text{historie},p]-V(x)
 \ge m_M/S>0.
$$

Po $t$ krocích je očekávaná cena minus $\frac43$-násobek očekávaného součtu logaritmů alespoň $tm_M/S-\mathrm{osc}(V)$. Ve stacionárním režimu se potenciál vyruší už při jednom kroku a jmenovatel je kladný. Tím je G1 dokázán z tabulky.

**Složení dělitelé.** Lze zvolit i $b>1$ dělící $M$ a účtovat nejlevnější pořadí jeho prvočinitelů za uvedené ceny. Protože $b\mid M$, známe $x\bmod b$ při volbě a můžeme určit celé pořadí předem. Každý další zbytek je už určen dělením $x\bmod b$. Složení přechodů má zákon $y_j(x,b)$ pro rovnoměrné $j<b$. Pro dva činitele $u,v$ totiž

$$
 \left\lfloor\frac{\lfloor(x+Mi)/u\rfloor+Mj}{v}\right\rfloor
 =\left\lfloor\frac{x+M(i+uj)}{uv}\right\rfloor,
$$

kde $0\le i<u$, $0\le j<v$ a $i+uj$ je rovnoměrné modulo $uv$. Výsledek plyne indukcí a součtem nerovností pro vnitřní kroky. Přímé dělení s cenou $\sum_{p\mid b}^{*}a_p+(x\bmod b)$ je alespoň tak drahé, protože nevážený součet smíšených cifer nepřesáhne hodnotu zbytku. Hvězdička počítá násobnosti.

**Důsledek pro prioritu.** G1 zahrnuje volby dělitelů z [§5 Amanovy práce](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29) a [Shriverova dodatku D](https://arxiv.org/pdf/1511.07842#page=17) při tomto přecenění. Nedostupnost souboru s 27 720 volbami tedy pro tuto otázku nevadí. Nekontroluji původní numerický výsledek pro $C(n)$. Z G1 neplyne překážka pro větší paměť, výhodnější identitu, jiný přechod ani rozhodování podle celé cifry $d<D$ s $D$ mimo modul. Ani počet stavů sám nerozhoduje. Například $20160$ z E má vyšší mocninu dvojky než $27720$ a nedělí ho.

## 3. Pevné základy s libovolným pořadím faktorů

**Výsledek G2.** Pro $D>1$ složené z $2,3,5,7$ nechť $s_D(d)$ je nejmenší součet smíšených cifer $d$ přes všechna pořadí prvočinitelů $D$, počítáno od nejnižší pozice. Pišme $F_D=\sum_{p\mid D}^{*}a_p$. Blok tohoto typu lze jako v E účtovat cenou $w_D(d)=F_D+s_D(d)$. Následující test dokládá

$$
 \frac{D F_D+\sum_{d=0}^{D-1}s_D(d)}{D\log_2D}>\frac43
$$

pro všechny níže uvedené vyloučené základy. Volba pořadí zde může využít celou cifru. Proto jde o samostatný test.

| Testovaná rodina | Celkem | Vyloučeno | Test nerozhodl |
|---|---:|---:|---:|
| $2^a3^b$, $1\le a+b\le31$ podle Amana, s. 29:8 | 527 | 527 | 0 |
| $2^a3^b\le 2^{40}$, bez 1 | 537 | 537 | 0 |
| $2^a3^b5^c7^e\le 2^{26}$, bez 1 | 3 173 | 3 173 | 0 |
| $2^a3^b5^c7^e\le 2^{40}$, bez 1 | 14 854 | 14 532 | 322 |

Exponenty jsou nezáporná celá čísla. Řádky se překrývají, nelze je sčítat. Hranice $2^{40}$ zahrnuje obě Amanovy zvlášť uvedené velké báze. Řádek s $2^{26}$ je dodatečné shrnutí dosahu testu, první nerozhodnutý základ je $70\,778\,880$. Čisté mocniny dvou počítáme do mřížky, přestože na ně nelze použít přenos E. Seznam všech 322 hodnot obsahuje [výpis](replay.txt). Pro žádnou z nich tento test nedokládá cenu pod prahem.

### Jak získat dolní odhad bez enumerace bilionu cifer

Pro danou cifru vezměme mezi nejlevnějšími pořadími lexikograficky nejmenší posloupnost prvočísel. Její zápis jako slovo dvojic $(p_i,d_i)$ je jednoznačný, protože pro dané pořadí jsou cifry určeny dělením. Každý souvislý úsek je stejným způsobem optimální pro vlastní součin a vlastní hodnotu. Pokud by šel zlepšit, výměna za jiný úsek téhož součinu a hodnoty by zachovala celý zbytek i všechny vnější pozice. Klesla by cena nebo by se při stejné ceně zlepšilo lexikografické pořadí.

Proto stačí **nutná** podmínka. Počítáme všechna slova se součinem $D$, v nichž jsou takto optimální všechny úseky délky nejvýše $L$. Při přidání nové nejvyšší cifry stačí posledních $L-1$ starších dvojic. Pro kontrolu každého nového koncového úseku spočteme jeho hodnotu $r$ Hornerovým pravidlem zprava a součin $m$. Porovnáváme jeho součet a první prvočíslo s lexikografickým minimem

$$
 T(m,r)=\min_{p\mid m,\ p\ {\rm prvočíslo}}
 (r\bmod p+T_1(m/p,\lfloor r/p\rfloor),p),
 \qquad T(1,0)=(0,0).
$$

Zde $T_1$ označuje první složku. Kontrolou všech kratších konců je dáno i řešení dalších shod. Počty sčítáme podle součinu, uchované přípony a součtu cifer, od prázdného slova. Vynecháme součty $\ge15$, které již nemohou klesnout.

Je-li $N_i$ počet takto dovolených slov součtu $i$, každé $d$ se $s_D(d)=i$ dodává jedno z nich. Rozdílná $d$ nemají totéž slovo. Více započítaných slov na jedno $d$ pouze oslabuje odhad. Sečtením velikostí hladin proto

$$
 \sum_{d<D}s_D(d)\ \ge\
 B_D:=\sum_{j=0}^{14}\max\left(0,D-\sum_{i=0}^j N_i\right).
$$

Vyloučení přijímáme jen při $S(DF_D+B_D)>D\sum_{p\mid D}^{*} L_p$. To je bezpečné podle horního zaokrouhlení v §2. Pro všechna $D$ začínáme $L=2$, pro nerozhodnutá pokračujeme $L=4$ a pro zbývající čistě dvojkovo-trojkové případy používáme ještě $L=5$. Jde o výpočetně omezené síto. Chybějící důkaz pro další $D$ nelze nahradit extrapolací.

| Konstrukce | $D$ | $F_D$ | $B_D$ už pro $L=2$ | Dolní odhad ceny na bit, zaokrouhlený dolů |
|---|---:|---:|---:|---:|
| Základ 24 | 24 | 5 | 43 | 1,481 |
| Arias de Reyna a van de Lune | 3 359 232 | 25 | 18 926 764 | 1,413 |
| Cordwell a kol. | 40 310 784 | 29 | 259 401 102 | 1,402 |
| Amano, věta 3 | 626 913 312 768 | 45 | 5 789 233 014 905 | 1,383 |
| Amano, věta 4 | 783 641 640 960 | 46 | 6 620 311 080 676 | 1,378 |

Hlavní výhoda je nezávislost na dvou obřích součtech z Amana. Tabulka se týká přeceněného minima přes pořadí prvočinitelů. Neprokazuje, že původní $D(b,r)$ z literatury pro obecná čísla je přesně rovno určitému rekurzivně získanému odhadu.

## 4. Reprodukční protokol

Kód a výpis v revizi [78c815b](https://github.com/Polik9000/integer-complexity-lab/commit/78c815b97f70e72823db30c90d4932b8fbe8f8c1) nad [62d59f0](https://github.com/Polik9000/integer-complexity-lab/commit/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604). V kořeni repozitáře spusťte

```bash
G=research/sparse-exponents/G-priority-review
python3 -I "$G/check_priority.py"
python3 -m pytest -q tests/test_sparse_priority.py
python3 -I research/sparse-exponents/E-synthesis/verify.py
python3 -m pytest -q
```

Linux x86-64, Intel Xeon Platinum 8370C, viditelná RAM přibližně 9,7 GiB, CPython 3.12.16, pytest 9.2.0. Samotné G používá standardní knihovnu. Zaznamenaný běh 21,908 s CPU a 85 684 KiB maximálního RSS. Čas a paměť na posledním řádku se mohou lišit. SHA-256 souboru `check_priority.py` je `969578fe25684684badb2d7754022db3520e68a4f289336ce5a953885127b75b`. Dva průchody se shodly v číselných závěrech.

Osm testů zahrnuje porovnání s přímým výčtem všech pořadí a všech cifer pro dané základy do 216, kontrolu volby při shodě cen, krácení součtů, nezávislou podobu přechodu, kontrolu logaritmů a poškození potenciálu. Celá sada prošla s 254 testy, s jedním upozorněním na zastaralé rozhraní v externím modulu anyio. Lokálně byly z revize přes GitHub načteny soubory testů a jejich závislosti a porovnány identifikátory Git blobů. V E ověřovač vrátil 20 160 stavů, rozpětí 74 655, přímou rezervu 178 a shodný otisk `e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa`. Přepočet E obsahuje také porovnání 882 a 883 z převzaté hmotnosti B. V G se negeneruje tato hmotnost ani žádné přesné minimum Mersennova čísla.
