# Průvodce důkazem: Mersennova čísla s exponenty předepsané binární váhy

Tento text je pro tebe, Tobiáši. Cílem je, abys každému kroku důkazu rozuměl natolik, že ho
dokážeš vysvětlit matematikovi **vlastními slovy** a odpovědět na doplňující otázky. Rukopis
([main.tex](../manuscript/main.tex), [PDF](../manuscript/main.pdf)) je anglicky a stručný. Tady je
totéž pomaleji, s příklady a s cvičeními, která si můžeš sám přepočítat.

> **Proč na tom záleží.** Harry Altman odmítl recenzi a kritizoval, že oslovení bylo napsané AI.
> Matematici chtějí mluvit s člověkem, který výsledku rozumí. Než článek komukoli pošleš, měl bys
> umět bez papíru říct: co věta tvrdí, proč je zajímavá, které tři kroky ji dokazují a kde je
> počítačový výpočet. Na konci je seznam otázek, na které si zkus odpovědět nahlas.

Stav: důkaz zkontrolovalo několik nezávislých AI sezení (D2, E, F a při psaní rukopisu i H).
**Žádný člověk-matematik ho zatím nezkontroloval.** Originalita je `UNVERIFIED`.

---

## 0. Mapa v jedné větě

Ukážeme, že u skoro všech exponentů $k$ s danou délkou a daným počtem jedniček ve dvojkovém
zápisu existuje **levnější** zápis čísla $2^k-1$, než dává známá „binární“ konstrukce. Uděláme to
tak, že

1. najdeme **lepší pravidlo**, jak číst exponent $k$ (dělit ho 2, 3, 5 nebo 7 podle zbytku), a
   počítačem ověříme, že je v průměru levné (**certifikát**, §4);
2. toto proměnlivé pravidlo převedeme na **jeden pevný základ** $D$ (§5) – to je hlavní nový trik;
3. dokážeme, že na exponentech s daným počtem jedniček se cifry v základu $D$ chovají „průměrně“
   (§6) – tahle část je analytická a v podstatě známá (Shmerkin).

---

## 1. Co je celočíselná složitost

$\mathsf C(N)$ = nejmenší počet jedniček, kterými zapíšeš $N$ jen pomocí $+$, $\times$ a závorek.

* $\mathsf C(6)=5$: $6=(1+1)(1+1+1)$.
* $\mathsf C(7)=6$: $7=(1+1)(1+1+1)+1$.
* $2^k=(1+1)^k$ stojí $2k$ jedniček.

Důležité: **jeden zápis dává jen horní mez.** Když najdu zápis se 100 jedničkami, vím
$\mathsf C(N)\le100$. Že to nejde levněji, je úplně jiná (a mnohem těžší) otázka.

## 2. Mersennova čísla a „přebytek“

$M_k=2^k-1$. Protože $M_{k+1}=2M_k+1=(1+1)\cdot M_k+1$, stojí každé zvětšení $k$ o jedna nejvýš
3 jedničky. Číslo $2^k$ samo stojí $2k$. Proto sledujeme **přebytek**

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

Česky: **„dělit exponent číslem $p$ se zbytkem $r$“ stojí $a_p+r$ jedniček navíc.**
To je jediný stavební kámen celého článku.

### Balodisova mez (Lemma 2.2)

Čteme dvojkový zápis $k$ zleva. Začátek „10“ nebo „11“ stojí $-1$ nebo $0$. Každá další cifra
$b$ znamená krok s $p=2$, $r=b$, tedy cenu $1+b$. Pro $k$ s $n$ ciframi a $h$ jedničkami:

$$A(k)\le n+h-4 .$$

Tohle dokázali Iraids, Balodis a spol. (2012). Na celé „vrstvě“ (všechna $k$ s danými $n,h$) je
tato mez **stejná konstanta**. Otázka článku: **jak často je přesně dosažena?**

**Cvičení 2.3.** $k=5=101_2$: $n=3,h=2$, mez dává $A(5)\le1$, tedy $\mathsf C(31)\le11$.
Spusť `python3 -I code/trees.py` – program přesně takové stromy staví, vyhodnocuje a počítá
jedničky.

## 3. Proč by to mělo jít levněji

Binární pravidlo platí za každou cifru 1 nebo 2 a za každou cifru „získá“ jeden bit exponentu.
Dělení sedmičkou stojí $4+r$ a získá $\log_2 7\approx2{,}81$ bitu. Když je zbytek $r$ malý, je to
lepší obchod. Trik: **podle zbytku vybírat, čím dělit.** Měříme to „cenou na bit“. Binární
pravidlo stojí na vrstvě s $h/n=1/3$ zhruba $1+1/3=4/3$ na bit. Pokud umíme průměrně $1{,}328$
na bit, ušetříme lineárně mnoho jedniček.

