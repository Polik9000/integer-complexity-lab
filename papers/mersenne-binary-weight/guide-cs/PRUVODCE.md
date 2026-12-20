# Průvodce důkazem: Mersennova čísla s exponenty předepsané binární váhy

Tento text je pro tebe, Tobiáši. Cílem je, abys každému kroku důkazu rozuměl natolik, že ho
dokážeš vysvětlit matematikovi **vlastními slovy** a odpovědět na doplňující otázky. Rukopis
([main.tex](../manuscript/main.tex), [PDF](../manuscript/main.pdf)) je anglicky a stručný. Tady je
totéž pomaleji, s příklady a s cvičeními, která si můžeš sám přepočítat.
Verze: revize 3 rukopisu (20. 12. 2026).

> **Proč na tom záleží.** Matematici chtějí mluvit s člověkem, který výsledku rozumí. Než článek
> komukoli pošleš, měl bys umět bez papíru říct: co věta tvrdí, pro které vrstvy platí, proč je
> zajímavá, které tři kroky ji dokazují a kde je počítačový výpočet. Na konci je seznam otázek,
> na které si zkus odpovědět nahlas.

Stav: důkaz kontrolovaly jen AI (fáze D2, E, F v ChatGPT, rukopis H v Claude Code a interní
oponentura v ChatGPT). Cestu přes cykly v §5 přímo auditovala jen fáze F. **Žádný člověk-matematik
ho zatím nezkontroloval.** Originalita je `UNVERIFIED`.

---

## 0. Mapa v jedné větě

Ukážeme, že na vrstvách s $\tfrac{41}{125}\le h/n\le1-\eta$ (exponenty $k$ délky $n$ s $h$
jedničkami) existuje u skoro všech $k$ zápis čísla $2^k-1$ **levnější**, než zaručuje známá
(Balodisova) mez; rovnost v této mezi je tam tedy exponenciálně vzácná. Z důkazu plyne i lineární
úspora: mimo výjimky je rozdíl meze a skutečného přebytku větší než $(c-\tau)n-(2D+4)$, kde
$c-\tau=10^{-6}$, takže pro dost velká $n$ aspoň $n/(2\cdot10^6)$. (Na hranici $h/n=41/125$ dává
samotná formulace věty jen ostré zlepšení; lineární úspora je z této silnější meze.) Na řidších
vrstvách ($h/n<41/125$) věta o rovnosti nic neříká. Uděláme to tak, že

1. najdeme **lepší pravidlo**, jak číst exponent $k$ (dělit ho 2, 3, 5 nebo 7 podle zbytku), a
   počítačem ověříme, že je v průměru levné (**certifikát**, §4);
2. toto proměnlivé pravidlo převedeme na **jeden pevný základ** $D$ (§5) – to je hlavní nový trik;
3. dokážeme, že na exponentech s daným počtem jedniček se cifry v základu $D$ chovají „průměrně“
   (§6) – tahle část je analytická a plyne ze Shmerkinovy věty (2019).

---

## 1. Co je celočíselná složitost

$\mathsf C(N)$ = nejmenší počet jedniček, kterými zapíšeš $N$ jen pomocí $+$, $\times$ a závorek.

* $\mathsf C(6)=5$: $6=(1+1)(1+1+1)$.
* $\mathsf C(7)=6$: $7=(1+1)(1+1+1)+1$.
* $2^k=(1+1)^k$ stojí **nejvýš** $2k$ jedniček. Že to pro každé $k$ nejde levněji, je otevřený
  problém; v článku to nepotřebujeme.

Důležité: **jeden zápis dává jen horní mez.** Když najdu zápis se 100 jedničkami, vím
$\mathsf C(N)\le100$. Že to nejde levněji, je úplně jiná (a mnohem těžší) otázka.

## 2. Mersennova čísla a „přebytek“

$M_k=2^k-1$. Protože $M_{k+1}=2M_k+1=(1+1)\cdot M_k+1$, stojí každé zvětšení $k$ o jedna nejvýš
3 jedničky. Proto sledujeme **přebytek** nad $2k$:

$$A(k)=\mathsf C(M_k)-2k .$$

**Cvičení 2.1.** $M_2=3=1+1+1$, takže $A(2)\le 3-4=-1$. $M_3=7$ stojí 6, takže $A(3)\le0$.

### Krok o jednu cifru (Lemma 2.1 v článku)

