# T0007 · Víceparametrické rodiny: nadpolylogaritmicky mnoho nestabilních čísel

Atlas II, stopa A. Úkol `…/loop/tasks/T0007.md`, výsledek `…/loop/results/T0007.md`. Opírá se o Větu A, Důsledek B
a Lemma C z [T0003](../T0003-witness-size/README.md) (explicitní nástup afinní rekurence) a o rukopis PR #30
(Lemma 4.1, odstavec za (13), Prop. 4.3). $U$ = nestabilní čísla, $\#U(X)=\#(U\cap[1,X])$.

## Výsledek

**Věta 1.** Pro každé $r\ge1$ je $\#U(X)\ge c_r(\log X)^{r+1}$ pro $X\ge X_0(r)$, s $c_r>0$.

**Věta 2.** Pro každé $\varepsilon>0$ a $X\ge X_0(\varepsilon)$ je
$$\#U(X)\ge\exp\Bigl(\bigl(\tfrac{e}{2\ln2}-\varepsilon\bigr)(\ln\ln X)^2\Bigr),\qquad\tfrac{e}{2\ln2}\approx0{,}0773,$$
kde $e=2-3\log_32$. Počet nestabilních čísel tedy roste rychleji než každá mocnina $\log X$.

Dosud bylo rigorózně známo jen $\#U(X)\gg\log X$ (jedna rodina věty E). Kladnou hustotu to nedokazuje a podle T0002
(Důsledek C′) touto metodou ani dokázat nejde: certifikovaná čísla mají $\delta(n)<e\log_2\log_3n$, a konstrukce níže
tuto hranici skoro vyčerpává.

## 1. Jeden pokles pro libovolný stabilní koeficient

**Lemma 1.** Nechť $a\ge2$ je stabilní, $3\nmid a$, $h\ge1$, $b=(a+1)/3^h$ je celé, $3\nmid b$, $s(b)\ge3$ a
$\gamma(a)>s(b)$. Pak pro každé $k\ge\kappa_B(a,b)$ (Důsledek B v T0003) má $N=a3^k+b$ jediný kladný pokles,
$d_h(N)=s(b)-2$. Zejména $N\in U$.

*Důkaz* (argument Prop. 4.3 rukopisu bez předpokladu na tvar $a$). Podle Důsledku B je $L_j(N)-3k=F(a,3^jb)$ pro všechna
$j$. Cesty pro $F(a,3^jb)$: (i) jen mocniny 3 jako násobitelé: minimum $C_*(a)+s(b)=C(a)+s(b)$ (Lemma 4.1, $a$ stabilní);
(ii) první jiný násobitel $3^vd$ s $1<d<a$: cena $\ge C_*(a)+\gamma(a)>C(a)+s(b)$ (rukopis za (13)); (iii) první jiný
násobitel $3^va$: pro $j<h$ je každý dosažený offset $\le3^jb\le(a+1)/3<a$, tedy nemožné; pro $j\ge h$ je
$\gcd(a,b)=1$ (z $3^hb-a=1$) a $3\nmid a$, takže $a$ nedělí žádné $3^xb$ a před násobením musí být odečtení (cena
$\ge1$), násobitel stojí $C(3^va)-3v\ge C(a)$ a zbylý kladný offset u koeficientu 1 aspoň 1: celkem $\ge C(a)+2$. Pro
$j=h$ cesta „odečti 1, vyděl $a$, zbytek 1“ stojí přesně $C(a)+2$ ($3^hN=a(3^{k+h}+1)+1$). $L_j$ je nerostoucí, tedy
$L_j-3k=C(a)+s(b)$ pro $j<h$ a $C(a)+2$ pro $j\ge h$. ∎

## 2. Rodina

Zvol $h=1$, $c=11=(102)_3$, $r\ge1$ a exponenty $3\le\ell_1<\dots<\ell_r$, $k\ge1$. Polož
$$a=\sum_{i=1}^r3^{\ell_i}+11,\qquad b=\frac{a+1}{3}=\sum_{i=1}^r3^{\ell_i-1}+4,\qquad N=a3^k+b .$$
Pak $3\nmid a$ ($a\equiv2$), $3\nmid b$ ($b\equiv1$), $s(b)=r+2\ge3$ a $c_r:=a-3^{\ell_r}=\sum_{i<r}3^{\ell_i}+11$ má
$3\nmid c_r$, $s(c_r)=r+2$, $\log_3c_r<\ell_{r-1}+1$ (pro $r=1$: $c_1=11$, $\log_3c_1<\ell_0+1:=3$).

**Lemma 2.** Je-li
$$\ell_r\ge A_r+5\ell_{r-1},\quad A_r:=7\Phi(2r+4)+10,\qquad k\ge A_r'+5\ell_r,\quad A_r':=7\Phi(2r+5)+10,$$
($\Phi(D)=(D/e)2^{D/e}$, pro $r=1$ čti $\ell_0=2$), pak $N\in U$ s jediným poklesem $d_1(N)=r$.

