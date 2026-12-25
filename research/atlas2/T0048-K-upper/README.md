# T0048 · Horní mez $K\le g(\delta_{st})$: mez platí, její báze je otázkou „záporného sdílení“

Zadání: `…/loop/tasks/T0048.md` (priorita normální, stopa B; původ T0044, R-0358). Úkol: z Věty A s prahem
$2^{\Lambda+O(\log\Lambda)}$ a Věty W odvodit $K(n)\le2^{O(\delta_{st}(n))}$, nebo vysvětlit, proč to nejde; porovnat s dolními
mezemi; oponentura; Lean, pokud to půjde krátce.

Značení:
- $L_j(n)=C(3^jn)-3j$ je nerostoucí v $j$; $C_*(n)=\min_jL_j(n)$; $K(n)$ je první index minima;
- $\delta_{st}(n)=C_*(n)-3\log_3n$; $3^{K(n)}n$ je *vůdce*; $e=\delta(2)=2-3\log_32\approx0{,}10721$;
- $P(D)=(D+2)^2(14{,}5+2{,}53\log_2(D+2))$; Věta W (R-0356): $s(n)\le2^{\delta(n)+1}P(\delta(n))$;
- $K_{\max}(D)=\sup\{K(n):n\ne1,\ \delta_{st}(n)\le D\}$.

## Verdikt

**Bod 1 je splněný, mez ale není nová.** Mez nezávislá na $n$ platí:
$K(n)\le2^{\delta_{st}(n)+O(\log(\delta_{st}(n)+2))}$. Je `PROVEN` vůči `LITERATURE` už od T0031 (Důsledek 3, zapsáno v R-0358).
Mez $K\le n^{0{,}35}$ z R-0358 je jen její důsledek (přes $\delta\le0{,}555\log_3n$). Rozpor mezi STATE („jen $n^{0{,}35}$“) a T0044
(„$2^{\delta_{st}+O(\log)}$“) je tedy jen ve čtení R-0358: platí obojí. Důkaz závisí jen na $\delta_{st}(n)$, ne na $\delta(n)$; výjimkou
je pouze $n=1$. Tady ho přepisujeme samostatně a s konstantou menší asi o faktor $9{,}3D$ (Věta 1).

**Nové:**
1. **Věta 2 (struktura velkého $K$; `PROVEN`).** Má-li terminální činitel vůdce velkou valuaci $v$, nese jeho větší sčítanec
   blok dvojek délky $\approx v$. Ten nelze rozpustit děděním až k hlavě $1$ (případ (F) je vyloučen). Musí skončit součinovým
   mostem $Z=H3^{K'}-c$ ($H>1$ dělí $n$), který je **levnější než vlastní hlava**: $C(Z)\le C_*(H)+3K'-1$.
2. **Důsledek 3 (polynomiální ekvivalence; `PROVEN` vůči `LITERATURE`).** Délka bloku je
   $W(Z)=K'-\mathrm{len}_3c$. Nechť $W_{\mathrm{neg}}(d)$ je největší délka bloku dvojek v čísle $Z=H3^{K'}-c$
   s $\delta(Z)<\min(\delta_{st}(H),d)-0{,}93$. Pak
   $$\frac{e\,K_{\max}(d)}{d}-1{,}06d-2{,}64\ \le\ W_{\mathrm{neg}}(d),\qquad K_{\max}(D)\ \le\ \frac De\bigl(W_{\mathrm{neg}}(D)+2{,}34D+8\bigr).$$
   Otázka „jak velké může být $K$ při daném $\delta_{st}$“ je tedy až na polynomiální faktory táž jako otázka „jak dlouhý blok
   dvojek může mít číslo, které je levnější než jeho hlava“.
3. **Důsledek 4 (záporné sdílení existuje; `PROVEN` vůči `LITERATURE` a `FORMALLY VERIFIED` R-0377).** Pro každé $M$ existují
   $H>1$, $K'$, $c\ge1$ s blokem délky $\ge M$ a $C(H3^{K'}-c)\le C_*(H)+3K'-1$. Relativní aditivita (RA) z T0041 proto bez
   podmínky na délku hlavy neplatí ani ve slabém tvaru $\delta(H3^K-c)\ge\delta_{st}(H)-0{,}93$.
4. **Lean (`FORMALLY VERIFIED`, `Atlas2/Leader.lean`):**
   - `min_split`: činitelé těsného součinu minimizéru jsou minimizéry svých částí;
   - `leader_no_three`: vůdce s $K\ge1$ nemá těsný činitel 3.

