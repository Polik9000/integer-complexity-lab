# D1 · Nezávislá rekonstrukce důkazů

Kontroluji [revizi 48f5a47](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). Čísla (1)–(8) patří [PATTERNS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md). Důkazy níže jsou matematické, se stavem `PROVEN` v uvedených mezích. Kde přidávám vlastní mez nebo odvození, výslovně to uvádím. [ISSUES.md](ISSUES.md) rozlišuje platnost původní argumentace od navržených doplnění.

## 1. Přesná úloha a základní odhady

Výrazy jsou konečné binární stromy, list je jednička, vnitřní operace jsou sčítání a násobení. Cena je počet listů včetně všech opakování. $P=C$ dovoluje obě operace bez omezení, $P=I$ u každého součtu požaduje alespoň jeden operand hodnoty 1. Pokud by v optimálním stromu existoval levnější podstrom stejné hodnoty, jeho dosazení by zlevnilo celek bez porušení pravidel. Součin s jedničkou nikdy není optimální. Těsný kořen znamená operaci dosahující minima, dvojici operandů bereme bez pořadí.

Pišme $s=s_3$, $s(0)=0$, $\delta_P(x)=P(x)-3\log_3 x$, $e=2-3\log_3 2=\log_3(9/8)>0$. Záznam $P_*$ dále vždy označuje stabilní cenu ve stejné gramatice.

**Logaritmická mez.** Indukcí přes optimální stromy $n\le3^{P(n)/3}$. Násobení zachovává odhad, u součtu $x+y$ pro $2\le x\le y$ stačí $x+y\le xy$. U $1+y$ pro $y\ge3$ stačí $(1+y)/y\le4/3<3^{1/3}$. Zbývají přímo ceny $1,2,3$ na prvních třech číslech. Proto $P(3^j)=3j$ pro $j\ge1$.

Pro $j\in\mathbb Z_{\ge0}$ definujme $L^P_j(n)=P(3^j n)-3j$. Jde o nerostoucí celá čísla zdola omezená $3\log_3 n$. Minimum $P_*(n)$ je dosaženo, jeho první index $K_P(n)$ je právě první $j$, pro které je $3^j n$ stabilní. Přitom

$$
P_*(3^r n)=P_*(n)+3r,\qquad P_*(xy)\le P_*(x)+P_*(y).
$$

První vztah plyne vynecháním konečného začátku, druhý vynásobením dvou minimalizujících násobků. Zvlášť $P_*(1)=0$, $P(1)=1$, $K_P(1)=1$. Pro $P=C$ vynechám horní či dolní index $P$. Úspora je $\Delta(n)=L_0(n)-\min_j L_j(n)$. Přesně platí

$$
d_j=L_{j-1}(n)-L_j(n)=\delta_C(3^{j-1}n)-\delta_C(3^j n),\quad
\Delta(n)=\sum_{j\ge1}d_j,\quad K(n)=\max(\{0\}\cup\{j:d_j>0\}).
$$

Tím je nutná polovina E hotova. Stačí realizovat každý konečný seznam kladných úspor s předepsanými kladnými čekáními a vynutit konstantní nekonečný konec.

**Dvě různé meze pro váhu.** Přenesení tří stejných mocnin na jednu vyšší sníží váhu o dvě. Tudíž $s(x+y)\le s(x)+s(y)$, $s(xy)\le s(x)s(y)$ a $s(3^r x)=s(x)$. Dále $s(n)\le P(n)$, s rovností jen v 1 a 2. Pro délku $m\ge4$ je $2m<3(m-1)$, pro $m=3$ by rovnost vyžadovala $n=9$ a $s(n)=6$ zároveň. Délka 2 se vyřeší zvlášť pro 3 a 4, od 5 do 8 je cena alespoň 5.

Klíčový silnější odhad je

$$
s(n)\le 2^{\delta_P(n)/e}.
$$

Indukce u těsného součinu plyne ze součtu defektů. U těsného součtu $n=x+y\ge4$, $x\le y$, je
$\delta_P(n)-\delta_P(y)=P(x)-3\log_3(1+x/y)$.
Pro $x=1$ je rozdíl nejméně $1-3\log_3(4/3)=2e$ a stačí $s(n)\le 2s(y)$. Pro $x\ge2$ je rozdíl nejméně $e$. Také rozdíl vůči $\delta_P(x)$ je nejméně $e$, při $x=y=2$ přesně $e$, jinak alespoň $3\log_3(xy/(x+y))\ge3\log_3(6/5)>e$. Každý člen $s(x),s(y)$ je tedy nejvýše polovinou požadované meze. Základy 1, 2, 3 platí přímo. Stejná indukce dává $\delta_P(n)\ge e$ mimo kladné mocniny 3 včetně zvláštní hodnoty $\delta_P(1)=1$. Aplikace na minimalizující násobek dává i

$$
s(n)\le 2^{(P_*(n)-3\log_3 n)/e}.
$$

U každého těsného součtu $x\le y$ platí $xy\le3^{P(n)/3}$ a $y\ge n/2$, tedy $x\le 2\cdot 3^{\delta_P(n)/3}$. Tento odhad zahrnuje i všechny shody cen.

## 2. Jednotný index stabilizace

Nechť $\delta_P(n)\le D_0$, kde $D_0\ge0$. Položme

$$
M=\lceil 2^{D_0/e}\rceil,\quad T=\lceil 2\cdot3^{D_0/3}\rceil,\quad
B=\lceil\log_3 T\rceil,\quad V=\lfloor D_0/e\rfloor(B+M+1).
$$

Tvrdím $K_P(n)\le V$. Je-li $K=K_P(n)>0$, vezměme $m=3^K n$. Platí $\delta_P(m)\le D_0$. Je-li $m>3$, žádný těsný rozklad nemůže obsahovat samostatný činitel 3. Přeskupení ostatních činitelů by dalo $P(m/3)\le P(m)-3$, tedy stejné minimum již v $K-1$. Jde o vyloučení činitele **hodnoty** 3. Dělitelnost složitějšího činitele třemi zůstává možná.

Rozložme $m$ rekurzivně podél libovolných těsných součinů až na faktory $w$ bez těsného součinového kořene. Žádné $w$ není 1 ani kladná mocnina 3, protože samotná 3 byla vyloučena a vyšší mocniny se těsně rozkládají. Každý faktor má těsný součet a defekt alespoň $e$. Součet defektů je $\delta_P(m)$, faktorů s násobnostmi je tedy nejvýše $\lfloor D_0/e\rfloor$.

Rozepišme $w=x+y$, $x\le y$. Pak $x\le T$, $s(y)\le M$ podle §1, pro $w=2$ přímo. Pro $v=\nu_3(w)>B$ má $y$ dole $v$ číslic čísla $3^v-x$. Doplňkem $x-1$ v řetězci samých dvojek dostaneme

$$
M\ge s(y)\ge 2v-s(x-1)\ge 2v-2B.
$$

Stačí tedy i $v\le B+M/2$. Sečtením a použitím $K\le\nu_3(m)$ plyne požadovaná volnější mez. Pro $K=0$ je zřejmá, pro $m=3$ máme $K=1,n=1,D_0\ge1$. Výjimečný vstup je pokryt.

**Výslovný důsledek D1.** Binární Hornerův postup od první jedničky v obou gramatikách stojí nejvýše $1+3\lfloor\log_2 n\rfloor$. Proto lze pro každé $n\ge1$ bez znalosti jeho ceny vzít

