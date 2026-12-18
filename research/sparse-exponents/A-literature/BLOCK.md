# Od dělení podle zbytku k jedinému pevnému základu

## Lemma B · existence levného bloku

Nechť $A(q)=C(2^q-1)-2q$, $q\ge1$. Existuje pevné $D$ s prvočiniteli $2,3,5,7$ a funkce $w_D$ na jeho cifrách, pro něž

$$
 A(Dq+r)\le A(q)+w_D(r)\quad(q\ge1,\ 0\le r<D),
 \qquad
 \frac{\sum_{r=0}^{D-1}w_D(r)}{D\log_2D}<\frac{1329}{1000}. \tag{B}
$$

**Evidence.** Stromy, převod konečné nerovnosti na (B) a odhady chyb mají níže úplný důkaz (`PROVEN`). Jediným výpočetním vstupem je (2) pro 20 160 stavů (`COMPUTATIONALLY VERIFIED`). Základ $D$ v (B) je mnohem větší než počet stavů. Jeho cifry se neenumerují.

### 1. Cena jednoho dělení

Pro $p\in P=\{2,3,5,7\}$ označme $R_p(x)=1+x+\cdots+x^{p-1}$. Užijeme tyto konkrétní stromy.

| $p$ | Zápis $R_p(x)$ | Přidané jedničky $a_p$ mimo kopie $x$ |
|---|---|---:|
| 2 | $1+x$ | 1 |
| 3 | $1+x(1+x)$ | 2 |
| 5 | $1+x(1+x)(1+x^2)$ | 3 |
| 7 | $1+x(1+x(1+x))(1+x^3)$ | 4 |

Každé $x^j$ v tabulce je součin $j$ samostatných kopií $x$. Po roznásobení posledního řádku obsahuje závorka $R_3(x)(1+x^3)$ stupně 0 až 5 právě jednou. Ve všech řádcích je celkem $p-1$ kopií $x$. Za $x$ dosaďme vlastní součin $q$ dvojic $(1+1)$. Zápis $M_q R_p(2^q)$ pro $M_{pq}=2^{pq}-1$ stojí proti stromu $M_q$ navíc $2q(p-1)+a_p$. Následník $M_{m+1}=(1+1)M_m+1$ přidá tři listy. Máme tedy

$$
 A(pq+d)\le A(q)+a_p+d,\qquad 0\le d<p. \tag{1}
$$

Pro každý součin $D$ těchto prvočísel definujme $w_D(r)$ jako **minimum ceny konstrukce** přes permutace jeho prvočinitelů s násobnostmi. Začíná se zbytkem $r$. Při dělení $p$ zaplatíme $a_p+(r\bmod p)$ a nahradíme $r$ dolní celou částí $r/p$. Končíme po spotřebování všech činitelů. Pokud aktuální index je $D'q+r'$ a $p\mid D'$, přejde na $(D'/p)q+\lfloor r'/p\rfloor$. Proto všechny skutečné indexy zůstávají kladné, i když pomocný zbytek klesne na nulu. Obrácením kroků a použitím (1) dostáváme první část (B). Nevyžaduje se sdílení podstromů.

### 2. Kontrolovatelná lokální nerovnost

Položme $M=20160=2^6 3^2\cdot5\cdot7$, $S=10000$. Pro každý stav $0\le x<M$ máme jeden dělitel $p=p(x)\in P$ a celočíselný potenciál $h(x)$. Následující stavy jsou

$$
 y_j(x,p)=\left\lfloor\frac{x+Mj}{p}\right\rfloor,\quad 0\le j<p.
$$

Položme $L_p=\lfloor\log_2(p^{13300})\rfloor$. V pořadí tabulky mají hodnoty $13300,21080,30881,37337$. Ověřená nerovnost pro **každé** $x$ je

$$
 p\,[S(a_p+(x\bmod p))-L_p-h(x)]
       +\sum_{j=0}^{p-1}h(y_j(x,p))\le -31p. \tag{2}
