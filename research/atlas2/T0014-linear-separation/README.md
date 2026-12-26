# T0014 · Lineární separace: H-0009 a její meze

Atlas II, stopa A, zadání `…/loop/tasks/T0014.md`. Hypotéza [H-0009](../../../hypotheses/H-0009-subtraction-inequality.md).
Značení jako v T0011: $\sigma(a,c,k)=C(a3^k-c)-3k-C_*(a)$, $R^*(c)=\max_{b\ge0}(s(b)-C(b+c))$,
$\varepsilon_k=-3\log_3(1-3^{-k/2})$, $\delta(2)=e=2-3\log_32$.

## Shrnutí

1. **H-0009 platí pro všechna $a$ se $\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$** (přibližně $2{,}25$ pro $k\ge8$). To je
   nekonečná třída. Důkaz stojí na klasifikaci Altmana a Zelinského (δ < 12δ(2), `LITERATURE`) a na konečném výpočtu.
2. Vždy platí $\sigma\ge-C(c)$. Pro $c\le3$ je porušení odčítací nerovnosti ekvivalentní souběhu $L_k(a)=C_*(a)$ a těsnosti součtu $a3^k=(a3^k-c)+c$. V datech je 99,7 %
   posledních porušení právě $c=1$.
3. **Lineární separace pro obecné $b$ neplatí.** Nástup afinního vzorce je pro $a=1$ nutně exponenciální v defektu: pro
   $b=3^m-1-3^j$, $m=2^p$, je $C(3^k+b)<3k+F(1,b)$ ještě při $k\approx2^{s(b)-2}$ (Věta 3). Verze předpokladu (L1) z T0011
   pro $a=1$ (lineární Důsledek B pro obecné $b$) tedy neplatí pro žádné konstanty. **Samotné (L1), které vyžaduje
   $a\ge2$, zůstává otevřené** (opraveno po oponentuře E). Exponenciála ve Větě A z T0003 je až na konstantu v exponentu
   nutná ($2^{\Lambda-O(1)}$ proti dokázanému $2^{\Lambda/e}$).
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

**Věta 2 (PROVEN podmíněně: za předpokladu AZ2012 Thm 5.1, které jsme nepřepočítali (`LITERATURE`); konečná část
`COMPUTATIONALLY VERIFIED`, dvěma nezávislými implementacemi).** Pro každé $a\ge1$, $k\ge4$ a
$1\le c\le3^{k/2}$ se $\delta_{st}(a)+R^*(c)+\varepsilon_k<12\delta(2)$ platí $\sigma(a,c,k)>R^*(c)$. Speciálně H-0009 platí
pro všechna $a$ se $\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$: pro $k\ge4$ je to $\delta_{st}<1{,}965$, pro $k\ge6$ je to
$2{,}18$ a pro $k\ge8$ je to $2{,}25$. Protože H-0009 sama uvažuje jen $k\ge\lceil2\delta_{st}(a)\rceil+4$, což je $\ge8$, kdykoli
$\delta_{st}(a)>1{,}5$, platí **H-0009 v plném rozsahu pro všechna $a$ se $\delta_{st}(a)<2{,}25$** (zpřesněno po oponentuře E). Do této třídy patří nekonečně mnoho $a$, např. všechna $3^i+1$, $2(3^i+1)$, $3^i+2$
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
těsný. Pro $c\in\{1,2,3\}$ je $R^*(c)=-C(c)$. Pro tato $c$ vylučuje H-0009 nad prahem
souběh obou rovností. Samotná těsnost nestačí. Pro $a=123707$, $k=4$, $c=1$ je
$C(10020267)=50=C(10020266)+1$, ale $L_5(a)=37<38=L_4(a)$. Proto $\sigma\ge0>R^*(1)=-1$.
Tento příklad pod prahem nevyvrací H-0009.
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
Verze (L1) pro $a=1$ je proto `REFUTED` pro všechny konstanty. Samotné (L1) z T0011 ale předpokládá $a\ge2$, $3\nmid a$,
$3\nmid b$, takže jím tento protipříklad není (oponentura E). Naivní obdoba s $a=2$ podle tabulky poklesy nedává. Také
v řeči Věty A, kde je předpoklad $\delta(N)\le\Lambda$ v jediném $k$: při poklesu je $\delta(N)\le p+q+1$. Volbou $p$ nejmenšího
s $2^{p+1}-2\ge\Lambda$, $j=0$ a $q=\Lambda-p-1$ dostaneme $k=2^{\Lambda-1}$ a $\log_3b<\Lambda+2$, takže každý práh tvaru
$\kappa(\Lambda,a,b)=f(\Lambda)+O(\log(a+b))$ musí mít $f(\Lambda)\ge2^{\Lambda-1}-O(\Lambda)$. Exponenciála $2M(\Lambda)=2^{\Lambda/e+1}$ je tedy nutná až na konstantu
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
prahy (T0011, Věta 7) tím zavřená **není**: Věta 7 používá (L1) jen pro $a=3^\ell+c\ge2$ a $b<a$. Ukazuje to ale, že obecná
lineární separace (pro všechna $a\ge1$) neplatí, a že případná lineární verze by musela využít $a\ge2$ nebo strukturu
rodiny.

