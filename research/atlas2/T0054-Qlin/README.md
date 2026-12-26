# T0054 · (Q_lin) pro prvočíselné hlavy: protipříklad, nebo důkaz?

Úkol `…/loop/tasks/T0054.md` (vysoká priorita, stopa A). Zadání: rozhodnout (Q_lin). Buď sestrojit nekonečnou rodinu prvočísel,
u které délka porušení (Q) roste lineárně v $\ell$, nebo převést místo, kde konstrukce selže, na důkaz (Q) s prahem $c\,\delta(a)$.
Přesně: (Q_lin) vyvrací jen růst rychlejší než $A_1\ell$ pro každé $A_1$ (lineární s libovolně velkou konstantou), a to u skoro
všech prvočísel úrovně (Poznámka 1).

**Značení** (T0047, T0050, T0053):
- $a\equiv2\pmod3$ je prvočíselná hlava, $3^\ell\le a<3^{\ell+1}$, $\Delta(a)=C(a)-C_*(a)$, $\delta(a)=C(a)-3\log_3a$.
- **(Q⁻)** v bodě $(K,c)$: každý rozklad $a3^K-c=xy$ s $2\le x\le y$, ve kterém 3-volné části $x$ a $y$ nejsou v $\{1,a\}$, má
  $C(x)+C(y)\ge3K+C(a)+2$. Délka úseku je $W=K-\mathrm{len}_3c$.
- **(Q⁺)** v bodě $(\beta,L)$: každý rozklad $a3^\beta+L=xy$ s $2\le x\le y$ a 3-volnou částí $x$ mimo $\{1,a\}$ má
  $C(x)+C(y)\ge3\beta+C(a)+3$.
- (Q)$(a;2,T)$ žádá obojí pro všechny úseky délky $W\ge T$ v režimu stran (T0047 Věta 6′).
- $\Delta_K(a):=C(a)+3K-C(a3^K)\in[0,\Delta(a)]$.
- Porušení nastává právě tehdy, když $\delta(x)+\delta(y)\le\delta(a)+2$ (minus), resp. $+3$ (plus), až na zlomky.
- **(Q_lin)** (T0053 Důsledek 2): existují $A_1,B_1$ a polynom $q$ takové, že pro všechna velká $\ell$ je aspoň $|\mathcal P_\ell|/q(\ell)$
  prvočísel z $\mathcal P_\ell$ nestabilních, nebo splňuje (Q)$(a;2,A_1\ell+B_1)$. Pak $\#U(X)\ge X^c$ pro každé $c<1/(22/3+A_1)$.

## Verdikt

**Outcome B.** (Q_lin) jsme nerozhodli. Oponentura v novém kontextu (`red-team/`) dala verdikt „správně s opravami“. V důkazech
chybu nenašla, měla tři výhrady k výkladu. Všechny opravy jsou zapracované (oddíl Oponentura).
1. **Poznámka 1 (co by znamenalo pohřbení):** řídká rodina porušení sama k vyvrácení (Q_lin) nestačí.
   - Selhání (Q_lin) by vyžadovalo, aby pro každý polynom $q$ nekonečně často bylo nestabilních méně než $1/q(\ell)$ prvočísel
     úrovně.
   - Certifikovaně nestabilních prvočísel $a\equiv2\pmod3$ je na úrovních $\ell=8..15$ 16,2–20,3 % (oponentura,
     `red-team/rt_power.txt`) a u $3^{18}$ aspoň 18,47 % (T0053), `OBSERVATION`.
   - Vynechá-li rodina na každé dost velké úrovni aspoň podíl $1/q_0(\ell)$, samotné údaje o jejích členech k vyvrácení nestačí.
   - Disjunkce „nestabilní“ k důkazu přímo nepomůže: polynomiální podíl nestabilních prvočísel by dal $\#U(X)\ge X^{1-o(1)}$
     rovnou. Dovoluje ale v důkazu (Q) předpokládat stabilitu, tj. $\Delta(a)=0$, a to zužuje okno v Lemmatu 3 z T0050, ve
     Větě 2 i v Tvrzení 3.
   - Smysluplný cíl je proto (Q) s lineárním prahem pro polynomiální podíl **stabilních** prvočísel úrovně.
2. **Věta 2 (pumpování periodických certifikátů, `PROVEN`, elementární).**
   - Periodický (Hornerův) certifikát porušení (Q⁻) přidá jen omezeně mnoho period, nejvýš $(\Delta(a)+C(c)+1)/C(d)$.
   - Pro Hornerovy certifikáty střídavé třídy na plus-straně platí obdoba $t\,C(3^p-1)\le\Delta(a)+2$ (Tvrzení 3).
   - Věta omezuje počet period, ne délku $W$. Délka může růst přes periodu $e$, přes bázi $K_0$ nebo přes $C(c)$ řádu $\delta(a)$.
     Účinné pumpování ale potřebuje $M\approx c3^e$. Pro $e>\ell+1$ je pak $M>a$ a každá trojice $(M,K_0\bmod e,c)$ připouští
     nejvýš jednu hlavu na úroveň. Takové rodiny jsou řídké a (Q_lin) podle Poznámky 1 nevyvrátí. Příklad z dat:
     $a=42\,515\,441=M+81$, $M=(3^{24}-1)/6643$, $e=24>\ell+1=16$.
   - Převod na důkaz (Q) nefunguje, protože skutečná porušení periodické certifikáty nepoužívají.
