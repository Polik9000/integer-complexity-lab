# T0028 · Dvojnásobná konstanta: $\#U(X)\ge\exp\bigl((\delta(2)/\ln2-\varepsilon)(\ln\ln X)^2\bigr)$

Vlastní úkol `…/loop/tasks/T0028-self.md`. Zlepšuje R-0317 (T0007, konstanta $\delta(2)/(2\ln2)\approx0{,}0773$).
Značení: $e=\delta(2)=2-3\log_32$, $M,V,\Phi$ jako v T0003 ($\Phi(D)=(D/e)2^{D/e}$), $\kappa(\Lambda,a,b)$ práh Věty A (R-0308).

## Myšlenka

T0007 dokazuje nestabilitu $N=a3^k+b$ přes Důsledek B, tedy celý afinní zákon s $\Lambda_0=\delta_{st}(a)+s(b)\approx2r+4$. Pro
nestabilitu ale stačí jednostranná mez $C(N)\ge3k+C(a)+3$ (T0025, Lemma 1). Tu dá Věta A použitá *sporem* s mnohem menším
$\Lambda=\delta(a)+2\approx r+4$: kdyby bylo $C(N)$ menší, měl by $N$ malý defekt, a pak by podle Věty A platil celý zákon, který
je s menší cenou v rozporu. Ztráta faktoru 2 z T0007 (tam uvedená u $s(c_r)+s(b)\approx2r$) tím zmizí.

## Lemma 1 (PROVEN; z Věty A)

Nechť $a\ge2$, $3\nmid a$, $b=(a+1)/3$ je celé, $F(a,b)\ge C(a)+3$ a $k\ge\kappa(\delta(a)+2,a,b)$. Pak $N=a3^k+b\in U$.
*Důkaz.* Předpokládejme $C(N)\le3k+C(a)+2$. Protože $N>a3^k$, je
$\delta(N)<3k+C(a)+2-3\log_3(a3^k)=\delta(a)+2=:\Lambda$. Věta A (R-0308) s tímto $\Lambda$ dává $C(N)=3k+F(a,b)\ge3k+C(a)+3$, spor.
Tedy $C(N)\ge3k+C(a)+3$. Protože $3N=a(3^{k+1}+1)+1$, je $C(3N)-3\le3k+C(a)+2<C(N)$, takže $N\in U$. ∎

## Lemma 2 (PROVEN; argument cest z T0007, Lemma 1)

Je-li $a\ge2$, $3\nmid a$, $b=(a+1)/3$ celé a $3\nmid b$, pak $F(a,b)\ge C_*(a)+\min(s(b),\gamma(a))$.
*Důkaz.* Jako případy (i)–(iii) v důkazu Lemmatu 1 z T0007 pro $j=0<h=1$:
- cesta jen s mocninami 3 jako násobiteli stojí aspoň $C_*(a)+s(b)$;
- cesta, jejíž první jiný násobitel je $3^vd$ s $1<d<a$, $d\mid a$, $3\nmid d$, stojí aspoň $C_*(d)+C_*(a/d)\ge C_*(a)+\gamma(a)$;
- násobitel $3^va$ je nemožný, protože dosažené offsety jsou $\le b<a$. ∎

Pro stabilní $a$ s $\gamma(a)\ge3$ a $s(b)\ge3$ je tedy $F(a,b)\ge C(a)+3$.

## Věta 3 (PROVEN; za stejných předpokladů jako R-0317: Věta A, Lemma C z T0003, kalkul cest rukopisu)

Rodina z T0007: $r\ge1$, $3\le\ell_1<\dots<\ell_r$, $a=\sum_i3^{\ell_i}+11$, $b=(a+1)/3$, $c_r=a-3^{\ell_r}$, $s(b)=s(c_r)=r+2$. Položme
$$A_r:=7\Phi(r+4)+10,\qquad A_r':=3\Phi(r+5)+10 .$$
Je-li $\ell_r\ge A_r+5\ell_{r-1}$ a $k\ge A_r'+5\ell_r$ ($\ell_0:=2$), pak $N=a3^k+b\in U$.
*Důkaz.*
1. *Stabilita a rezerva.* Lemma C(ii) z T0003 s $c=c_r$ a $H=2$: $a$ je stabilní s $C(a)=3\ell_r+s(c_r)$, pokud
   $\ell_r\ge\kappa_B(1,c_r)$ ($\Lambda_0=s(c_r)=r+2$, tedy $\kappa_B(1,c_r)\le7\Phi(r+3)+5\ell_{r-1}+9$). Dále $\gamma(a)>2$, pokud
   $\ell_r>2(M(r+4)+\lfloor\log_3c_r\rfloor)+\log_3(1+c_r)$, což je nejvýš $2\Phi(r+4)+3\ell_{r-1}+5$ (Lemma 0 z T0003,
   $\log_3(c_r+1)\le\ell_{r-1}+1$). Obojí kryje $A_r+5\ell_{r-1}$, stejně jako vedlejší podmínku $\ell_r>L(c_r)$, protože $L(c_r)\le\ell_{r-1}+1$.
   Protože $\gamma$ je celé, je $\gamma(a)\ge3$.
2. Podle Lemmatu 2 je $F(a,b)\ge C(a)+\min(r+2,3)=C(a)+3$.
3. $\delta(a)=3\ell_r+r+2-3\log_3a<r+2$, tedy $\Lambda:=\delta(a)+2<r+4$. Podle Lemmatu 0 z T0003 je
   $\kappa(\Lambda,a,b)\le2\Phi(r+4)+\Phi(r+5)+4\log_3(a+b+1)+3\le3\Phi(r+5)+4\ell_r+7\le k$ (užito $a+b+1<3^{\ell_r+1}$).
   Lemma 1 dává $N\in U$. ∎

