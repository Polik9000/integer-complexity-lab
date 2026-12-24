# T0022 · H-0010 ($s(n)\le2^{\delta(n)+3}$): nepodmíněně pro malé defekty a podmíněný ostrý práh

Zadání `…/loop/tasks/T0022.md`. Hypotéza [H-0010](../../../hypotheses/H-0010-weight-exponent-one.md).

## 1. H-0010 pro všechna čísla s defektem pod $43\delta(2)$

**Věta 1 (`PROVEN` za podmínky, že použité pokrytí je správné; jeden konečný výpočetní krok ve dvou implementacích).**
Pro všechna $n\ge1$ s $\delta(n)<34\delta(2)\approx3{,}645$ platí $s(n)\le2^{\delta(n)+2{,}3927}$. S pokrytím $S_{43}$ totéž pro
$\delta(n)<43\delta(2)\approx4{,}610$ (tabulka níže).

Podmínky:
- (A1) věty z literatury, na kterých stojí pokrytí (Altman 2015 Thm 4.10 a AZ2012 Thm 4.4 jako u R-0332) a TCS 2016 Prop. 2.14;
- (A2) korektnost pravidel prořezávání použitého pokrytí. Pro $S_{34}$ a $S_{43}$ z T0015 je prověřila oponentura G, pravidla
  P1–P6 pokrytí z T0020 oponenturu neprošla.

Obě množiny čísel jsou nekonečné a hodnoty nejsou omezené tabulkou. H-0010 (konstanta 3) na nich tedy platí.

*Důkaz.* Každé $n$ s $\delta(n)<K\delta(2)$ je $3^jm$, kde $m$ je vůdce se stejným defektem a $s(m)=s(n)$. Pokrytí $S_K$
(T0015/T0020, Altman 2015 Thm 4.10) reprezentuje $m$ efektivně: $m=3^if(3^{e_1},\dots,3^{e_d})$ a
$\delta(m)=\delta_{f,C}(e):=C+3\sum e-3\log_3f(3^e)$. Rozdělme proměnné na „velké“ ($e_i>E$) a „malé“ (hodnoty $0..E$).
Pro každou oblast (podmnožinu velkých proměnných a hodnoty malých) platí:
- $s(m)\le\sum_S s(P_S)$, kde $f=\sum_Sx_L^SP_S(x_{\text{malé}})$ (subaditivita $s$ a $s(3^km)=s(m)$);
- $\delta(m)\ge\delta_{f,C}$ v bodě (malé hodnoty, velké $=E+1$), protože $\delta_{f,C}$ roste v každé proměnné (TCS 2016
  Prop. 2.14).

Každé $E$ dává platnou mez, u každé dvojice tedy bereme nejmenší z mezí pro $E\in\{1,2,4,6,10\}$. Maximum přes dvojice je
horní mezí pro $\log_2s(n)-\delta(n)$ (`cover_weight2.py`). ∎ Monotonie $\delta_{f,C}$ je přímo vidět i bez citace: pro
$f=Ax_i+B$ s $B>0$ je $\delta_{f,C}=\text{konst}-3\log_3(A+B3^{-e_i})$, a všechny dvojice obou pokrytí mají kladný absolutní člen
(ověřil oponent J).

| pokrytí | počet dvojic | mez pro $E=1$ | zpřesněná mez ($E\le10$) | soubor |
|---|---:|---:|---:|---|
| $S_{34}$ (T0015, `covering_S34.txt`) | 8 280 | 2,5905 | **2,39267** | `cw34b_t0015.txt` |
| $S_{34}$ (T0020, druhá implementace) | 42 653 | 2,5905 | **2,39267** | `cw34b_t0020.txt` |
| $S_{43}$ (T0015, `dump_cover.py 43`) | 129 294 | 2,68977 | **2,39267** | `cw43b_t0015.txt` |
| $S_{43}$ (T0020) | 1 135 638 | 2,6898 | **2,39267** | `cw43b_t0020.txt` |

Kontrola meze hrubou silou (`test_bound.py`): 400 náhodných dvojic, všechna $e\in[0,5]^d$, 14 665 bodů, žádné překročení.
Zpřesněná mez je skoro ostrá. Maximum v tabulce do $4\cdot10^9$ je $2{,}391885$ v bodě $n=2^{15}(3^{10}+1)$ (T0017, oponent J).
Pro všechna $n$ s $\delta(n)<43\delta(2)$ tedy leží supremum $\log_2s(n)-\delta(n)$ v intervalu $[2{,}391885;\ 2{,}39267]$.
Extrém dávají čísla $2^{15}\prod(3^{a_i}+1)$: $s(2^{15})=16$ a $\log_2s(2^{15})-15\delta(2)=2{,}3918$. Zpřesnění navrhl oponent J
(původně jsme brali jen $E=1$, mez pak byla 2,5905, resp. 2,6898).
Podmínky: věty z literatury použité pro pokrytí (jako u R-0332) a TCS Prop. 2.14. Obě implementace pokrytí jsou ověřené
jen pod $4\cdot10^9$, ne formálně.

