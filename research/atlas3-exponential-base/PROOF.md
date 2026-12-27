# Důkaz exponenciální báze 2

**Atlas III A, RQ-15.** Status `PROVEN`, ruční důkaz s níže uvedenými
závislostmi z Atlasu I a II. Nezávislá oponentura nové konstrukce zatím chybí.
Odhad z PR #37 není předpokladem žádného kroku.

Pro kladné celé $m$ je $C(m)$ nejmenší počet jedniček ve výrazu pro $m$
s operacemi $+$ a $\times$. Položme

$$
L_j(m)=C(3^jm)-3j,\qquad C_*(m)=\min_{j\ge0} L_j(m),\qquad
K(m)=\min\{j\ge0:L_j(m)=C_*(m)\}.
$$

Minimum existuje, protože celočíselná posloupnost $L_j$ neroste a zdola
ji omezuje $3\log_3 m$ (Selfridgeova mez). Budeme psát
$\delta(m)=C(m)-3\log_3m$, $\delta_{\rm st}(m)=C_*(m)-3\log_3m$,
$s(m)=s_3(m)$, $s(0)=0$ a pro reálné $D\ge0$

$$
K_{\max}(D)=\sup\{K(m):m\ge1,\ \delta_{\rm st}(m)\le D\}.
$$

## Věta A

Pro každé celé $r\ge2$ existují libovolně velká $N$ taková, že

$$
K(N)\ge 2^r,\qquad \delta_{\rm st}(N)<r+4 .
$$

Speciálně pro všechna reálná $D\ge6$ platí

$$
2^{\lfloor D\rfloor-4}\le K_{\max}(D)\le4096(D+2)^2\,2^D,
\qquad
\boxed{\displaystyle\lim_{D\to\infty}K_{\max}(D)^{1/D}=2}.
$$

### 1. Dvě dříve dokázané vlastnosti

Použijeme tyto kvalitativní verze. Obě jsou k dispozici už na základní
revizi `55a6586`, bez výsledků PR #37.

1. Pro pevná $B\ge1,c\ge0,H\ge0$ (celá) a všechna dost velká $\ell$
   platí následující separace. Pokud $uv=3^\ell B+c$, $1\le u\le v$ a
   $C_*(u)+C_*(v)\le3\ell+H$, potom $u\mid c$ a $u\mid 3^\ell B$.
   Viz [`sep_mul`](../../lean/IntegerComplexity/Atlas/Separation.lean).
2. Pro pevná $a>0,x\ge0$ platí $C(3^ka+x)=3k+F(a,x)$ pro všechna dost velká $k$.
   Viz [`column`](../../lean/IntegerComplexity/Atlas/Affine.lean). Cena $F$ je
   minimum cen cest z $(a,x)$. Při nulovém zbytku se platí $C_*(a)$.
   Lze odečíst $0<z\le x$ za $C(z)$ nebo při $a=ud$, $x=3^\rho u y$,
   $3\nmid u$, $3^\rho u>1$, $y>0$ pokračovat z $(d,y)$ za $L_\rho(u)$.
   Každá cesta stojí aspoň $C_*(a)$ ze subaditivity $C_*$ při násobení.
   Odečítáním jednotek podle trojkových číslic a dělením třemi za nulu
   lze dosáhnout ceny $C_*(a)+s(x)$.

Vstup 1 lze také rychle odvodit z omezenosti $s$ při omezeném stabilním
defektu. Součet defektů činitelů je nejvýše $H$, takže $s(u)s(v)$ je
omezen nezávisle na $\ell$. Zvolme pevné $t$ s $3^t>c$ a pišme
$v=v_0+3^t v_1$, $0\le v_0<3^t$. Pro $\ell\ge t$ je $u v_0\equiv c\bmod 3^t$,
tedy $u v_0\ge c$. Z $u\le\sqrt{3^\ell B+c}$ plyne pro dost velká $\ell$
také $u v_0<3^{\lfloor 2\ell/3\rfloor}$. Kdyby $q=u v_0-c>0$, číslo
$3^t u v_1=3^\ell B-q$ má ciferný součet aspoň
$2\ell-s(q-1)\ge2\ell-2\lfloor2\ell/3\rfloor$, ale nanejvýš $s(u)s(v)$.
Zbývá $u v_0=c$, což dokazuje obě dělitelnosti.

### 2. Oddělení součinu jedinou jedničkou

Pro pevné $B>0$ s $3\nmid B+1$ položme

$$
a=3^\ell B+(B+1)=B(3^\ell+1)+1 .
$$

Pro každé pevné celé $G\ge0$ a všechna dost velká $\ell$ platí

$$
uv=a,\quad u,v>1\quad\Longrightarrow\quad
C_*(u)+C_*(v)>C_*(a)+G . \tag{1}
$$

