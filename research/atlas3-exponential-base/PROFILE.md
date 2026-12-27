# Přesný krok, velikost poklesu a počet číslic

**Status `PROVEN`, ruční důkaz** s [D1 a D2](DIGITS.md).
[Profile.lean](../../lean/IntegerComplexity/Atlas3/Profile.lean)
ověřuje přenos přesného profilu za předpokladu stability a přesné ceny
vstupního bloku. Tento předpoklad dokazujeme níže v §1 na papíře.
Pro [samotnou exponenciální bázi](PROOF.md) není potřeba.

Používáme značení z věty A. Pro celá $r\ge2$ položme

$$
h=2^r,\quad B=2(3^h-1),\quad a=B(3^\ell+1)+1,\quad
b=3^{\ell-h}B+2,\quad N=3^ka+b,\quad P=3(k+\ell+h)+r+5 .
$$

## Věta B

1. Pro každé $\ell\ge790h$ a každé $k\ge3\ell+820h$ platí
   $$K(N)=h,\qquad C_*(N)=P,\qquad
   r+5-3\log_3 2<\delta_{\rm st}(N)<r+63/20 .$$
   Zejména lze vzít $N<3^{4000h}$.
2. Pro všechna dost velká $\ell$ a následně všechna dost velká $k$
   podle $\ell$ platí pro **každé** $j\ge0$
   $$L_j(N)=P+2h\,{\bf 1}_{j<h}.$$
   Jediný pokles nastává při přechodu z $h-1$ na $h$. Má velikost $2h$.
   Číselné prahy v bodě 1 pro tuto silnější část netvrdíme.

### 1. Cena bloku

Z konstrukce známe $C(B)\le3h+r+1$. Nechť $C_*(B)\le3h+r$.
Pro $h\ge4$ platí $B/3^h\ge160/81$,
$3\log_3(160/81)>37/20$ (porovnejme $160^{60}>3^{37}81^{60}$).
To dává $\delta_{\rm st}(B)<r-37/20$. Odhad D1 by znamenal

$$
2h=s(B)<7\cdot 2^{r-37/20}<2\cdot2^r,
$$

protože $7^{20}<2^{57}$. Spor. Celočíselnost a $C_*(B)\le C(B)$ tedy dávají
$C_*(B)=C(B)=3h+r+1$.

### 2. Cena dvou přičtených jednotek

Nechť $A>0$, $b_0>1$, $3\nmid b_0$, $\gcd(A,b_0)=1$. Pro každé $j\ge0$

$$
 F(A,3^j b_0)\ge C_*(A)+2 . \tag{3}
$$

Součet všech cen násobitelů a koncové ceny je aspoň $C_*(A)$.
Kladný zbytek vyžaduje aspoň jedno odčítání. Pokud všechna odčítání
stojí dohromady jen jednu jedničku, odečetli jsme právě jednou jedničku.
Vrácením předchozích kroků pak $3^j b_0=3^v u$, kde $u\mid A$, $3\nmid u$.
Nutně $v=j$ a $b_0=u\mid A$, spor. Viz též
[`Path.plus_cost`](../../lean/IntegerComplexity/Atlas2/PlusCost.lean)
a zdejší `offset_price`.

Použití (3) pro $(B,B+1)$ spolu s afinní větou pro všechny sloupce
([`trajectory`](../../lean/IntegerComplexity/Atlas/Affine.lean))
dává pro dost velká $\ell$

$$
3\ell+C_*(B)+2\le C_*(a)\le C(a)\le3\ell+C(B)+2.
$$

