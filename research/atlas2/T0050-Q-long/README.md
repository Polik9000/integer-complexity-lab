# T0050 · Podmínka (Q) pro dlouhé úseky: platí asymptoticky?

Zadání: `…/loop/tasks/T0050.md` (priorita vysoká). Navazuje na T0047 (Věta 6′, Tvrzení 3) a T0041 (Důsledek 5, 7).
Předregistrace: `PREREG.md` (commit 5425aea, před spuštěním testu).

Značení jako v T0041 a T0047:
- $\delta(n)=C(n)-3\log_3n$, $\delta_{st}=C_*-3\log_3n$, $\Delta=C-C_*$;
- $s$ je trojkový ciferný součet, $\psi$ je funkce z Věty W (R-0356): $\log_2s(n)\le\delta(n)+\psi(\delta(n))$;
- $\ell$ je délka hlavy ($3^\ell\le a<3^{\ell+1}$).

Pro prvočíselnou hlavu $a$ je (Q) celočíselné tvrzení (T0047, Tvrzení 3 (c)):
- (Q⁻) v bodě $(K,c)$: každý rozklad $a3^K-c=xy$, $2\le x\le y$, s trojkově volnými částmi obou činitelů mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3K+C(a)+2$;
- (Q⁺) v bodě $(\beta,L)$: každý rozklad $a3^\beta+L=xy$, $2\le x\le y$, s trojkově volnou částí $x$ mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3\beta+C(a)+3$.

Délka úseku je $W_c=K-\mathrm{len}_3c$, resp. $W=\beta-\mathrm{len}_3L$. Definice (Q)$(a;t_0,T)$ žádá obojí pro $W\ge T$ a
ve vedlejším režimu ($W_c\ge\mathrm{len}_3a+\mathrm{len}_3c+2$, resp. $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$).

## Verdikt

**Outcome B.** (Q) jsme nedokázali ani nevyvrátili. Otázku zadání ale umíme přesně rozdělit podle růstu prahu $T$:

1. **Exponenciální $T$ platí a nic nedává** (Tvrzení 1, `PROVEN` relativně k Větě W). Pro prvočíselné $a$ platí (Q⁺)
   s $T=2^{\tau+2\psi(\tau)+1}$, $\tau=\delta(a)+2$. (Q⁻) platí s posunutým prahem $2^{\tau+2\psi(\tau)}+\mathrm{len}_3a+\mathrm{len}_3c+2$.
   Je to Důsledek 5 z T0041 v jazyce (Q). Dává práh $2^{\delta+O(\log\delta)}$, tedy jen tvar $\exp(c(\log\log X)^2)$. Bod 3 zadání
   (výsledek $\exp(c(\log X)^{1/d})$ pro $T=2^{O(\delta)}$) proto **opravujeme**.
2. **Převod prahu na počet** (Tvrzení 2, `PROVEN` relativně k Větě 6′ z T0047 a `l1star_count_sub`; předpoklady (ii) a
   polynomiální podíl dobrých členů zůstávají):
   - $T=O(\delta)$, nebo i $T=O(\ell)$: $\#U(X)\ge X^c$. Konstantní $T$ tedy **není potřeba**, lineární stačí, protože
     $\delta(a)\le2\ell+2$;
   - $T=O(\delta^e)$: $\#U(X)\ge\exp(c(\log X)^{1/e})$.
3. **Lemma 3 (relativní dolní mez pro (Q⁻); `PROVEN`, elementární).** Každý rozklad $H3^K-c=xy$ splňuje
   $C(x)+C(y)\ge3K+C_*(H)-C(c)$, a to pro každé $W$. Porušení (Q⁻) proto leží v okně šířky $\Delta(a)+C(c)+2$. Pro $c=1$ a
   $\Delta(a)=0$ jsou to jen tři možné hodnoty. Pro (Q⁺) analogie není, protože by vyžadovala odčítání.