Vskutku $C_*(a)\le C(a)\le3\ell+C(B)+2$ pro $\ell\ge1$.
Při porušení (1) a $u\le v$ použijeme separaci s **pevným**
$H=C(B)+2+G$, $c=B+1$. Potom $u\mid B+1$, tedy $3\nmid u$,
a z $u\mid3^\ell B$ dostáváme $u\mid B$. Nutně $u=1$, spor.
To je důvod pro přičtení jedničky v definici $a$. Nepotřebujeme
prvočíselnost $a$, stabilitu $B$ ani přesnou cenu $B$.

### 3. Přenos na dobu čekání

Nechť $a>1$ splňuje (1), $h\ge1$, $b>0$, $3^h b=a+1$ a
$G\ge s(b)>C(a)+2-C_*(a)$. Pak pro všechna dost velká $k$ má
$N=3^k a+b$ vlastnosti

$$
 K(N)\ge h,\qquad \delta_{\rm st}(N)<\delta(a)+2 . \tag{2}
$$

Jde o [T0040, větu 1](../atlas2/T0040-K-general/README.md)
([`shift_family`](../../lean/IntegerComplexity/Atlas2/ShiftPrime.lean)).
Pro úplnost, pro $0\le j<h$ je $x=3^jb\le(a+1)/3<a$.
V cestě pro $F(a,x)$ nelze odebrat najednou celý nenulový koeficient
$a$ jako násobitel, neboť zbytek jen klesá. První odebrání vlastního
činitele $u>1$ by spolu s pokračováním stálo nejméně
$C_*(u)+C_*(a/u)>C_*(a)+G$. Bez takového kroku stojí cesta aspoň
$C_*(a)+s(x)$, protože dělení třemi nemění ciferný součet a
$s(z)\le C(z)$. Horní cesta z §1 tedy dává přesnou rovnost

$$
L_j(N)=3k+C_*(a)+s(b)\qquad (0\le j<h)
$$

pro jedno společné dost velké $k$ a všechny větší exponenty. Stačí maximum
konečně mnoha prahů. Naopak $3^hN=a(3^{k+h}+1)+1$ dává
$L_h(N)\le3k+C(a)+2$. Přísné porovnání vylučuje **všechny** dřívější
indexy. Z $N>3^ka$ plyne i druhá nerovnost (2). Pozdější pokles nevadí.

### 4. Volba bloku

Zvolme $r\ge2$, $h=2^r$, $B=2(3^h-1)$. Zde $B\equiv1\bmod3$.
Teleskopický součin

$$
 B=4\prod_{i=0}^{r-1}(3^{2^i}+1)
$$

dává $C(B)\le4+3(h-1)+r=3h+r+1$. Vezměme $G=2h+2$
a až poté $\ell\ge h+1$ tak velké, že platí (1). Máme

$$
a=B(3^\ell+1)+1,\qquad b=3^{\ell-h}B+2,\qquad a+1=3^h b .
$$

Trojkový zápis $B=3^h+(3^h-2)$ dává $s(B)=2h$ a oddělené
bloky dávají $s(b)=2h+2=G$. Dále $B\ge(16/9)3^h$ a $(16/9)^3>3$,
takže $3\log_3 a>3(\ell+h)+1$. Z toho

$$
 C(a)+2-C_*(a)\le\delta(a)+2
 \le 3(\ell+h)+r+5-3\log_3 a < r+4 <2h+2 .
$$

Poslední ostrá nerovnost platí od $r=2$ indukcí. Použití (2) dokončuje
konstrukci. Pořadí voleb je $r$, pak $\ell$ a teprve nakonec $k$.
Všichni tito svědci s $k\ge1$ jsou $2\bmod3$.

### 5. Limita

Položme $r=\lfloor D\rfloor-4$ pro reálné $D\ge6$.
Dolní odhad platí v každém bodě díky $r+4\le D$.
Horní odhad je [PR #34, afaa260](https://github.com/Polik9000/integer-complexity-lab/tree/afaa260b3f3eb2186c1112396678a887c81560f2/lean-real/AtlasReal)
s [kontrolou #35](https://github.com/Polik9000/integer-complexity-lab/blob/0b5d2a4b02cf9607dd9519c8d072597f1d8e0172/research/atlas2-formalization-audit/POSUDEK.md).
Tudíž

$$
1-\frac5D<\frac{\log_2 K_{\max}(D)}D
\le1+\frac{12+2\log_2(D+2)}D .
$$

Obě krajní meze jdou k jedné. Umocněním dvou dostáváme limitu 2,
i pro reálné $D$. Zejména žádné $c<2$ nedává horní mez $c^{D+o(D)}$
pro $1<c<2$, ani po násobení polynomem. Zde se nedokazuje existence limity
$K_{\max}(D)/2^D$.
