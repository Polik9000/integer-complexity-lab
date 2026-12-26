# T0026 · H-0010 obecně: proč chybí důkaz a co by znamenal

Zadání `…/loop/tasks/T0026.md`. Hypotéza [H-0010](../../../hypotheses/H-0010-weight-exponent-one.md). Stav před úkolem:
H-0010 platí pro $\delta(n)<43\delta(2)$, pro $n<3^{97}$ a pro skoro všechna $n$ (R-0341, R-0343).

## 1. Extrémní konstanta $2^{15}$

**Tvrzení 1 (`COMPUTATIONALLY VERIFIED`, konečné; tabulka EXP-0011).** Pro $k\le31$ je $C(2^k)=2k$ a
$\max_{k\le31}\bigl(\log_2s(2^k)-\delta(2^k)\bigr)=\log_2 16-15\delta(2)=2{,}3918$, nabyté jen v $k=15$ ($s(2^{15})=16$). Dále
$\log_2s(2^k)-\delta(2^k)<2{,}39$ pro každé $k\ge25$ s $C(2^k)=2k$, protože tam stačí triviální $s(2^k)\le2(\lfloor k\log_32\rfloor+1)$.

Všechny extrémní dvojice pokrytí (T0022) mají tvar $2^{15}\prod(\dots)$. Rodina $2^{15}\prod_{i<t}(3^{a_i}+1)$ s oddělenými
exponenty dává $\log_2s-\delta\to\log_2s(2^{15})-15\delta(2)$ pro každé $t$, tedy i pro libovolně velký defekt
($\delta\approx1{,}61+t$). Konstanta 2,3918 je tak přirozený kandidát na přesné supremum.

## 2. Ztráta při násobení odhadů: lemma o asymptotickém režimu

**Lemma 2 (PROVEN, elementární).** Pro low-defect strom $f$ označme $W(f)$ součet ciferných součtů koeficientů a
$\delta_\infty(f)=C-3\log_3(\text{vedoucí koeficient})$, tedy limitu $\delta_{f,C}(e)$ pro všechna $e_i\to\infty$. Pro
$\beta_\infty(f):=\log_2W(f)-\delta_\infty(f)$ platí:
- pro součin konstanty $K$ a lineárních činitelů je $\beta_\infty(K\prod g_i)\le\beta(K)+\sum\beta_\infty(g_i)$, kde
  $\beta(K)=\log_2s(K)-\delta(K)$;
- pro lineární krok je $\beta_\infty(hx+c)\le\beta_\infty(h)$, protože $\log_2(1+s(c))\le C(c)$.

Kladné příspěvky tedy dávají jen konstantní uzly ($K=2^{15}$: 2,39; $K=2$: 0,89). Mez ale *sčítá* příspěvky konstant
z různých větví, ačkoli se tyto konstanty v číslech násobí ($s(2^{15}\cdot2^{15})=s(2^{30})$, ne $16^2$). Pouhé vynásobení dvou odhadů $s\le2^{\delta+\beta}$ pro těsný součin vede k
$s(xy)\le2^{\delta(xy)+2\beta}$. Pro $\beta>0$ tak nezískáme původní konstantu.
Jde o omezení tohoto kroku. Možnost silnějšího indukčního invariantu zůstává otevřená.

## 3. Co by obecná H-0010 znamenala pro $\|2^k\|$