Klíčová identita: $2^{pq}-1=(2^q-1)\cdot(1+x+x^2+\dots+x^{p-1})$, kde $x=2^q$.
Závorku $R_p(x)=1+x+\dots+x^{p-1}$ umíme zapsat levně:

| $p$ | zápis $R_p$ | mocniny $x$ celkem | další jedničky $a_p$ |
|---|---|---|---|
| 2 | $1+x$ | 1 | 1 |
| 3 | $1+x(1+x)$ | 2 | 2 |
| 5 | $1+x(1+x)(1+x^2)$ | 4 | 3 |
| 7 | $1+x\,(1+x(1+x))\,(1+x^3)$ | 6 | 4 |

**Cvičení 2.2.** Roznásob $x(1+x)(1+x^2)$ a ověř, že vyjde $x+x^2+x^3+x^4$.

Každé $x^j=2^{jq}$ stojí $2jq$ jedniček. Ve všech řádcích je součet exponentů $j$ roven $p-1$,
takže $R_p(2^q)$ stojí $2q(p-1)+a_p$. Vynásobíme stromem pro $M_q$:

$$\mathsf C(M_{pq})\le \mathsf C(M_q)+2q(p-1)+a_p \quad\Longrightarrow\quad A(pq)\le A(q)+a_p .$$

A když potom $r$-krát uděláme $Y\mapsto(1+1)Y+1$, dostaneme

$$\boxed{A(pq+r)\le A(q)+a_p+r\qquad(0\le r<p).}$$

Česky: **„dělit exponent číslem $p$ se zbytkem $r$“ zvýší přebytek nejvýš o $a_p+r$.**
(Celkový počet jedniček vzroste víc, o $2(pq+r-q)+a_p+r$; „$a_p+r$“ je jen přírůstek přebytku.)
To je jediný stavební kámen celého článku.

### Balodisova mez (Lemma 2.2)

Čteme dvojkový zápis $k$ zleva. Začátek „10“ nebo „11“ stojí $-1$ nebo $0$. Každá další cifra
$b$ znamená krok s $p=2$, $r=b$, tedy přírůstek přebytku $1+b$. Pro $k\ge2$ s $n$ ciframi a $h$
jedničkami:

$$A(k)\le n+h-4,\qquad\text{tj.}\qquad \mathsf C(2^k-1)\le 2k+\lfloor\log_2k\rfloor+h-3 .$$

Tohle je důsledek práce Iraidse, Balodise a spol. (2012). Na celé „vrstvě“ (všechna $k$ s danými
$n,h$) je **mez pro přebytek** stejná konstanta $n+h-4$; mez pro celý počet jedniček $2k+n+h-4$
konstantní není, protože závisí na $k$. Otázka článku: **jak často je mez přesně dosažena?**

**Cvičení 2.3.** $k=5=101_2$ a $k=6=110_2$ mají obě $n=3,h=2$, tedy stejnou mez přebytku $1$.
Pro celé počty to dává $\mathsf C(31)\le11$ a $\mathsf C(63)\le13$. Spusť
`python3 -I code/trees.py` – program přesně takové stromy staví, vyhodnocuje a počítá jedničky.

## 3. Proč by to mělo jít levněji

Měříme „cenu na bit“: přírůstek přebytku děleno počtem bitů exponentu, které krok „spotřebuje“.
Binární pravidlo platí za cifru 0 jedničku a za cifru 1 dvě; na vrstvě s $h/n=1/3$ je to zhruba
$(n+h)/n=4/3$ na bit.

* Dělení trojkou beze zbytku stojí $a_3=2$ a spotřebuje $\log_2 3\approx1{,}585$ bitu:
  $2/1{,}585\approx1{,}262$ na bit, **lepší** než $4/3$.
* Dělení sedmičkou beze zbytku stojí $4$ a spotřebuje $\log_2 7\approx2{,}807$ bitu:
  $\approx1{,}425$ na bit, **horší** než $4/3$. Sedmička se vyplatí jen kvůli tomu, do jakého
  stavu nás převede.

Trik: **podle zbytku vybírat, čím dělit.** Pokud umíme průměrně $1{,}328$ na bit, ušetříme oproti
mezi lineárně mnoho jedniček, ovšem jen tam, kde je mez dost velká (tj. $h/n\ge41/125$).

Potíž: zbytky exponentu nejsou náhodné, a na vrstvě s pevným počtem jedniček už vůbec ne. Proto
celý zbytek důkazu.

## 4. Certifikát (Lemma 4.1) – jediné místo, kde je potřeba počítač