$$
U(n)=1+3\lfloor\log_2 n\rfloor-3\log_3 n,\qquad
K_P(n)\le V(U(n)),\qquad 0\le P(n)-P_*(n)\le\lfloor U(n)\rfloor .
$$

Zde $V(D_0)$ označuje celý výše definovaný výraz. Mez je hrubá. Jelikož $U(n)=O(\log n)$, je $V(U(n))$ nejvýše polynomiální v hodnotě $n$. Z toho neplyne polynomiální čas v bitové délce vstupu.

## 3. Proč cenově dostupný součin nemůže překlenout mezeru

Pro pevná celá $a,b>0$ má $N=a3^k+b$ defekt nejvýše $C(a)+C(b)$ pro $C$, resp. $I(a)+b$ pro $I$. Sčítance v těsném součtu s menším operandem $x$ mají tudíž $x\le T$ a pro velké $k$ platí $s(N-x)\le M$. Kdyby $x>b$, posledních $k$ číslic $N-x$ by mělo váhu $2k-s(x-b-1)$. To vylučuje všechna $x>b$ naráz, neboť je jich omezeně mnoho.

Pro součiny dokážu přímo obecnější tvrzení. Stačí, že $uv=N$, $u,v>1$ a $s(u)s(v)\le M'$ pro konstantu nezávislou na $k$. Podmínku splňuje jak těsný součin, tak libovolný součin se stabilní cenou nejvýše $P_*(N)+H$ při pevném $H\ge0$. Ve druhém případě je totiž součet stabilních defektů faktorů nejvýše $D_0+H$, takže lze vzít $M'=\lceil2^{(D_0+H)/e}\rceil$.

Rozviňme každý činitel na multiset jednotkových mocnin 3. V roznásobení dochází nejvýše k $M'$ přenosům, neboť každý ubere dvě jednotky. Každou původní jednotku lze sledovat do výsledné číslice. Její exponent neklesá a stoupne nejvýše o $M'$. Pro $L=\lfloor\log_3 b\rfloor$, $A=\lfloor\log_3 a\rfloor$ zvolme

$$
k-M'>2L,\qquad 2(k-M'-L)>k+A .
$$

Ve výsledku leží obsazené pozice v $[0,L]$ a $[k,k+A]$, obě části jsou neprázdné. Původní exponenty součinu tedy leží v $[0,L]$ nebo $[k-M',k+A]$. Nízká jednotka nedosáhne horní části, vysoká nemůže skončit dole. Proto jsou už **součty hodnot původních jednotek** v těchto dvou třídách rovny $b$ a $a3^k$.

Označme krajní exponenty činitelů $i,I'$ a $j,J$. Součet $i+j$ je nízký, $I'+J$ vysoký. Ze smíšených součtů $I'+j,i+J$ nemohou být oba nízké, neboť pak $I'+J\le2L$. Nemohou být ani oba vysoké, protože $i,j\le L$ by dalo $I'+J\ge2(k-M'-L)>k+A$. Po záměně je $I'+j\le L$, tudíž $I'\le L$. Pro každý exponent $r$ ve druhém činiteli má celá skupina $u3^r$ rozpětí nejvýše $L$, kratší než mezera mezi třídami. Patří tedy vždy celá na jednu stranu. To dává $u\mid b$ i $u\mid a3^k$. Ze $u\le b$ a růstu $N$ plyne, že $u$ je nakonec menší činitel. Argument připouští všechny shody, včetně společných dělitelů $a,b$.

## 4. Rekurence A a její přesný rozsah

Pro $b=0$ položme $F_P(a,0)=P_*(a)$. Pro $b>0$ minimalizujme nad označenými operacemi

$$
\begin{aligned}
+x &: \quad P(x)+F_P(a,b-x), &&1\le x\le b,\quad x=1\ \text{pro }I,\\
\times d &: \quad P(d)-3r+F_P(a/u,b/d), &&
d\ge2,\ d\mid b,\ d=3^r u,\ 3\nmid u,\ u\mid a .
\end{aligned}
$$

U součinu je $d\mid a3^k$ pro všechna $k\ge r$ právě při $u\mid a$. Druhý operand je $(a/u)3^{k-r}+b/d$, odkud pochází člen $-3r$. Každý krok zmenší $b$, i když $u=1$. Indukce podle $b$ současně pro všechna $a$ začíná stabilizací. Pro pevnou dvojici je možných dětí konečně mnoho. Pro každou vezmeme její práh, u součinu zvětšený o $r$, a přidáme práh §3 i podmínky, aby vypsané operandy byly menší. Všechny položky jsou pak uskutečnitelné a každé optimum musí být na seznamu. Odtud pro všechna dost velká $k$

$$
P(a3^k+b)=3k+F_P(a,b).
$$

Pro $b>0$ jsou minimalizující štítky přesně všechny neuspořádané optimální kořeny. Pro $b=0$ nebyl seznam kořenů tvrzen. Hodnota $P_*(1)=0$ je normalizovaná cena vysoké části, nikde nevzniká bezplatný list.

Pro posun $j$ užijme §4 na $(a,3^j b)$ při exponentu $k+j$. Výsledek je nejprve bodový. Pro původní $N$ však §2 s $D_0$ z §3 dává pevné $V$, takže po maximu konečně mnoha prahů opravdu platí

$$
P_*(N)=3k+\min_{0\le j\le V}F_P(a,3^j b).
$$

Pro $a=1$ nebo prvočíslo $a=p>\max(3,b)$ jsou možné jen součinové štítky $3^r$, $r>0$, dělící aktuální zbytek. Ty mají nulovou přirážku a zachovávají váhu. Každý součet zaplatí alespoň úbytek váhy. Odečítáním jednotek do dělitelnosti třemi a dělením se dosáhne přesně $P_*(a)+s(b)$. Těsné jsou všechny zmíněné mocniny a právě součty $1\le x\le b\bmod 3$ povolené gramatikou. Rovnost totiž vyžaduje současně $P(x)=s(x)$ a žádný přenos při přičtení $x$. To uzavírá i doplněk A o shodách.

## 5. Rezerva proti vlastním rozkladům a přímý jediný pokles

Nyní $P=C$, $F=F_C$. Cesta rekurzí z §4 platí za jednotlivé operace a za koncový stav se zbytkem 0 zaplatí stabilní cenu zbývajícího koeficientu. Vymezme

$$
\gamma(a)=\min_{\substack{d\mid a\\1<d<a}}\bigl(C_*(d)+C_*(a/d)-C_*(a)\bigr),\qquad \min\varnothing=+\infty .
$$

Jde o nezápornou rezervu podle §1. V každém stavu platí

$$
 C_*(a)\le F(a,b)\le C_*(a)+s(b). \tag{1}
$$

Dolní mez se přenáší indukcí podle $b$, protože násobitel $d3^v$ s $3\nmid d$ má přirážku $C(d3^v)-3v\ge C_*(d)$ a zanechá koeficient $a/d$. Horní mez je přesné minimum mezi cestami používajícími ze součinů pouze mocniny 3, podle účtování číslic z §4. Je-li první jiný součin označen $d3^v$ s $1<d<a$, vše před ním má nezápornou cenu a od štítku dál je cena alespoň $C_*(d)+C_*(a/d)\ge C_*(a)+\gamma(a)$. Tím jsou zahrnuty i cesty s dalšími vlastními děleními.

Je-li $3\nmid b$, $0<b<a$, $H\ge0$ pevné a $\gamma(a)>H+s(b)$, pak

$$
 \gamma(a3^k+b)>H \quad\text{pro všechna dost velká } k . \tag{2}