4. **Data: délka porušujících úseků roste lineárně s $\delta$, ne exponenciálně** (`OBSERVATION`, předregistrovaný test
   prošel):
   - data oponenta T0047 jsou cenzurovaná hranou tabulky, růst se z nich změřit nedá;
   - na všech 325 prvočíselných hlavách $5\le a<2187$ (přesně) leží necenzurovaná maxima pod $4\delta(a)+0{,}2$ (Q⁻), resp.
     $4\delta(a)+5{,}6$ (Q⁺);
   - **101 porušení (Q⁻) leží uvnitř vedlejšího režimu** (37 hlav, 91 z nich má $a\equiv2\pmod3$). (Q⁻) tedy potřebuje práh
     $T$ nad vedlejším režimem;
   - (Q⁺) ve vedlejším režimu: 0 porušení;
   - předregistrované předpovědi P1–P3 (lineární model $T=4\delta+O(1)$) jsme testovali na nových hlavách. T1: 520 hlav,
     přesně. T2: 24 hlav s $\delta$ až 6,7, za hranou tabulky do $W\approx29$, s certifikovanými výrazy. **Ani jedna předpověď
     neselhala.**
   - Rozsah je malý ($\delta\le6{,}7$) a test T2 používá horní odhady, takže nenalezené porušení nic nedokazuje. Exponenciální
     růst (W* řádu $2^\delta$, tj. 50–100 při $\delta\approx6$) data nepodporují, ale nevylučují.

**Co z toho plyne pro cestu k $X^c$.** Tisíce protipříkladů (Q) při malém $W$ (T0047) cestu nezavírají. Ve všech datech je
nejdelší porušující úsek $O(\delta)$, a lineární práh přesně stačí na $X^c$. Zbývá **důkaz** (Q) s lineárním prahem, aspoň pro
polynomiální podíl blokové rodiny. Na ten chybí metoda: potřebná relativní dolní mez je přesně překážka z T0047. Lemma 3 ji
dává zdarma pro (Q⁻) až na aditivní konstantu, ale bez růstu ve $W$. Pro (Q⁺) ji nedává vůbec.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: dnes umíme dokázat, že „nestabilních“ čísel do $X$ je aspoň $\exp(c(\log\log X)^2)$. To je jen o málo víc
než mocnina logaritmu. Cesta z T0041 a T0047 by dala mnohem víc, totiž aspoň $X^c$, kdyby platila jediná podmínka (Q). Ta
říká, že číslo tvaru „hlava, dlouhý úsek nul nebo dvojek, ocas“ nejde levně zapsat jako součin, který úsek „přemostí“.
(Q) má práh $T$: od jaké délky úseku má platit. Rozhoduje, jak rychle musí $T$ růst se složitostí hlavy:
- lineárně: dostaneme $X^c$;
- polynomiálně: dostaneme $\exp(c(\log X)^{1/e})$;
- exponenciálně: nic nového.

Recenzent se po T0047 obával, že tisíce protipříkladů při krátkých úsecích cestu zabíjejí. Tady ukazujeme, že v datech
protipříklady končí u délky úměrné složitosti hlavy, tedy přesně v režimu, který stačí. Důkaz zatím nemáme.

## Tvrzení 1 (exponenciální práh; `PROVEN` relativně k Větě W)

Nechť $a$ je prvočíslo a $\tau=\delta(a)+2$.
- (a) (Q⁺) platí v každém bodě s $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$ a $W>2^{\tau+2\psi(\tau)+1}$.
- (b) (Q⁻) platí v každém bodě s $W_c>2^{\tau+2\psi(\tau)}+\mathrm{len}_3a+\mathrm{len}_3c+2$.
- Pro složené $a$ platí totéž pro každý dělitel $H$, s $\tau_H=\delta_{st}(H)+\Delta(a)+2$ místo $\tau$.

*Důkaz.*
- Nechť $Z=xy$ je rozklad z definice, $x=3^ru$, $u=\mathrm{tf}(x)\notin\{1,a\}$, a předpokládejme $\delta(x)+\delta(y)\le\tau$.
  Pro prvočíselné $a$ je (Q) ekvivalentní s $\delta(x)+\delta(y)>\delta(a)+2$ (T0047, Tvrzení 3 (c)).