$$

Kandidáta lze reprodukovat bez velkého datového souboru. Začněme $h_0=0$ a opakujme

$$
 h_{i+1}(x)=\min_{p\in P}
 \left[S(a_p+(x\bmod p))-L_p+
 \left\lfloor p^{-1}\sum_{j<p}h_i(y_j(x,p))\right\rfloor\right].
$$

Vezměme $h=h_{29}$ a nejmenší minimalizující $p$ při výpočtu $h_{30}$. Zaokrouhlení dolů včetně záporných čísel je jen při návrhu. [certificate.py](certificate.py) přepočítá (2) bez zaokrouhlení a bez minimalizace. Maximum levé strany po vynásobení $210/p$ je $-6615$. Poprvé nastává ve stavu $10146$ a leží pod požadovanou mezí $-6510$. Rozsah $h$ je od $-28668$ do $45987$. Stačí libovolná tabulka splňující (2) a tento rozsah, bez předpokladu optimality nebo konvergence iterace.

Nechť řetězec $X_i$ přejde ze stavu $x$ rovnoměrně na uvedených $p(x)$ následníků. Označme $H=h/S$, $\lambda=1329/1000$ a

$$
 g(x)=a_{p(x)}+(x\bmod p(x))-\lambda\log_2p(x).
$$

Protože $L_p/S\le1{,}33\log_2p$ a $\log_2p<3$, dostáváme z (2)

$$
 g(x)+\mathbb E[H(X_{i+1})\mid X_i=x]-H(x)
 \le -31/10000+0{,}001\log_2p\le-1/10000.
$$

Sečtením a využitím rozpětí $H$ pod 8 pro libovolný počáteční zákon platí

$$
 \mathbb E\sum_{i<t}g(X_i)\le -t/10000+8. \tag{3}
$$

Zatím jde o abstraktní řetězec. Zvláště by nebylo oprávněné vybrat $k$ s pevnou vahou a prohlásit jeho podíly za tento řetězec.

### 3. Kolik kopií každého prvočinitele připravit

Označme přechodovou matici $Q$. Vždy lze volit $j=0$, a tedy přejít z $x$ na $\lfloor x/p(x)\rfloor\le x/2$. Tak se za 15 kroků z každého stavu dostaneme do nuly s pravděpodobností alespoň $\beta=7^{-15}$, včetně případného setrvání v nule. Každý řádek $Q^{15}$ tedy obsahuje společnou část $\beta$ v nule. Po jejím odečtení a normalizaci zůstává stochastická matice. Proto $Q^{15}$ zkracuje vzdálenost v totální variaci alespoň na faktor $1-\beta$. Násobení stochastickou maticí samo vzdálenost nezvyšuje, přímo z trojúhelníkové nerovnosti pro polovinu normy $\ell^1$.

Stacionární zákon $\pi$ existuje jako limita vybrané podposloupnosti průměrů prvních $m$ zákonů, protože jejich posun o jeden krok je změní nejvýše o $1/m$ v totální variaci. Je jednoznačný kontrakcí. Pro libovolnou množinu stavů $E$ tedy

$$
 |Q^j(x,E)-\pi(E)|\le(1-\beta)^{\lfloor j/15\rfloor},
 \qquad B_0:=\sum_{j\ge0}(1-\beta)^{\lfloor j/15\rfloor}=15/\beta.
$$

Pišme $\pi_p=\pi\{x:p(x)=p\}$ a $N_p=\#\{0\le i<t:p(X_i)=p\}$. Pro každý počáteční zákon máme

$$
 \mathbb E(N_p-t\pi_p)^2\le t(1+2B_0).
$$

Skutečně, po roznásobení jsou diagonální členy nejvýše jedna. Pro $i<j$ podmiňme na $X_i$. Druhý centrovaný indikátor má podmíněný průměr v absolutní hodnotě nejvýše $(1-\beta)^{\lfloor(j-i)/15\rfloor}$, první je omezen jedničkou. Sečtení dává tvrzení.