Vezmeme $m=20160=2^6\cdot3^2\cdot5\cdot7$ „stavů“ (zbytky exponentu modulo $m$). Když je
exponent $N=s+mZ$ a vydělíme ho $p$ (které dělí $m$), nový zbytek je jeden z $p$ „následníků“
$y_j=\lfloor(s+jm)/p\rfloor$ – který to je, rozhoduje číslo $j=Z \bmod p$, o kterém nic nevíme.

Certifikát je tabulka celých čísel $v(s)$, potenciál je $V(s)=v(s)/10^6$. Pro každý stav musí
existovat **aspoň jedno** prvočíslo $p\in\{2,3,5,7\}$ („přípustné“), pro které

$$\underbrace{a_p+(s\bmod p)-c\log_2 p}_{\text{cena kroku minus cíl}}\;+\;\underbrace{\tfrac1p\textstyle\sum_j V(y_j)-V(s)}_{\text{změna potenciálu}}\;\le\;-\tfrac1{2000},$$

kde $c=166/125=1{,}328$. A navíc **rozpětí** $\max V-\min V<8$.

**Intuice:** potenciál je „účetní rezerva“. Některý krok je drahý, ale převede nás do stavu, kde
budou další kroky levné; $V$ tuto budoucí výhodu započítá. Když se nerovnost sečte přes $T$
kroků, změny potenciálu se vyruší (teleskopicky) až na rozdíl dvou hodnot, který je menší než 8:

$$\mathbb E\,[\text{součet (cena} - c\cdot\text{bity)}]\le -T/2000+8 .$$

Pro $T=100\,000$ to je $\le-42$: **v průměru** jsme pod cílem. Pozor: je to tvrzení o průměru
přes náhodný exponent, ne záruka pro každý jednotlivý exponent.

**Příklad (ověř si ho).** Stav $s=1590$, $p=2$: $s\bmod2=0$, $v(1590)=-229948$, následníci
$795$ a $10875$ s hodnotami $-86734$ a $281762$. Levá strana krát $10^6$:
$10^6\cdot(1+0)-1\,328\,000+\tfrac{-86734+281762}{2}+229948=-538$, tedy $-538/10^6\le-500/10^6$.
Tohle je nejtěsnější stav celé tabulky (rezerva jen $38/10^6$). **Pozor:** nerovnost platí pro
**průměr** přes následníky, ne pro každý přechod zvlášť. Přechod do 795 dává
$-0{,}328-0{,}086734+0{,}229948=-0{,}184786$, ale přechod do 10875 dává
$-0{,}328+0{,}281762+0{,}229948=+0{,}183710$; teprve průměr je $-0{,}000538$.

**Jak se ověřuje.** Nerovnost se vynásobí $10^6\cdot p$, aby byla čísla celá:
$p\bigl(10^6(a_p+s\bmod p)-v(s)+500\bigr)+\sum_j v(y_j)\le\lfloor\log_2 p^{1328000p}\rfloor$.
Pravé strany jsou 2656000, 6314490, 15417602, 26097171 pro $p=2,3,5,7$. Logaritmus se porovná
přesně: pro celé $N$ platí $N\le\log_2 X$ právě když $N\le$ (počet bitů $X$) $-1$. Žádná desetinná
čísla, žádné zaokrouhlovací chyby. Výsledek: 15 290 stavů má přesně jedno přípustné prvočíslo,
4 639 dvě, 231 tři.

**Co si ověřit sám:**
```bash
python3 -I papers/mersenne-binary-weight/code/verify_drift.py
```
Vypíše `PASS`, stejný otisk SHA-256 vektoru $v$ jako kontrola F (`dd1a01d7…`), příklad
$s=1590$, a ukáže, že **pozměněné** tabulky odmítne (nulový vektor, rozpětí 8, snížená hodnota ve
stavu 20000, necelé číslo). Odmítání podvržených dat je stejně důležité jako přijetí správných.
Ověřovač ve fázi A **nekontroloval podmínku rozpětí** $\max V-\min V<8$; mohl by tedy přijmout
upravenou tabulku, která ji porušuje. Kanonický certifikát ji splňuje, takže žádný výsledek
dotčen nebyl. Chyba je opravená a hlídá ji
[test](../../../tests/test_sparse_block_certificate_span.py).