**Srovnání s dolními mezemi (bod 2):**
- nepodmíněně $D^3/54\lesssim K_{\max}(D)\le2^{D}P(D)(1+o(1))$;
- za H-0014 $K_{\max}(D)\ge2^{D/2-O(1)}$.

Otevřená zůstává báze exponenciály (mezi polynomem a 2). Podle Důsledku 3 je to přesně otázka součinových mostů nad blokem
dvojek, tedy objekt T0047 (Q⁻), jen bez podmínky na délku hlavy. Konvexní zpřesnění ani strukturní věta bázi nemění. Báze 2
stojí jen na Větě W a ta je ostrá (T0031 Důsledek 4).

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: některá čísla $n$ se zlevní, když je vynásobíme mocninou trojky. Výraz pro $3^jn$ pak stojí méně
než $3j$ jedniček navíc. $K(n)$ říká, kolik trojek je potřeba, než se zlevňování zastaví. Víme, že $K$ může být velké
(aspoň zhruba třetí mocnina „defektu“ $\delta_{st}$) a že nemůže být větší než asi $2^{\delta_{st}}$. Mezi těmito mezemi je propast.
Ukazujeme, že velké $K$ má vždy stejnou příčinu: uvnitř optimálního výrazu je číslo s dlouhým úsekem dvojek, které je
paradoxně levnější než jeho vlastní začátek. Kdo umí odhadnout délku takového úseku, umí odhadnout $K$, a naopak. Dvě dosud
oddělené otázky (stabilizace a aditivita přes bloky z T0041 a T0047) jsou tak jedna.

## Lemma 1 (vůdce a jeho terminální činitelé)

Nechť $n\ne1$, $K=K(n)\ge1$, $m=3^Kn$, $D=\delta(m)=\delta_{st}(n)$. Rozdělme optimální výraz pro $m$ podél těsných součinů:
$m=w_1\cdots w_t$, $C(m)=\sum C(w_i)$, a žádné $w_i$ nemá těsný rozklad na součin dvou čísel $\ge2$ (jsou *terminální*).
Pišme $w_i=3^{v_i}u_i$ s $3\nmid u_i$. Pak:
- (a) žádné $w_i$ není mocnina 3, a proto $\delta(w_i)\ge e$ a $t\le D/e$;
- (b) $\sum\delta(w_i)=D$;
- (c) $\delta(w_i)=\delta_{st}(u_i)$ pro každé $i$, tj. každý terminální činitel je minimizér pro svou trojkově volnou část;
- (d) $K\le\sum_iv_i$.

*Důkaz.*
- (a) Je-li $w_i=3$, je $C(m)=3+\sum_{j\ne i}C(w_j)\ge3+C(m/3)\ge C(m)$, tedy $L_{K-1}(n)=L_K(n)$. To je spor s tím, že $K$ je
  první minimum (Lean `leader_no_three`). Mocniny $3^j$ s $j\ge2$ mají těsný rozklad $3\cdot3^{j-1}$ a $1$ terminální činitel
  není. Podle Altman–Zelinsky 2012, Thm 1.6 (`LITERATURE`, přečteno doslova, viz `BIBLIOGRAPHY.md`) mají čísla s
  $\delta<1$ tvar ze seznamu, v němž je nejmenší kladný defekt $\delta(2\cdot3^k)=e$. Proto $\delta(w_i)\ge e$.
- (b) $C$ je na rozkladu aditivní a $\log$ je multiplikativní.
- (c) $n=3^{\nu_3(n)}\prod u_i$. Ze subaditivity $C_*$ (Lean `star_mul`) a z $\delta_{st}(3x)=\delta_{st}(x)$ plyne
  $D=\delta_{st}(n)\le\sum\delta_{st}(u_i)\le\sum\delta(3^{v_i}u_i)=\sum\delta(w_i)=D$. Všude tedy platí rovnost. Lean
  `min_split` to dokazuje celočíselně pro rozklad na dva činitele; pro $t$ činitelů indukcí, protože hypotéza vyžaduje jen
  minimizér, ne první minimum.
- (d) $\sum v_i=\nu_3(m)=K+\nu_3(n)$. ∎

Lemma 1 (a), (b), (d) jsou obsahem Lemmatu 2.2 rukopisu (T0003, T0013). Bod (c) jsme v přečtených částech repozitáře v této
podobě nenašli.