$$

V opačném případě by pro libovolně velká $k$ existoval rozklad s přirážkou nejvýše $H$. Menší činitel $d$ musí podle §3 dělit $b$ i $a3^k$, tedy $d\mid a$ a $1<d\le b<a$. Pro všechna tato $d$ současně dávají §4 a (1)

$$
 C_*(N/d)\ge3k+C_*(a/d),\qquad
 C_*(N)\le3k+C_*(a)+s(b).
$$

První odhad používá (1) při **každém** indexu konečného minima pro $N/d$, druhý stačí při indexu 0. Rezerva rozkladu je tak alespoň $\gamma(a)-s(b)>H$. Při prázdném seznamu možných $d$ je spor již v dělitelnosti. Nevyžaduje se $\gcd(a,b)=1$.

Pro pevné $c>0$ s $3\nmid c$ nemůže menší činitel větší než jedna dělit současně $c$ a $3^\ell$. Tedy pro libovolnou pevnou rezervu §3 její porušení nakonec vylučuje,

$$
 \gamma(3^\ell+c)\longrightarrow+\infty. \tag{3}
$$

Pro libovolné pevné $c>0$ navíc $3^\ell+c$ nakonec stojí $3\ell+s(c)$ a je stabilní. V §4 stačí pro koeficient 1 dosadit $s(3^j c)=s(c)$ do minima. Tato poslední věta o ceně nepotřebuje nesoudělnost.

**Přímá konstrukce.** Pro $h,G\ge1$ položme $B_0=\sum_{i=0}^G3^i$, $c=3^h B_0-1$, $a=3^\ell+c$. Dost velké $\ell$ zaručí stabilitu $a$, $\gamma(a)>G+2$ a $\ell-h>G$. Pak $3\nmid a$, $b=(a+1)/3^h=3^{\ell-h}+B_0$ má váhu $S=G+2$ a $3\nmid b$. Pro $N=a3^k+b$ a pevné $j$ určíme $F(a,3^j b)$.

- Do $j=h-1$ je počáteční zbytek nejvýše $(a+1)/3<a$. Vlastní dělitel je drahý, celý $a$ nelze odebrat. Minimum je $C(a)+S$.
- Od $j=h$ by první násobitel $a3^v$ musel následovat po alespoň jednom odečtu, jinak by $a\mid3^{j-h}(a+1)$, což je nemožné. Štítek stojí $C(a)$ v posunu díky stabilitě, následný kladný zbytek stojí alespoň 1. Minimum je alespoň $C(a)+2$, a naopak při $j=h$ platí $3^hN=a(3^{k+h}+1)+1$. Ztrojnásobením se tato horní mez drží dál.

Stačí vzít prahy pro $0\le j\le\max(V,h)$ podle §2 a §4. Pro všechna větší $j$ již křivka neklesá. Právě jeden pokles má tedy velikost $S-2=G$ v kroku $h$. Důkaz nepoužívá stabilitu 1, která by byla chybná. Přímá konstrukce se proto nesmí nahradit pouhým dosazením $t=1$ do (4).

**Sousední rozdíly.** Platí $C(m-1)-C(m)\ge-1$ pro $m\ge2$ a rovnost nastává u $m=3^k+1$ pro $k\ge1$ logaritmickou mezí a přičtením 1. Pro $g\ge0$ vezměme $c=\sum_{i=0}^g3^i$, $a=3^\ell+c$ stabilní s $\ell>g$ a $\gamma(a)>g+1$. Při $m=a(3^k+1)$ pracujeme se zbytky $a-1$ a $a$. První nedovolí dělení celým $a$ a má váhu $g+1$. Druhý připouští dělení $a$ se zbytkovým stavem $(1,1)$, levnější cesta není možná podle (1), kladnosti zbytku a ceny prvního dělení jiným číslem než mocninou 3. Posuny jsou $C(a)+g+1$ a $C(a)+1$. To pokrývá i $g=0$.

## 6. Vložení dalšího poklesu

Fixujme $h\ge1$, kladné stabilní celé $t$ a kladná $W,S$. Nechť $3\nmid a$, $s(a)\le W$, $b=(a+t)/3^h$ je celé, $s(b)=S$ a $\gamma(a)>S$. Stačí uvažovat celočíselné $S$, jinak předpoklady nemají řešení. Následující explicitní postačující práh pro $a$ doplňuji jako kontrolu uniformity. Položme

$$
 B_1=\lceil 3^{S/3}\rceil,\quad J=\lceil\log_3 B_1\rceil,\quad
 a>\max\{B_1,t\,3^{J+\lceil WS/2\rceil}\}.
$$

Zejména $a>t$. Pro takto pevné $a,b$ a $N=a3^k+b$ dokážu pro všechna dost velká $k$ současně pro všechna $j\ge0$

$$
 L_j(N)-3k=
 \min\left\{C_*(a)+S,\ 1+C(t)+\min_{0\le v\le j-h} C(3^v a)\right\}. \tag{4}
$$

Vnitřní minimum je před $h$ nekonečné. Koeficient $a$ nemusí být stabilní.

**Horní odhad.** První možnost dostaneme při $j=0$ z (1) a A a pak monotonií. Druhou pro $v\ge0$ z identity

$$
3^{h+v}N=(3^v a)(3^{k+h}+1)+3^v t .
$$

Pravá strana stojí nejvýše $C(3^v a)+3(k+h)+1+C(t)+3v$. Odečtením $3(k+h+v)$ a dalšími ztrojnásobeními dostaneme všechna požadovaná horní omezení. Jde o běžnou cenu $C(3^v a)$.

**Dolní odhad pro pevné $j$.** Zkoumejme jakoukoli cestu v $F(a,3^j b)$ za nejvýše $C_*(a)+S$. Bez součinu obsahujícího jiný faktor než 3 jsme hotovi podle (1). První takový součin nemůže využít vlastní dělitel $a$ podle §5. Musí tedy mít štítek $a3^v$. Před $h$ to nejde, protože $3^j b\le(a+t)/3<a$.

Pro $j\ge h$ nechť $r$ je celkový exponent trojky vydělený až po tento štítek včetně. Předchozí odečty jsou $x_i$ po již vydělených exponentech $r_i$, takže $0\le r_i\le r-v$. Po štítku zbývá stav $(1,y)$ s $y\ge1$. Obrácením operací dostaneme

$$
3^{j-h}(a+t)=a3^r y+\sum_i3^{r_i}x_i .
$$

Jelikož $a+t<2a<3a$, platí $r\le j-h$. Pro $u=j-h-r\ge0$ máme

$$
 w=(a+t)3^u-ay=\sum_i 3^{r_i-r}x_i .
$$

Levá strana zaručuje celistvost i při záporných exponentech vpravo. Kdyby $w=0$, pak $a\mid t3^u$, tedy $a\mid t$, neboť $3\nmid a$. To odporuje $0<t<a$. Předešlých odečtů je tedy alespoň jeden. Po odečtení ceny štítku, která je nejméně $C_*(a)$, zbývá rozpočet

$$
 s(y)+\sum_i C(x_i)\le S,\qquad
 1\le w\le\sum_i x_i\le3^{\sum_i C(x_i)/3}\le B_1 .
$$

Odhad pro součet $x_i$ je logaritmická mez aplikovaná na výraz vzniklý sečtením optimálních podstromů. Nevyžaduje těsnost tohoto součtu.