**Proč F hlásí jiné počty prvočísel.** F volí v každém stavu prvočíslo s nejmenším zaokrouhleným
skóre (a ověřuje pro něj o něco silnější podmínku), náš program hlásí nejmenší přípustné
prvočíslo. Liší se to ve 400 stavech (např. $s=10$: F vybere 5, my 2). Oba ale kontrolují
**stejný** vektor $v$ – a k důkazu stačí jakékoli přípustné prvočíslo.

**Pozor na nezávislost.** Dvě důkazové cesty (cykly v článku, kvóty v A) používají **tentýž**
certifikát. Nejsou to dvě nezávislá potvrzení výpočtu. Samostatně napsané jsou jen dva programy,
které certifikát kontrolují (F a tento), a oba napsala AI.

## 5. Od proměnlivého pravidla k jednomu pevnému základu (Propozice 3.1) – hlavní nápad

Proč to potřebujeme: pravidlo „dělit podle zbytku“ volí dělitele podle $k$. Ale pro §6 potřebujeme
**jeden pevný základ $D$** (tvaru $2^{a}3^{b}5^{c}7^{e}$) a pro každou cifru $u$ v tomto
základu cenu $w_D(u)$ = cena nejlevnějšího pořadí, ve kterém $D$ rozdělit na prvočinitele.
Lemma 2.3 říká $A(Dq+u)\le A(q)+w_D(u)$, protože dělení $Dq+u$ v daném pořadí dává **stejné
zbytky** jako dělení samotného $u$ a skončí v $q$ (`trees.py` to ověřuje přímo pro všechna
pořadí). Potřebujeme, aby **průměr** $w_D$ přes všechny cifry byl menší než $c\log_2 D$.

**Myšlenka důkazu (pravděpodobnostní existenční argument):**

1. Vezmi náhodné obrovské číslo $Z_0$ a pouštěj na něj pravidlo z certifikátu.
2. **Skrytý podíl (Lemma 5.1):** po každém dělení je ještě nepoužitá část čísla rovnoměrně
   náhodná na intervalu, jehož **délka závisí na dosavadní historii** – ale vždy je dělitelná
   vším, co ještě potřebujeme. Proto má každý další zbytek správné (rovnoměrné) rozdělení a
   nerovnost z §4 platí v průměru.
3. Rozděl běh na $K=10^{24}$ **cyklů**: v každém je $T_0=100\,000$ adaptivních kroků a pak 10
   pevných dělení $2^6\cdot3^2\cdot5\cdot7$ („spláchnutí“), které vrátí přesně skrytý podíl.
   Záznam cyklu je počáteční stav a volby $J_1,\dots,J_{T_0}$. Díky spláchnutí jsou cykly
   **nezávislé a stejně rozdělené**. Každý cyklus má průměrnou přirážku $<-42+37=-5$
   (37 je cena spláchnutí, 8 je rozpětí potenciálu).
4. **Čebyševova nerovnost**, zvlášť pro pět součtů (přirážky a počty dvojek, trojek, pětek,
   sedmiček): s pravděpodobností aspoň $1-5\cdot10^{-10}$ je součet přirážek $\le-4K$ a počty
   jsou blízko svých průměrů. Uvnitř jednoho cyklu jsou počty závislé; to nevadí, protože se
   používá jen nezávislost **mezi** cykly.
5. **Pevné kvóty:** podle těchto průměrů zvolíme předem $D=\prod p^{e_p}$ s trochu většími
   exponenty. V dobrém případě prvočinitele, které zbydou, dodělíme v pevném pořadí (stojí to
   málo). Ve špatném případě vezmeme libovolné pořadí (drahé, ale vzácné).
6. **Přenos na cifru:** pro každé $Z_0$ je tím pevně dané jedno pořadí prvočinitelů $D$ (nic se
   nepodmiňuje). Zbytky při dělení $Z_0$ i cifry $u=Z_0\bmod D$ v tomto pořadí vyjdou stejně
   (Lemma 2.3). Proto je cena tohoto pořadí horní mez pro $w_D(u)$.
7. Zprůměrováním: $\overline{w}_D-c\log_2 D\le K\cdot(-2{,}998\ldots)<-2K<0$. Hotovo.

**Cvičení 5.1.** Ověř Čebyševa: $P(G^c)\le 100b^2/K+4\cdot10^4b^2/K=40100\,b^2/K$, kde
$b=100\,010$. Vyjde $40108020401/10^{20}\approx4{,}0\cdot10^{-10}$. (`verify_drift.py` to počítá
přesnými zlomky.)