3. **Data** (předregistrováno, `PREREG.md`; zpětné hledání pro $\ell=8..15$, 838 056 hlav na úrovni 15):
   - Porušení (Q⁻) v režimu stran existují na každé úrovni $8..15$. Všech 176 prošlo přísným parserem (`certify_sr.txt`).
     Plus-strana v režimu stran porušení nemá.
   - Pro (Q_lin) se počítají jen hlavy v $\mathcal P_\ell$, u kterých jsme pokles nenašli. Takových hlav s porušením v režimu
     stran je po úrovních 13, 13, 20, 9, 3, 0, 0, 1 (oponentura, `red-team/rt_sr.txt`). Polovina všech hlav s minus-porušením
     ($W\ge\ell+1$) je certifikovaně nestabilní (891 z 1766, základní podíl je 16–20 %).
   - Nejdelší porušení mají $W=17$–$21$ na každé úrovni. Počet vyhodnocených kandidátů ale klesá ze 106 660 ($\ell=10$)
     na 4 976 ($\ell=15$), zatímco hlav přibude 165×, a kofaktory leží většinou u hranice tabulky. Pokles $\max W/\ell$
     z 2,25 na 1,27 je artefakt pokrytí, ne trend.
   - Předpovědi P2–P4 neměly sílu, protože v jejich oknech nebyl na vyšších úrovních vyhodnocen ani jeden kandidát. U P3
     a P4 to platí na všech úrovních. P1 je testovatelná, ale slabá. Data (Q_lin) nepodporují ani nevyvracejí.
   - Čtyři minus-porušení v režimu stran překračují obálku T0050 $W\le4\delta(a)+0{,}16$, nejvíc o 2,70 u $a=42\,515\,441$
     ($\delta=4{,}03$, $W=\ell+4$). Práh $O(\delta(a))$ pro všechny hlavy proto vypadá nepravděpodobně, práh $O(\ell)$ ne
     (`OBSERVATION`).
4. **Pozorování 4 (přenos minus → plus, `PROVEN`, elementární; návrh oponentury).** Minus-porušení v bodě $(K,1)$ s $x=3^p+1$
   dává plus-porušení v bodě $(K+p,1)$ s $W^+=W^-+p$. To vysvětluje pozorování T0050, že plus-porušení bývají delší.
5. **Rozbor (bez štítku).** Heuristicky je (Q_lin) věrohodná. Chybějící krok je stejný jako v T0050: dolní mez pro složitost
   čísel s dlouhým periodickým blokem, která roste s délkou bloku.

**Doporučení.** Je to třetí útok na (Q) (T0047, T0050, T0054) a narazil na stejnou překážku. Podle pravidel smyčky doporučuji
přímé útoky na (Q) a cestu k $X^c$ odložit, dokud nebude nová metoda pro dolní meze. Zbývající podcesty (polynomiální práh,
hlavy s malým defektem) nejsou snazší (Poznámka 5). Teorie polynomů nízkého defektu (Altman, Arias de Reyna) dává
vypočitatelný práh pro jednotlivou hlavu. Stejnoměrnou mez lineární v $\ell$ v přečtených částech nedává (`LITERATURE`,
arXiv:2111.00671v6, Věta 1.18(1)).

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: chceme dokázat, že čísel, která se po vynásobení trojkou zlevní, je hodně, aspoň $X^c$ mezi čísly do $X$.
Cesta k tomu je postavená. Vedle papírových důkazů a jedné převzaté věty (Věta W, Altman) v ní zbývá jediná nedokázaná
hypotéza (Q). Ta říká, že čísla tvaru „prvočíslo, pak dlouhý blok dvojek“ (minus-strana) nebo „prvočíslo, pak dlouhý blok
nul“ (plus-strana, obojí v trojkové soustavě) nejdou levně rozložit na součin.
- Kdybychom (Q) dokázali s lineárním prahem, měli bychom mocninnou dolní mez $X^c$ pro počet nestabilních čísel. V repozitáři
  je zatím jen $\exp(c(\ln\ln X)^2)$ (R-0317, R-0350, R-0351). Literaturu o počtu nestabilních čísel jsme celou neprověřili.
- Kdyby (Q) selhala pro skoro všechna prvočísla a skoro všechna prvočísla byla stabilní, věděli bychom, že cesta je mrtvá.

Ani jedno se nepovedlo. Poznámka 1 omezuje dosah konstrukcí s malým pokrytím. Nevyřazuje všechny možné konstrukce.

## Poznámka 1: co by znamenalo pohřbení (Q_lin)