**Vyloučení alternativního podílu.** Napišme $y=3^u+z$. Jelikož $az=t3^u-w>-a$ a $t<a$, je $0\le z<3^u$. Pokud $z>0$, pak $3^u>a/t$, tedy $u>J+\lceil WS/2\rceil$ a $3^u>w$. Z rovnosti $s(y)=1+s(z)$ plyne

$$
 WS\ge s(a)s(z)\ge s(az)
  =s(t3^u-w)\ge 2u-s(w-1)\ge 2u-2J>WS.
$$

Pro poslední číslice jsme opět doplnili $w-1$ do samých dvojek. Není zde žádný předpoklad o rozdílnosti prvočíselných činitelů $a,t$. Zbývá $z=0$, $y=3^u$, $w=t3^u$.

**Cena odečtů.** Nyní $\sum_i3^{r_i}x_i=t3^{u+r}$. Seskupme členy při stejném $r_i$, začněme v nejvyšší obsazené poloze a sestupujme po jedné pozici až k nule. Každý přechod násobí třemi a jen obsazená poloha vyžaduje přičíst skupinu. Netvoříme výraz pro nulu. Nejvyšší poloha je nejvýše $r-v$, tedy

$$
 C(t)+3(u+r)=C(t3^{u+r})\le 3(r-v)+\sum_i C(x_i).
$$

První rovnost je právě použití stability $t$. Spolu se štítkem a cenou zbývajícího stavu dostaneme alespoň

$$
 C(3^v a)-3v+C(t)+3(u+v)+1=C(3^v a)+C(t)+1+3u.
$$

Protože $v\le r\le j-h$, je tato cena nejméně druhou možností v (4). Započtení $v$ do horního patra odečtů by chybně zlevnilo tuto mez o $3v$.

**Od bodové rovnosti k nekonečnému konci.** Levá strana je pro každé $k$ konstantní od $V=V(C(a)+C(b))$. Na pravé straně od indexu $K(a)$ běžné ceny $C(3^v a)$ rostou po třech. Průběžné minimum je tedy konstantní nejpozději od $j=h+K(a)$. Porovnejme jen $0\le j\le\max\{V,h+K(a)\}$ a vezměme maximum příslušných prahů pro $k$. Tím je (4) dokázáno v požadovaném pořadí kvantifikátorů. Tento postup by nefungoval s prahem $V$ závislým na $k$.

## 7. Jak získat přesně předem zadaný seznam

Pár $(q,f)$ vyjadřuje čekání $q\ge1$ kroků od předchozího poklesu, včetně kroku s úsporou $f\ge1$. Před prvním párem měříme od 0. Po posledním páru požadujeme samé nuly.

**Účinek jedné operace.** Nechť $A_v=C(3^v a)$. Potom $A_v-A_{v-1}=3-d_v(a)$. Od posledního rekordu běžné ceny až do dalšího poklesu se $A_v$ zvyšuje po třech. Při dalším páru $(q,f)$ je změna od předchozího rekordu přesně $3q-f$. Jestliže u všech párů vstupního seznamu platí $f>3q$, každý konec čekání vytvoří nový přísný rekord a jinde rekord nevznikne. Po posledním poklesu $A_v$ už jen roste.

Do okamžiku $h-1$ platí první možnost v (4). V $h$ je její náskok nad druhou možností

$$
 g=S-1-C(t)-\Delta(a). \tag{5}
$$

Pokud $g>0$, od $h$ rozhoduje druhá možnost, protože už se nezvýší. Přibude pár $(h,g)$ a **každý** starý pár se změní z $(q,f)$ na $(q,f-3q)$. Při $f=3q$ by přísný rekord nevznikl. To je důvod ostré nerovnosti.

**Plán.** Číslujme požadované páry odzadu, chronologicky tedy $(h_R,G_R),\ldots,(h_1,G_1)$. Zvolme stabilní počáteční $a_0$. V kroku $i=1,\ldots,R$ vložíme velikost $g_i=G_i+3(R-i)h_i$. Indukční invariant po tomto kroku je čekání $h_l$ a velikost $G_l+3(R-i)h_l$ v pořadí $l=i,i-1,\ldots,1$. Před krokem $i$ je totiž pro každé $l<i$ velikost rovna $G_l+3(R-i+1)h_l>3h_l$. Vložení ubere přesně požadovaných $3h_l$ bez vynechání či posunu starých čekání vůči sobě. Tím

$$
 D_0^{\rm list}=0,\qquad
 D_i^{\rm list}=\Delta(a_i)=\sum_{l=1}^i(G_l+3(R-i)h_l). \tag{6}
$$

V tomto a dalším oddíle budeme psát jen $D_i$ pro $D_i^{\rm list}$. Plán se týká úspor, neznáme a nepotřebujeme jednotlivé hodnoty $C(a_i)$. Například cílové poklesy 1 v druhém a 4 v pátém kroku nejprve vyžadují velikost 13 po třech krocích. Následující vložení ji zmenší o 9.

## 8. Existují čísla, která plán uskuteční

Předpokládejme $R>0$. Pro fixovaný seznam definujme $Q_R=1$, $Q_{i-1}=h_i+Q_i+3$, $H=\sum_i h_i$. Pro celé $m$ rostoucí do nekonečna položme $M=(2^R+2)m$ a $U_q=(3^q-1)/2$. Číslo $U_q$ má v trojkové soustavě $q$ jedniček.

**Nejdříve pouze předpisy.** Budoucí vstup do kroku $i$ má mít na spodních $Q_{i-1}$ místech číslo $U_{Q_{i-1}}+\eta_i$ s $\eta_1=0$ a $\eta_i=1$ pro $i>1$. Pro $h=h_i$ jsou tudíž spodní $h$ místa $u_i=U_h+\eta_i$, kde $0<u_i<3^h$, i když $h=1$. Začněme $W_0=m+Q_0+1$. Rekurzivně zvolme jediné $\epsilon_i\in\{0,1,2\}$, pro které je celé

$$
 z_i=\frac{W_{i-1}-D_{i-1}-g_i-2(h_i+\epsilon_i)}3. \tag{7}
$$

Jednoznačnost plyne z invertibility 2 modulo 3. Zaveďme $p_i=h_i+Q_i$ a $r_i=3^{h_i}-u_i+\lambda_{\epsilon_i}3^{p_i}$ s $(\lambda_0,\lambda_1,\lambda_2)=(0,2,5)$. Každé $r_i$ je kladné, nedělitelné třemi a při změně $m$ má nejvýše tři možnosti. Formálně položme

$$
 S_i=W_{i-1}+1+s(r_i)-2(h_i+\epsilon_i),\qquad W_i=W_{i-1}+S_i. \tag{8}
$$

Zatím nebylo potřeba vybrat žádné $\ell$ nebo $k_i$ ani předpokládat neověřenou cifernou váhu. Pro pevný seznam je $W_i=2^i m+O(1)$ a $z_i=2^{i-1}m/3+O(1)$. Chyby jsou omezené i při střídání tříd $\epsilon_i$. Pro všechna dost velká $m$ máme kladné počty a

$$
 Q_0+H<z_1<\cdots<z_R<M-H .
$$

Platí to i pro poslední nerovnost, neboť $2^{R-1}/3<2^R+2$. Vezměme $t_i=3^{z_i}+r_i$. Podle §5 pro koeficient 1 lze zvětšit $m$ tak, aby všechna $t_i$ byla stabilní a $C(t_i)=3z_i+s(r_i)$. U každého $i$ jde o konečně mnoho pevných zbytků, jejichž prahy lze maximalizovat před poslední volbou $m$. Dosazením (7) a (8) pak