**Na co se recenzent nejspíš zeptá:** „Proč jsou cykly nezávislé, když délka intervalu závisí na
historii?“ Odpověď: pravděpodobnost konkrétního záznamu cyklu je $\frac1m\prod\frac1{p_i}$ pro
**každou** historii – stačí, aby zbývající rozsah čísla byl dělitelný vším potřebným. To zajistíme
volbou $Z_0<\Pi=210^{E}$ s velkým $E$. Délka intervalu tedy ovlivní, *kolik* čísel zbývá, ale ne
rozdělení dalšího záznamu.

Číslo $D$ je astronomicky velké: má řádově $10^{29}$ prvočinitelů (počítáno i s násobností).
Nikdo ho nepočítá – stačí, že existuje. Proto konstanty ve větě **nejsou spočítané** a mez, od
které věta platí, nemá praktické použití.

## 6. Cifry v základu $D$ na pevné vrstvě (Propozice 3.2)

Teď víme: průměrná cifra je levná. Ale exponenty s pevným počtem jedniček nejsou rovnoměrně
rozložené! Potřebujeme: pro skoro všechna $k\in\mathcal S(n,h)$ je **průměr cen cifer** $k$
v základu $D$ blízko celkového průměru, s výjimkami jen exponenciálně vzácnými.

Kroky:

1. **Změna míry.** Místo „přesně $h$ jedniček“ vezmeme nezávislé bity, každý je 1 s
   pravděpodobností $h/n$. Podmínka „přesně $h$ jedniček a vedoucí jednička“ má
   pravděpodobnost aspoň $\eta/(n+1)$. Takže exponenciálně malá pravděpodobnost zůstane
   exponenciálně malá i po podmínění (ztratíme jen faktor $(n+1)/\eta$).
2. **Exponenciální naklonění (Chernoff).** Místo „součet je velký“ zkoumáme součin
   $\prod F(Z/D^i)$ s $F=e^{\lambda(\text{cena}-\text{cíl})}$; jeho průměr na kružnici je $<1$.
3. **Trigonometrický polynom.** $F$ je skoková funkce; nahradíme ji shora hladkým trigonometrickým
   polynomem $\mathcal P$ (Fejér). Pak umíme pracovat s $e^{2\pi i \ell x}$.
4. **Podmínění na vyšších bitech (Lemma 6.1).** Cifra s indexem $i$ závisí hlavně na bitech
   v okně kolem pozice $i\log_2 D$. Když známe všechny **vyšší** bity, bity v okně jsou nezávislé
   a „rozmažou“ Fourierovy členy. Dostaneme pro každé $i$ podmíněnou mez $b_i$.
5. **Weylova rovnoměrnost.** Protože $\log_2 D$ je iracionální ($D$ není mocnina dvou), posloupnost
   $\{i\log_2 D\}$ je rovnoměrně rozložená. Malá je **průměrná hodnota podmíněných mezí $b_i$
   v každé třídě** (ne každá jednotlivá mez); odhadneme ji Parsevalem.