**Tvrzení 3 (PROVEN, triviální).** H-0010 pro $n=2^k$ je ekvivalentní s
$$\|2^k\|\ \ge\ 3k\log_32+\log_2s(2^k)-3 .$$
Obecný důkaz H-0010 by tedy dal dolní mez pro $\|2^k\|$ lepší než Selfridgova $3\log_3n$ o $\log_2s(2^k)-3$. Podle
Stewartova výsledku má $2^k$ v trojkové soustavě aspoň $\Omega(\log k/\log\log k)$ nenulových cifer (`LITERATURE`, citováno
v Altman–Zelinsky 2012, s. 5, přečteno v `az.txt`; Stewartův článek sám jsme nečetli). Z H-0010 by tedy plynulo
$\|2^k\|-3k\log_32\ge\log_2\Omega(\log k/\log\log k)-3\to\infty$. Stav literatury podle přečtených zdrojů: $\|2^k\|=2k$ je ověřeno pro
$k\le48$ (A45 Thm 1.6). Obecně je to podle Altmana „quite far from being proven“ (A45, s. 4). AZ2012 (s. 5) zdůrazňuje, že
by to znamenalo silnou aritmetickou nezávislost mocnin 2 a 3. Že $\|2^k\|-3k\log_32\to\infty$, jsme v přečtených zdrojích
nenašli. Plynulo by to nejspíš z Altmanova pokrytí a věty o podprostoru pro S-jednotkové rovnice (náčrt, `UNVERIFIED`), ale
kvantitativní tvar, který vyžaduje H-0010, je výrazně silnější. H-0010 tedy v sobě nese netriviální tvrzení
o dolních mezích složitosti mocnin dvojky, což ukazuje, proč je obecný důkaz těžký. Data mu neodporují (do $k\le31$ je
$\|2^k\|=2k$).

## 4. Protipříklady

Strukturovaní kandidáti s $\delta\ge4{,}61$ a velkým $s$, jak navrhuje zadání: $2^i\prod(3^{a}+1)\prod(2\cdot3^{b}+1)$,
$(3^{2^i}+1)$ se čtyřkami a dvojkami. Podle Lemmatu 2 mají v asymptotickém režimu $\beta_\infty\le\beta(K_{\text{celk}})$, kde
$K_{\text{celk}}$ je součin konstant. Činitel $(2\cdot3^b+1)$ přispívá $+0{,}48$, ale jeho dvojky se slučují s ostatními
konstantami a přenosy ciferný součet sníží: pro $t$ činitelů je $s\approx2^t\cdot0{,}3t$ a $\log_2s-\delta\approx-0{,}107t+\log_2(0{,}3t)$,
nejvýš asi 0,6. Protipříklad by potřeboval konstantu $K$ s $\log_2s(K)-\delta(K)>3$ a $K\ge3^{97}$ (R-0343). Mezi mocninami
dvojky do $2^{31}$ takové $K$ není a pro $k\ge25$ to vylučuje triviální mez (pokud $C(2^k)=2k$).

## Verdikt

**Outcome C** (přesná překážka): obecná H-0010 implikuje dolní mez $\|2^k\|\ge3k\log_32+\log_2s(2^k)-3$, kterou v přečtených
zdrojích neznáme (Tvrzení 3). Přímé násobení odhadů ztrácí konstantu (Lemma 2). Extrémní konstanta je $2^{15}$
(Tvrzení 1). Protipříklad jsme nenašli a podle analýzy by musel mít konstantu s neobvykle velkým ciferným součtem.

## Oprava po T0031 (24. 12.)

Závěr „Outcome C: obecná H-0010 implikuje dolní mez pro $\|2^k\|$, kterou neznáme“ byl příliš pesimistický:
- Už rukopisná mez $s\le2^{\delta/e}$ (Lemma 2.1) se Stewartovou větou dává $\delta(2^k)\ge e\log_2N_3(2^k)\to\infty$. Kvalitativně to plyne
  i z pokrytí (Altman 2015 Thm 4.10) bez věty o podprostoru.
- T0031 (R-0356) dokazuje $s(n)\le2^{\delta+1}(\delta+2)^2(14{,}5+2{,}53\log_2(\delta+2))$, tedy H-0010 až na činitel polynomiální v $\delta$.
  Překážka z Lemmatu 2 se týká jen důkazu konstanty $\beta$ indukcí přes uzly; T0031 ji obchází odhadem velikosti koeficientů.

Otevřená zůstává jen H-0010 s přesnou konstantou 3.