Negace (Q_lin) zní: pro každé $A_1,B_1$ a každý polynom $q$ existuje nekonečně mnoho $\ell$, pro která je
$$\#\{a\in\mathcal P_\ell:\ a\ \text{nestabilní, nebo (Q)}(a;2,A_1\ell+B_1)\}\ <\ |\mathcal P_\ell|/q(\ell).$$
Plynou z toho dvě věci (obě přímo z definice):
- Podíl nestabilních prvočísel v $\mathcal P_\ell$ je nekonečně často menší než $1/q(\ell)$, pro každý polynom $q$.
  - T0053 našel u 504 914 prvočísel $a\equiv2\pmod3$ u $3^{18}$ aspoň 18,47 % certifikovaně nestabilních (`OBSERVATION`, jedna
    úroveň).
  - Oponentura doplnila úrovně $\ell=8..15$: 16,2–20,3 % s mírně rostoucím trendem (`red-team/rt_power.txt`).
  - Pohřbení by tedy vyžadovalo, aby tento podíl později spadl pod každou polynomiální mez.
- Rodina $\mathcal F$, pro kterou $|\mathcal F\cap\mathcal P_\ell|\le(1-1/q_0(\ell))|\mathcal P_\ell|$ pro nějaký kladný polynom $q_0$ a všechna dost velká $\ell$,
  sama o sobě (Q_lin) nevyvrátí. I kdyby každý její člen selhal, všichni vynechaní mohou splňovat disjunkci.
  Pro $q=2q_0$ by pak požadovaná ostrá nerovnost neplatila na žádné dost velké úrovni.
  - Mezi zde zkoumané příklady patří $a_m$ z T0040, hlavy $a\equiv-1\pmod{3^h}$ z T0048 i dvoublokové hlavy z dat níže.

**Výklad.** Část „nestabilní“ v (Q_lin) dělá z negace tvrzení o hustotě, které konečná data nerozhodují. Jako cesta
k důkazu nepomůže přímo, protože polynomiální podíl nestabilních prvočísel by dal $\#U(3^{\ell+1})\ge3^\ell/\mathrm{poly}(\ell)$
rovnou, bez (Q). Dovoluje ale v důkazu (Q) předpokládat $\Delta(a)=0$ (oponentura, MINOR 4). Rozhodovat má smysl (Q)-část,
klidně jen pro stabilní hlavy:
$$(\mathrm Q_{\mathrm{lin}}^{\mathrm Q}):\ \text{aspoň }|\mathcal P_\ell|/q(\ell)\text{ prvočísel z }\mathcal P_\ell\text{ splňuje (Q)}(a;2,A_1\ell+B_1).$$
Ta implikuje (Q_lin). Práh $c\,\delta(a)$ z návrhu úkolu je lineární v $\ell$, protože $\delta(a)\le C(a)-3\ell\le1{,}76\ell+O(1)$
podle $C(n)\le3\log_2n$ (binární Hornerovo schéma, elementární). Důkaz (Q) pro $W\ge c\,\delta(a)$ by tedy dal (Q_lin) s $A_1\approx1{,}76c$.

## Věta 2: pumpování periodických certifikátů (minus-strana)

Nechť $e\ge1$, $c\ge1$ a $M\ge2$ dělí $c(3^e-1)$. Položme $d=c(3^e-1)/M$. Předpokládejme, že $M\mid a3^{K_0}-c$ pro nějaké
$K_0\ge0$ a že $y_0=(a3^{K_0}-c)/M\ge1$. Pro $t\ge0$ je pak $M\mid a3^{K_0+te}-c$ a
$$y_t:=\frac{a3^{K_0+te}-c}{M}\quad\text{splňuje}\quad y_{t+1}=3^ey_t+d .$$
**Hornerův certifikát** v bodě $K=K_0+te$ je rozklad $Z=M\cdot y_t$ s horní mezí
$$B_t=C(M)+C(y_0)+t\,(3e+C(d))\ \ge\ C(M)+C(y_t).$$

**Věta 2** (`PROVEN`). Je-li $B_t\le3(K_0+te)+C(a)+1$ (certifikát dokazuje porušení (Q⁻), pokud platí podmínky na 3-volné
části), pak
$$t\,C(d)\ \le\ \Delta_{K_0}(a)+C(c)+1\ \le\ \Delta(a)+C(c)+1,\qquad\Delta_{K_0}(a):=C(a)+3K_0-C(a3^{K_0}).$$

*Důkaz.*
- Rekurence: $a3^{K+e}-c=3^e(a3^K-c)+c(3^e-1)$. Vydělením $M$ dostaneme $y_{t+1}=3^ey_t+d$, a odtud indukcí mez $B_t$.
- $a3^{K_0}=My_0+c$, tedy $C(a)+3K_0-\Delta_{K_0}(a)=C(a3^{K_0})\le C(M)+C(y_0)+C(c)$. To je Lemma 3 z T0050 pro $t=0$.
- Dosazením do $B_t\le3K_0+3te+C(a)+1$ vyjde $C(a)+3K_0-\Delta_{K_0}-C(c)+3te+tC(d)\le3K_0+3te+C(a)+1$.
- Nakonec $\Delta_{K_0}(a)\le\Delta(a)$, protože $C(a3^{K_0})-3K_0\ge C_*(a)$. ∎