$$
 S_i-1-C(t_i)-D_{i-1}
 =W_{i-1}-2(h_i+\epsilon_i)-3z_i-D_{i-1}=g_i.
$$

**Ověření číslic.** Fixujme takové $m$. Vezměme $c=U_{Q_0}+3^M U_m$ a $a_0=3^\ell+c$ s $\ell>M+m$. Potom $3\nmid c$, spodní blok je správný a $s(a_0)=W_0$. V kroku $i$ pro $a=a_{i-1}$ tvořme

$$
 b_i=(a+t_i)/3^{h_i},\qquad a_i=a3^{k_i}+b_i,\qquad
 k_i>M+H,\quad 3^{k_i}>b_i .
$$

Počítejme nejprve s nutnými mezerami, bez předpokladu o cenách.

1. Přičtení $3^h-u_i$ ke spodním $h$ pozicím zahájí přenos na jednotkách. V každé další ze spodních $h$ pozic je doplněk do dvojky a příchozí jednička, takže přenos pokračuje. V pozici $h$ se jednička změní na dvojku a přenos skončí. Celkem jich je $h$. Pozice $h,\ldots,h+Q_i-1$ proto po vydělení dávají právě $U_{Q_i}+1$.
2. V oddělené trojici od $p_i$ do $p_i+2=Q_{i-1}-1$ jsou tři jedničky. V zápisu od nejvyšší pozice vedou součty $111_3+0$, $111_3+2_3$, $111_3+12_3$ postupně k $111_3,120_3,200_3$. Nastane tedy přesně $\epsilon_i$ dalších přenosů. Poslední nikdy neopustí blok. Pro $Q_i=1$ je začátek trojice právě o jednu pozici nad číslicí změněnou na 2, stále bez překryvu.
3. V pozici $z_i$ je před přičtením nula. Původní horní část je od $M$ výše a kopie posunuté o $k_l$ začínají ještě výše. Na každé větvi výrazu mohou všechny následné dělicí posuny ubrat celkem nejvýše $H$. Horní části tudíž zůstávají od $M-H$ výše. Nízké změny zůstávají pod $Q_0$. Předchozí přidaná jednotka v poloze $z_l$, $l<i$, byla buď zkopírována nahoru, nebo zůstala nejvýše v $z_l<z_i$ a současně nad $Q_0$ díky $z_l>Q_0+H$. Toto rozdělení pozic se indukcí zachovává, protože předchozí dva typy přenosů končí v nízkém bloku. Nová jednotka tedy přenos nevyvolá.
4. Výsledný součet je dělitelný $3^h$ a dělení nemění váhu. Přenos ubírá dvě jednotky, takže skutečně $s(b_i)=S_i$. Jelikož $3^{k_i}>b_i$, obě části $a_i$ se skládají bez přenosu a $s(a_i)=W_i$. Spodní blok zůstává $U_{Q_i}+1$, neboť $k_i>Q_i$. Zvlášť $b_i\equiv a_i\equiv2\pmod3$.

**Současné splnění cenových podmínek.** Všechny $t_i,W_i,S_i$ jsou již pevné. Pro každý krok známe postačující práh z §6 s daty $(h_i,t_i,W_{i-1},S_i)$. Zvětšeme nejdříve $\ell$, aby $a_0$ bylo stabilní, překračovalo první práh a mělo $\gamma(a_0)>\sum_{l=1}^R S_l$. To umožňuje (3) pro nyní **pevné** $c$.

Na začátku kroku $i$ je $a=a_{i-1}$ nad příslušným prahem a $\gamma(a)>\sum_{l=i}^R S_l$. Ze $t_i<a$ plyne $0<b_i<2a/3<a$. Pro dané $a,b_i$ volíme $k_i$ nad maximem těchto konečných požadavků.

- Podmínky na počet míst a oddělení kopií z tohoto oddílu.
- Práh (4), který již platí pro celou nekonečnou trajektorii.
- Práh (2) s rezervou $\sum_{l>i}S_l$. Předpoklad je přesně zajištěn indukcí a $s(b_i)=S_i$.
- Při $i<R$ též tak velké $k_i$, aby $a_i$ překročilo práh pro krok $i+1$. To lze, protože $a_i$ s $k_i$ roste a následující práh je předem pevný.

Zvětšení $k_i$ žádný z předchozích požadavků neporuší. Podle §7 se nyní uskuteční (6) a zbude rezerva do dalšího kroku. Po $R$ krocích se člen $3(R-i)h_l$ vynuluje. Vzorec (4) dál nepřipouští žádné dodatečné rekordy. Pro pevné předchozí volby **každé** dost velké $k_R$ dává vyhovující $a_R$, přísně rostoucí s $k_R$.

**Prázdný nosič.** Stačí $n=3^\ell+1$ pro dost velká $\ell$ podle §5. Dokonce pro každé $\ell\ge1$ dává striktní nerovnost $3\log_3(3^j n)>3(j+\ell)$ po zaokrouhlení dolní mez $3(j+\ell)+1$, dosaženou přímým výrazem. Číslo $1$ samo není příkladem nulového seznamu.

Tím je E dokázána. Pro $(K,\Delta)$ je přesná množina možností $\{(0,0)\}\cup\mathbb Z_{>0}^2$. Nekonečně mnoha realizací lze dosáhnout vždy s $3\nmid n$. Počáteční cenu nelze zároveň libovolně fixovat, neboť omezená cena připouští jen konečně mnoho hodnot $n$.

## 9. Počet prvočíselných dělitelů

Po fixování všech parametrů kromě posledního exponentu je k dispozici celý konec rodiny $N_k=a3^k+b$ s $3\nmid b$. Pro nulový seznam použijme $a=b=1$. V každé nekonečné aritmetické posloupnosti přípustných $k$ s kladným krokem se vyskytuje nekonečně mnoho různých prvočíselných dělitelů napříč členy. Jinak označme jejich konečnou množinu $P$, zvolme index $k_0$ v této posloupnosti a pro každé $p\in P$ položme $e_p=\nu_p(N_{k_0})$, případně 0. Všechna $p$ jsou odlišná od 3.

Násobení třemi permutuje invertibilní třídy modulo $m=p^{e_p+1}$. Vynásobením všech těchto tříd a zkrácením jejich invertibilního součinu dostaneme $3^{\varphi(m)}\equiv1\pmod m$. Stačí tedy zvolit podposloupnost s počátkem $k_0$ a krokem násobným původnímu kroku i všem periodám $\varphi(p^{e_p+1})$. Každá valuace zůstane přesně $e_p$, i pokud původně byla nulová. To by nutilo $N_k$ zůstat konstantní.

Zvolme proto nový prvočíselný dělitel některého členu. Zúžením na další podposloupnost s krokem navíc násobným $p-1$ udržíme tohoto dělitele i všechny předchozí. Platí to i pro $p=2$. Po každém pevném počtu opakování zbývá nekonečně mnoho členů. Tento závěr nevynucuje prvočíselnost žádného vstupu.

## 10. Samostatná kontrola vět B a C

Tento oddíl a §11 kontrolují [THEOREMS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/THEOREMS.md). Nejsou vstupem do E.

### 10.1 Výběr prvočísla

Pro všechna dost velká $m$ je v $[3^{m-1},3^m)$ alespoň konstanta krát $3^m/m$ prvočísel. Stačí odečíst hodnoty $\vartheta$ z [prvočíselné věty](SOURCES.md) na krajích a použít $\log p\le m\log 3$. Krajní body už jsou složené.