## Věta 4 (hlavní; PROVEN za předpokladů Věty 3)

$$\#U(X)\ \ge\ \exp\Bigl(\bigl(\tfrac{\delta(2)}{\ln2}-\varepsilon\bigr)(\ln\ln X)^2\Bigr)\qquad\text{pro každé }\varepsilon>0\text{ a }X\ge X_0(\varepsilon),$$
$\delta(2)/\ln2\approx0{,}15467$. To je dvojnásobek konstanty z R-0317.

*Důkaz.* Doslova Věta 2 z T0007 s novými prahy. Nechť $L=\lfloor\log_3X\rfloor-1$, $\theta\in(0,1)$ a $r=\lfloor\theta\,e\log_2L\rfloor$
(v T0007 bylo $\theta(e/2)\log_2L$). Pak $\Phi(r+5)\le\frac{r+5}{e}2^{5/e}L^{\theta}=o(L)$, takže pro velká $L$ je
$A_r,A_r'\le L/200$ a intervaly z Věty 1 T0007 jsou neprázdné: $\ell_1<\dots<\ell_{r-1}$ v $[3,\lfloor L/40\rfloor]$,
$\ell_r\in[A_r+5\ell_{r-1},\lfloor L/7\rfloor]$, $k\in[A_r'+5\ell_r,L-\ell_r]$. Každé takové $N$ je $\le3^{L+1}\le X$ a podle Lemmatu 3
z T0007 ($k\ge5\ell_r$) jsou navzájem různá. Počet je aspoň $\binom{\lfloor L/40\rfloor-2}{r-1}\ge(L/(50r))^{r-1}$, tedy
$\ln\#U(X)\ge(r-1)\ln\frac{L}{50r}=\bigl(\theta\frac{e}{\ln2}-o(1)\bigr)(\ln L)^2$. Protože $\ln L=\ln\ln X-O(1)$ a $\theta<1$ je
libovolné, plyne tvrzení. ∎

**Poznámka 5 (podmíněně H-0010; náčrt, nepřezkoumáno řádek po řádku).** Za H-0010 jsou prahy Věty A a Lemmatu C řádu
$2^{\Lambda+O(\log\Lambda)}$ (R-0342 pro Větu A; pro Lemma C stejná záměna $M\to2^{D+H+6}$, $V\to V_H$, nepřezkoumáno). Stejné počítání
s $r=\lfloor\theta\log_2L\rfloor$ pak dává $\#U(X)\ge\exp((1/\ln2-\varepsilon)(\ln\ln X)^2)$, $1/\ln2\approx1{,}443$, tedy blízko stropu
této metody (asi 1,524, náčrt níže).

## Srovnání a meze

- R-0317: $\delta(2)/(2\ln2)\approx0{,}0773$. Nově: $\delta(2)/\ln2\approx0{,}1547$.
- **Bariéra R-0319 (1,524) se na nová čísla přímo nevztahuje** (upřesněno po oponentuře N). Omezuje množinu $S_{sep}$ čísel
  certifikovaných celým Důsledkem B ($k\ge\kappa_B$ s $\Lambda_0\approx2r+4$). Nová čísla mají $k\approx3\Phi(r+5)+5\ell_r$, což je pro
  $\theta>1/2$ hluboko pod $2M(2r+4)$, takže v $S_{sep}$ nejsou. Mimo Důsledek C′ z T0002 jsou také, protože certifikát je
  jednostranný.
- **Tvrzení 6 (PROVEN; z Věty 1 T0008, strop této metody).** Nechť $S_1(X)$ je množina čísel $N=a3^k+(a+1)/3\le X$
  s $k\ge\kappa(\delta(a)+2,a,(a+1)/3)$, tedy těch, která certifikuje Lemma 1. Pak
  $\#S_1(X)\le\exp((\beta+o(1))(\ln\ln X)^2)$ s $\beta=(\ln2+e\ln3/3)/(\ln2)^2\approx1{,}524$.
  *Důkaz.* $\kappa\ge2M(\delta(a)+2)\ge2\cdot2^{(\delta(a)+2)/e}$ a $k\le\log_3X$, tedy $\delta(a)\le e(\lambda-1)-2<e\lambda$,
  $\lambda=\log_2\log_3X$. $N$ je určené dvojicí $(a,k)$, kde $a\le X$ a $k\le\log_3X$. Věta 1 z T0008 s $s=e\lambda$ omezuje počet $a$
  stejně jako v Důsledku 2 tamtéž a činitel $\log_3X+1$ za $k$ se pohltí do $o(1)$. ∎ (Navrhl oponent N.)
  Mezi 0,1547 a 1,524 tedy pro tuto metodu zbývá faktor asi 10. Kladnou hustotu U jí dokázat nelze.
- Náčrt oponenta v T0007/T0012 (`UNVERIFIED`) pro čísla s $\delta<e\log_2\log_3n$ dává stejnou konstantu $e/\ln2$. Zde jde
  o nestabilní čísla s důkazem.
- Lean (R-0331) formalizuje jen slabší $(\log X)^{r+1}$; nová konstanta formalizovaná není.
- Poznámky oponenta: předpoklad $3\nmid a$ v Lemmatu 1 a $3\nmid b$ v Lemmatu 2 jsou zbytečné. Věta 3 dokazuje jen $N\in U$, ne
  jediný pokles $d_1=r$ z T0007, a počítání víc nepotřebuje.

## Oponentura N (independent-context AI check, same model)

`red-team/`: Lemma 1, Lemma 2, Věta 3 a Věta 4 jsou správné, číselně ověřené pro $r=1..39$. Opraveno: srovnání s bariérou
R-0319 a doplněná vedlejší podmínka $\ell_r>L(c_r)$.
