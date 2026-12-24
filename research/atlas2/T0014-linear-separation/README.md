# T0014 · Lineární separace: H-0009 a její meze

Atlas II, stopa A, zadání `…/loop/tasks/T0014.md`. Hypotéza [H-0009](../../../hypotheses/H-0009-subtraction-inequality.md).
Značení jako v T0011: $\sigma(a,c,k)=C(a3^k-c)-3k-C_*(a)$, $R^*(c)=\max_{b\ge0}(s(b)-C(b+c))$,
$\varepsilon_k=-3\log_3(1-3^{-k/2})$, $\delta(2)=e=2-3\log_32$.

## Shrnutí

1. **H-0009 platí pro všechna $a$ se $\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$** (přibližně $2{,}25$ pro $k\ge8$). To je
   nekonečná třída. Důkaz stojí na klasifikaci Altmana a Zelinského (δ < 12δ(2), `LITERATURE`) a na konečném výpočtu.
2. Vždy platí $\sigma\ge-C(c)$. Pro $c\le3$ je porušení H-0009 přesně těsný součet $a3^k=(a3^k-c)+c$. V datech je 99,7 %
   posledních porušení právě $c=1$.
3. **Lineární separace jako celek neplatí.** Nástup afinního vzorce je nutně exponenciální v defektu: pro $b=3^m-1-3^j$,
   $m=2^p$, je $C(3^k+b)<3k+F(1,b)$ ještě při $k\approx2^{s(b)-2}$ (Věta 3). Předpoklad (L1) z T0011 tedy neplatí pro žádné
   konstanty. Exponenciála ve Větě A z T0003 je až na konstantu v exponentu nutná ($2^{\Lambda-O(1)}$ proti dokázanému
   $2^{\Lambda/e}$).
4. Součinová část separace v doslovném znění (každý těsný součin $N=df$ má $d\mid b$) neplatí ani na datech:
   1 118 z 9 600 dvojic $a,b\le120$ má těsný „křížící“ součin i při největším $k$ v tabulce.

## 1. H-0009 pro malý stabilní defekt

**Lemma 1 (PROVEN).** (i) $R^*(c)\le-1$ pro všechna $c\ge1$ a $R^*(c)\le2-\log_3c$. (ii) Je-li $\sigma(a,c,k)\le R^*(c)$ pro
$1\le c\le3^{k/2}$, pak $\delta(a3^k-c)\le\delta_{st}(a)+R^*(c)+\varepsilon_k$.
*Důkaz.* (i) Pro $b'$ délky $L$ je $s(b')\le2L$ a $C(b'+c)\ge3\log_3(b'+c)$. Rozbor $3^{L-1}\le c$ a $3^{L-1}>c$ dává
$s(b')-C(b'+c)\le2-\log_3c$. Pro $m=b'+c$ s $L(m)\ge4$ je $C(m)\ge3(L(m)-1)+1$ (nebo $m$ je mocnina 3, a pak
$s(b')\le2(L(m)-1)$), takže $s(b')-C(m)\le2-L(m)\le-2$. Pro $m<27$ rozhoduje výpočet (`Rstar-1300.txt`, $R^*(1)=-1$,
$R^*(2)=-2$, $R^*(c)\le-3$ pro $3\le c\le1300$). (ii) $3\log_3(a3^k-c)\ge3k+3\log_3a-\varepsilon_k$, protože
$c/(a3^k)\le3^{-k/2}$. ∎

**Věta 2 (PROVEN relativně k AZ2012 Thm 5.1, `LITERATURE`, a ke konečnému výpočtu).** Pro každé $a\ge1$, $k\ge4$ a
$1\le c\le3^{k/2}$ se $\delta_{st}(a)+R^*(c)+\varepsilon_k<12\delta(2)$ platí $\sigma(a,c,k)>R^*(c)$. Speciálně H-0009 platí
pro všechna $a$ se $\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$: pro $k\ge4$ je to $\delta_{st}<1{,}965$, pro $k\ge6$ je to
$2{,}18$ a pro $k\ge8$ je to $2{,}25$. Do této třídy patří nekonečně mnoho $a$, např. všechna $3^i+1$, $2(3^i+1)$, $3^i+2$
a $(3^i+1)(3^j+1)$.
*Důkaz.* Pro $a=1$ je $\delta_{st}=0$ a porušení by dalo $\delta(y)<0$. Nechť tedy $a\ge2$. Podle Lemmatu 1 by porušení
dalo $\delta(y)<12\delta(2)$ pro $y=a3^k-c$. Takové $y$ je v seznamu Věty 5.1 z AZ2012 (doslovné znění je v
`BIBLIOGRAPHY.md`, PDF arXiv:1207.4841 SHA-256 `5ee225ff…4137`).
- *Rodina (7)*, $y=u3^{l+j}+v3^j$ s $(u,v)\in\{(1,1),(2,2),(4,4),(2,1),(4,2),(4,1)\}$: protože $3^j\mid c\le3^{k/2}$, je
  $j\le k/2$. Je-li $l+j\ge k$, je $c\equiv-v3^j\pmod{3^k}$, tedy $c\ge3^k-4\cdot3^{k/2}>3^{k/2}$. Je-li $l+j<k$, je
  $c\ge2\cdot3^k-4\cdot3^{k-1}-4\cdot3^{k/2}>3^{k/2}$ pro $k\ge4$. To je spor.