Vezměme celé $u\ge1$, $t=u^3$, $b_p=\lceil t\pi_p+u^2\rceil$ a

$$
 D=M\prod_{p\in P}p^{b_p}.
$$

Z posledního odhadu a sjednocení přes čtyři dělitele plyne

$$
 \Pr(\exists p:N_p>b_p)\le4(1+2B_0)/u. \tag{4}
$$

Navíc $t\le\sum b_p\le t+4u^2+4$. Volba $D$ je deterministická. Stacionární zákon je určen konečným racionálním systémem $\pi Q=\pi,\ \sum\pi(x)=1$ a nezávisí na budoucím vstupu.

### 4. Přesná simulace uvnitř jedné cifry

Zvolme $r$ rovnoměrně v $[0,D)$ mezi celými čísly. Zpočátku $r=x+Mz$, kde $x$ je rovnoměrný stav a podmíněně na něm je $z$ rovnoměrné v $[0,D/M)$. Prvních $t$ dělení chceme volit podle $p(x)$, vždy do vyčerpání dostupné kvóty $b_p$. Činitele samotného $M$ prozatím necháme stranou.

Po každé dosavadní povolené historii stavů platí tentýž popis s aktuálním zbytkem $x+Mz$ a délkou rozsahu $z$ rovnou součinu zbývajících kvótových činitelů. Pokud ještě smíme zvolit $p=p(x)$, je tato délka dělitelná $p$. Rozklad $z=pz'+j$ proto dává nezávislé rovnoměrné $j$ a $z'$ v příslušných rozsazích a

$$
 \left\lfloor (x+Mz)/p\right\rfloor = y_j(x,p)+Mz'.
$$

Hodnoty $y_j$ leží v $[0,M)$ a jsou různé. Cena závisí jen na $x$, protože $p\mid M$. Tím je indukce po celé historii prokázána a řetězec s rovnoměrným začátkem lze s děleními ztotožnit až do prvního pokusu o překročení kvóty. Poté lze abstraktní řetězec dokončit zvlášť. Neúspěch nastane právě tehdy, když v něm některé $N_p>b_p$, protože počty neklesají.

Při úspěchu doplníme po $t$ krocích všechny zbývající faktory včetně $M$ v libovolném pevném pořadí. Při neúspěchu je možno použít od začátku jakékoli pevné pořadí všech faktorů $D$. Oba návody jsou přípustné pro $w_D$. Skutečný dělitel vždy vybíráme jen podle cifry a stavu kvót.

### 5. Rezerva po doplnění

Od ceny každého kroku odečtěme $\lambda\log_2p$. Součet odečtených hodnot je vždy $\lambda\log_2D$. Absolutní hodnota jednoho rozdílu je nejvýše 10, i při libovolném pořadí faktorů. Celkový počet faktorů včetně deseti z $M$ je nejvýše $t+4u^2+14$.

Na úspěchu stojí doplnění nad rámec $\sum_{i<t} g(X_i)$ nejvýše $10(4u^2+14)$. Na neúspěchu je rozdíl proti téže náhodné sumě shora omezen $10(2t+4u^2+14)$. Tím se vyhneme použití nepodmíněného průměru (3) na vybrané úspěšné dráhy. Z (3) a (4) dostáváme

$$
\begin{aligned}
 \mathbb E w_D(r)-\lambda\log_2D
 &\le -t/10000+8+10(4u^2+14)\\
 &\quad +10(2t+4u^2+14)\,4(1+2B_0)/u.
\end{aligned}
$$

Poměr kladných členů k $t=u^3$ je nejvýše $988(1+2B_0)/u$. Stačí například jednou provždy zvolit $u=10^9(1+2B_0)$. Tím je pravá strana záporná a (B) dokázáno. Explicitní volba ukazuje pořadí kvantifikátorů. Základ se fixuje před limitem v délce exponentu a nemusí být prakticky vyčíslitelný pro běžné vstupy.