- Protože $s(x)=s(u)$ a $\psi$ roste, dává Věta W $\log_2(s(u)s(y))\le\tau+2\psi(\tau)$.
- (a) Lemma 2 z T0041 dává $s(u)s(y)\ge2W-2\lceil\log_3u\rceil$. Dále $u\le x\le\sqrt Z<3^{(\mathrm{len}_3a+\beta)/2}$ a
  $\beta=\alpha+W$, takže $s(u)s(y)\ge W-\mathrm{len}_3a-\alpha-2\ge W/2$. Spor s $W/2>2^{\tau+2\psi(\tau)}$.
- (b) Totéž s Lemmatem 2⁻ z T0047: $s(u)s(y)\ge W_c-\mathrm{len}_3a-\mathrm{len}_3c-2>2^{\tau+2\psi(\tau)}$. ∎

Tvrzení je jen přepis Důsledku 5 z T0041 do jazyka (Q). Uvádíme ho, protože odpovídá na otázku zadání „platí (Q)
asymptoticky?“: **ano, s exponenciálním prahem, a to triviálně.** Pro počet to nic nedává (Tvrzení 2 (c)).

## Tvrzení 2 (práh → počet; `PROVEN` za předpokladů)

Nechť `good` vybírá členy blokové rodiny (T0041, Důsledek 7: $l\ge4$, $\Delta(a)\le\min(c_0,r-1,\mu(a)+\gamma(a)-2)$), pro
něž platí (Q)$(a;\Delta(a)+2,T(a))$. `l1star_count_sub` vyhodnocuje práh v bodě $(\ell,r)=(G(3+2n)+1,\,n+1)$. Platí
$\delta(a)\le r+2$ (Horner) a $\delta_{st}(H)\le2\ell+2$ pro každý dělitel $H$.
- (a) Je-li $T(a)\le A_1\ell+B_1$, nebo $T(a)\le A_1\delta(a)+B_1$, platí (L1\*) v bodě
  $P(\ell,r)=5\ell+7+\lceil2(r+4)/3\rceil+\max(T(a),T_0(c_0))$. Tady $T_0(c_0)=2^{c_0+2+2\psi(c_0+2)+1}$ je člen z Věty 6′.
  Dále $P+\ell+1\le A(\ell+r)$ se stupněm $d=1$. Obsahuje-li `good` aspoň $2^n/q(n)$ členů bloku, dává `l1star_count_sub`
  $\#U(X)\ge X^c$.
- (b) Je-li $T(a)\le A_1(\delta(a)+2)^e$, je stupeň $d=e$ a $\#U(X)\ge\exp(c(\log X)^{1/e})$.
- (c) Je-li jen $T(a)=2^{\kappa\delta(a)}$ (Tvrzení 1), je $P\le A(\ell+r)^d$ splněno jen pro členy s
  $\delta(a)\le(d/\kappa)\log_2\ell+O(1)$. Kolik takových členů blok má, nevíme. S odhadem $\delta(a)\le r+2$ z toho nic
  neplyne, protože $r=n+1\approx\ell/(2G)$.

*Důkaz.*
- Věta 6′ (T0047) s $t_0=\Delta(a)+2\le c_0+2$ a prahem $\max(T(a),T_0(c_0))$ dává (L1\*). Podmínka (ii) plyne z Věty 1
  z T0039 jako v Důsledku 7 z T0041.
- Odhady $P+\ell+1\le A(\ell+r)^d$ plynou z $r+4\le4(\ell+r)$ a $\delta(a)\le r+2$.
- `l1star_count_sub` (`FORMALLY VERIFIED`, `Atlas2/SubCount.lean`) žádá jen $P\ge\ell+1$ a $P+\ell+1\le A(\ell+r)^d$ pro
  $r\ge1$. Při $A((5G+2)(n+1))^d<\mathrm{len}_3X$ dává $|{\tt goodBlk}|\ge2^n/q(n)$ různých nestabilních čísel $\le X$. Volba
  $n\asymp(\log X)^{1/d}$ dává tvrzení. ∎