**Důsledek.** Hornerův certifikát prodlouží úsek o nejvýš $e\,(\Delta(a)+C(c)+1)/C(d)$ číslic za bázi $K_0$. Pro $d=c$ (tj.
$M=3^e-1$) je to nejvýš $e\,(1+(\Delta(a)+1)/C(c))$. Při omezeném $\Delta$ a $c$ jde o pevný počet period.
Věta tedy omezuje počet period, ne délku úseku. Při rostoucím $e$, rostoucí bázi $K_0$ nebo $C(c)$ řádu $\delta(a)$ může $W$
růst. Účinné pumpování ($C(d)$ malé) ale chce $M\approx c3^e$. Pro $e>\ell+1$ je pak $M>a$ a pro pevné $(M,K_0\bmod e,c)$
je na úrovni nejvýš jedna hlava. Takové rodiny jsou řídké (Poznámka 1).

**Co Věta 2 neříká.**
- O bázi $K_0$ a o rozkladu $y_0$ neříká nic. Certifikát v bázi je obecný rozklad.
- Týká se jen Hornerových certifikátů. Optimální zápis $y_t$ může být levnější, protože obsahuje jiné rozklady, odečtení
  malých čísel v cestě a podobně.
- Nalezená dlouhá porušení (Data) takové jiné zápisy používají. Například pro hlavu 10 859 z T0050 vede cesta
  $y=(a3^{19}-1)/2$ přes děliče 2, 3 a 2188.

Kontrola: `pumpcheck.py` (4000 náhodných čísel $a\not\equiv0\pmod3$ z $[3^6,3^9)$, ne nutně prvočísel, $e\le8$, 0,6 s). Vyšlo 4230 porušujících Hornerových certifikátů, z toho
262 s $t\ge1$ (nejvýš $t=3$). Mez nikdy neselhala, 57 případů je těsných (`pumpcheck.txt`).

## Tvrzení 3: střídavá třída (plus-strana)

Lemma 3 z T0050 pro plus-stranu obecně neplatí, protože $a3^\beta=xy-L$ potřebuje odčítání. Pro Hornerovy certifikáty
jedné přirozené třídy analogie platí. Do třídy patří porušení $W^+=23$ u hlavy 10 859 (T0050). To ale leží mimo režim stran
(na plus-straně začíná na $W\ge24$) a hlava je certifikovaně nestabilní, takže pro (Q_lin) nehraje roli.

Nechť $p\ge1$, $q=3^p$ a $a3^j=k(q+1)+1$ pro nějaké $j\ge0$, $k\ge1$. Pak pro $t\ge0$ a $K_t=j+p+2pt$ platí
$$a3^{K_t}+1=(q+1)\,y_t,\qquad y_t=1+qG_t,\qquad G_0=k,\quad G_{t+1}=q^2G_t+(q-1).$$
(Ověření: $a3^{j+p}+1=kq(q+1)+q+1=(q+1)(kq+1)$ a $(q+1)y_{t+1}=q^2(q+1)y_t-q^2+1$.) Hornerův certifikát má mez
$B_t=C(q+1)+1+3p+C(k)+t\,(6p+C(q-1))$.

**Tvrzení 3** (`PROVEN`). Je-li $B_t\le3K_t+C(a)+2$, pak $t\,C(3^p-1)\le\Delta_j(a)+2\le\Delta(a)+2$,
kde $\Delta_j(a)=C(a)+3j-C(a3^j)$.

*Důkaz.* Z $a3^j=k(q+1)+1$ plyne $C(a)+3j-\Delta_j(a)\le C(k)+C(q+1)+1$. Dosazením dostaneme
$B_t\ge3p+C(a)+3j-\Delta_j(a)+t(6p+C(q-1))$. Porovnání s $3K_t+C(a)+2=3j+3p+6pt+C(a)+2$ dává tvrzení. ∎

Protože $C(3^p-1)\ge3\log_3(3^p-1)>3p-1$, je pro $p\ge2$ a $\Delta(a)\le2$ vždy $t=0$. Střídavá periodicita tedy porušení
neprodlouží vůbec. Porušení u 10 859 ($p=7$, $k=134$, $j=3$, $t=1$) má proto levnější zápis než Hornerův. Kofaktor je
$y_1=134\cdot3^{21}+3^{14}-3^7+1$.

## Pozorování 4: přenos minus → plus (navrhla oponentura)

**Pozorování 4** (`PROVEN`, elementární). Nechť $a3^K-1=(3^p+1)\,r$ je porušení (Q⁻) v bodě $(K,1)$, tj.
$C(3^p+1)+C(r)\le3K+C(a)+1$. Pak $a3^{K+p}+1=(3^p+1)(3^pr+1)$ je porušení (Q⁺) v bodě $(K+p,1)$ a $W^+=W^-+p$.

