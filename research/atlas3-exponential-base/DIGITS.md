# Pomocný odhad s absolutní konstantou

**Status `PROVEN`, ruční důkaz.** Tento dodatek slouží k určení přesných
cen v nové rodině a k lineárnímu odhadu počtu číslic. [Základní věta A](PROOF.md)
ani její [formální kontrola](VERIFICATION.md) jej nepoužívají.

V [PR #37, `2–5](https://github.com/Polik9000/integer-complexity-lab/blob/5f70f55f5094d9b7a996cf289ef8db4226c8d86f/research/atlas3-digit-bound/PROOF.md)
je důležitý nápad rozvinout součet v celém součinu. Zde ověřuji a dokazuji
jen potřebnou slabší verzi s vlastními prahy. Pro ni není třeba určit
extrémní slovo, řešit první přenos ani klasifikovat rovnosti. Druhá část
vychází z rozkladu podle valuací z [T0048](../atlas2/T0048-K-upper/README.md)
a porovnání s [odvozením v #37](https://github.com/Polik9000/integer-complexity-lab/blob/5f70f55f5094d9b7a996cf289ef8db4226c8d86f/research/atlas3-digit-bound/CONSEQUENCES.md).
Ostrá konstanta z #37 ani mez $21/16$ se zde nepřebírají jako ověřený vstup.

## D1. Pro každé kladné celé $n$ platí $s(n)<7\cdot 2^{\delta_{\rm st}(n)}$

Položme $p=3\log_3 2$, $e=2-p$. Platí $1.892<p<1.893$,
$e>0.107$ a $2^{-e}<0.93$, stačí porovnat
$3^{1892}<2^{3000}<3^{1893}$ a $93^{1000}2^{107}>100^{1000}$.

Pro přiřazenou cenu $l$ pišme

$$
W(n,l)=s(n)n^p/2^l,\qquad W(n)=W(n,C(n))=s(n)2^{-\delta(n)}.
$$

Prázdnému součinu přisoudíme zvlášť cenu nula a váhu jedna.
U ostatních výrazů přechod k optimální ceně váhu nesníží.
Běžné trojkové přenosy dávají $s(u+v)\le s(u)+s(v)$ a rozvinutí
součinu na mocniny tří dává $s(uv)\le s(u)s(v)$.

**Mezera.** Mimo mocniny tří platí $\delta(n)\ge e$. Pro $n\le4$ to plyne
z přímých cen. Při optimálním součinu použijeme indukci a sčítání defektů.
Při optimálním součtu $n=a+b\ge5$, $a\ge b$, platí
$C(n)\ge1+3\log_3(n-1)$. Pro $b=1$ to dává Selfridgeova mez na $a$.
Pro $b\ge2$ použijeme $ab\ge2(n-2)\ge(3/2)(n-1)>3^{1/3}(n-1)$
a Selfridgeovu mez na oba sčítance. Proto
$\delta(n)\ge1-3\log_3(5/4)>e$.

**Redukce.** Předpokládejme, že $n$ je nejmenší protipříklad k $W(n)<7$.
Rozkládejme jej na součiny dvou čísel $>1$ při zachování ceny až do koncových
činitelů. Každý z nich má optimální kořenový součet. Mocniny tří
v součinu lze vynechat beze změny váhy. Pro koncový činitel $u=a+b\ge64$,
$a\ge b$, označme zbývající součin $M$ s cenou $L$, $A=C(a),B=C(b)$.

- Pro $b\ge2$ je $W(n)$ nejvýše
  $2^{-B}(1+b/a)^p W(Ma,L+A)+2^{-A}(1+a/b)^p W(Mb,L+B)$.
  Oba koeficienty jsou nejvýše $(1/a+1/b)^p\le(17/32)^p$
  a $2(17/32)^{3/2}<1$. Obě menší váhy jsou pod sedmi, spor.
- Pro $b=1$ a $a$ mimo mocniny tří použijeme
  $W(n)\le\frac12(1+1/a)^p(W(Ma,L+A)+2^{-\delta(a)}W(M,L))$.
  Součet koeficientů je nejvýše $(64/63)^2(1+0.93)/2<1$.
  V obou případech se odhady získají prostým dosazením do definice $W$
  po použití $s(M(a+b))\le s(Ma)+s(Mb)$.

Zbývají tedy vedle malých činitelů jen $F_t=3^t+1$ s $t\ge4$ za cenu
$3t+1$. Žádný se nevyskytuje třikrát. Rozvoj třetí mocniny dává
$s(F_t^3)\le4$, takže vynecháním tří kopií se dostáváme k menšímu
součinu s větší vahou, protože $4(1+3^{-t})^{3p}/8<1$.
Každá ponechaná kopie zvyšuje váhu nanejvýš v poměru $(1+3^{-t})^p$.
Logaritmus celkového zesílení je nejvýše
$4\sum_{t\ge4}3^{-t}=2/27$, tedy násobek je menší než $27/25$.

**Malé činitele.** Pro každý koncový $u<64$ kromě trojky máme
$u^2\le2^{C(u)}$. Pro 2 a 4 je to rovnost. Pro $u\ge5$ platí
$C(u)\ge5$ a z odhadu pro součet výše dostáváme následující tabulku.

| Cena $l$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | $\ge12$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Horní mez $u$ | 5 | 7 | 10 | 13 | 19 | 28 | 39 | 63 |

Pro jejich součin $X$ s cenou $l$ tedy $X^2\le2^l$ a
$W(X,l)\le s(X)/X^e$. Položíme-li ciferné jednotky co nejníže,
vidíme, že nejmenší čísla vah $2t$ a $2t+1$ jsou $3^t-1$ a $2\cdot3^t-1$.
Proto $s(X)\le2\log_3(X+1)$. Pro $1\le X<27$ stačí $s(X)\le6$.
Jinak pro $z=\ln X$ platí

$$
\frac{s(X)}{X^e}\le
\frac{2(z+1/27)\exp(-0.107z)}{\ln3}
\le \frac{2}{0.107\ln3\exp(1-0.107/27)}<6.4 .
$$

Maximum prostředního výrazu dostaneme derivací. Stačí $\ln3>1.09$
(první tři členy řady $2\sum_{i\ge0}2^{-(2i+1)}/(2i+1)$)
a $\exp(0.996)>2.70$ (členy do stupně šest).
Dohromady $W(n)<6.4\cdot27/25<7$, spor.
Aplikace na $3^{K(n)}n$ zachová ciferný součet a dá D1.

## D2. Pro všechna reálná $D\ge0$ platí $K_{\max}(D)<2\cdot2^D$

Nechť $n>1$, $K=K(n)>0$. Rozložme $3^K n$ jako výše po optimálních
součinech. Mezi koncovými činiteli není 3, jinak bychom po jejím
vynechání dosáhli minima už v $K-1$. Jiná čistá mocnina tří by se dále
rozložila. Pro činitel $w$ s kladnou valuací tedy pišme
$w=u3^v=x+y$, $u\ge2$, $v=\nu_3(w)\ge1$, $1\le x\le y$,
$C(w)=C(x)+C(y)$, $d=\delta(w)$.

Nejprve $w\ge30$. Při $w=3m$, $2\le m\le9$ dávají postupně
$c_m=2,3,4,5,5,6,6,6$ horní meze na $C(m)$.
Přitom $(3m-1)^3>3^{c_m+2}$, takže optimální součet by vyžadoval
více než $3+c_m$ jedniček. Pro $w\ge30$ je $d\ge1$.
Skutečně $d=C(x)+\delta(y)+3\log_3(1-x/w)$. Při $x=1$ je
$y\equiv2\bmod3$, a tedy $\delta(y)\ge e>3\log_3(30/29)$.
Při $x=2$ stačí $2+3\log_3(28/30)>1$ a při $x\ge3$ stačí $3-p>1$.

Dokážeme $v<2\cdot2^d$. Pro $x>v$ plyne ze Selfridgeovy meze
$2^d\ge(xy/w)^p\ge(x/2)^p\ge x/2$. Pro $x\le v$ se při odčítání
od $w$ dostává

$$
s(y)=s(u-1)+2v-s(x-1)\ge1+2v-s(x-1),\qquad
s(y)<7\cdot2^d\,2^{-C(x)}(1-x/w)^{-p}.
$$

Zde $x\le v\le3^v$ a druhý odhad plyne z D1 a $\delta_{\rm st}(y)\le\delta(y)$.

- Je-li $x=1$, pak $s(y)\ge2v$ a $(7/4)(30/29)^2<2$.
- Je-li $x=2$, pak $s(y)\ge2v$ a $(7/8)(30/28)^2<2$.
- Při $x\ge3$ máme $s(y)\ge v$, $x/w\le v/(2\cdot3^v)\le1/9$
  (pro $v\ge2$), a $(7/8)(9/8)^2<2$.

Tím je bodový odhad dokázán. Pro $d_1,d_2\ge1$ je
$2^{d_1}+2^{d_2}\le2^{d_1+d_2}$. Sečteme tedy valuace, použijeme
nezápornost ostatních defektů a jejich součet $\delta_{\rm st}(n)$.
Dostáváme $K<2\cdot2^{\delta_{\rm st}(n)}$. Pro $n=1$ je $K(1)=1$,
pro stabilní čísla $K=0$. Množina možných indexů je neprázdná,
omezená a celočíselná, proto ostrá nerovnost platí i pro její maximum.