**Pozorování 4 (OBSERVATION; doslovná součinová část na datech).** Pro $a,b\le120$, $3\nmid a$, $b\ge1$ a všechna $k$ s
$a3^k+b\le4\cdot10^9$ (`prodsep.c`, 9 600 dvojic) má 1 118 dvojic i při největším $k$ těsný součin $N=df$ s $d\nmid b$ nebo
$d\nmid a3^k$. Nejčastější nejmenší takový dělitel je 2, 5, 7, 4, 13, 19. Příklad: $3^k+17=2\cdot\frac{3^k+17}2$ je těsný
pro všechna $k=8..20$. Vzorec $C=3k+s(17)=3k+5$ přitom platí pro $k=12,15,16,18,19,20$ a pro $k=8,9,10,11,13,14,17$ jsou
poklesy pod něj.
Doslovná součinová část tedy neplatí ani pro malé $\Lambda$ a $k\le20$. Vzorec může platit, i když separace neplatí.

## Verdikt

**Outcome A podle zadání** (H-0009 dokázaná pro nekonečnou třídu, $\delta_{st}(a)<2{,}25$) **a zároveň C pro celý
program:** Věta 3 dokazuje, že nástup afinního vzorce je pro $a=1$ nutně exponenciální v defektu. To je nová ostrost Věty A
(R-0308) a vyvrácení verze (L1) pro $a=1$. Samotné (L1) z T0011 (pro $a\ge2$) zůstává otevřené. *(Verdikt opraven po
oponentuře E; v prvním znění jsem chybně tvrdil, že (L1) je vyvrácené celé.)*

## Soubory a reprodukce

`azcheck.py` (konečná část Věty 2), `Rstar-1300.txt` (přesné $R^*(c)$ pro $c\le1300$ z `../T0011-beyond-separation/subtract.c`,
prvních 250 řádků je totožných s `Rstar-250.txt`), `prodsep.c` (Pozorování 4), `dips.py` (kontrola Věty 3). Příkazy:
`python3 -I azcheck.py cost.bin Rstar-1300.txt`, `python3 -I dips.py cost.bin`,
`gcc -O3 -march=native -o prodsep prodsep.c && ./prodsep cost.bin 1 120 1 120`. Každý běh trvá do 1 minuty.

## Oponentura E (2026-12-24)

Oponent v novém kontextu (stejný model) si nejdřív všechna čtyři tvrzení dokázal sám (fáze 1) a teprve pak četl tento
text. Zápisy jsou v `red-team/`. Výsledky: Lemma 1, Lemma 3, Věta 2 a důkaz Věty 3 souhlasí. Jeho vlastní výčet kandidátů
dal stejných 20 jako `azcheck.py`, jeho $R^*$ je totožné s `Rstar-1300.txt` a jeho tabulka do $10^7$ souhlasí bajt po bajtu
s naší. Klasifikace AZ2012 Thm 5.1 se na $[1,10^7]$ reprodukuje přesně (843 čísel). **Hlavní chyba**, opravená výše: (L1)
předpokládá $a\ge2$, takže protipříklad s $a=1$ ho nevyvrací. Drobnosti: volba $b$ v odhadu $f(\Lambda)$, „$\le$“ místo „$\approx$“
a podmíněný štítek u Věty 2.