*Důkaz.* $a3^{K+p}+1=3^p\bigl((3^p+1)r+1\bigr)+1=(3^p+1)(3^pr+1)$. Dále $C(3^pr+1)\le3p+C(r)+1$, takže
$C(3^p+1)+C(3^pr+1)\le3(K+p)+C(a)+2<3(K+p)+C(a)+3$. Číslo $3^p+1$ není dělitelné třemi a je $\equiv1\pmod3$, tedy různé od $a$
a od 1, a $3^p+1\le3^pr+1$. Délky jsou $W^-=K-1$ a $W^+=K+p-1$. ∎

U hlavy 10 859 je porušení $W^+=23$ přesně posun minus-porušení $K=17$, $W=16$ ($M=2188=3^7+1$) o $p=7$ (`red-team/rt_chain.txt`).
To vysvětluje pozorování T0050, že plus-porušení bývají asi o 5 delší. Do režimu stran plus-strany se takový posun dostane
jen při velkém $p$.

## Data: zpětné hledání (předregistrováno)

**Metoda** (`revsearch.py`, `PREREG.md`):
- Levný dělitel $M$ je součin malého $s\le20$ a nejvýš dvou bloků $3^e\pm1$, $(3^e\pm1)/2,4,8$ s $e\le36$. Bereme jen $M$
  s defektem horní meze $\le6$; takových $M$ je 35 040.
- Pro každé $M$ a $K$ se dopočtou hlavy $a$ v příslušné zbytkové třídě.
- Porušení se certifikuje mezí $C_{ub}(M)+C(r)<3K+C(a)+2$ (resp. $+3$) s přesnými $C(r)$ a $C(a)$ z tabulky EXP-0011.
- Hledají se jen úseky s $W\ge\ell+1$.
- Běh pro $\ell=8..15$ trval 52 s.

**Výsledky** (`revsearch_l8_15.txt`; podíl = část prvočísel $a\equiv2\pmod3$ úrovně s certifikovaným porušením):

| $\ell$ | hlav | max $W$ (−/+) | max $W/\ell$ (−/+) | podíl $W\ge\ell+1$ (−/+) | podíl $W\ge1{,}5\ell$ (−/+) | podíl $W\ge2\ell$ (−/+) | hlav v režimu stran (−) |
|---|---|---|---|---|---|---|---|
| 8 | 690 | 18 / 17 | 2,25 / 2,12 | 0,320 / 0,725 | 0,077 / 0,235 | 0,0101 / 0,0043 | 52 |
| 9 | 1 879 | 17 / 18 | 1,89 / 2,00 | 0,202 / 0,575 | 0,008 / 0,032 | 0 / 0,0005 | 34 |
| 10 | 5 082 | 18 / 18 | 1,80 / 1,80 | 0,079 / 0,300 | 0,003 / 0,008 | 0 / 0 | 41 |
| 11 | 13 908 | 18 / 18 | 1,64 / 1,64 | 0,029 / 0,083 | 1,4·10⁻⁴ / 4,3·10⁻⁴ | 0 / 0 | 17 |
| 12 | 38 449 | 20 / 19 | 1,67 / 1,58 | 0,005 / 0,019 | 8·10⁻⁵ / 5·10⁻⁵ | 0 / 0 | 14 |
| 13 | 106 819 | 19 / 21 | 1,46 / 1,62 | 9·10⁻⁴ / 0,003 | 0 / 2·10⁻⁵ | 0 / 0 | 3 |
| 14 | 298 507 | 19 / 20 | 1,36 / 1,43 | 1,4·10⁻⁴ / 7,5·10⁻⁴ | 0 / 0 | 0 / 0 | 1 |
| 15 | 838 056 | 19 / 21 | 1,27 / 1,40 | 4·10⁻⁵ / 1,2·10⁻⁴ | 0 / 0 | 0 / 0 | 1 |

**Předpovědi.** Vyhodnocení je aritmeticky správné, předpovědi ale neměly sílu. Počty kandidátů v oknech spočetla
oponentura (`red-team/rt_power.txt`).
- P1 platí: max $W/\ell$ na úrovních 12–15 (1,67 / 1,62) nepřesáhl úrovně 8–11 (2,25 / 2,12). Max $W$ ale stojí na 17–21
  kvůli pokrytí, takže $\max W/\ell$ klesá mechanicky.
- P2 je netestovatelná. V okně $W\ge2\ell$ nebyl pro $\ell\ge12$ vyhodnocen ani jeden kandidát; pro $\ell=8..11$ jich bylo
  1099, 293, 52 a 4 (minus).
- P3 je netestovatelná. V okně $W\ge3{,}5\ell+4$ nebyl vyhodnocen žádný kandidát na žádné úrovni.
- P4 je netestovatelná. V okně plus-strany v režimu stran nebyl vyhodnocen žádný kandidát.
- Je to stejná vada jako v T0050 (MAJOR 1 tamní oponentury). Předpovědi nic nedokládají.

**Post-hoc rozbor** (`posthoc.py`, `posthoc_l8_15.txt`; nepředregistrováno):
- Na každé úrovni má nejdelší porušení kofaktor $r$ s $\log_3r\in[16{,}5;\,20{,}1]$, většinou u hranice tabulky
  $\log_3(4\cdot10^9)=20{,}2$.