**Oprava proti zadání.** Bod 3 zadání očekával z $T=2^{O(\delta)}$ výsledek „možná jen $\exp(c(\log X)^{1/d})$“. Ten ale
vyžaduje polynomiální $T$. Exponenciální $T$ je zadarmo (Tvrzení 1) a na tvar $\exp(c(\log\log X)^2)$ nestačí ani v blokové
rodině, viz (c).

## Lemma 3 (relativní dolní mez pro záporný ocas; `PROVEN`)

Pro každé $H,K\ge1$, $1\le c<H3^K$ a každý rozklad $H3^K-c=xy$ platí
$$C(x)+C(y)\ \ge\ C(H3^K)-C(c)\ \ge\ 3K+C_*(H)-C(c).$$

*Důkaz.* $H3^K=xy+c$, tedy $C(H3^K)\le C(x)+C(y)+C(c)$. Dále $C(H3^K)=L_K(H)+3K\ge C_*(H)+3K$. ∎

*Důsledek.* Pro prvočíselné $a$ leží cena každého porušení (Q⁻) v bodě $(K,c)$ v intervalu
$[3K+C_*(a)-C(c),\ 3K+C(a)+1]$. Ten má $\Delta(a)+C(c)+2$ celočíselných hodnot a jeho šířka **nezávisí na $\delta_{st}(a)$
ani na $W$**. (Q⁻) s prahem $T$ nezávislým na $\delta_{st}$ by tedy plynulo z jediné stejnoměrné nerovnosti:
$C(x)+C(y)-3K-C_*(H)+C(c)\ge g(W)$ s $g\to\infty$ („přebytek“ roste s délkou úseku). Data (níže) naznačují, že u hlav s větším $\delta$
přebytek roste pomaleji nebo začíná níž. Stejnoměrné $g$ proto pravděpodobně neexistuje, ale lineární práh tomu nevadí.

Pro kladný ocas ($a3^\beta+L=xy$) analogie neplatí: $a3^\beta=xy-L$ potřebuje odčítání. Proto je (Q⁺) těžší polovina.
Data jsou ale na straně (Q⁺) příznivější: ve vedlejším režimu nemá ani jedno porušení.

## Data

Tabulka $C(n)$ pro $n\le4\cdot10^9$ (EXP-0011). Porušení je *certifikované*, pokud $C(x)+C(y)$ shora odhaduje přesná hodnota
z tabulky nebo explicitní výraz z `ub.py`, ověřený přísným parserem `algorithms/expression.py` (hodnota i počet jedniček).
$C(a)$ je vždy přesně z tabulky.

**Trénovací data (před předregistrací).**
- `train.py` → `train.txt`: 224 prvočíselných hlav oponenta T0047. Hlavy mají až 19 cifer a tabulka dovoluje jen $W\le1$ až $9$.
  U 220 z 224 hlav sahá porušení až k hraně, takže jde o cenzuru, ne o měření.
- `explore_small.py` → `explore_small.txt` (325 prvočíselných hlav $5\le a<2187$, $c,L\le26$, přesně):

  | $\delta(a)$ | hlav | max $W^*_-$ | max $W^*_+$ |
  |---|---|---|---|
  | $[0,1)$ | 4 | 4 | 8 |
  | $[1,2)$ | 33 | 6 | 10 |
  | $[2,3)$ | 110 | 10 | 13 |
  | $[3,4)$ | 133 | 13 | 14 |
  | $[4,5)$ | 40 | 12 | 13 |
  | $[5,6)$ | 5 | 12 | 13 |
  | $[6,7)$ | 1 | 12 | 12 |

  V posledních pásmech je většina hodnot u hrany tabulky. Necenzurované hlavy (312 pro (Q⁻), 247 pro (Q⁺)) splňují
  $W^*_-\le4\delta+0{,}16$ a $W^*_+\le4\delta+5{,}6$.
- `side.py` → `side.txt`: 101 porušení (Q⁻) ve vedlejším režimu, 37 hlav (nejmenší 59, 89, 107), všechna s malým $x$
  (většinou $x=2$). (Q⁺) ve vedlejším režimu: 0 porušení.