6. **Součin po třídách.** Indexy rozdělíme do tříd tak daleko od sebe, aby se jejich **okna
   nepřekrývala**. Vyšší bity ale sdílejí: činitel s vyšším indexem je určený bity, na kterých
   podmiňujeme u nižšího indexu. Proto součin odhadujeme **od nejmenšího indexu**: podmíníme na
   vyšších bitech, nejmenší činitel nahradíme jeho mezí $b_i$, zbytek součinu je pevný, a
   pokračujeme indukcí. Pak AM–GM dá $\rho^{\#\text{třída}}$ s $\rho<1$ a Markovova nerovnost
   dokončí důkaz.

**Co je tady známé:** tuto propozici lze odvodit ze Shmerkinovy věty 1.11 (Annals 2019); odvození
je zapsané ve fázi G. Článek to říká otevřeně a **nenárokuje si** novost této části. Náš
elementární důkaz je jen pro úplnost.

## 7. Složení (důkaz Věty 1.1)

$k$ zapíšeme v základu $D$: $k=D^tq+\text{cifry}$, kde $1\le q<2D$. Lemma 2.3 použité $t$-krát:

$$A(k)\le A(q)+\sum_i w_D(u_i)<2D+\tau n\le cn-4$$

pro velké $n$ mimo výjimky z §6. Balodisova mez $n+h-4$ je pro $h\ge\frac{41}{125}n$ alespoň
$cn-4$, takže na vrstvách s $\frac{41}{125}\le h/n\le1-\eta$ je **rovnost v Balodisově mezi
exponenciálně vzácná.** Na vrstvě $3r$ bitů a váhy $r$ ($h/n=1/3>41/125$): skoro vždy ušetříme
víc než $2r/125$ jedniček. Pro $h/n<41/125$ (např. $1/4$) věta o rovnosti nic neříká.

## 8. Co je nové a co ne (to musíš umět říct přesně)

| Část | Stav |
|---|---|
| Lemma 2.1 pro $p=2,3$, Balodisova mez | známé (Iraids a kol. 2012) |
| $p=5,7$ | jednoduché identity, nic objevného |
| pevný základ + minimum přes pořadí | známé pro obyčejnou složitost (Arias de Reyna–van de Lune, Cordwell a kol., Amano) |
| pravidla podle zbytku + stacionární průměry | známé pro obyčejnou složitost (Steinerberger, Shriver, Amano) |
| cifry na pevné vrstvě (§6) | plyne ze Shmerkina 2019 |
| **certifikát pro exponent Mersennova čísla (§4)** | možná nové |
| **převod na jeden pevný blok (§5)** | možná nové – hlavní nápad |
| **věta o vzácnosti rovnosti na vrstvách** | možná nové |

„Možná nové“ znamená: rešerše G nic staršího nenašla. To **není důkaz**, že to nikdo
neudělal. Rozhodne až odborník.

## 9. Co článek NEtvrdí

* Neurčuje přesnou hodnotu $\mathsf C(M_k)$ pro žádné nové $k$.
* Neříká nic o $k=2^j$ (váha 1, hypotéza H-0003).
* Neříká nic o rovnosti v Balodisově mezi na vrstvách s $h/n<41/125$.
* Konstanta 1,328 není optimální (optimalizační úloha není vyřešená; už samotná rezerva
  $\tau<c$ by ve složení dovolila i koeficient mezi $\tau$ a $c$) a hranice, od které věta
  platí, není spočítaná.
* Důkaz nezajišťuje stejnoměrnost u krajních hustot, tj. když $h/n\to0$ nebo $h/n\to1$
  (konstanty závisí na $\eta$).

## 10. Jak to říct matematikovi za 60 sekund (tvými slovy, toto je jen kostra)

1. *Balodisova mez* $\mathsf C(2^k-1)\le 2k+\lfloor\log_2 k\rfloor+H(k)-3$ dává pro přebytek
   $\mathsf C(2^k-1)-2k$ konstantu na exponentech dané délky a váhy.
2. Ukazujeme, že na vrstvě s podílem jedniček mezi $41/125$ a $1-\eta$ je tato mez dosažena jen
   u exponenciálně malého podílu exponentů; například pro exponenty s $3r$ bity a $r$ jedničkami
   skoro vždy ušetříme víc než $2r/125$.
3. Klíč: pravidlo „děl exponent 2/3/5/7 podle zbytku“ má počítačem ověřenou horní mez
   průměrné ceny $1{,}328$ na bit; převedeme ho na jeden pevný smíšený základ a pak použijeme rozložení cifer
   v tomto základu na exponentech s pevnou váhou (to plyne ze Shmerkina).
4. Nové je hlavně to převedení a aplikace na Mersennova čísla; chci vědět, jestli to už někdo
   neudělal, a jestli je správný krok s cykly.

## 11. Otázky na sebe (zkus odpovědět bez dívání)

1. Proč jeden levnější strom stačí k vyloučení rovnosti, ale k jejímu potvrzení nestačí nic
   takového?
2. Kolik stojí $R_5(2^q)$ a proč?
3. Co je potenciál $V$ a proč je důležité, že jeho rozpětí je menší než 8?
4. Jakou podmínku nekontroloval ověřovač ve fázi A a co by to mohlo způsobit?
5. Proč nestačí pravidlo podle zbytku a potřebujeme pevný základ $D$?
6. Proč jsou cykly nezávislé, i když délka intervalu závisí na historii?
7. Proč musí mít $D$ lichý prvočinitel?
8. Proč se součin v §6 odhaduje od nejmenšího indexu?
9. Kterou část bys označil za známou ze Shmerkina?
10. Proč nejsou konstanty $C_\eta,\gamma_\eta$ spočítané?
11. Proč věta neříká nic o vrstvě s $h/n=1/4$?
12. Co by znamenalo, kdyby někdo našel starší pevný blok s cenou pod $4/3$ na bit?