- Absolutní maximum $W$ stojí kolem 18–21 a počty hlav s pevným $W\ge16$ s $\ell$ neklesají (minus: 7, 4, 10, 8, 14, 9, 17, 35).
- Pokles $\max W/\ell$ a podílů s $\ell$ je proto hlavně artefakt pokrytí. Potvrzení P1 a P2 je slabé, jak předregistrace
  předpokládala.
- Nejlepší porušení mají strukturované hlavy a děliče. Například $a=6803$ (minus, $W=18$) má $M=3280=(3^8-1)/2$ a hlava
  $a=4373=2\cdot3^7-1$ z pilotu je dvoubloková.
- Hlava 6803 je ale certifikovaně nestabilní a má $s(b)=2$, takže do $\mathcal P_\ell$ nepatří. Relevantní příklady (v $\mathcal P_\ell$,
  pokles nenalezen) jsou $a=133\,103$ ($\ell=10$, $W=18$) a $a=42\,515\,441$ ($\ell=15$, $W=19$, $M=(3^{24}-1)/6643$).

**Režim stran a stabilita** (oponentura, `red-team/rt_sr.txt`; minus-strana, plus-strana nemá v režimu stran nic):

| $\ell$ | hlav s porušením | z nich nestabilních | $s(b)\le2$ | relevantních | max $W$ relevantních |
|---|---|---|---|---|---|
| 8 | 52 | 37 | 4 | 13 | 15 |
| 9 | 34 | 18 | 3 | 13 | 16 |
| 10 | 41 | 21 | 0 | 20 | 18 |
| 11 | 17 | 7 | 1 | 9 | 16 |
| 12 | 14 | 10 | 2 | 3 | 17 |
| 13 | 3 | 1 | 2 | 0 | – |
| 14 | 1 | 1 | 0 | 0 | – |
| 15 | 1 | 0 | 0 | 1 | 19 |

**Štítky.**
- Všech 176 porušení v režimu stran je `COMPUTATIONALLY VERIFIED`. Výraz $(\mathrm{expr}(M))\cdot(\mathrm{expr}(r))$ z optimálních
  tabulkových výrazů prošel přísným parserem `algorithms/expression.py` (hodnota i počet jedniček) a pozměněná kopie byla
  zamítnuta (`certify_sr.py`, `certify_sr.txt`). Devět případů certifikovala nezávisle oponentura (`red-team/rt_certify.txt`).
- Ostatní porušení (mimo režim stran) stojí na součtu $C_{ub}(M)+C(r)$ s přesným $C(r)$ z tabulky, bez parseru, jedna
  implementace. Slouží jen pro podíly v tabulce; pro (Q) nehrají roli.
- Podíly jsou dolní meze na podíl porušujících hlav, `COMPUTATIONALLY VERIFIED` pro danou metodu.
- Trendy jsou `OBSERVATION` a kvůli pokrytí skoro bez síly.
- Čísla v tabulce nepotvrzují, že by kterákoli hlava (Q) splňovala.

## Rozbor: kde konstrukce selže (heuristika, bez štítku)

Dlouhé porušení u hlavy $a$ potřebuje rozklad $a3^K-c=xy$ s $\delta(x)+\delta(y)\le\delta(a)+2$. Podle Lemmatu 3 z T0050 je
k dispozici nejvýš $\Delta(a)+C(c)+2$ jednotek „rezervy“ a ta na délce úseku nezávisí.
- **Periodické mechanismy** spotřebují aspoň $C(d)\ge1$ rezervy za každou periodu (Věta 2, Tvrzení 3). Pevná perioda tedy
  $W\to\infty$ nedá; dlouhé periody dávají jen řídké rodiny (Věta 2, dovětek).
- **Neperiodické shody:** levný dělitel $M\approx3^{K+\ell-\rho}$ a kofaktor $r\approx3^\rho$ s malým defektem.
  - Pro pevné $(M,K,c)$ je přípustná jen jedna zbytková třída hlav modulo $M$, tedy podíl asi $1/M\approx3^{\rho-K-\ell}$
    hlav úrovně $\ell$.
  - Podíl hlav s porušením délky $W$ je proto zhruba $3^{-W}\sum_\rho N_{\rm levné}\,3^{\rho-\ell}\,P_\rho$. Zde $P_\rho$ je
    pravděpodobnost, že kofaktor délky $\rho$ má defekt $\le\delta(a)+2-\delta(M)$.
  - Pro $\rho\le\ell$ je $P_\rho\approx1$. Pro $\rho>\ell$ rozhodují velké odchylky rozdělení defektu. Ty mohou dát faktor
    $e^{\lambda\ell}$, takže typický práh vychází $W^*\approx(\lambda/\ln3)\ell+O(\log\ell)$, tedy lineární.
  - Hodnotu $\lambda$ neznáme. Data ji změřit nemohou, protože kofaktory jsou omezené tabulkou.
- **Závěr heuristiky.** (Q_lin) je věrohodná s nějakým $A_1$. Pohřbení by naopak vyžadovalo, aby přebytek ceny rozkladů
  s $W$ nerostl u skoro všech stabilních hlav. Lemma 3 to nezakazuje, protože omezuje jen to, o kolik může rozklad podlézt.
  Proti mluví jen vzácnost shod. (Opraveno podle oponentury, MINOR 6.)