## Věta 1 (explicitní horní mez; `PROVEN` vůči `LITERATURE`)

Pro $n\ne1$ a $D=\delta_{st}(n)$:
$$K(n)\ \le\ P(D)\bigl(2^D+10{,}1\,D\bigr)+15{,}7\,D .$$
To je $2^{D+2\log_2D+\log_2\log_2D+O(1)}$. T0031 Důsledek 3 má
$V_W(D)=\lfloor D/e\rfloor(B(D)+2^DP(D))\approx9{,}33D\cdot2^DP(D)$.

*Důkaz.*
- Terminální $w_i$ s $v_i\ge1$ je $\ge6$ a nemá těsný součin, takže jeho optimální výraz je součet $w_i=x+y$, $x\le y$,
  $C(w_i)=C(x)+C(y)$.
- Podle Lemmatu 3 z T0041 je $x\le2\cdot3^{d_i/3}$ pro $d_i=\delta(w_i)$, tedy $\mathrm{len}_3x\le d_i/3+1{,}64$.
- *Defekt sčítance.* $\delta(w_i)-\delta(y)=C(x)-3\log_3(1+x/y)>0$:
  - pro $x\ge2$ je $C(x)\ge2>3\log_32$;
  - pro $x=1$ to platí, je-li $y\ge3$, a $y\le2$ dává $w_i\le3$.
- *Valuace.* Z $3^{v_i}\mid x+y$ a $x<3^{\mathrm{len}_3x}$ plyne, že $y$ má na pozicích $[\mathrm{len}_3x,v_i)$ samé dvojky (Lean `borrow`). Proto
  $v_i\le\mathrm{len}_3x+s(y)/2\le d_i/3+1{,}64+2^{\delta(y)}P(\delta(y))\le d_i/3+1{,}64+2^{d_i}P(d_i)$.
- *Konvexita.* Sčítáme přes $i$ s $v_i\ge1$. Takových je $t'\le t\le D/e$, s $d_i\ge e$ a $\sum d_i\le D$. Funkce $2^d$ je
  konvexní, takže maximum $\sum2^{d_i}$ na tomto simplexu leží ve vrcholu: $\sum2^{d_i}\le2^{D-(t'-1)e}+(t'-1)2^e\le2^D+1{,}08\,t'$.
  Funkce $P$ je rostoucí. Odtud $K\le D/3+1{,}64t'+P(D)(2^D+1{,}08t')$ a s $t'\le9{,}328D$ dostaneme tvrzení. ∎

Úspora proti T0031: místo „počet činitelů × nejhorší činitel“ dovoluje konvexita jen jednoho drahého činitele.

## Věta 2 (struktura velkého $K$; `PROVEN`)

