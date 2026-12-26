# T0003 · Horní mez nejmenšího svědka vzoru poklesů

Atlas II, stopa B. Úkol `…/loop/tasks/T0003.md`, výsledek `…/loop/results/T0003.md`. Odkazy „rukopis“ míří na
`papers/integer-complexity-drop-patterns/manuscript/main.tex` ve větvi `research/structure-atlas-f2-manuscript`
(commit 3276432, PR #30); čísla rovnic jsou průběžná (1)–(30), věty a lemmata číslované po oddílech.

## Shrnutí

Pro vzor $d$ (nezáporná celá čísla s konečným nosičem, $d\ne0$) je $w(d)$ nejmenší $n$ s $(d_j(n))_{j\ge1}=d$.
Důkaz věty E ve formě rukopisu dává svědky velikosti **věže výšky asi $R+2$** ($R$ = počet kladných poklesů): práh
každé etapy je polynomiální ve velikosti předchozího koeficientu. Ukazujeme, že všechny prahy rukopisu lze řídit jen
**mezí defektu** uzlu a logaritmem velikosti (Věta A). Z toho plyne:

* jeden pokles $d_h=G$: $\log_2\log_3 w\le\Xi/e+\log_2(\Xi/e)+5{,}65$, $\Xi=2G+2h+3$ (Věta D), tj. **dvojitá exponenciála**;
* obecný vzor: $\log_2\log_2\log_3 w(d)\le R+5{,}23+\max\{(h+5)/e+\log_2((h+5)/e)+4{,}40,\ \log_2\Pi+5{,}91\}$,
  kde $h$ je největší mezera mezi poklesy a $\Pi=\Delta+RK+K+R+1$ (Věta E′), tj. **trojitá exponenciála pevné výšky**;
* dolní mez $w(d)\ge2^{(\Delta-1)/1{,}1073}$ (Tvrzení F); vůči $K$ jen polynomiální $\log_2 w\ge0{,}0968\log_2K-O(\log\log K)$.

Skutečná minima jsou nepoměrně menší: nejmenší $n$ s prvním poklesem právě v kroku $h$ má pro $h\le8$
$\log_3n\le h+5{,}3$ (nejhůř $h=2$, jinak $\le h+4{,}5$), nejmenší $n$ s $d_1\ge G$ pro $G\le5$ má $\log_3n\approx4{,}1G-2$ (§7). Mezera je tedy obrovská
a podle §8 ji nelze zavřít touž metodou (číslicová separace potřebuje práh exponenciální v defektu).

Konstanta: $e=2-3\log_32\approx0{,}107210$, $1/e\approx9{,}327$. Funkce z rovnice (7) rukopisu:
$M(D)=\lceil2^{D/e}\rceil$, $T(D)=\lceil2\cdot3^{D/3}\rceil$, $B(D)=\lceil\log_3T(D)\rceil$,
$V(D)=\lfloor D/e\rfloor(B(D)+\lfloor M(D)/2\rfloor)$; všechny jsou neklesající. $L(b)=\lfloor\log_3b\rfloor+1$
(počet trojkových číslic), $s$ trojkový ciferný součet, $F(a,b)$ rekurence (10) rukopisu.

**Lemma 0 (elementární).** Pro $D\ge1/2$ je $M(D)\le\Phi(D)$ a $V(D)\le\Phi(D)$, kde $\Phi(D)=(D/e)2^{D/e}$
je rostoucí. *Důkaz:* $B(D)\le D/3+2$, $M(D)\le2^{D/e}+1$, a pro $D\ge1/2$ je $2^{D/e}\ge2D/3+5$ i $D/e\ge4{,}6$.

**Lemma 2.2′ (zesílení Lemmatu 2.2 rukopisu).** Je-li $n\ne1$ a $\delta_{st}(n)\le D$, pak $K(n)\le V(D)$.
*Důkaz.* Pro $K=K(n)>0$ a $m=3^Kn$ je $m>3$ (jinak $n=1$) a $\delta(m)=\delta_{st}(n)$. Důkaz Lemmatu 2.2 rukopisu
v případě $m>3$ používá předpoklad jen přes $\delta(m)\le D$ (počet terminálních činitelů $\le\lfloor\delta(m)/e\rfloor$,
pro každého $x\le T(\delta(m))$, $s(y)\le M(\delta(m))$) a první dosažení minima v $K$; samotné $\delta(n)$ potřebuje
jen v případě $m=3$. Výjimka $n=1$ je nutná: pro $D<e$ je $V(D)=0$, ale $K(1)=1$ a $\delta_{st}(1)=0$. ∎

## 1. Separace řízená jen mezí defektu

**Lemma S.** Nechť $a,b\ge1$, $N=a3^k+b$, $\Lambda\ge\delta(N)$, $H\ge0$ a
$$k>2\bigl(M(\Lambda+H)+\lfloor\log_3b\rfloor\bigr)+\log_3(a+b).$$
Pak (i) menší sčítanec každého těsného součtu $N$ je nejvýš $b$; (ii) každý rozklad $N=df$, $1<d\le f$, těsný nebo se
$C_*(d)+C_*(f)\le C_*(N)+H$, má $d\mid b$ a $d\mid a3^k$.

*Důkaz.* Doslova důkaz Lemmatu 3.1 rukopisu (jeho krok 3 potřebuje $b<3^k$, což plyne z $k>2\lfloor\log_3b\rfloor+2$).
Ten z $D=C(a)+C(b)$ používá jen nerovnost $\delta(N)\le D$: v (i) přes
$x\le T(\delta(N))$ a $s(y)\le2^{\delta(y)/e}\le2^{\delta(N)/e}$ (Lemma 2.1), v (ii) přes
$s(d)s(f)\le2^{(\delta(d)+\delta(f))/e}$, resp. $\le2^{(\delta_*(d)+\delta_*(f))/e}\le2^{(\delta(N)+H)/e}$.
Podmínky (i) $3^k>T(\Lambda)$ a $2k-2B(\Lambda)>M(\Lambda)$ plynou z $k>2M(\Lambda)$, protože
$3M(\Lambda)\ge2B(\Lambda)$ a $2M(\Lambda)\ge B(\Lambda)\ge\log_3T(\Lambda)$ (pro $\Lambda<1$ je $B\le1$; jinak $B\le\Lambda/3+2$ a
$M\ge2^{\Lambda/e}\ge1+6{,}4\Lambda$). ∎

**Pozorování P (dědění meze).** Je-li $N=x+y$ těsný součet, $x\le y$, $N\ge4$, pak $\delta(y)<\delta(N)$
(Lemma 2.1: přírůstek $\ge e$). Je-li $N=df$ těsný součin, pak $\delta(N/d)=\delta(N)-\delta(d)\le\delta(N)$.

## 2. Afinní rekurence s explicitním nástupem

Pro $\Lambda\ge0$, $a\ge1$, $b\ge0$ položme
$$\kappa(\Lambda,a,b)=2M(\Lambda)+V(\Lambda+1)+3\log_3(b+1)+\log_3(a+b)+3 .$$

**Věta A.** Je-li $k\ge\kappa(\Lambda,a,b)$, $N=a3^k+b$ a $\delta(N)\le\Lambda$, pak $C(N)=3k+F(a,b)$.

*Důkaz* indukcí podle $b$ (pro všechna $a$ a $k$ zároveň).

*$b=0$.* Pro $a\ne1$ je $\delta_{st}(a)\le\delta(a3^k)\le\Lambda$ a Lemma 2.2′ dává $K(a)\le V(\Lambda)<k$, tedy $C(a3^k)=C_*(a)+3k$. Pro $a=1$ je
$C(3^k)=3k$ ($k\ge1$) a $F(1,0)=0$.

*$b>0$, dolní mez.* Vezmi optimální formuli pro $N$ ($N\ge3^k+1\ge4$). Podmínka Lemmatu S s $H=0$ (ostrá nerovnost) platí, protože
$V(\Lambda+1)+3\log_3(b+1)+3>2\lfloor\log_3b\rfloor+2$; tím je i $b<3^k$. Je-li kořen těsný součet $x+(N-x)$, je $x\le b$, potomek
$N-x=a3^k+(b-x)$ má $\delta<\Lambda$ (P) a $\kappa(\Lambda,a,b-x)\le\kappa(\Lambda,a,b)$, takže indukce dává
$C(N)=C(x)+3k+F(a,b-x)\ge3k+F(a,b)$ (návěští „Add $x$“). Je-li kořen těsný součin $d\cdot(N/d)$, je $d=3^ru$,
$d\mid b$, $u\mid a$, potomek $(a/u)3^{k-r}+b/d$ má $\delta\le\Lambda$ (P) a
$\kappa(\Lambda,a/u,b/d)\le\kappa(\Lambda,a,b)-r$: pro $r\ge1$ je
$3\log_3(b+1)-3\log_3(b/d+1)\ge3\log_3(d/2)\ge3r-1{,}9\ge r$ (užito $3^r\le d\le b$), pro $r=0$ triviálně, a
$\log_3(a/u+b/d)\le\log_3(a+b)$. Indukce dává $C(N)\ge C(d)-3r+3k+F(a/u,b/d)\ge3k+F(a,b)$.

*$b>0$, horní mez.* Uskutečni optimální cestu pro $F(a,b)$ jako formuli (jako v důkazu Prop. 3.2). Odečtení jsou
vždy proveditelná, dělení $3^ru$ potřebuje jen $r\le k-p$. V koncovém stavu $(A,0,p)$ stojí $A3^{k-p}$ za
$C_*(A)+3(k-p)$, pokud $k-p\ge K(A)$. Z dolní meze a $\delta(N)\le\Lambda$ je
$F(a,b)\le C(N)-3k\le3\log_3(a+b3^{-k})+\Lambda$; cena cesty je aspoň $3\log_3a+\delta_{st}(A)$ (poplatky násobení
$\ge C_*(u)\ge3\log_3u$, $a=A\prod u$). Protože $3^k\ge3b$, je $\delta_{st}(A)<\Lambda+1$, tedy
$K(A)\le V(\Lambda+1)$ (Lemma 2.2′ pro $A\ne1$; $K(1)=1$). Offsety zůstávají kladná celá čísla až do posledního
odečtení, takže součin všech násobitelů je $\le b$, tedy $3^p\le b$. Proto $k-p\ge\kappa-\log_3b>V(\Lambda+1)\ge K(A)$
a $k-p>1=K(1)$. ∎

**Důsledek B (jeden práh pro všechny kroky).** Nechť $a,b\ge1$, $\Lambda_0=\delta_{st}(a)+s(b)$, $V_0=V(\Lambda_0)$ a
$$k\ge\kappa_B(a,b):=\kappa(\Lambda_0,a,b)+4V_0+L(b).$$
Pak pro $N=a3^k+b$ a všechna $j\ge0$ je $L_j(N)-3k=F(a,3^jb)$, $K(N)\le V_0$ a
$C_*(N)-3k=\min_{0\le i\le V_0}F(a,3^ib)$.

*Důkaz.* Hornerovo schéma na číslice $b$ nad $a3^{k-L(b)}$ dává pro $k-L(b)\ge K(a)$ (a $K(a)\le V_0$: pro $a\ne1$ z Lemmatu 2.2′, pro $a=1$ protože $\Lambda_0\ge s(b)\ge1$ a
$V(1)=2898\ge1$)
$C(N)\le C_*(a)+3k+s(b)$, tedy $\delta(N)<\Lambda_0$. Pro $j\le V_0$ je $\delta(3^jN)\le\delta(N)$ a
$\kappa(\Lambda_0,a,3^jb)\le\kappa(\Lambda_0,a,b)+4j$, takže Věta A dává $C(3^jN)=3(k+j)+F(a,3^jb)$. Pro $N\ne1$ je podle Lemmatu 2.2′
$K(N)\le V(\delta_{st}(N))\le V_0$, tedy $L_j=L_{V_0}$ pro $j>V_0$; identita $F(a,3^jb)=F(a,3^{V_0}b)$ plyne
z téhož argumentu pro jedno dost velké $k'$ (jako v Cor. 3.3 rukopisu). ∎

**Lemma C (přenos a semínko, explicitně).** (i) Nechť $0<b<a$, $3\nmid b$, $H\ge0$, $\gamma(a)>H+s(b)$,
$\Lambda_0=\delta_{st}(a)+s(b)$. Pro $k\ge\kappa_C:=\kappa(\Lambda_0+H,a,b)+4V(\Lambda_0+H)+L(b)$ je
$\gamma(a3^k+b)>H$. (ii) Pro $c\ge1$, $3\nmid c$: $3^\ell+c$ je stabilní s cenou $3\ell+s(c)$ pro
$\ell\ge\kappa_B(1,c)$, a $\gamma(3^\ell+c)>H$ pro $\ell>2(M(s(c)+H)+\lfloor\log_3c\rfloor)+\log_3(1+c)$, $\ell>L(c)$
(Horner nad $3^{\ell-L(c)}$ potřebuje $\ell-L(c)\ge K(1)=1$).

*Důkaz.* (i) Jako Lemma 4.2 rukopisu. Rozklad $N=df$ s přebytkem $\le H$: Lemma S se slackem $H$ a
$\Lambda=\Lambda_0\ge\delta(N)$ dává $d\mid b$, $d\mid a$, $1<d\le b<a$. Horní mez $C_*(N)\le C(N)\le3k+C_*(a)+s(b)$
(Horner). Dolní mez $C_*(N/d)\ge3k+C_*(a/d)$: z přebytku je $\delta_{st}(N/d)\le\delta(N)+H\le\Lambda_0+H$; pro
$K'=K(N/d)\le V(\Lambda_0+H)$ (Lemma 2.2′) a $m'=3^{K'}N/d=(a/d)3^{k+K'}+3^{K'}b/d$ je $\delta(m')=\delta_{st}(N/d)$ a
Věta A s $\Lambda_0+H$ dává $C(m')=3(k+K')+F(a/d,3^{K'}b/d)\ge3(k+K')+C_*(a/d)$ (Lemma 4.1). Přebytek je tedy
$\ge\gamma(a)-s(b)>H$, spor. (ii) Důsledek B s $a=1$ ($F(1,\cdot)=s(\cdot)$, $\delta_{st}(1)=0$); pro $\gamma$ Lemma S se
slackem a $\delta(3^\ell+c)\le s(c)$: dělitel $d>1$ by dělil $c$ i $3^\ell$. ∎

## 3. Jeden předepsaný pokles

**Věta D.** Pro $h,G\ge1$ existuje $n$ s jediným kladným poklesem $d_h(n)=G$ a
$$\log_2\log_3n\le\Xi/e+\log_2(\Xi/e)+\log_250,\qquad\Xi=2G+2h+3 .$$

*Důkaz.* Konstrukce Prop. 4.3 rukopisu: $B_0=(3^{G+1}-1)/2$, $c=3^hB_0-1$ ($3\nmid c$, $s(c)=G+2h$,
$\log_3c<h+G+1$), $a=3^\ell+c$, $b=3^{\ell-h}+B_0$ ($s(b)=G+2$), $N=a3^k+b$. Důkaz Prop. 4.3 potřebuje: $\ell>h+G$,
$a$ stabilní, $\gamma(a)>G+2$ a pro $N$ rovnosti Cor. 3.3; zbytek je čistá analýza cest v $F$. Podle Lemma C(ii) stačí
$\ell\ge\ell^*:=\max\{\kappa_B(1,c),\,2(M(2G+2h+2)+h+G+1)+h+G+2\}$, podle Důsledku B $k\ge\kappa_B(a,b)$, kde
$\Lambda_0=\delta(a)+G+2<2G+2h+2$. Lemma 0 a $\Xi\ge2G+2h+2$: $\kappa_B(1,c)\le7\Phi(\Xi)+5(h+G+2)+4$, tedy
$\ell^*\le7\Phi(\Xi)+5(h+G)+15$; $\kappa_B(a,b)\le7\Phi(\Xi)+5\log_3(a+b+1)+4\le7\Phi(\Xi)+5\ell^*+14$.
Pro $n=N$ s $\ell=\lceil\ell^*\rceil$, $k=\lceil\kappa_B(a,b)\rceil$ je $\log_3n\le\ell+k+1\le6\ell^*+7\Phi(\Xi)+17\le49\Phi(\Xi)+30(h+G)+107\le50\Phi(\Xi)$
(poslední krok: $\Phi(\Xi)\ge\Phi(7)>2^{65}$). ∎

Pro $h=G=1$: $\log_2\log_3w\le77{,}0$; pro $(h,G)=(8,1)$: $\le209{,}1$ (`bounds.py`). Rukopis v tomtéž místě
(práh s $D=C(a)+C(b)\approx3\ell$) dává $k\approx2^{3\ell/e}$, tedy **trojitou** exponenciálu.

## 4. Obecný vzor

**Věta E′.** Nechť $d\ne0$ má $R$ kladných poklesů, poslední v kroku $K$, mezery $h_i$ (první od nuly),
$h=\max h_i$, součet $\Delta$. Pak
$$\log_2\log_2\log_3w(d)\le R+5{,}23+\max\Bigl\{\tfrac{h+5}{e}+\log_2\tfrac{h+5}{e}+4{,}40,\ \log_2\Pi+5{,}91\Bigr\},
\qquad\Pi=\Delta+RK+K+R+1 .$$

*Důkaz.* Konstrukce §6–§7 rukopisu se značením tamtéž ($Q_i$, $J=K$, $P$, $W_i$, $S_i$, $g_i$, plánované úspory
$D_i$, $\varepsilon_i$, $z_i$, $\rho_i$, $t_i=3^{z_i}+\rho_i$, $c$, $a_0=3^\ell+c$, $b_i$, $a_i$). Všechna „dost velká“
místa nahradíme explicitními hodnotami.

1. *Volba $m$.* Položme $\Gamma=\sum G_\lambda+3RK$ (shora omezuje všechna $g_i$ i $D_i$), $Q_0=K+3R+1$
   a $Z_0=7\Phi(h+5)+5Q_0+4$. Platí $s(\rho_i)=h_i+2\varepsilon_i\le h+4$, $3\nmid\rho_i$ a
   $\log_3(\rho_i+1)\le p_i+2=Q_{i-1}-1<Q_0$, takže $\kappa_B(1,\rho_i)\le Z_0$ a pro $z_i\ge Z_0$ je $t_i$ stabilní
   s $C(t_i)=3z_i+h_i+2\varepsilon_i$ (Lemma C(ii)). Volíme
   $m:=\lceil m^*\rceil$, $m^*:=3Z_0+3Q_0+3K+2\Gamma+3h+6$ ($m^*$ není celé, protože $Z_0$ obsahuje $\Phi$; opraveno v T0012). Pak $z_1\ge(m+Q_0+2-\Gamma-2h-4)/3\ge\max(Z_0,Q_0+K+1)$;
   $3(z_{i+1}-z_i)\ge S_i-2\Gamma-2h-4\ge W_0-h-2\Gamma-2h-4>0$ (užito $W_i=2W_{i-1}+1-h_i$, $S_i\ge W_0-h$);
   $z_R\le W_{R-1}/3<P-K$. Tím platí (27) a stabilita všech $t_i$.
2. *Meze defektu.* $W_R\le2^RW_0=2^R(m+Q_0+2)\le2^R(m^*+Q_0+3)$ (protože $h_i\ge1$; zpřesněno v T0012). Indukcí $\delta_{st}(a_i)\le\delta(a_i)<W_i-1$
   ($\delta(a_0)<s(c)=W_0-1$; Horner v kroku $i$). Pro etapu $i$ je tedy $\Lambda_i=\delta_{st}(a_{i-1})+S_i<W_R-1$ a
   rezerva $H_i=\sum_{\lambda>i}S_\lambda\le W_R$, $\Lambda_i+H_i<W_R-1$ (protože $\delta_{st}(a_{i-1})+\sum_{\lambda\ge i}S_\lambda<W_{i-1}-1+\sum_{\lambda\ge i}S_\lambda\le W_R-1$). *(Opraveno v T0012: člen $V(\Lambda+H+1)$ v Lemmatu C(i) potřebuje $\Lambda_i+H_i<W_R-1$, ne jen $<W_R$; plyne to z vlastní meze $\delta_{st}(a_{i-1})<W_{i-1}-1$.)*
3. *Volba $\ell$.* Stačí $\ell^*=7\Phi(W_R)+5(P+m+2)+W_R^2+2W_R+2\le8\Phi(W_R)$: pokrývá $\ell>P+m$, stabilitu $a_0$
   ($\kappa_B(1,c)$, $s(c)<W_R$, $\log_3(c+1)\le P+m+1$), $\gamma(a_0)>\sum S_\lambda$ (Lemma C(ii) s $s(c)+H<W_R$)
   a velikostní podmínky (15) první etapy ($\log_3t_1\le W_R$, $\beta_1\le W_R$, $W_0S_1/2\le W_R^2/2$).
4. *Volba $k_i$.* Stačí $k_i^*=7\Phi(W_R)+5\log_3(a_{i-1}+1)+L(b_i)+P+K+W_R^2+2W_R+6$: pokrývá Důsledek B pro
   $(a_{i-1},b_i)$ (tím Lemma 5.1 a 6.1), Lemma C(i) s $H_i$ (rezerva (30); dříve chybně „(39)“), $k_i>P+K$, $3^{k_i}>b_i$
   a velikostní podmínky další etapy.
5. *Velikost.* Volíme $k_i=\lceil k_i^*\rceil$. Z $a_i<(a_{i-1}+1)3^{k_i}$ plyne
   $\alpha_i=\log_3a_i<\alpha_{i-1}+k_i^*+2$ (jedna jednotka pro strop a jedna pro $\log_3(a_{i-1}+1)$).
   Pro $W=W_R$ máme $L(b_i)\le\alpha_{i-1}+1$, $P\le2W$ a $K\le W$. Tedy
   $\alpha_i\le7\alpha_{i-1}+7\Phi(W)+W^2+5W+14\le7\alpha_{i-1}+8\Phi(W)$.
   Protože $\alpha_0\le\ell^*+1+\log_32\le8\Phi(W)$, součet geometrické řady dává $\alpha_R<10\cdot7^R\Phi(W)$, tedy
   $\log_3w(d)\le\alpha_R+1\le17\cdot7^R\Phi(W_R)$ a
   $\log_2\log_3w\le W_R/e+\log_2(W_R/e)+2{,}81R+4{,}1\le2W_R/e$ (protože $W_R\ge m^*$ je obrovské).
   Odtud $\log_2\log_2\log_3w\le\log_2(2/e)+R+\log_2(m^*+Q_0+3)$ a
   $m^*+Q_0+3\le21\Phi(h+5)+60\Pi$ (rozepsáním $Z_0,Q_0,\Gamma$, $h\le K$). ∎

Příklad rukopisu $(0,1,0,0,4)$: $\log_2\log_2\log_3w\le92{,}5$. Mez rukopisu jako výška věže: každá etapa
$k_i\approx a_{i-1}^{17{,}7}$, tj. $\log_3a_i\approx a_{i-1}^{17{,}7}$, výška $\approx R+2$.

## 5. Dolní meze

**Tvrzení F (PROVEN).** (i) $w(d)\ge2^{(\Delta-1)/(3-3\log_32)}\ge2^{(\Delta-1)/1{,}1073}$. (ii) Je-li $K(n)\ge K$, pak
$V(D_n)\ge K$ s $D_n=1+3\lfloor\log_2n\rfloor-3\log_3n$, tedy $D_n\ge e\log_2K-e\log_2\log_2K-O(1)$ a
$\log_2w(d)\ge(e/1{,}1073)\log_2K-O(\log\log K)$.

*Důkaz.* $\Delta(n)\le\lfloor D_n\rfloor$ a $K(n)\le V(D_n)$ (rukopis §2, „Bounds from the input“);
$D_n\le1+3(1-\log_32)\log_2n$; $V\le\Phi$ (Lemma 0) a invertování $\Phi$. ∎

## 6. Data: přesná minima malých případů (`least.c`, tabulka do $4\cdot10^9$ z EXP-0011)

První pokles v kroku $h$ a $d_1\ge G$ závisí jen na krocích $\le h$, resp. 1, které jsou pro všechna menší $n$ vidět;
nejmenší nalezené $n$ je proto **přesné minimum** (bez cenzury):

| $h$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| nejmenší $n$ s $d_1=\dots=d_{h-1}=0<d_h$ | 1 | 3019 | 1787 | 10929 | 3643 | 38249 | 249779 | 217697 |
| $\log_3n$ | 0 | 7,29 | 6,81 | 8,46 | 7,46 | 9,61 | 11,31 | 11,18 |

| $G$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| nejmenší $n$ s $d_1(n)\ge G$ | 1 | 683 | 166571 | 4721323 | 536522243 |
| $\log_3n$ | 0 | 5,94 | 10,93 | 13,97 | 18,30 |

$d_1(536522243)=5$: $C(n)=64$, $C(3n)=62$; obě hodnoty dala jak tabulka (ověřená kontrolou rekurence), tak nezávisle
`algorithms/exact_single.py` nad tabulkou $4\cdot10^8$. Žádné $n\le4\cdot10^9/3$ nemá $d_1\ge6$; žádné
$n$ nemá první pokles v kroku $h\ge9$ s $3^h n\le4\cdot10^9$. O pozdějších krocích mimo tabulku z toho nic neplyne. To jsou minima **jen pro první pokles**, ne pro celý vzor
(pozdější poklesy z tabulky nevidíme).

## 7. Kde vzniká ztráta a proč tato metoda nedá jednoexponenciální mez

Ztráta 1 (odstraněna Větou A): práh s $D=C(a)+C(b)\approx3\log_3a$ místo meze defektu; ten dělal z každé etapy
exponenciálu. Ztráta 2 (zůstává): číslicová separace potřebuje $k>2M(\Lambda)$ s
$M(\Lambda)=\lceil2^{\Lambda/e}\rceil$. Exponenciála v $\Lambda$ je u této metody nutná, ne jen artefakt odhadu:
$\prod_{i\le r}(3^{k_i}+1)$ s dostatečně rozestoupenými $k_i$ má ciferný součet $2^r$ a defekt $<r$, takže každá mez
$s(n)\le f(\delta(n))$ musí mít $f(r)\ge2^r$. Pro jeden pokles je $\Lambda\approx2G+2h$, tedy metoda nemůže dát lépe než
$\log_3w\approx2^{c(G+h)}$. Ztráta 3 (obecný vzor): stabilita $t_i=3^{z_i}+\rho_i$ s $s(\rho_i)\approx h_i$ vyžaduje
$z_i\gtrsim2^{h_i/e}$, a tím $m$ a všechny defekty exponenciální v $h$; odtud třetí patro.

Jednoexponenciální mez $\log_3w(d)=O(K+\Delta)$, kterou data naznačují, by potřebovala dolní meze pro konkrétní rodiny
bez číslicové separace. To je otevřené.

## Oponentura (2026-12-23)

Nezávislý oponent (subagent v novém kontextu, dostal rukopis a tento text, ne můj závěr) prošel Lemma S, Větu A,
Důsledek B, Lemma C a Větu D: **přijmout s drobnými opravami**, žádná matematická chyba. Opraveno: (1) zesílení Lemmatu
2.2 je vysloveno jako Lemma 2.2′ s nutnou výjimkou $n=1$; (2) přesná nerovnost pro podmínku Lemmatu S; (3) zdůvodnění
$3^p\le b$ a $k-p>K(A)$; (4) konstanta ve Větě D (17 a 107 místo 16 a 106, závěr beze změny); (5) $V_0\ge1$ pro $a=1$;
(6) $b<3^k$ v Lemmatu S. Oponent také ověřil číselně $3M\ge2B$, $2M\ge B$ pro $\Lambda\in[0,20]$ a Lemma 2.1 pro
$n\le40\,000$, zopakoval hodnoty 76,96 a 209,13 a zjistil, že rodina $(3^m+1)^2$ ukazuje nutnost koeficientu $\ge2$ u
$\log_3b$ v každém prahu tvaru $c\log_3b+f(\Lambda)$ ($\kappa$ má 3). Věta E′, Tvrzení F a data neprověřoval.

## Nezávislá kontrola v T0012 (2026-12-23)

Tři oponenti v novém kontextu, bez přístupu k recenzím a k sekci Oponentura (zápisy mimo repozitář, shrnutí v
`…/loop/results/T0012.md`). (A) odvodil Větu A a Důsledek B sám z rukopisu dřív, než četl tuto poznámku: **platí**,
liší se jen konstanty. Důsledek B je volný: stačí $\kappa+3V(\Lambda_0)$ místo $+4V(\Lambda_0)$ a člen $L(b)$ je zbytečný
($\kappa$ už obsahuje $V(\Lambda_0+1)+3\log_3(b+1)\ge V(\Lambda_0)+L(b)$); uvedené konstanty platí, jen nejsou nejlepší.
(C) prošel Větu E′ krok za krokem proti §5–§7 rukopisu, s výpočtem v 100místné aritmetice pro sedm vzorů: **platí po
opravách** výše (celé $m$, $\Lambda_i+H_i<W_R-1$, odkaz (30), $\alpha_0$); konstanty $5{,}23$, $4{,}40$, $5{,}91$ se nemění.
Pro vzory $(1)$, $(0,1,0,0,4)$, $(2,0,1)$ vyšlo $\log_2\log_2\log_3w\le72{,}39$, $92{,}46$, $82{,}94$ (konstrukce sama
$70{,}39$, $90{,}46$, $80{,}94$).

**Nutnost logaritmických členů prahu** (od oponenta A, přepočteno z tabulky):
- *Koeficient 2 u $\log_3b$ je nutný* (`PROVEN` s Lemmatem C(ii)): pro $a=1$, $b=2\cdot3^x+1$, $k=2x$ je
  $N=(3^x+1)^2$, $C(N)\le6x+2<6x+3=3k+s(b)=3k+F(1,b)$ a $\delta(N)<2$. Žádný práh tvaru $f(\Lambda)+c\log_3b$ s $c<2$ tedy
  nestačí; Věta A má $3\log_3(b+1)$. Tabulka: $C((3^x+1)^2)=6x+2$ pro $x\le8$.
- *Koeficient aspoň 1 u $\log_3a$*: $a=3^m+2$, $b=1$, $k=m$ dává opět $(3^m+1)^2$ (`OBSERVATION` pro $m\le7$; obecně
  přes Lemma 4.2 rukopisu, nepřezkoumáno).
- *Bez $\Lambda$ to nejde*: $C(3^{14}+17)=46<47=3\cdot14+s(17)$, protože $3^{14}+17=26\cdot(9(1+27+27^2+27^3)+1)$
  (`COMPUTATIONALLY VERIFIED`, tabulka); vyvrací např. práh $2\log_3(ab)+8$.
- Empiricky nalezené dolní meze funkce $f(\Lambda)$ jsou malé ($f(3)\ge4{,}3$, $f(4)\ge6{,}2$) a nic nenaznačuje, že by
  exponenciální $f$ bylo nutné (`OBSERVATION`, omezeno rozsahem $N\le10^7$). *Překonáno v T0014: exponenciální nástup je pro $a=1$ nutný (R-0329), v T0016 pro každé pevné $a\ge2$ (R-0333).*

