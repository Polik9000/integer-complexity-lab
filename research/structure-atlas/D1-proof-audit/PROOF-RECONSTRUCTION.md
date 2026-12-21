# D1 · Nezávislá rekonstrukce důkazů

Kontroluji [revizi 48f5a47](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). Čísla (1)–(8) patří [PATTERNS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md). Důkazy níže jsou matematické, se stavem `PROVEN` v uvedených mezích. Kde přidávám vlastní mez nebo odvození, výslovně to uvádím. [ISSUES.md](ISSUES.md) rozlišuje platnost původní argumentace od navržených doplnění.

## 1. Přesná úloha a základní odhady

Výrazy jsou konečné binární stromy, list je jednička, vnitřní operace jsou sčítání a násobení. Cena je počet listů včetně všech opakování. $P=C$ dovoluje obě operace bez omezení, $P=I$ u každého součtu požaduje alespoň jeden operand hodnoty 1. V obou případech lze dosadit levnější podstrom stejné hodnoty a ušetřit i v celku. Součin s jedničkou nikdy není optimální. Těsný kořen znamená operaci dosahující minima, dvojici operandů bereme bez pořadí.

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