Potíž: zbytky exponentu nejsou náhodné, a na vrstvě s pevným počtem jedniček už vůbec ne. Proto
celý zbytek důkazu.

## 4. Certifikát (Lemma 4.1) – jediné místo, kde je potřeba počítač

Vezmeme $m=20160=2^6\cdot3^2\cdot5\cdot7$ „stavů“ (zbytky exponentu modulo $m$). Když je
exponent $N=s+mZ$ a vydělíme ho $p$ (které dělí $m$), nový zbytek je jeden z $p$ „následníků“
$y_j=\lfloor(s+jm)/p\rfloor$ – který to je, rozhoduje číslo $Z \bmod p$, o kterém nic nevíme.

Certifikát je tabulka čísel $V(s)$ („potenciál“) a volba dělitele $d(s)$ pro každý stav, tak aby

$$\underbrace{a_p+(s\bmod p)-c\log_2 p}_{\text{cena kroku minus cíl}}\;+\;\underbrace{\tfrac1p\textstyle\sum_j V(y_j)-V(s)}_{\text{změna potenciálu}}\;\le\;-\tfrac1{2000}$$

pro každý stav, kde $c=166/125=1{,}328$. A navíc $\max V-\min V<8$.

**Intuice:** potenciál je „účetní rezerva“. Některý krok je drahý, ale převede nás do stavu, kde
budou další kroky levné; $V$ tuto budoucí výhodu započítá. Když se nerovnost sečte přes $T$
kroků, změny potenciálu se vyruší (teleskopicky) až na rozdíl dvou hodnot, který je menší než 8:

$$\mathbb E\,[\text{součet (cena} - c\cdot\text{bity)}]\le -T/2000+8 .$$

Pro $T=100\,000$ to je $\le-42$: v průměru jsme pod cílem.

**Jak se ověřuje.** Všechno se násobí $10^6\cdot p$, aby byla čísla celá. Jediný logaritmus se
porovná přesně: pro celé $N$ platí $N\le\log_2 X$ právě když $N\le$ (počet bitů $X$) $-1$.
Žádná desetinná čísla, žádné zaokrouhlovací chyby.

**Co si ověřit sám:**
```bash
python3 -I papers/mersenne-binary-weight/code/verify_drift.py
```
Vypíše `PASS`, stejný otisk SHA-256 jako nezávislá kontrola F
(`dd1a01d7…`) a ukáže, že **pozměněné** tabulky odmítne (nulový vektor, příliš velký rozptyl,
snížená hodnota ve stavu 20000). Odmítání podvržených dat je stejně důležité jako přijetí
správných – jinak by ověřovač mohl „přijmout cokoli“. Přesně taková chyba byla v ověřovači A
(neřešil rozptyl potenciálu) a teď je opravená
([test](../../../tests/test_sparse_block_certificate_span.py)).

**Pozor na nezávislost.** Dvě důkazové cesty (cykly v článku, kvóty v A) používají **tentýž**
certifikát. Nejsou to dvě nezávislá potvrzení výpočtu. Nezávislé jsou jen dva programy, které
certifikát kontrolují (F a tento).

## 5. Od proměnlivého pravidla k jednomu pevnému základu (Propozice 3.1) – hlavní nápad

Proč to potřebujeme: pravidlo „dělit podle zbytku“ volí dělitele podle $k$. Ale pro §6 potřebujeme
**jeden pevný základ $D$** (třeba $D=2^{a}3^{b}5^{c}7^{e}$) a pro každou cifru $u$ v tomto
základu cenu $w_D(u)$ = nejlevnější pořadí, ve kterém $D$ rozdělit na prvočinitele. Lemma 2.3
říká $A(Dq+u)\le A(q)+w_D(u)$. Potřebujeme, aby **průměr** $w_D$ přes všechny cifry byl menší
než $c\log_2 D$.

**Myšlenka důkazu (pravděpodobnostní existenční argument):**

1. Vezmi náhodné obrovské číslo $Z_0$ a pouštěj na něj pravidlo z certifikátu.
2. **Skrytý podíl (Lemma 5.1):** po každém dělení je zbytek ještě nepoužité části čísla pořád
   rovnoměrně náhodný. Proto se pravidlo chová jako náhodná procházka po stavech a nerovnost z §4
   platí.
3. Rozděl běh na $K=10^{24}$ **cyklů**: v každém je $100\,000$ adaptivních kroků a pak 10 pevných
   dělení $2^6\cdot3^2\cdot5\cdot7$, které „vyčistí“ stav. Díky tomu jsou cykly **nezávislé a
   stejně rozdělené**. Každý cyklus má průměrnou přirážku $<-42+37=-5$.