- **Kde konstrukce selže přesně.** Zkoumané Hornerovy certifikáty platí za periodu. Neperiodické shody jsou vzácné.
  Převod na důkaz by potřeboval stejnoměrnou dolní mez typu „přebytek roste s délkou bloku“, tedy funkci $g(W)\to\infty$
  z Lemmatu 3 v T0050. Pro obecné zápisy (s odčítáním malých čísel v cestě a s děliči mimo periodu) ji neumíme. Digitální
  metody (Věta W, Lemma 2⁻) dávají jen $g(W)\approx\log_2W$, odtud exponenciální práh z T0050.

## Oponentura

Nezávislá AI v novém kontextu (stejný model), fáze 1 naslepo (`red-team/phase1.md`), fáze 2 s README (`red-team/phase2.md`).
Verdikt „správně s opravami“, žádný BLOCKER. Ověřila Poznámku 1, Větu 2, Tvrzení 3 a přesnou reprodukci dat (stejné SHA-256).
Devět porušení certifikovala znovu přísným parserem.

| # | závažnost | nález | jak vyřešeno |
|---|---|---|---|
| 1 | MAJOR | data neodlišují relevantní hlavy: plus-strana nemá nic v režimu stran, polovina minus-porušitelů je nestabilní, hlavní příklady jsou nestabilní | tabulka „Režim stran a stabilita“, nové příklady 133 103 a 42 515 441, Verdikt 3 |
| 2 | MAJOR | P2–P4 neměly v okně žádný bod | předpovědi přeznačeny jako netestovatelné, počty bodů doplněny |
| 3 | MAJOR | Věta 2 omezuje počet period, ne $W$ | dovětek k Větě 2 a Verdikt 2: růst přes dlouhou periodu je možný, ale dává řídké rodiny |
| 4 | MINOR | disjunkce „nestabilní“ dovoluje předpokládat $\Delta=0$ | Poznámka 1 a Verdikt 1 upraveny |
| 5 | MINOR | „vždy $\log_3r\approx19{,}5$–$20{,}1$“ neplatí | opraveno na „většinou u hranice“, doplněn počet vyhodnocených kandidátů |
| 6 | MINOR | věta „pohřbení vyžaduje růst rezervy“ je obráceně | opraveno v Rozboru |
| 7 | MINOR | porušení neprošla parserem | všech 176 v režimu stran prošlo parserem (`certify_sr.py`) |
| 8 | MINOR | obálka $4\delta+0{,}16$ z T0050 překročena | Verdikt 3: práh $O(\delta)$ pro všechny hlavy nepravděpodobný, $O(\ell)$ ne |
| 9 | MINOR | bod 3 zadání chybí | Poznámka 5 |
| 10 | MINOR | novostní jazyk | oddíl „Proč“ přepsán |
| 11 | NIT | Tvrzení 3: definice $\Delta_j$, jen Hornerovy certifikáty, 10 859 mimo režim stran | doplněno |
| 12 | NIT | přenos minus → plus | Pozorování 4 |
| 13 | NIT | „18–21“ místo „17–21“; pumpcheck běží na náhodných číslech, 0,6 s | opraveno |
| 14 | NIT | PREREG odkazuje na „Tvrzení 1“ a `viol_l8_15.json`; v (Q⁻) chybí $2\le x\le y$ | (Q⁻) doplněno; PREREG se jako předregistrace nemění: jeho „Tvrzení 1“ je Poznámka 1, jeho `viol_l8_15.json` je `viol.json` |
| 15 | NIT | oddíl „Proč“: „jediný dílek“, plus-strana jsou bloky nul | opraveno |
| 16 | proced. | záznamy v RESULTS, logu a RQ chyběly | doplněny v commitu s oponenturou (R-0392) |

## Poznámka 5: zbývající cesty (bod 3 zadání)

Zadání se ptá, kterou ze zbývajících cest zkusit, například $\exp(c(\log X)^{1/e})$ z prahu $A_1\ell^e+B_1$.
- **Polynomiální práh pro typické hlavy** naráží na stejnou překážku. Průměrný defekt prvočísel $a\equiv2\pmod3$ roste zhruba
  o 0,33 na úroveň: 4,42 při $\ell=8$ a 8,08 při $\ell=19$ (`deltaprime.txt`, 3000 prvočísel na úroveň, `OBSERVATION`). Práh
  $2^{\delta(a)+2\psi(\delta(a)+2)+2}$, který máme zdarma (T0050 Tvrzení 1), je tedy pro typickou hlavu exponenciální v $\ell$.
  Polynomiální práh by potřeboval přebytek $g(W)\gtrsim W^{1/e}$. Ciferné metody (Věta W, Lemma 2⁻) dávají jen $g(W)\approx\log_2W$.