**Co to neříká.** Pro omezené $\delta$ je každá mez $s(n)\le$ konst. triviálně „exponenciální s libovolným exponentem“.
Asymptotiku H-0010 (pro $\delta\to\infty$) Věta 1 neřeší. Ukazuje jen, že konstanta 3 platí všude, kam dnes pokrytí dosáhne.

**Důsledek 1a (za podmínek Věty 1; elementární).** H-0010 platí pro všechna $n<3^{97}\approx10^{46}$ a mez
$s(n)\le2^{\delta(n)+2{,}39267}$ pro všechna $n<3^{64}$.
*Důkaz.* Pro $\delta(n)<43\delta(2)$ jde o Větu 1. Jinak $2^{\delta(n)+3}\ge2^{43\delta(2)+3}>195{,}3$, zatímco
$s(n)\le2(\lfloor\log_3n\rfloor+1)\le194$ pro $n<3^{97}$. Pro konstantu 2,39267: $2^{43\delta(2)+2{,}39267}>128{,}2$ a
$s(n)\le128$ pro $n<3^{64}$. ∎

**Důsledek 1b (za podmínek Věty 1 a `LITERATURE`: Konyagin–Oganesyan 2026, Thm 2).** H-0010 platí pro všechna $n$ až na
množinu nulové hustoty. Podle Thm 2 je $\|n\|>3{,}06\log_3n$, tedy $\delta(n)>0{,}06\log_3n$, pro všechna $n$ mimo množinu
nulové hustoty. Pro $\log_3n\ge69$ je $0{,}06\log_3n\ge\log_2(2\log_3n+2)-3\ge\log_2s(n)-3$, a menší $n$ pokrývá Důsledek 1a.
H-0010 tak může selhat jen pro $n\ge3^{97}$ z výjimečné množiny Konyagina–Oganesyana, tj. pro čísla s neobvykle malým defektem
$4{,}61\le\delta(n)<\log_2s(n)-3$.

## 2. H-0010 ⇒ ostrý základ 2 v prahu Věty A

**Věta 2 (PROVEN za předpokladu H-0010).** Položme $M_H(D)=2^{D+6}$ a $V_H(D)=\lfloor D/e\rfloor\bigl(B(D)+2^{D+2}\bigr)$. Platí-li
H-0010, platí Věta A (R-0308) s prahem $\min(\kappa,\kappa_H)$, kde
$$\kappa_H(\Lambda,a,b)=2M_H(\Lambda)+V_H(\Lambda+1)+3\log_3(b+1)+\log_3(a+b)+3\ \le\ \bigl(75(\Lambda+1)+128\bigr)2^{\Lambda}+3{,}2(\Lambda+1)(\Lambda+9)+3\log_3(b+1)+\log_3(a+b)+3 .$$
*Důkaz.* Důkaz Věty A (T0003) používá ciferný odhad $s\le2^{\delta/e}$ (Lemma 2.1 rukopisu) jen na třech místech:
1. v Lemmatu S (i) pro větší sčítanec $y$ těsného součtu: $s(y)\le2^{\delta(y)/e}$;
2. v Lemmatu S (ii) pro těsný součin: $s(d)s(f)\le2^{(\delta(d)+\delta(f))/e}$;
3. v Lemmatu 2.2′ (mez $K$) pro větší sčítanec terminálního činitele: $s(y)\le M(D)$, odkud $v\le B(D)+\lfloor M(D)/2\rfloor$.

Za H-0010 je $s(y)\le2^{\delta(y)+3}\le2^{\Lambda+3}$ a $s(d)s(f)\le2^{\delta(d)+\delta(f)+6}\le2^{\Lambda+H+6}$ (stabilní verze přes
$s(3^Kn)=s(n)$). Lemma S proto platí se šířkou $2(M_H(\Lambda+H)+\lfloor\log_3b\rfloor)+\log_3(a+b)$. Pomocné podmínky
$3^k>T(\Lambda)$ a $2k-2B(\Lambda)>2^{\Lambda+3}$ plynou z $k>2M_H(\Lambda)$, protože $B(\Lambda)\le\Lambda/3+2\le2^{\Lambda+6}$. Lemma 2.2′ platí
s $V_H$. Zbytek důkazu Věty A tyto veličiny jen přenáší. Odhad: $B(\Lambda+1)\le\Lambda/3+3$ a $1/e<9{,}328$, tedy
$V_H(\Lambda+1)\le\frac{\Lambda+1}{e}(\Lambda/3+3+2^{\Lambda+3})\le75(\Lambda+1)2^\Lambda+3{,}2(\Lambda+1)(\Lambda+9)$ a $2M_H=128\cdot2^\Lambda$. ∎

**Důsledek.** S dolní mezí z R-0329 ($f(\Lambda)\ge2^{\Lambda-1}-O(\Lambda)$ pro $a=1$) by za H-0010 platilo
$2^{\Lambda-1-o(1)}\le f(\Lambda)\le2^{\Lambda+\log_2\Lambda+O(1)}$. Základ exponenciály by tedy byl přesně 2. Nepodmíněně dnes
máme $2^{\Lambda/e}$, tedy $2^{9{,}33\Lambda}$.