- *Ostatní rodiny*, $y=\mu3^j$ s $\mu$ z konečné množiny ($\mu\le2048$): znovu $j\le k/2$ a $a3^k\le(\mu+1)3^{k/2}$, takže
  $a\ge2$ vynutí $k\le12$ a $a\le2049$. Všechny takové kandidáty $(\mu,j,k,a,c)$ vypíše `azcheck.py` (je jich 20, výstup `azcheck-out.txt`) a u
  každého je podle přesné tabulky $\sigma>R^*(c)$. Program bere horní odhad $C_*(a)$, takže $\sigma$ odhaduje zdola. ∎

*Důsledek (součtová část separace s lineární šířkou pro tuto třídu).* Podle Lemmatu 6 z T0011: je-li
$\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$, $k\ge\max(K(a)+L(b),\ 2\log_3T(\Lambda),\ 8)$, pak každý těsný součet čísla
$N=a3^k+b$ má menší sčítanec $\le b$.

**Lemma 3 (PROVEN; tvar porušení).** Vždy platí $\sigma(a,c,k)\ge-C(c)$, protože
$C_*(a)+3k\le C(a3^k)\le C(a3^k-c)+C(c)$. Rovnost nastane, právě když $C(a3^k)=C_*(a)+3k$ a součet $a3^k=(a3^k-c)+c$ je
těsný. Pro $c\in\{1,2,3\}$ je $R^*(c)=-C(c)$. Pro tato $c$ tedy H-0009 říká jen to, že $a3^k$ nad prahem nemá optimální
výraz tvaru $(a3^k-c)+c$. Jde o součtovou část separace pro $b=0$.
*Data:* mezi 12 177 čísly $a\le10^5$ s nějakým porušením (pod prahem) je poslední porušení ve 12 141 případech $c=1$ a ve
36 případech $c=2$. Příklad: $59\cdot3^5=2^{11}\cdot7+1$ s $C(14337)=C(14336)+1=29$.

**Slabší verze (bod 2 zadání).** Certifikované případy jsou ty, kde vůdce $3^{K}a$ má $\delta<\delta(107)$, takže
Altmanova Věta 9(2) zaručuje přesné $C_*$. Takových $a$ s porušením je 214 a nástup je u nich nejvýš $\delta_{st}+3{,}14$
($a=59$). Certifikovaný protipříklad ani k „nástup $\le\delta_{st}+4$“ tedy není. U necertifikovaných $a$ dosahuje
pozorovaný nástup až $2\delta_{st}$ ($a=54683$: nástup 10 při $\delta_{st}\approx5{,}21$). To ale platí jen za předpokladu, že
$C_*(a)$ je pozorované minimum (`OBSERVATION`).

## 2. Proč lineární separace jako celek neplatí