V situaci Lemmatu 1 nechť $v=v_i\ge2{,}34d+8$ pro $d=\delta(w_i)$ a nechť $w_i=x+y$ je optimální součet ($x\le y$). Pak
$y=u_i3^{v}-x$ je číslo s blokem dvojek. Optimální výraz pro $y$ obsahuje uzel $Z=H3^{K'}-c$ s těmito vlastnostmi:
- (i) $H\mid u_i$ (tedy $H\mid n$), $H>1$, $c\ge1$;
- (ii) délka bloku $W(Z)=K'-\mathrm{len}_3c\ge v-1{,}06d-2{,}64$;
- (iii) $\delta(Z)<\delta_{st}(H)-0{,}93$ a $\delta(Z)<d-0{,}93$; celočíselně $C(Z)\le C_*(H)+3K'-1$;
- (iv) $Z=x'y'$ je těsný součin, v němž trojkově volná část ani jednoho činitele nedělí $H$ (most (P⁻) z T0047).

*Důkaz.*
- $\mathrm{len}_3x\le d/3+1{,}64$, takže $W_c=v-\mathrm{len}_3x\ge2d+6{,}36>2\delta(y)+6$ a $x<3^v$. Platí tedy Věta 1 z T0047 pro $Y=y$
  ($H=u_i$, $K=v$, $c=x$): cesta $y=Z_0,\dots,Z_r$ končí v (F) nebo (P⁻) a splňuje odhady (a)–(d) tamtéž.
- Dále $y\ge w_i/2\ge3^v/2$ a $x\le2\cdot3^{d/3}$, tedy $x/y\le4\cdot3^{d/3-v}<0{,}025$. Proto $d-\delta(y)>0{,}93\,C(x)\ge0{,}93$.
- Z (c), (d) tamtéž a z Lemmatu 1 (c) ($\delta_{st}(u_i)=d$):
  $$\delta(Z_r)\le\delta(y)-\sum_{(\times)}\delta(x_j)<d-0{,}93-\sum_{(\times)}\delta(x_j)\le d-0{,}93-(\delta_{st}(u_i)-\delta_{st}(H_r))=\delta_{st}(H_r)-0{,}93 .$$
- V případě (F) je $H_r=1$ a $\delta_{st}(1)=0$ (Lean `star_one`), takže $\delta(Z_r)<0$. To je spor. Cesta tedy končí v (P⁻), což dává
  (i) a (iv), a (iii) plyne z odvozených nerovností.
- (ii) je odhad (a) z Věty 1 T0047: $W_r\ge W_c-0{,}72\delta(y)-1\ge v-d/3-1{,}64-0{,}72d-1$.
- Celočíselný tvar (iii): $3\log_3Z<3K'+3\log_3H$, tedy $C(Z)<3K'+C_*(H)-0{,}93$, a obě strany jsou celá čísla. ∎

*Poznámka.* Lemma 1 (c) je klíčové. Bez něj by (F) nebyl spor, jen odhad (T0047 Důsledek 2). U vůdce je každý terminální činitel
minimizér, a dědění celé hlavy proto „nemá z čeho platit“ součtové kroky.

**Zpřesnění Věty 1.** Věta W na $Z$ dává $2W(Z)\le s(Z)\le2^{\delta(Z)+1}P(\delta(Z))$, tedy $W(Z)<2^{d-0{,}93}P(d)$, a
$v_i\le2{,}34d_i+8+0{,}525\cdot2^{d_i}P(d_i)$. Konvexita pak dává $K(n)\le0{,}525\,P(D)(2^D+10{,}1D)+77{,}1D$.

## Důsledek 3 (ekvivalence s délkou bloku v záporném sdílení; `PROVEN` vůči `LITERATURE`)

Definujme $W_{\mathrm{neg}}(d)=\sup\{K'-\mathrm{len}_3c:\ H\ge2,\ 1\le c<3^{K'},\ \delta(H3^{K'}-c)<\min(\delta_{st}(H),d)-0{,}93\}$, s $\sup\emptyset=0$. Pak pro $d\ge e$:
- (a) $K_{\max}(d)\le(d/e)\bigl(W_{\mathrm{neg}}(d)+2{,}34d+8\bigr)$;
- (b) $W_{\mathrm{neg}}(d)\ge e\,K_{\max}(d)/d-1{,}06d-2{,}64$;
- (c) $W_{\mathrm{neg}}(d)<2^{d-0{,}93}P(d)$ (Věta W, protože $s(Z)\ge2W(Z)$).

*Důkaz.*
- (a): podle Lemmatu 1 (d) je $K\le\sum v_i$ a $t\le d/e$. Každé $v_i$ je buď $<2{,}34d+8$, nebo podle Věty 2 (ii) $\le W(Z)+1{,}06d+2{,}64$
  pro nějaké $Z$ započtené ve $W_{\mathrm{neg}}(d)$.
- (b): pro $n$ s $\delta_{st}(n)\le d$ a velkým $K(n)$ má některý činitel $v_i\ge K/t\ge eK/d$. Věta 2 pak dává uzel $Z$ s
  $W(Z)\ge v_i-1{,}06d-2{,}64$ a $\delta(Z)<\min(\delta_{st}(H),d)-0{,}93$. Pokud je $v_i<2{,}34d+8$, je pravá strana (b) záporná.
- (c): Věta W. ∎

**Co z toho plyne.**
- $K_{\max}$ a $W_{\mathrm{neg}}$ se liší nejvýš polynomiálním faktorem v $d$.
- Horní mez $K_{\max}\le2^{d+O(\log d)}$ je přesně odhad (c) pro $W_{\mathrm{neg}}$. Zlepšit bázi 2 v horní mezi pro $K$ je ekvivalentní
  ukázat, že záporné sdílení nesnese blok delší než $2^{cd}$ pro nějaké $c<1$.
- Exponenciální dolní mez pro $K$ by dala exponenciálně dlouhé bloky se záporným sdílením, a naopak by k ní byla potřeba.
- Dolní meze pro $W_{\mathrm{neg}}$ přímo nejdou ukázat bez dolní meze pro $\delta_{st}(H)$. To je táž obtíž, která brzdí dolní meze
  pro $K$.

## Důsledek 4 (záporné sdílení s libovolně dlouhými bloky; `PROVEN` vůči `LITERATURE`, opírá se o `FORMALLY VERIFIED` R-0377)

Pro každé $M$ existují $H\ge2$, $K'$ a $1\le c<3^{K'}$ s $K'-\mathrm{len}_3c\ge M$ a $C(H3^{K'}-c)\le C_*(H)+3K'-1$. Konkrétně:
- $W_{\mathrm{neg}}(d)\ge e(4t^3+2t^2)/(6t+2)-1{,}06(6t+2)-2{,}64$ pro $d=6t+2$ (z `cubic_t2`), asymptoticky $W_{\mathrm{neg}}(d)\gtrsim e\,d^2/54\approx d^2/504$;
- za H-0014 (R-0366) $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$.