4. **Čebyševova nerovnost:** se pravděpodobností aspoň $1-5\cdot10^{-10}$ je součet přirážek
   $\le-4K$ a počty použitých dvojek, trojek, pětek, sedmiček jsou blízko svých průměrů.
5. **Pevné kvóty:** podle těchto průměrů zvolíme předem $D=\prod p^{e_p}$ s trochu většími
   exponenty. V dobrém případě prvočinitele, které zbydou, dodělíme v pevném pořadí (stojí to
   málo). Ve špatném případě vezmeme libovolné pořadí (drahé, ale vzácné).
6. **Přenos na cifru:** zbytky při dělení $Z_0$ i cifry $u=Z_0\bmod D$ stejnými prvočísly vyjdou
   stejně (Lemma 2.3(1)). Proto cena každého takového pořadí je horní mez pro $w_D(u)$.
7. Zprůměrováním: $\overline{w}_D-c\log_2 D\le K(-3+0{,}002)<-2K<0$. Hotovo.

**Cvičení 5.1.** Ověř Čebyševa: $P(G^c)\le 100b^2/K+4\cdot10^4b^2/K=40100\,b^2/K$, kde
$b=100\,010$. Vyjde $\approx4{,}0\cdot10^{-10}$. (`verify_drift.py` to počítá přesnými zlomky.)

**Na co se recenzent nejspíš zeptá:** „Proč jsou cykly nezávislé?“ Odpověď: pravděpodobnost
konkrétního záznamu cyklu je $\frac1m\prod\frac1{p_i}$ bez ohledu na to, co bylo dřív – pokud je
zbývající rozsah čísla dělitelný vším potřebným. To zajistíme volbou $Z_0<\Pi=210^{E}$ s velkým
$E$.

Číslo $D$ je astronomicky velké (má řádově $10^{29}$ prvočinitelů). Nikdo ho nepočítá – stačí,
že existuje. Proto jsou konstanty ve větě **neefektivní**.

## 6. Cifry v základu $D$ na pevné vrstvě (Propozice 3.2)

Teď víme: průměrná cifra je levná. Ale exponenty s pevným počtem jedniček nejsou rovnoměrně
rozložené! Potřebujeme: pro skoro všechna $k\in\mathcal S(n,h)$ je **průměr cen cifer** $k$
v základu $D$ blízko celkového průměru, s výjimkami jen exponenciálně vzácnými.

Kroky:

1. **Změna míry.** Místo „přesně $h$ jedniček“ vezmeme nezávislé bity, každý je 1 s
   pravděpodobností $h/n$. Podmínka „přesně $h$ jedniček a vedoucí jednička“ má
   pravděpodobnost aspoň $\eta/(n+1)$. Takže exponenciálně malá pravděpodobnost zůstane
   exponenciálně malá i po podmínění.
2. **Exponenciální naklonění (Chernoff).** Místo „součet je velký“ zkoumáme součin
   $\prod F(Z/D^i)$ s $F=e^{\lambda(\text{cena}-\text{cíl})}$; jeho průměr na kružnici je $<1$.
3. **Trigonometrický polynom.** $F$ je skoková funkce; nahradíme ji shora hladkým trigonometrickým
   polynomem $\mathcal P$ (Fejér). Pak umíme pracovat s $e^{2\pi i \ell x}$.
4. **Podmínění na vyšších bitech.** Cifra číslo $i$ v základu $D$ závisí hlavně na bitech kolem
   pozice $i\log_2 D$. Když známe všechny vyšší bity, zbylé bity jsou nezávislé a „rozmažou“
   Fourierovy členy. Proto podmíněný průměr je malý (Lemma 6.1).
5. **Weylova rovnoměrnost.** Protože $\log_2 D$ je iracionální (D není mocnina dvou), posloupnost
   $\{i\log_2 D\}$ je rovnoměrně rozložená; průměr chyby jde tedy k číslu, které umíme odhadnout
   Parsevalem.