**Věta 3 (PROVEN; nástup afinního vzorce je nutně exponenciální).** Nechť $p\ge1$, $m=2^p$, $0\le j<m$,
$b=3^m-1-3^j$ (takže $s(b)=2m-1$), $0\le q\le2m-p-3$ a $k=j+m2^q$. Pak
$$C(3^k+b)\ \le\ 3k+p+q+1\ <\ 3k+s(b)=3k+F(1,b).$$
Nejmenší práh, od kterého platí $C(3^k+b)=3k+F(1,b)$, je tedy větší než $j+2^{2m-3}\ge2^{s(b)-2}$. Protože pro $a=1$ je
$\Lambda_0=\delta_{st}(1)+s(b)=s(b)$ a $\log_3b<m$, **žádný práh tvaru $c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$ neplatí.**
(L1) z T0011 je proto `REFUTED` pro všechny konstanty. Také v řeči Věty A, s $\Lambda\ge\delta(N)\approx p+q+1$, musí být
$\kappa(\Lambda,1,b)>2^{\Lambda-2}$ pro vhodné $b$. Exponenciála $2M(\Lambda)=2^{\Lambda/e+1}$ je tedy nutná až na konstantu
v exponentu.
*Důkaz.* Položme $R=(3^{m2^q}-1)/(3^m-1)=\sum_{i<2^q}3^{mi}$. Pak $(3^m-1)(3^jR+1)=3^{j+m2^q}-3^j+3^m-1=3^k+b$. Dále
$3^m-1=2\prod_{i<p}(3^{2^i}+1)$ dává $C(3^m-1)\le3m+p-1$. Z $R_{2n}=R_n(3^{mn}+1)$ indukcí dostaneme
$C(R)\le3m(2^q-1)+q+1$. Tedy $C(3^k+b)\le(3m+p-1)+(3j+C(R)+1)\le3k+p+q+1$. Konečně $F(1,b)=s(b)$, což je Lemma C(ii)
a v Leanu `F_one`. ∎
*Lean* (`lean/IntegerComplexity/Atlas2/Dips.lean`, 152 řádků): `dip` je přesně tato nerovnost s `F 1 b`, `dip_corollary`
dává pro každé $p\ge1$ pokles při $k\ge2^{2\cdot2^p-3}$ (`FORMALLY VERIFIED`, axiomy `propext`, `Classical.choice`, `Quot.sound`).
*Tabulka* (`dips.py`): pro všech 32 případů s $3^k+b\le4\cdot10^9$, $p\le4$, platí $C\le$ mez $<3k+s(b)$. Pro $b=79$
($\Lambda_0=7$) jsou poklesy pod vzorec při $k=4,8,16$ a podle identity i při $k=32$. Pro $b=6559$ ($\Lambda_0=15$)
podle identity i při $k=8192$.
*Co to znamená:* Lemma 6 a H-0009 (součtová část) mohou platit dál, ale nestačí. Poklesy jdou přes **součiny**
($d=3^m-1\nmid b$), takže součinová část separace potřebuje exponenciální šířku doopravdy. Cesta k $X^c$ přes lineární
prahy (T0011, Věta 7) je v obecném znění zavřená. Zbývá jen možnost, že pro zvláštní rodinu z T0007 jsou prahy lineární.

**Pozorování 4 (OBSERVATION; doslovná součinová část na datech).** Pro $a,b\le120$, $3\nmid a$, $b\ge1$ a všechna $k$ s
$a3^k+b\le4\cdot10^9$ (`prodsep.c`, 9 600 dvojic) má 1 118 dvojic i při největším $k$ těsný součin $N=df$ s $d\nmid b$ nebo
$d\nmid a3^k$. Nejčastější nejmenší takový dělitel je 2, 5, 7, 4, 13, 19. Příklad: $3^k+17=2\cdot\frac{3^k+17}2$ je těsný
pro všechna $k=8..20$. Vzorec $C=3k+s(17)=3k+5$ přitom platí pro $k=12,15,16,18,19,20$ a pro $k=8,9,10,11,13,14,17$ jsou
poklesy pod něj.
Doslovná součinová část tedy neplatí ani pro malé $\Lambda$ a $k\le20$. Vzorec může platit, i když separace neplatí.

## Verdikt

**Outcome A podle zadání** (H-0009 dokázaná pro nekonečnou třídu, $\delta_{st}(a)<2{,}25$) **a zároveň C pro celý
program:** lineární separace jako celek neplatí. Věta 3 dokazuje, že nástup afinního vzorce je nutně exponenciální
v defektu. To je nová ostrost Věty A (R-0308) a vyvrácení (L1) z T0011.

## Soubory a reprodukce

`azcheck.py` (konečná část Věty 2), `Rstar-1300.txt` (přesné $R^*(c)$ pro $c\le1300$ z `../T0011-beyond-separation/subtract.c`,
prvních 250 řádků je totožných s `Rstar-250.txt`), `prodsep.c` (Pozorování 4), `dips.py` (kontrola Věty 3). Příkazy:
`python3 -I azcheck.py cost.bin Rstar-1300.txt`, `python3 -I dips.py cost.bin`,
`gcc -O3 -march=native -o prodsep prodsep.c && ./prodsep cost.bin 1 120 1 120`. Každý běh trvá do 1 minuty.