U všech stejně pravděpodobných doplněných slov délky $L$ nad ciframi základu 2 nebo 3 pišme $X_i$ pro číslici po odečtení střední hodnoty. Jsou nezávislé a omezené. Ve čtvrtém momentu součtu přežijí jen $\sum_i E X_i^4+6\sum_{i<j}E X_i^2 E X_j^2=O(L^2)$. Příspěvek každé odchylky přes $\epsilon L$ je alespoň $(\epsilon L)^4$, takže výjimečný podíl je $O_\epsilon(L^{-2})$.

- Pro $L=\lceil m\log_2 3\rceil$ je $2^L<2\cdot3^m$. Mimo výjimky $s_2(p)\le0{,}501 L$ a binární konstrukce stojí nejvýše $2L+s_2(p)$. Protože $3^{22}<2^{35}$ a $2501\cdot35<3980\cdot22$, po odečtení $3(m-1)$ zůstane pro všechna dost velká $m$ nejvýše $0{,}98m$. Zaokrouhlení $L$ přidává jen konstantu. Také $\Delta(p)\le\delta_C(p)$.
- Pro pevný počet posunů $|t|\le2m$ je zobrazení $p\mapsto p+t$ prosté do trojkových slov délky $m+1$. Mez $0{,}99m$ je lineárně pod jejich průměrem.
- Pro $1\le h\le m/1000$ je $\lceil p/3^h\rceil$ ve slovech délky $m-h+1$ s průměrem alespoň $0{,}999m+1$. Počet předobrazů jednoho slova je nejvýše $3^h$, takže i po přepočtu je výjimek $O(3^m/m^2)$. Pro pevné $d\ge2$ stačí u $\lceil p/d\rceil$ délka $m$ a nejvýše $d$ předobrazů.

Vyřazujeme tedy $o(3^m/m)$ **celých čísel** před omezením na prvočísla. Parametry smějí záviset na $m$ v uvedených mezích, počet posunů musí zůstat omezený. Nevyžaduje se nezávislost žádných dvou testů.

### 10.2 B a velikost svědků

Zvolme takové $p$, $b=\lceil p/3^h\rceil$, $r=3^h b-p$. Pro velké $m$ platí $1\le r<3^h$ a $3^{h-1}b=(p+r)/3<p$. Pro $n=p3^k+b$ a všechna $j<h$ je proto nakonec $L_j(n)=3k+C_*(p)+s(b)$ podle §4. V $h$ použijeme $3^h n=p(3^{k+h}+1)+r$. Binární cena $C(r)\le1+3\lfloor\log_2 r\rfloor\le1+5h$ plyne z $3^3<2^5$. Úspora je alespoň

$$
 s(b)-\Delta(p)-1-C(r)\ge0{,}01m-2-5h .
$$

Pro předem dané $h,G$ stačí zvětšit $m$, fixovat $p,b$ a pak nechat $k$ růst. V B je to dolní mez první úspory. Přesná velikost a vyloučení dalších poklesů pocházejí až z E.