- Průzkum za hranou tabulky (`ub.py`, hlavy 107, 59, 347, $c=1$): cena nejlepšího mostu minus $3K$ roste o $1/4$ na cifru.
  Optimální výraz (rozklad z tabulky) je Hornerovo schéma se základem $81$, například
  $(107\cdot3^{13}-1)/2=85\,296\,280=40\cdot(1+81(1+81(1+4\cdot81)))$. Porušení u 107 končí u $W_c=12$.

**Předregistrovaný test (`test.py` → `test.txt`, 25 CPU-min).**
- T1 (520 prvočíselných hlav $2187\le a<6561$, přesně): 78 437 certifikovaných porušení (malé $W$), žádné neporušuje P1–P3.
  $\max(W-4\delta)$ je $-1{,}01$ pro (Q⁻) a $4{,}15$ pro (Q⁺).
- T2 (24 hlav s největším $\delta$ v $[2187,19683)$, $\delta=5{,}55$ až $6{,}69$; $c,L\in\{1,2\}$; za hranou tabulky):
  - vyhodnoceno 69–75 z 88–92 bodů na hlavu. Vynechány jsou hlavně nejvyšší $K$ (časový strop) a body, kde `ub.py` překročil
    200 000 uzlů. Prohledáno tedy zhruba do $K\approx29$–$30$;
  - všechny nalezené certifikáty prošly přísným parserem;
  - nejdelší certifikovaná porušení jsou $W^*_-\ge18$ a $W^*_+\ge23$ (hlava 10859, $\delta=5{,}62$), jinak $W^*_-\le14$,
    $W^*_+\le19$;
  - **P1, P2, P3 neselhaly ani jednou.**
- Odchylka od předregistrace: první běh T2 spotřeboval paměť (memo `ub.py` asi 13 GB) a byl zastaven. Přidali jsme strop
  paměti a počtu uzlů (docstring `test.py`), parametry testu jsou beze změny. T1 je deterministické a v obou bězích stejné.
- Co test neukazuje: okno nad předpovězenou mezí ($4\delta+2<W\le29$) je pro hlavy s $\delta\ge6{,}5$ téměř prázdné. Nenalezené
  porušení je jen slabý doklad, protože `ub.py` je horní odhad.

## Rozbor: odkud jsou dlouhá porušení (není tvrzení)

- Porušitelé (Q⁻) ve vedlejším režimu mají většinou $a\equiv2\pmod3$, tedy hlavu končící dvojkou. Most je $a3^K-c=2\cdot y$.
  Činitel $y$ má optimální výraz typu „blokové slovo krát Hornerovo schéma s periodou $p$“. Přebytek nad podlahou z Lemmatu 3
  pak roste zhruba o $1/p$ na cifru ($p=4$ u 107, 59, 347). Okno z Lemmatu 3 má šířku $\Delta+C(c)+2$, takže porušení končí u
  $W\approx p(\Delta+C(c)+2)$ plus počáteční odstup od podlahy.
- Exponenciální práh by vyžadoval mosty, jejichž cena roste nad mez (Q⁻) jen jako $\log_2W$ (zdvojování bloků
  $R_{2^t}=\prod(3^{2^i}+1)$). Hlava ale zdvojování brání: horní část čísla se v součtu platí dvakrát. Takový most známe jen
  pro *dlouhé* $c$: pro $a'=(3^m+1)/4$ je $a'(3^{2M}-1)=2\cdot(3^m+1)\cdot R^{(2)}_M$ s $R^{(2)}_M=(9^M-1)/8$. Pro $M=2^t$ stojí most
  nejvýš $3K+C(a')+2+t-\delta(a')-1{,}2$ (papírový odhad), takže (Q⁻) s $c=a'$ selže pro $t\lesssim\delta(a')+1{,}2$. Kontrola pro
  $m=7$ ($a'=547$, $C(a')=20$): při $M=8$ cena 69 proti mezi 70 (porušení, ale mimo vedlejší režim), při $M=16$ rovnost
  118 = 118. Takové $c$ ale Věta 6′ nepoužívá: tam je $\mathrm{len}_3c\le1{,}06\delta+3$. **Doporučení:** v definici (Q⁻) omezit
  $\mathrm{len}_3c$, aby nežádala víc, než Věta 6′ potřebuje.