Proto je $a$ stabilní. Stejné (3) platí pro $(a,b)$, neboť
$3^h b=a+1$ a $b\equiv2\bmod3$. Tím je $L_j(N)\ge3k+C_*(a)+2=P$
pro dost velká $k$ a všechny indexy. V kroku $h$ máme opačnou
nerovnost přímo z výrazu $3^hN=a(3^{k+h}+1)+1$. Od tohoto kroku
je tedy $L_j=P$. Pro $j<h$ použijeme §2–3 [důkazu A](PROOF.md)
s $G=2h+2=s(b)$, což dává $L_j=P+2h$. To dokazuje bod 2.
V Leanu odpovídají těmto krokům `lift_stable` a `pulse_from_block`
s využitím původní věty [`single_prices`](../../lean/IntegerComplexity/Atlas/Single.lean).

### 3. Kvantitativní verze pro jeden levný sloupec

Délkou $\lambda(x)$ rozumíme počet trojkových číslic, $\lambda(0)=0$.
Uvažujme $Z=3^{\alpha+W}H+L$, $H>0$, $0\le L<3^\alpha$,
$\lambda=\lambda(H)$ a celé $D\ge0$. Pro

$$
 W>\alpha+\lambda+49\cdot2^D+2 \tag{4}
$$

platí následující dvě tvrzení.

- Jestliže $\delta(Z)\le D$, potom $C(Z)\ge3(\alpha+W)+F(H,L)$.
- Jestliže $Z=uv$, $1\le u\le v$, $\delta_{\rm st}(u)+\delta_{\rm st}(v)\le D$,
  potom $u\mid L$ a $u\mid3^{\alpha+W}H$.

**První tvrzení.** Použijeme [T0041, `path_or_bridge`](../../lean/IntegerComplexity/Atlas2/Bridge.lean).
Jeho přesnou alternativou k dolní mezi pomocí cesty je optimální uzel
$Z'\le Z$ s $\delta(Z')\le D$ jednoho ze dvou druhů.