Při $h=\lfloor m/1000\rfloor$ dostáváme nejméně $0{,}005m-2$. Kontrola prahu v originále je důležitá, neboť existence libovolně velkých $k$ sama odhad velikosti nedává. V celé rekurzi před poklesem je koeficient $p$ a zbytek $b'<p$. Pro $b'>0$ je $C(p)+C(b')\le2+10m$ binární konstrukcí a na nule stačí defekt $p$. Vezměme $M,T,V$ z §2 s $D_0=2+10m$. Pro exponent alespoň

$$
 k_0=10(M+T+V+m+1)
$$

jsou splněny obě mezery z §3 s $M'=M$ a $A,L<m$. U součtů je $3^{k_0}>T$ a $2k_0-2T>M$. Povolené operandy nejvýše $b'<p$ jsou skutečně menší, na nule stačí $V$. Cesta může dělit jen mocninami 3 a součet jejich exponentů je nejvýše $\log_3 b'<m$ pro kladný vstupní zbytek. I při mezilehlých odečtech to plyne z toho, že do posledního dělení zůstává kladný celočíselný podíl. Proto $k=k_0+m$ vyhovuje současně pro všechny počáteční posuny $j<h$. Platí $k=\exp(O(m))$, $\log n=O(k+m)$ a $\log\log n=O(m)$. Jak $K(n)$, tak $\Delta(n)$ jsou alespoň řádu $\log\log n$ podél téže neomezené rodiny.

**Další důsledky.** Pro pevné $d\ge2$ vezměme $p>d$, $b=\lceil p/d\rceil$ s vysokou váhou. Pak $0<db-p<d$ a $dn=p(d3^k+1)+(db-p)$. Odečtením horní meze od přesné ceny podle A dostaneme $C(n)-C(dn)\ge0{,}01m-C(d)-1-\max_{1\le r<d}C(r)$. Pro $3^k-1$ dá §1 přímo

$$
 C(3^k-1)-3k\ge e\log_2(2k)-3\log_3\!\left(\frac{3^k}{3^k-1}\right).
$$

U $m'=p(3^k+1)$ pro pevné prvočíslo $p$ dává A při předpokladu $F(p,p)=C(p)+1$ rozdíl $C(m'-1)-C(m')=C_*(p)+s(p-1)-C(p)-1$ nakonec přesně. Pro stabilní $p$ podmínku splní přímý součin a dolní odhad ceny cest. Při $p=3$ jsou všechny násobitele mocniny 3 a $s(3)=1$, při $p=2$ funguje tentýž rozbor zbytku menšího než $p$.

### 10.3 C a jediné optimální sčítání

Je-li $t=u+v$ těsně, lze u $n>2t$ změnit kořen $t+(n-t)$ na $u+(v+n-t)$ bez ztráty a s jiným menším sčítancem. Proto je nutná aditivní nerozložitelnost v optimu, včetně vakuózního případu $t=1$.

Pro opačný směr vyberme podle §10.1 prvočíslo $p>\max(3,t)$ s $s(p+t)>1+C(t)+\Delta(p)$. Ve stavu $(p,p+t)$ je cesta bez dělení obsahujícího $p$ příliš drahá. Před prvním takovým dělením se nesmí dělit třemi, neboť $p+t<2p$. Ze stejného důvodu může jít pouze o dělení $p$ při zbytku přesně $p$. Odečtené části mají součet $t$, minimální celkovou cenu $C(t)$ a zůstane $(1,1)$ za 1. Dostáváme přesně $3k+C(p)+C(t)+1$ u $n=p(3^k+1)+t$. Přípustnými optimálními prvními odečty jsou $t$ a právě všechna $0<x<t$ s $C(x)+C(t-x)=C(t)$, protože zbytek částí lze seskupit, resp. použít jedinou část $t-x$.

Pro nekonečně mnoho složených $n$ stačí zvolit dost velké $k_0$ s prvočíselným dělitelem $q\ne3$. Takový existuje, jelikož $\nu_3(n)$ je nakonec $\nu_3(p+t)$ a $n$ roste. Při zvětšování $k$ o násobky $q-1$ zůstává $q$ dělitelem, časem vlastním. Tím je dokázána i dostatečnost. Čísla $3^i$, $i\ge2$, jsou příklady požadovaných $t$, neboť těsný součet by podle §1 zvýšil defekt nad nulu.

## 11. Věta D ve dvou gramatikách

Pro $p>3$ prvočíslo, $1\le t<p$, $N=p3^k+(p+t)$, zkoumejme posun $F_P(p,3^j(p+t))$. Bez štítku obsahujícího $p$ stojí nejméně $P_*(p)+s(p+t)$. Jinak použijme pouze účetní identitu ze začátku §6 s $j$ místo $j-h$. Získáme

$$
 (p+t)3^u=py+w,\quad u=j-r\ge0,\quad
 1\le w=\sum_i 3^{r_i-r}x_i\le\sum_i x_i,\quad
 \text{cena v posunu}\ \ge P_*(p)+s(y)+\sum_i P(x_i).
$$

Platí $p\nmid t3^u$ a po prvním štítku $p3^v$ zbývá koeficient 1. Nepoužívá se stabilita $t$, práh pro $a$ z (4) ani libovolné sčítání v gramatice $I$.

**Číslo 73.** Prvočíselnost stačí ověřit dělením 2, 3, 5 a 7. Horní cenu 13 dává $8\cdot9+1$. Při ceně nejvýše $12+3j$ u $73\cdot3^j$ by byl defekt menší než $12-3\log_3 72=3e$. Těsný součet s výsledkem alespoň 5 přitom přidá nad defekt většího operandu alespoň jednu z hodnot
$1-3\log_3(5/4)$, $2-3\log_3(5/3)$, $3-3\log_3 2$, všechny větší než $3e$. Po rozvinutí těsných součinů by zbyly jen faktory 2, 3, 4, což nedovoluje dělitele 73. V obou gramatikách je tedy běžná i stabilní cena 13.

Pro $t=6$ je $C(6)=5$ z $2\cdot3$ a logaritmické meze. Součty $1+5,2+4,3+3$ mají všechny cenu 6. Jelikož $s(79)=7>1+5$, §10.3 vynutí pro $j=0$ jediný běžný optimální kořen s menším sčítancem 6.

Bez štítku 73 včetně jeho násobků mocninou 3 je posun alespoň 20. Při pokusu o cenu nejvýše 18 v $C$ zbývá na odečty nejvýše 4, tedy $\sum x_i\le\lfloor3^{4/3}\rfloor=4$. Při pokusu o nejvýše 19 v $I$ se odečítají jen jednotky a je jich nejvýše 5. V obou případech tedy $1\le w\le5$ a $s(y)\le5$, protože alespoň jeden odečet je nutný. Nyní $y=\lfloor 79\cdot3^u/73\rfloor$ a $w$ je zbytek. Kontrola je konečná i bez programu.

| $u$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Podíl | 1 | 3 | 9 | 29 | 87 | 262 | 788 |
| Zbytek | 6 | 18 | 54 | 16 | 48 | 71 | 67 |

Další podíl vznikne připsáním trojkové číslice. Od $u=6$ má tedy váhu alespoň $s(788)=6$. Ani jedna levnější možnost neexistuje. Horní meze 19 a 20 v posunu dají $73(3^k+1)+6$ s pětijedničkovou šestkou, resp. se šesti přírůstky. Pro každou gramatiku stačí ověřit dolní mez až po $V$ z §2, jak v §4. Tím pro všechna dost velká $k$ a všechna $j\ge0$ platí ceny $3(k+j)+19$, resp. $3(k+j)+20$. Argument neurčuje počátek platnosti.

**Neomezenost $I_*-C_*$.** V §10.1 vyberme $t=2m$, požadujme vysokou váhu $p+t$ a malý běžný defekt $p$. Vyřaďme ještě prvočíselné dělitele čísel $t3^u-w$, $0\le u\le3m^2$, $1\le w\le m$. Všechna jsou kladná, je jich $O(m^3)$ a každé má nejvýše $O(m^2)$ různých prvočíselných dělitelů podle bitové délky. Proto $O(m^5)$ dalších výluk výběr nezmaří.

Kdyby v $I$ byla cena v posunu pod $3\log_3 p+0{,}99m$, musí dojít na štítek obsahující $p$. Protože každý předchozí odečet je jednotka, dostáváme $w\le m$ a $s(y)\le m$. Z $0<w<t<p$ vychází $y=3^u+z$, $0<z<3^u$ a $pz=t3^u-w$. Pro $u\le3m^2$ odporuje dělitelnost výběru $p$. Pro $u>3m^2$ máme $2m^2\ge s(p)s(z)\ge s(pz)\ge2u-s(w-1)>2m^2$, neboť $s(w-1)\le w-1<m$. Spor je v obou případech. Pro pevné $p,t$ přejdeme opět konečným minimem ke stabilní ceně. V $C$ stačí přímý výraz za posun $C(p)+1+C(2m)$. Rozdíl stabilních cen je proto nejméně $0{,}01m-1-C(2m)\to\infty$.

Toto je výrok o cenách. Za identifikace z §4.2 Ariase de Reyny rovnost kompaktů implikuje shodu stabilních cen pro všechna $n$, což D vylučuje. Konstrukce a axiomy druhého kompaktu nejsou v důkazu cen použity.

## 12. Nezávislá kontrola malých stabilit D1

**Vlastní doplněk D1, nikoli součást původního důkazu.** V [TRANSFER.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/TRANSFER.md) a u malých koeficientů se C opírá o Altmanovu větu 8.2. Pro všechny potřebné případy stačí následující menší kontrola. Analytická redukce je `PROVEN`, konečné vstupy jsou `COMPUTATIONALLY VERIFIED`. Nereplikuji tak klasifikaci nejmenšího nestabilního defektu na všech přirozených číslech.

**Pomocné tvrzení.** Jestliže $3\nmid y$, $\delta_C(y)<9/10$, pak $y<512$.

Rozložme $y>1$ až na terminální faktory $w$ podél těsných součinů. Žádný faktor není dělitelný třemi. Všechny mají defekt menší než $9/10$ a těsný součet s menším operandem $x\le2\cdot3^{0{,}3}<3$. Pro $w\ge32$ by přírůstek defektu činil alespoň $1-3\log_3(32/31)>9/10$ pro $x=1$ nebo $2-3\log_3(32/30)>9/10$ pro $x=2$. Proto $w<32$.

Ukážeme $w\le2^{\delta_C(w)/e}$. Pro 2 a 4 je rovnost. Pro $5\le w\le7$ a $x=1$ je přírůstek nejméně $1-3\log_3(5/4)>3e$, pro $8\le w<32$ nejméně $1-3\log_3(8/7)>5e$. Pro $w\ge5$ a $x=2$ je nejméně $2-3\log_3(5/3)>5e$. Tím jsou případy vyčerpány. Vynásobením a sečtením defektů máme $y\le2^{\delta_C(y)/e}<2^9$ díky $e>1/10$.

**Redukce.** Nechť $\mathcal S=\{2,\ldots,106\}\cup\{115,230\}$. Obsahuje s každým prvkem i všechny jeho dělitele větší než jedna. Níže ověřuji, že na $\mathcal S$ je $\delta_C(n)<23/8$ a že žádné ztrojnásobení v řetězci do 512 nepřináší úsporu.

Pro spor vezměme nejmenší nestabilní $n\in\mathcal S$. Nemůže být dělitelné třemi, neboť 3 je stabilní a jinak je $n/3$ stabilní z minimality. Uvažujme **první** úsporu v kroku $k\ge1$ a $m=3^k n$. Máme $m>512$ a $\delta_C(m)\le\delta_C(n)-1<15/8$. Těsný součin nemůže mít za činitel čistou kladnou mocninu 3, protože by úspora musela nastat dříve. Jinak by šlo o $3^i d$ a $3^{k-i}(n/d)$ s $1<d<n$. Obě jádra jsou stabilní z minimality a cena by byla $3k+C(d)+C(n/d)\ge3k+C(n)$. Zbývá těsný součet $m=x+y$ s $x\le y$.

Podle §1 je $x\le 2\cdot 3^{5/8}<5$ a $3\log_3(m/y)\le3\log_3(513/509)<1/40$. Pro $x\ge2$ by přírůstek defektu byl větší než $2-1/40>15/8$. Tedy $x=1$ a $\delta_C(y)<15/8-1+1/40=9/10$. Přitom $y=m-1$ není dělitelné třemi. Pomocné tvrzení dává $y<512$ ve sporu s $m>512$. To je důvod, proč zde konečný test stačí.

**Reprodukce.** Spustit v CPythonu 3.12 příkazem `python3 -` se vstupem níže, bez přepínače `-O`. Kód je celý součástí tohoto dokumentu. Všechny testy mezí používají celá čísla. Pro každé $n$ se zkoušejí všechny součty a všechny vlastní součiny bez prořezávání. Poslední dva řádky výstupu slouží i ke kontrolám v §11 a §13.

```python
from math import isqrt
C = [0, 1]
for n in range(2, 513):
    sums = [C[x]+C[n-x] for x in range(1, n//2+1)]
    prod = [C[x]+C[n//x] for x in range(2, isqrt(n)+1) if n%x == 0]
    C.append(min(sums+prod))
S = [*range(2, 107), 115, 230]
checks = 0
for n in S:
    assert all(d in S for d in range(2,n) if n%d == 0)
    assert 3**(8*C[n]) < 3**23 * n**24
    m, cost = 3*n, C[n]+3
    while m <= 512:
        assert C[m] == cost
        m, cost = 3*m, cost+3
        checks += 1
assert 3**19 > 2**30 and 513**120 < 3*509**120
assert 32**30 < 3*31**30 and 32**3 < 3*30**3
assert 3*4**3*8**3 > 5**3*9**3
assert 3*7**3*8**5 > 8**3*9**5
assert 9*3**3*8**5 > 5**3*9**5 and 27*8**5 > 8*9**5
assert 3**17*107**3 < 3**16*230**3
print(len(S), checks)
print([(n,C[n]) for n in (10,23,46,53,71,73,79,107,115,230,321)])
print([(u,divmod(79*3**u,73)) for u in range(7)])
```

Výstup na jednom CPU AMD EPYC 9V45, Debian 13, CPython 3.12.16, přibližně 0,02 s, bez datových souborů a bez vstupní tabulky.

```text
107 184
[(10, 7), (23, 11), (46, 12), (53, 13), (71, 14), (73, 13), (79, 14), (107, 16), (115, 15), (230, 17), (321, 18)]
[(0, (1, 6)), (1, (3, 18)), (2, (9, 54)), (3, (29, 16)), (4, (87, 48)), (5, (262, 71)), (6, (788, 67))]
```

Tedy 107 ověřovaných vstupů a 184 párů $(n,3^k n)$ s $k\ge1$. Dále $C(321)=18<19=C(107)+3$ skutečně dokládá nestabilitu 107. Pro menší vstupy $n>1$ je stabilita kontrolována v plném rozsahu. U libovolné jiné rodiny nelze z konečné shody vyvozovat totéž bez samostatné redukce.

## 13. Přenosy a protipříklad k silnějšímu čtení

**Stabilní prvočíslo.** Pro stabilní $p>3$ a $3^h\mid p+1$, $b=(p+1)/3^h$, $s(b)>2$, lze převzít výpočet v §5, protože $\gamma(p)=+\infty$. Před $h$ je $3^j b<p$, potom se musí před štítkem obsahujícím $p$ provést kladný odečet. Vyjdou posuny $C(p)+s(b)$ a $C(p)+2$. Není nutné $3\nmid b$, ale pak nelze požadovat $3\nmid n$. Příklady $p=23,71$ s $b=8$ mají $s(8)=4$ a čekání 1 a 2.

**Rodina 230.** Původní porovnání $\delta_C(230)<\delta_C(107)$ je přesně $3^{17}107^3<3^{16}230^3$. Obě dotčené stability 230 a 23 jsou zajištěny také §12. U $230\cdot3^j$ je cena $17+3j$. Kořeny s 2 a 5 jí dosáhnou, protože $2+15=5+12=17$ a druhou část lze ztrojnásobovat. Kořen s 10 stojí $7+11+3j=18+3j$. Proto selhává uzavřenost na nejmenší společný násobek. Komplementární dělitelé $115\cdot3^j$ a $46\cdot3^j$ mají největší společný dělitel $23\cdot3^j$, jenž by určoval opět chybějící řez. Při $j=0$ mají oba rozklady délku dva i po úplném rozložení, protože $46=2\cdot23$ stojí součinem 13 a $115=5\cdot23$ součinem 16, vždy o jednu více než optimum.

**Celočíselná dolní mez.** Pro $r=\lfloor\log_2(s(n)^{32})\rfloor$ dává §1 $32\delta_C(n)\ge re$. Umocněním se základem 3 a použitím $3^e=9/8$ získáme $3^{32C(n)}8^r\ge n^{96}9^r$. Neúspěch vyvrací rozpočet, úspěch sám neprokazuje existenci výrazu.

**Masky.** Pro $F_i=2^{2^i}+1$ je $\prod_{i<j}F_i=2^{2^j}-1=F_j-2$ při $j\ge1$. Činitelé jsou navzájem nesoudělní, neboť jsou liché. U neprázdné masky $m$ stojí přímý součin $Q(m)$ nejvýše $U(m)=2m+s_2(m)$. Dosažení tohoto konkrétního rozpočtu jako minima na celé masce $2^j-1$ vynutí stejnou optimalitu na všech neprázdných podmaskách, jinak by šlo nalézt levnější celek. Existuje alespoň $(2^j-2)/2$ různých neorientovaných součinových řezů a z posledního faktoru vyplývá $C(2^r)=2r$ pro $1\le r\le2^{j-1}$. Je-li bit 0 vynechán, lze jakýkoli těsný činitel $d>1$ dané podmasky včetně samotného $Q(m)$ přeskupit s nevyužitou 3. Proto $C(3d)=C(d)+3$. Tvrzení jsou implikace pro pevné $j\ge1$ za hypotézy rovnosti, nikoli důkaz této hypotézy ani výrok o všech násobcích $3^k d$.

**Protipříklad k vypuštění prahu pro $a$.** Pro $a=79,t=53,h=1,b=44$ jsou $a,t$ stabilní podle §12 a $s(b)=6$. Bez prahu pro $a$ by (4) dala přirážku 6 nad $C(79)$ pro všechna $j$. Ve skutečnosti jsou zbytky 44, 132, 396. Při 44 dává výsledek přímo A. Při 132 lze buď zůstat u 6, nebo před dělením 79 odečíst celkem 53, což stojí příliš mnoho. Při 396 dává $396=79\cdot5+1$ přirážku $1+s(5)=4$. Je i optimální. Kdyby cesta s celým 79 stála navíc nejvýše 3, předchozí odečty by stály nejvýše 2, protože $s(y)\ge1$. V zápisu §6 je proto $1\le w\le2$ a $u\in\{0,1\}$. Při $u=0$ je nejmenší kladný zbytek 53, při $u=1$ vyjde $w=1,y=5$ a už $s(y)=3$ kromě alespoň jednoho odečtu. Tím je přesně vysvětleno $6,6,4$ bez nutnosti věřit výstupu simulace rekurze. V tomto případě $a$ nesplňuje velikostní práh z §6, takže původní (4) zůstává nedotčena.