*Důkaz.* $a=3^{\ell_r}+c_r$. Lemma C(ii) z T0003 s $c=c_r$: $a$ je stabilní s $C(a)=3\ell_r+s(c_r)$, pokud
$\ell_r\ge\kappa_B(1,c_r)$, a $\gamma(a)>H:=r+2=s(b)$, pokud $\ell_r>2(M(s(c_r)+H)+\lfloor\log_3c_r\rfloor)+\log_3(1+c_r)$
a $\ell_r>L(c_r)$. Podle Lemmatu 0 z T0003 ($M,V\le\Phi$ pro argument $\ge1/2$, $\Phi$ roste) je
$\kappa_B(1,c_r)\le7\Phi(r+3)+5\log_3(c_r+1)+4\le7\Phi(2r+4)+5\ell_{r-1}+9$ a druhá podmínka
$\le2\Phi(2r+4)+3\ell_{r-1}+5$. Obojí kryje první předpoklad. Pak Lemma 1 s $h=1$: $\Lambda_0=\delta_{st}(a)+s(b)
=\delta(a)+r+2<2r+4$ ($C(a)=3\ell_r+s(c_r)$), tedy $\kappa_B(a,b)\le7\Phi(2r+5)+5\log_3(a+b+1)+4\le7\Phi(2r+5)+5\ell_r+9$
($a+b+1<3^{\ell_r+1}$). ∎

**Lemma 3 (různost).** Různé přípustné $(\ell_1,\dots,\ell_r,k)$ dávají různá $N$. *Důkaz.* $k\ge5\ell_r$ a
$\ell_1\ge3$, takže trojkové číslice $N$ jsou: 1 na pozicích 0, 1 (z čísla 4) a $\ell_i-1\ge2$ (z $b$, všechny $<k$),
blok $c=(102)_3$ na pozicích $k..k+2$ a 1 na pozicích $\ell_i+k\ge k+3$. Nejnižší číslice 2 je na pozici $k$, tím je
určeno $k$ a z pozic nad $k+2$ všechna $\ell_i$. ∎

## 3. Počítání

Nechť $L=\lfloor\log_3X\rfloor-1$; každé přípustné $N$ s $\ell_r+k\le L$ je $\le3^{L+1}\le X$.

*Věta 1.* Pro pevné $r$ a $L\ge L_0(r)$ zvol $\ell_1<\dots<\ell_{r-1}$ v $[3,\lfloor L/40\rfloor]$, $\ell_r$ v
$[A_r+5\ell_{r-1},\lfloor L/7\rfloor]$ a $k$ v $[A_r'+5\ell_r,L-\ell_r]$. Délky intervalů jsou aspoň $L/40-4$,
$L/7-L/8-A_r-1$ a $L-6L/7-A_r'-1$, takže počet je $\ge\binom{\lfloor L/40\rfloor-2}{r-1}(L/60)(L/8)\gg_rL^{r+1}$.
S Lemmaty 2–3: $\#U(X)\ge c_r(\log X)^{r+1}$. ∎

*Věta 2.* Zvol $\theta\in(0,1)$ a $r=\lfloor\theta\,(e/2)\log_2L\rfloor$. Pak $7\Phi(2r+5)\le7\cdot\tfrac{2r+5}{e}
2^{5/e}L^{\theta}=o(L)$, takže pro velká $L$ platí $A_r,A_r'\le L/200$ a výběr z důkazu Věty 1 je přípustný. Počet je
aspoň $\binom{\lfloor L/40\rfloor-2}{r-1}\ge\bigl(\tfrac{L}{50r}\bigr)^{r-1}$, tedy
$\ln\#U(X)\ge(r-1)\ln\frac{L}{50r}=\bigl(\theta\tfrac{e}{2\ln2}-o(1)\bigr)(\ln L)^2$. Protože $\ln L=\ln\ln X-O(1)$ a
$\theta<1$ je libovolné, plyne Věta 2. ∎

## 4. Kontrola na datech (OBSERVATION)

`famcheck.py` nad tabulkou do $4\cdot10^9$ (EXP-0011): u členů s $3N\le4\cdot10^9$ se předpovězený vzor (jediný pokles
$r$ v kroku 1, v pozorovaném horizontu) objevil u 81 z 135 ($r=1$), 41 z 661 ($r=2$), 34 z 2 227 ($r=3$). To není
v rozporu: dokázané prahy $A_r$ jsou astronomické a malé členy je nesplňují. Pro $r=1$ se $d_1=1$ ukazuje zhruba od
$k\approx\ell+3$ (mřížka $\ell\le12$, $k\le16$), tedy skutečný nástup je asi lineární se sklonem 1, ne 5.

## Co není ukázáno

Kladná hustota (vyloučeno pro tuto metodu, T0002 C′). Jestli lze dostat $\exp(c(\log\log X)^A)$ s $A>2$ nebo
$X^{o(1)}$ jinou konstrukcí. Celý důkaz stojí na Větě A z T0003 (nezávislá oponentura probíhá).