- **Hlavy s malým defektem** (heuristika, bez štítku). Pro $\delta(a)\lesssim e\log_2\ell$ je zdarma dostupný práh zhruba
  polynomiální v $\ell$. Takové hlavy jsou ale řídké. Podle věty o pokrytí (Altman, `LITERATURE`, arXiv:1603.06122, Věta 1.3)
  leží čísla s defektem pod $r$ v hodnotách konečně mnoha polynomů v mocninách trojky. Cesta tedy nejspíš vrací jen řád
  $\exp(c(\ln\ln X)^2)$, jaký už dávají R-0317, R-0350 a R-0351, které takové řídké hlavy používají. Přesný počet (velikost
  pokrývajících množin pro rostoucí $r$) neznáme.
- **Literatura** (`LITERATURE`, arXiv:2111.00671v6, Věta 1.18(1), čteno jen v úvodu). Altman a Arias de Reyna dokazují pro
  stabilní $a$, že $C((a3^k+1)3^m)=C(a)+3k+3m+1$ pro všechna $k\ge K$, kde $K$ je algoritmicky vypočitatelné. Podle poznámky za
  Větou 1.20 se věta na případy „o 2 vedle“ rozšířit nedá. Metoda polynomů nízkého defektu tedy dává vypočitatelný práh pro
  jednotlivou hlavu a jen pro $+1$. Stejnoměrnou závislost na $a$ (lineární v $\ell$), kterou (Q_lin) potřebuje, v přečtených
  částech nedává.

Žádná ze zbývajících podcest není s dnešními nástroji snazší. Doporučení proto zní odložit (Q) jako celek, ne přejít na
polynomiální práh.

## Jak reprodukovat

Větev `research/loop`, adresář `research/atlas2/T0054-Qlin/`, Python 3.13, tabulka EXP-0011 (`cost.bin`, 4·10⁹ bajtů):
```
python3 revsearch.py <cost.bin> 6 7 30 20 6 > pilot_l6_7.txt                     # 14 s (pilot)
python3 revsearch.py <cost.bin> 8 15 36 20 6 viol.json > revsearch_l8_15.txt     # 52 s, 1 jádro, < 1 GB
python3 posthoc.py viol.json > posthoc_l8_15.txt                                 # < 1 s
python3 pumpcheck.py <cost.bin> 4000 54 > pumpcheck.txt                          # 0,6 s
python3 certify_sr.py <cost.bin> <kořen repozitáře> viol.json > certify_sr.txt   # 0,6 s, parser
python3 deltaprime.py <cost.bin> 3000 7 > deltaprime.txt                          # < 1 min
```
Příkazy oponentury jsou v `red-team/phase2.md`.
`viol.json` (1,4 MB) není v repozitáři. Jeho SHA-256 je `ec01c7ac0ec32c40463b73559639dd7246d09744ca0e71785bc3617056f1ca7f` a je
deterministický. Skripty importují `qlib.py` a `ub.py` z `T0050-Q-long/`.

## Co ověřeno a co ne

- Ověřeno:
  - Věta 2, Tvrzení 3 a Pozorování 4: krátké ruční důkazy. První dva zkontrolovala oponentura řádek po řádku, Věta 2 má
    i numerickou kontrolu.
  - Poznámka 1: plyne z definice (oponentura souhlasí).
  - Porušení v režimu stran: všech 176 prošlo přísným parserem. Reprodukci dat oponentura potvrdila (stejné SHA-256).
- Neověřeno:
  - (Q_lin) ani (Q_lin^Q). Žádná hlava v tomto úkolu nemá dokázané (Q) pro všechna dlouhá $W$.
  - Heuristika v Rozboru (hodnota $\lambda$) a v Poznámce 5.
  - Altman a Arias de Reyna (arXiv:2111.00671v6): čten jen úvod (Věta 1.18(1), poznámka za Větou 1.20) přes fetch. Zbytek článku
    a jeho případné explicitní meze pro $K$ nečteny. Altman 2016 (arXiv:1603.06122): čtena Věta 1.3 a 1.5 v úvodu.
- V Leanu nic. Věta 2 by šla formalizovat snadno, ale cenu nemá, protože se týká jen jedné třídy certifikátů.

## Návrh dalšího kroku

1. **Odložit (Q).** Podle pravidla „dvakrát stejná překážka bez nové metody“ přerušit cestu k $X^c$ přes (Q). Shrnutí
   překážky: chybí stejnoměrná dolní mez $g(W)\to\infty$ pro přebytek ceny rozkladů čísla $a3^K-c$.
2. **Nová metoda (četba, ne výpočet):** Altman a Arias de Reyna dávají vypočitatelné $K$ pro jednotlivou hlavu, jen pro $+1$
   (Věta 1.18(1)). Zbývá přečíst důkaz a zjistit, zda z něj jde vyčíst explicitní mez pro $K$, stejnoměrnou v $a$, a zda
   jde přenést na $-1$ a na obecné $c$. Lineární mez v $\ell$ by dala (Q⁻) s lineárním prahem pro stabilní hlavy.
3. **Přesměrovat úsilí** na T0049-self (amortizace výpůjček), kde překážka je jiného typu. T0055 (Lean) je hotový.