- U součtu $Z'=x+y$, $0<x\le y$, je $2W\le s(y)+2\lambda(x)$.
  Z $C(x)+C(y)=C(Z')$ plyne $3\log_3(x/2)\le D$ a
  $\delta(y)\le D+3\log_3 2-C(x)<D+1$. Podle D1 tak
  $2W<14\cdot 2^D+2D/3+4$, což odporuje (4) již z $D\le2^D$.
- U součinu $Z'=3^v u y$, $3^v u\le y$, je
  $2W\le s(u)s(y)+2\lambda(u)$. Defekty obou činitelů
  $3^v u$ a $y$ se sčítají a $s(3^v u)=s(u)$, proto podle D1 je
  $s(u)s(y)<49\cdot2^D$. Dále $u\le\sqrt Z$ a $Z<3^{\alpha+W+\lambda}$,
  tedy $2\lambda(u)\le\alpha+W+\lambda+2$. Opět spor s (4).

Zbývá cesta s cenou aspoň $F(H,L)$.

**Druhé tvrzení.** Z D1 máme $s(u)s(v)<49\cdot2^D$. Rozložme
$v=v_0+3^\alpha v_1$ se zbytkem $0\le v_0<3^\alpha$.
Číslo $q=uv_0-L$ je násobek $3^\alpha$ větší než $-3^\alpha$, tedy nezáporné.
Kdyby $q>0$, pak $q<3^{\alpha+\lambda(u)}$ a podle (4)
$\lambda(u)\le(\alpha+W+\lambda)/2+1<W$. Odečtení od
$3^{\alpha+W}H$ dává

$$
 2(W-\lambda(u))\le s(3^\alpha u v_1)\le s(u)s(v)<49\cdot2^D ,
$$

ve sporu s (4). Tudíž $uv_0=L$, což dává obě dělitelnosti.

### 4. Dosazení lineárních prahů

Stačí $\ell\ge790h$, $k\ge3\ell+820h$. Použijeme $\lambda(B)=h+1$,
$\lambda(a)=\ell+h+1$, $B+1<3^{h+1}$, $b<3^{\ell+1}$.
Z výrazů pro $a,3^hN$ a $3\log_3(B/3^h)>37/20$ plyne už před
dokázáním přesných cen

$$
\delta(a)<r+2,\qquad
\delta_{\rm st}(N)\le P-3\log_3 N<r+63/20<r+4 .
$$

**Stabilita koeficientu.** Podle D2 je $j=K(a)<8h$.
Na $Z=3^j a$ použijeme první tvrzení §3 s $D=r+2$,
$\alpha=h+1+j$, $W=\ell-h-1$, $H=B$, $L=3^j(B+1)$.
Podmínka (4) vyžaduje $\ell>3(h+1)+j+196h+2$, což platí.
Po odečtení $3j$ a použití (3) máme $C_*(a)\ge3\ell+C_*(B)+2$.
Jako v §2 to znamená $C_*(a)=C(a)=3\ell+3h+r+3$.

**Rozklady koeficientu.** Kdyby $a=uv$, $1<u\le v$ a
$C_*(u)+C_*(v)\le C_*(a)+2$, pak součet stabilních defektů
nepřesahuje $r+4$. Druhé tvrzení §3 s $\alpha=h+1$, $W=\ell-h-1$,
$H=B$, $L=B+1$ stačí za $\ell>3(h+1)+784h+2$. Platí pro zvolené
$\ell$, protože $h\ge4$. Opět $u\mid B+1$ i $u\mid B$, spor.
Získali jsme tedy (1) z důkazu A s $G=2$.

**První minimum.** Z D2 plyne $j=K(N)<32h$. Nyní použijeme první
tvrzení §3 na $Z=3^jN$ při $D=r+4$, $\alpha=\ell+1+j$,
$W=k-\ell-1$, $H=a$, $L=3^j b$. Stačí
$k>3\ell+h+5+j+784h$, což zvolené $k$ splňuje.
Proto $C_*(N)\ge3k+F(a,3^jb)\ge P$ podle (3). Vzhledem k výrazu
pro $3^hN$ nastává rovnost a $j\le h$.
Pro $j<h$ by zbytek byl menší než $a$. Každá cesta bez vlastního
činitele stojí aspoň $C_*(a)+s(b)>C_*(a)+2$ a cesta s ním také
přísně více než $C_*(a)+2$ právě dokázanou mezerou.
Takový index nemůže být minimem. Tedy $K(N)=h$.

**Velikost.** Platí $a=2\cdot3^{\ell+h}-2(3^\ell-3^h)-1$ a $b\le2\cdot3^\ell$.
Pro $\ell\ge h+1$, $k\ge1$ proto

$$
\frac{160}{81}3^{k+\ell+h}< N<2\cdot3^{k+\ell+h}.
$$

Odečtením $3\log_3 N$ od $P$ získáme obě meze na skutečný stabilní
defekt. Pro volbu $\ell=790h,\ k=3190h$ je $k+\ell+h=3981h$,
takže $N<3^{4000h}$. Tím je bod 1 dokázán.

### 5. Důsledky

- Pro každé reálné $D\ge103/20$ lze vzít $r=\lfloor D-63/20\rfloor$.
  Tedy $K_{\max}(D)\ge 2^{\lfloor D-63/20\rfloor}>2^{D-83/20}$.
  V kombinaci s D2 máme $K_{\max}(D)=\Theta(2^D)$.
- Pro $X\ge3^{16000}$ zvolme největší mocninu dvou
  $h\le(\log_3 X)/4000$. Pak $\max_{n\le X} K(n)>(\log_3 X)/8000$.
  Tento závěr má jiný parametr než $K_{\max}(D)$.
- Při růstu $r$ je poměr $N/3^{k+\ell+h}\to2$ rovnoměrně pro uvedené
  lineární prahy. Proto $\delta_{\rm st}(N)=r+5-3\log_3 2+o(1)$.
  Zvláště $\limsup_D K_{\max}(D)/2^D\ge 2^{3\log_3 2-5}$.
  Existence limity tohoto poměru zůstává otevřená.