*Důkaz.*
- `not_quadratic_large` (Lean, R-0377) s konstantou $c=100$ dává $N$ a $D'\ge Y$ s $\delta_{st}(N)\le D'$ a $K(N)>100D'^2$.
- $N$ není mocnina 3, protože pak by bylo $K=0$. Lemma 1 dává $t\le D'/e$, tedy nějaké $v_i>100eD'\ge10{,}7D'\ge2{,}34D'+8$ (pro $D'\ge1$).
- Věta 2 dává uzel s blokem $\ge10{,}7D'-1{,}06D'-2{,}64\ge M$ pro $Y$ dost velké.
- Kvantitativní tvar plyne z Důsledku 3 (b) s `cubic_t2` ($K_{\max}(6t+2)\ge4t^3+2t^2$) a s R-0377 (asymptotika $D^3/54$, analýza)
  a R-0366. ∎

**Vztah k T0041 a T0047.**
- T0041 vyvrátil (RA) na hustých hlavách $A_m$ jen v tom smyslu, že $\delta(a_m)$ neroste o $\log_2W$ nad $\delta_{st}(A_m)$.
- Důsledek 4 dává *záporný* relativní defekt. Bloky jsou libovolně dlouhé, v datech je nenajdeme (jen existence), a dokázané
  je to nepodmíněně.
- Podmínka na režim (blok delší než hlava, $W_c\ge\mathrm{len}_3H+\mathrm{len}_3c+2$) v (RA), (RP⁻) a (Q⁻) je tedy nutná. V těchto
  příkladech musí být hlava $H$ delší než blok, jinak by (Q⁻) z T0047 selhalo pro každé $t\ge-0{,}93$.
- Že hlavy jsou dlouhé, nedokazujeme. Je to jen podmínka, kterou by splnit musely, kdyby (Q⁻) platilo.

## Srovnání s dolními mezemi (bod 2 zadání)

| | $K_{\max}(D)$ | status | zdroj |
|---|---|---|---|
| horní mez | $\le0{,}525P(D)(2^D+10{,}1D)+77{,}1D=2^{D+2\log_2D+O(\log\log D)}$ | `PROVEN` vůči `LITERATURE` | Věta 1, Věta 2 zde; dříve R-0358 |
| nepodmíněná dolní | $\ge4t^3+2t^2$ pro $D=6t+2$; asymptoticky $\gtrsim D^3/54$ | `FORMALLY VERIFIED` (`cubic_t2`); asymptotika analýza | R-0377 |
| podmíněná dolní | $>3\cdot2^{(D-5{,}15)/2}$ podél posloupnosti s $D\to\infty$ | `PROVEN` za H-0014 (`CONJECTURE`) | R-0366 |
| malé $D$ | $K\le2D-2\le7$ pro $D<4{,}61$ | `PROVEN` (podmíněně správností pokrytí) | R-0344 |

**Co zůstává otevřené.**
1. Báze exponenciály: nepodmíněně mezi „polynomem“ ($\ge3$. mocnina) a 2. Za H-0014 je aspoň $\sqrt2$.
   - Báze $\sqrt2$ v R-0366 pochází z odhadu $E(m-1)\le2\log_2m$.
   - Pro $m-1=2^j$ ($E=j$) by táž rodina dala bázi 2. Prvočísel $a_m$ v takto řídké podposloupnosti se ale heuristicky čeká jen
     konečně mnoho: pravděpodobnost $\asymp1/m$ a $\sum_j2^{-j}<\infty$. To je `OBSERVATION`/heuristika, ne tvrzení.
   - Zda je pravá báze 2, $\sqrt2$ nebo menší, nevíme.
2. Podle Důsledku 3 je to otázka o $W_{\mathrm{neg}}$: jak dlouhý blok dvojek snese součinový most $x'y'$ nad hlavou $H$ s
   $\delta(x')+\delta(y')<\delta_{st}(H)-0{,}93$. Je to (Q⁻) z T0047 bez podmínky na délku hlavy.
3. Nepodmíněná superpolynomiální dolní mez. Kandidát je rozšíření T0046 na $r$ činitelů hlavy (kvazipolynomiální mez), viz
   „Návrh dalšího kroku“.

**Proč konvexita a struktura nestačí na lepší bázi.**
- Každý krok horní meze je ostrý sám o sobě:
  - mez $v\le\mathrm{len}_3x+s(y)/2$ je dosažena pro $y=u3^v-x$;
  - Věta W je ostrá až na polynom ($3^{2^r}-1$, T0031 Důsledek 4);
  - počet drahých činitelů je po konvexitě jen jeden.
- Chybí vazba mezi *terminálností* (Lemma 1 (c), Věta 2 (iii)) a ciferným součtem. Tu žádná dnešní dolní mez nevidí. Na stejném
  místě se zastavil T0013 („rozhodovat musí terminálnost $w$“) a T0047 (součinové mosty).

## Jak reprodukovat

```bash
(cd lean && lake build && lake env lean IntegerComplexity/Atlas2/Leader.lean)
(cd lean && lake env lean scripts/CheckAxioms.lean | grep -A1 "min_split\|leader_no_three")
```

Výpočty nejsou potřeba. Režim Věty 2 ($v\ge2{,}34d+8\ge16$ pro $d\ge3{,}6$) leží mimo tabulku EXP-0011, kde je pozorované $K\le8$.
Prostředí: Lean 4.35.0.

## Co ověřeno a co ne

- `FORMALLY VERIFIED`:
  - `min_split`, `leader_no_three` (`lean/IntegerComplexity/Atlas2/Leader.lean`); axiomy viz `CheckAxioms`;
  - použité dřívější: `star_mul`, `star_scale`, `star_one`, `borrow`, `sum_neg`, `prod_inherit_neg`, `pow_inherit_neg`,
    `cubic_t2`, `not_quadratic_large`.
- `PROVEN` (papírově, neformalizováno): Lemma 1 (c) pro $t$ činitelů (indukce z `min_split`), Věta 2, Důsledek 3 (a), (b).
- `PROVEN` vůči `LITERATURE`:
  - Lemma 1 (a) (AZ2012 Thm 1.6, přečteno);
  - Věta 1, Důsledek 3 (c) a Důsledek 4, přes Větu W (Altman 2015, Thm 4.10, R-0356).
- Podmíněné: báze $\sqrt2$ za H-0014. Heuristika o $m-1=2^j$ je jen `OBSERVATION`.
- Neověřeno daty: Věta 2 v režimu $v\ge16$. Tabulka tam nesahá.
- Neformalizováno: celá Věta 2 (potřebuje formalizovanou cestu Věty 1 z T0047, ne jen kroky) a konvexní odhad.
- Novost netvrdíme. Lemma 1 (c), Větu 2 ani ekvivalenci $K_{\max}\asymp_{\mathrm{poly}}W_{\mathrm{neg}}$ jsme v přečtených zdrojích
  (repozitář; Altman A45, AZ2012, Altman 2015) nenašli.

## Návrh dalšího kroku

1. **Vlastní úkol: $r$ činitelů hlavy (rozšíření T0046).** Nepodmíněná dolní mez $K_{\max}(D)\ge D^{r}/c_r$ pro každé $r$, a při
   $r\asymp\log D$ kvazipolynomiální $\exp(c\log^2D)$. Jde o jediný přímý způsob, jak zvednout nepodmíněnou dolní mez, a podle
   Důsledku 3 by zároveň prodloužil bloky v záporném sdílení.
2. Hledat přímé (ne přes $K$) příklady záporného sdílení s krátkou hlavou ($\mathrm{len}_3H<W$). Taková hlava by vyvrátila
   (Q⁻) z T0047 a s ním celou cestu přes Větu 6′. Tabulka dovoluje jen $W\le20$, proto spíš algebraicky.
3. Formalizovat cestu Věty 1 z T0047 jako induktivní predikát. Pak by šla formalizovat i Věta 2.

## Oponentura

Viz `red-team/` (doplní se).