**Důsledek 3 (nepodmíněně pro malá $\Lambda$, z Věty 1).** Pro $\Lambda+1<43\delta(2)$, tj. $\Lambda<3{,}61$, mají všechna čísla
v důkazu Věty A, jejichž ciferný součet se odhaduje, defekt pod $43\delta(2)$ (sčítance $<\Lambda$, činitele $\le\Lambda$, sčítance
v Lemmatu 2.2′ $<\Lambda+1-e$; ověřil oponent J). Lze tedy použít Větu 1 s konstantou $\beta=2{,}3927$ místo 3. Věta A pak platí s prahem (s $\beta=2{,}3927$)
$2^{\Lambda+2\beta+1}+\lfloor(\Lambda+1)/e\rfloor(B(\Lambda+1)+2^{\Lambda+\beta})+3\log_3(b+1)+\log_3(a+b)+3$. Při $\Lambda=3{,}6$ je hlavní
část asi $3{,}5\cdot10^{3}$ místo asi $1{,}7\cdot10^{14}$ u $\kappa$ z R-0308 (`PROVEN` za stejných podmínek jako Věta 1).

## 3. Proč obecný důkaz s $c<1/e$ nevychází

T0017, Tvrzení 1: čistá mez $s\le2^{\kappa\delta}$ vyžaduje $\kappa\ge1/e$ kvůli $n=2$. Mez s konstantou se indukcí přes
součiny dokázat nedá, protože se násobí konstanty. Přístup přes polynomy z Věty 1 problém přesouvá, ale neodstraňuje.
Váha $W(f)=\sum s(\text{koef.})$ je submultiplikativní a krok $g\cdot x+c$ přidá $s(c)\le2^{C(c)}$ s přírůstkem defektu $C(c)$,
takže exponent 1 projde. Konstantní činitele (například $2^{15}$ ve všech extrémních dvojicích tabulky výše) ale přispívají
$s(c)$ při defektu jen $\delta(c)$. Pro $c=2^k$ je $s(2^k)\le1{,}26k+2$ proti $2^{0{,}107k}$, což dá konstantu, ale jen pro
omezené $k$. Obecný důkaz by potřeboval mez pro $s$ samotných konstant, tedy opět H-0010. Kruh se uzavře jen tehdy, když
konstanty v efektivních dvojicích mají omezenou váhu vůči defektu. To je otevřené.

## Jak reprodukovat

```
export ICL_COST_BIN=/path/to/cost.bin                         # tabulka EXP-0011 (jen pro sestavení pokrytí)
python3 cover_weight2.py ../T0015-alg8-certificate/covering_S34.txt 2.393     # < 1 s
python3 dump_cover.py 43 S43_t0015.txt                         # asi 18 min, 12 GB virtuální paměti (tabulka je mmap)
python3 cover_weight2.py S43_t0015.txt 2.393                   # 9 s
python3 conv_t0020.py ../T0020-second-implementation/S43.txt > S43_t0020_alt.txt   # S43.txt vyrobí T0020 build.py 43
python3 cover_weight2.py S43_t0020_alt.txt 2.393               # 64 s
python3 test_bound.py                                          # kontrola meze hrubou silou
```
Velké soubory se necommitují: `S43_t0015.txt` (129 294 řádků, SHA-256 `8f56247c869ac813…`, stejný deterministický běh jako
EXP-0013) a $S_{43}$ z T0020 (`26e7896b…37a50`). Commit kódu: větev `research/loop` (viz `results/T0022.md`).

## Oponentura J (independent-context AI check, same model)

`red-team/`: oponent si nejdřív sám odvodil Věty 1–4 (`phase1.md`), pak četl tento soubor. Vlastním kódem reprodukoval obě
hodnoty pro $E=1$, navrhl zpřesnění na 2,393, potvrdil Větu 2 i Důsledek 3 a výčet tří míst, kde Věta A používá ciferný odhad.
Opraveno podle něj:
- štítek Věty 1: nekonečné tvrzení je `PROVEN` podmíněně, ne `COMPUTATIONALLY VERIFIED`;
- uvedená závislost na pravidlech pokrytí T0020 (proto řádek pro $S_{43}$ z T0015);
- práh ve Větě 2 je $\min(\kappa,\kappa_H)$, protože pro $\Lambda\lesssim0{,}85$ je $\kappa_H$ větší;
- doplněné příkazy k reprodukci.


## Doplnění po T0031 (24. 12.)

Kruh z §3 se uzavírá, až na činitel polynomiální v $\delta$. Ve *stavebním* pokrytí Altmana 2015 (Thm 4.10) jsou konstanty omezené
(prvky $B_\alpha$, $T_\alpha$ a pevná $b$) a stupeň je $\le k-1$. Odhad $s(\text{koef.})\le2\log_3(\text{koef.})+2$ pak dává
$s(n)\le2^{\delta+1}(\delta+2)^2(14{,}5+2{,}53\log_2(\delta+2))$ pro všechna $n$ (R-0356). Věta 2 (báze 2 v prahu Věty A) tak platí
nepodmíněně, s polynomiální ztrátou (R-0358).