6. **Součin po třídách.** Indexy rozdělíme do tříd tak daleko od sebe, aby se jejich bity
   nepřekrývaly; součin podmíněných odhadů dá $\rho^{\#\text{třída}}$ s $\rho<1$. Markovova
   nerovnost dokončí důkaz.

**Co je tady známé:** tuto propozici lze odvodit ze Shmerkinovy věty 1.11 (Annals 2019). Článek
to říká otevřeně a **nenárokuje si** novost této části. Náš elementární důkaz je jen pro
úplnost.

## 7. Složení (důkaz Věty 1.1)

$k$ zapíšeme v základu $D$: $k=D^tq+\text{cifry}$, kde $1\le q<2D$. Lemma 2.3 použité $t$-krát:

$$A(k)\le A(q)+\sum_i w_D(u_i)<2D+\tau n\le cn-4$$

pro velké $n$ mimo výjimky z §6. A protože Balodisova mez je $n+h-4$, je pro $h\ge\frac{41}{125}n$
alespoň $cn-4$, takže **rovnost v Balodisově mezi je exponenciálně vzácná.** Na vrstvě $3r$ bitů a
váhy $r$: skoro vždy ušetříme víc než $2r/125$ jedniček.

## 8. Co je nové a co ne (to musíš umět říct přesně)

| Část | Stav |
|---|---|
| Lemma 2.1 pro $p=2,3$, Balodisova mez | známé (Iraids a kol. 2012) |
| $p=5,7$ | jednoduché identity, nic objevného |
| pevný základ + minimum přes pořadí | známé pro obyčejnou složitost (Arias de Reyna–van de Lune, Cordwell a kol., Amano) |
| pravidla podle zbytku + stacionární průměry | známé pro obyčejnou složitost (Steinerberger, Shriver, Amano) |
| cifry na pevné vrstvě (§6) | plyne ze Shmerkina 2019 |
| **certifikát pro exponent Mersennova čísla (§4)** | pravděpodobně nové |
| **převod na jeden pevný blok (§5)** | pravděpodobně nové – hlavní nápad |
| **věta o vzácnosti rovnosti na vrstvách** | pravděpodobně nové |

„Pravděpodobně nové“ znamená: rešerše G nic staršího nenašla. To **není důkaz**, že to nikdo
neudělal. Rozhodne až odborník.

## 9. Co článek NEtvrdí

* Neurčuje přesnou hodnotu $\mathsf C(M_k)$ pro žádné nové $k$.
* Neříká nic o $k=2^j$ (váha 1, hypotéza H-0003).
* Konstanta 1,328 není optimální a začátek platnosti není spočítaný.
* Nic neplatí stejnoměrně, když $h/n\to0$ nebo $h/n\to1$.

## 10. Jak to říct matematikovi za 60 sekund (tvými slovy, toto je jen kostra)

1. *Balodisova mez* $\mathsf C(2^k-1)\le 2k+\log_2 k+H(k)-3$ je konstantní na exponentech dané
   délky a váhy.
2. Ukazujeme, že na takové vrstvě je dosažena jen u exponenciálně malého podílu exponentů.
3. Klíč: pravidlo „děl exponent 2/3/5/7 podle zbytku“ má počítačem ověřenou průměrnou cenu
   $1{,}328$ na bit; převedeme ho na jeden pevný smíšený základ a pak použijeme rozložení cifer
   v tomto základu na exponentech s pevnou váhou (to je v podstatě Shmerkin).
4. Nové je hlavně to převedení a aplikace na Mersennova čísla; chci vědět, jestli to už někdo
   neudělal.

## 11. Otázky na sebe (zkus odpovědět bez dívání)

1. Proč jeden levnější strom stačí k vyloučení rovnosti, ale k jejímu potvrzení nestačí nic
   takového?
2. Kolik stojí $R_5(2^q)$ a proč?
3. Co je potenciál $V$ a proč je důležité, že $\max V-\min V<8$?
4. Proč by ověřovač, který nekontroluje rozptyl $V$, mohl přijmout špatný certifikát?
5. Proč nestačí pravidlo podle zbytku a potřebujeme pevný základ $D$?
6. Proč jsou cykly nezávislé?
7. Proč musí mít $D$ lichý prvočinitel?
8. Kterou část bys označil za známou ze Shmerkina?
9. Proč jsou konstanty $C_\eta,\gamma_\eta$ neefektivní?
10. Co by znamenalo, kdyby někdo našel starší pevný blok s cenou pod $4/3$ na bit?

## 12. Poznámky k e-mailům

* **Qizheng He** nezávisle potvrdil hodnoty $k=62..69$ svým řešičem. To se týká tabulky přesných
  hodnot (EXP-0008/0009), **ne této věty**. Do článku to nepatří, pokud ho nepoužije.
* **Prof. Křížek** odkázal na Zeckendorfovu větu 7.1 ve své knize (2021). Zatím jsme to
  nezkoumali. Zeckendorfův zápis (součty Fibonacciho čísel) s touto větou přímo nesouvisí, ale
  stojí za to se podívat, zda jeho poznámka nemíří na jinou konstrukci. Stav: `UNVERIFIED`.
* **Harry Altman** odmítl recenzi. Ponaučení: první kontakt piš sám, krátce, a řekni otevřeně,
  co dělala AI.