- Pro řídké hlavy (bloková rodina) žádný mechanismus sdílení neznáme. Heuristika proto říká, že tam je $T$ ještě menší.

## Jak reprodukovat

Z kořene repozitáře, větev `research/loop`; tabulka EXP-0011 (`cost.bin`, 4 GB):

```bash
cd research/atlas2/T0050-Q-long
python3 train.py <cesta>/cost.bin > train.txt                       # 2 s
python3 explore_small.py <cesta>/cost.bin 2 2187 > explore_small.txt   # 8 s
python3 side.py <cesta>/cost.bin 2 2187 > side.txt                     # 8 s
python3 test.py <cesta>/cost.bin > test.txt                            # 4 procesy, 25 CPU-min, 7 min
```

Prostředí: 4vláknový Xeon 2,1 GHz, 15 GB RAM, Python 3.13 + numpy. Faktorizace vlastní (Miller–Rabin, deterministický pro
$n<3{,}3\cdot10^{24}$, a Pollard rho; `qlib.py`). T2 závisí na časovém stropu, takže počty vyhodnocených bodů se mezi stroji
mohou mírně lišit. Certifikovaná porušení jsou ale deterministická.

## Co ověřeno a co ne

- `PROVEN`: Lemma 3 (elementární). Tvrzení 1 relativně k Větě W, Lemmatu 2 (T0041) a Lemmatu 2⁻ (T0047). Tvrzení 2 relativně
  k Větě 6′ (T0047), Větě 1 z T0039 a `l1star_count_sub` (`FORMALLY VERIFIED`).
- `COMPUTATIONALLY VERIFIED` (konečná tvrzení):
  - 101 porušení (Q⁻) ve vedlejším režimu (přesně z tabulky). Vedlejší režim (Q⁻) tedy nestačí: pro hlavu 107 je potřeba
    $T\ge13$;
  - 0 porušení (Q⁺) ve vedlejším režimu mezi prvočíselnými hlavami $<6561$ v rozsahu tabulky ($L\le26$);
  - certifikovaná porušení z T2 (výrazy ověřené parserem).
- `OBSERVATION`: $W^*(a)\le4\delta(a)+O(1)$ na všech datech ($\delta\le6{,}7$, $W\lesssim29$). Předregistrovaný test P1–P3
  prošel.
- **Nedokázáno:** (Q) s polynomiálním ani lineárním prahem pro jedinou nekonečnou rodinu hlav. Ani vyvrácení.
- Neformalizováno: nic nového v Leanu. Lemma 3 je dvouřádková nerovnost a `l1star_count_sub` už ověřený je.

## Návrh dalšího kroku

1. Cestu k $X^c$ přes (Q) **neopouštět kvůli protipříkladům**: v datech jsou krátké. Překážka je jen v důkazu. Tím se mění
   závěr T0047 („opustit“) na přesnější: opustit, dokud nebude nová relativní dolní mez. Cíl je teď konkrétní: **(Q) s prahem
   $A\ell$** pro polynomiální podíl blokové rodiny.
2. Kandidát na metodu je jen pro (Q⁻): zesílit Lemma 3 o růst přebytku, například přes Lemma 2⁻ a strukturu optimálních
   výrazů periodického činitele. Pro (Q⁺) chybí i kandidát.
3. Omezit v definici (Q⁻) délku $c$ na $O(\delta)$ (Rozbor). Aktualizovat znění v T0047, RQ-17 a v článku.
4. Výpočetně už nepokračovat: další rozšiřování rozsahu by bylo „zvyšování exponentů“. Rozhodlo by jen nové tvrzení.

## Oponentura

ČEKÁ (nezávislá kontrola v odděleném kontextu, `red-team/`).
