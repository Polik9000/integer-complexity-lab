# T0031 · Váhová mez $s(n)\le2^{\delta(n)+O(\log\delta(n))}$ a efektivní růst $\|2^a3^b\|-3\log_3(2^a3^b)$

Zadání `…/loop/tasks/T0031.md`. Navazuje na T0022 (H-0010 pro $\delta<4{,}61$), T0026 (proč obecná H-0010 chyběla) a T0027
(neefektivní $\delta(2^a3^b)\to\infty$ přes S-jednotky). Značení: $s$ trojkový ciferný součet, $N_3(m)$ počet nenulových trojkových
číslic, $e=\delta(2)$, $\delta(n)=C(n)-3\log_3n$.

## Výsledek

**Věta W (`PROVEN` vůči `LITERATURE`: Altman, Michigan Math. J. 64 (2015), Thm 4.10 s důkazem; Altman–Zelinsky 2012, Thm 1.6).**
Pro každé $n\ge1$ platí
$$s(n)\ \le\ 2^{\delta(n)+1}\,(\delta(n)+2)^2\,\bigl(14{,}5+2{,}53\log_2(\delta(n)+2)\bigr).$$
Hypotéza H-0010 ($s(n)\le2^{\delta(n)+3}$) tedy platí až na polylogaritmický činitel. Ekvivalentně
$\delta(n)\ge\log_2s(n)-(2+o(1))\log_2\log_2s(n)$.

**Důsledek 1 (efektivní růst; `PROVEN` vůči `LITERATURE`).** Pro všechna $a\ge1$, $b\ge0$:
$$\|2^a3^b\|-3\log_3(2^a3^b)\ \ge\ \log_2N_3(2^a)-(2+o(1))\log_2\log_2N_3(2^a).$$
Podle Stewartovy věty (J. reine angew. Math. 319 (1980) 63–72; `LITERATURE`, citováno v Altman–Zelinsky 2012, s. 5:
$N_3(2^a)=\Omega(\log a/\log\log a)$; Mittal–Sharma, arXiv:2409.06232, úvod: „Stewart proved an effective version“; Stewartův
text jsme nečetli) je pravá strana efektivně $\ge(1-o(1))\log_2\log a$. Totéž platí pro $q^a3^b$ s každým prvočíslem $q\ne3$.

To je explicitní rostoucí funkce $f(a)\to\infty$ s $\|2^a\|\ge3a\log_32+f(a)$, o kterou žádá zadání. Řádově je slabá
($\log\log a$), ale efektivní. V přečtených zdrojích (Altman A45, AZ2012, Altman 2015, Altman TCS 2016, Altman–Arias de Reyna
2025, rukopis PR #30) jsme ji nenašli.

**Poctivá poznámka.** Slabší tvar Důsledku 1 plyne už z rukopisné meze $s(y)\le2^{\delta(y)/e}$ (Lemma 2.1 rukopisu PR #30):
$\delta(2^a3^b)\ge e\log_2N_3(2^a)$. T0026 i T0027 tuto jednoduchou cestu přehlédly; T0026 tvrdil, že $\|2^k\|-3k\log_32\to\infty$
jsme „nenašli“, a T0027 dokazoval jen neefektivní tvar. Věta W zlepšuje konstantu z $e\approx0{,}107$ na $1-o(1)$.

**Důsledek 2 (báze 2 v nástupu afinní rekurence, nepodmíněně; `PROVEN` vůči `LITERATURE`).** Věta A (R-0308) platí s prahem
$\kappa_W(\Lambda,a,b)=2^{\Lambda+O(\log(\Lambda+2))}+3\log_3(b+1)+\log_3(a+b)+3$. Spolu s R-0329 je tedy báze exponenciálního
nástupu přesně 2. To je dosud podmíněný závěr R-0342 (za H-0010), teď bez podmínky.

**Důsledek 3 (`PROVEN` vůči `LITERATURE` a R-0314).** $K(n)\le2^{\delta_{st}(n)+O(\log(\delta_{st}(n)+2))}$ pro $n\ne1$. Proto
$K_{\max}(N)\le N^{0{,}5552\log_32+o(1)}=N^{0{,}3503+o(1)}$ (dříve $N^{3{,}268}$, R-0314).

## Důkaz Věty W

**Pokrytí (`LITERATURE`, Altman 2015, Thm 4.10 a jeho důkaz, s. 13–14, přečteno ve zdroji).** Pro každé $\alpha\in(0,1)$ a $k\ge1$
existuje konečná množina $S_{k,\alpha}$ nízkodefektních dvojic $(f,C)$ stupně $\le k-1$ taková, že každý vůdce $m$ s $\delta(m)<k\alpha$
je efektivně 3-reprezentován nějakou dvojicí: $m=f(3^{n_1},\dots,3^{n_d})$ s $n_i\ge0$. Množiny se staví takto:
- $S_{1,\alpha}=\{(N,\|N\|):N\in B_\alpha\}$;
- $S_{k+1,\alpha}$ obsahuje:
  1. součiny $f\otimes g$ s $f\in S_{i,\alpha}$, $g\in S_{j,\alpha}$, $i+j=k+2$, $2\le i,j\le k$ (pro $k+1=2$ součiny dvou nebo tří prvků $S_{1,\alpha}$);
  2. $f\otimes x+b$ s $f\in S_{k,\alpha}$ a pevným $b$, $\|b\|<(k+1)\alpha+3\log_32$;
  3. $v(f\otimes x+b)$ s $v\in B_\alpha$;
  4. $n\in T_\alpha$;
  5. $vn$ s $n\in T_\alpha$, $v\in B_\alpha$.

Zde $B_\alpha$ jsou vůdci s $\delta<\alpha$ a $T_\alpha$ je konečná množina z Def. 2.8 téhož článku. Nízkodefektní polynom je
multilineární s nezápornými celými koeficienty (Prop. 4.2).

**Lemma W1 (velikost konstant).** $\max B_\alpha\le\beta_\alpha:=\max\bigl(512,\,1+2{,}731/(1-\alpha)\bigr)$ a
$\max T_\alpha<t_\alpha:=1+2{,}731/(1-\alpha)$.

*Důkaz.*
- *$B_\alpha$:* čísla s $\delta<1$ jsou podle AZ2012 Thm 1.6 (přečteno doslova) tvaru $3^k$, $2^a3^k$ ($a\le9$), $5\cdot2^a3^k$ ($a\le3$),
  $7\cdot2^a3^k$ ($a\le2$), $19\cdot3^k$, $13\cdot3^k$ a $(3^j+1)3^k$. Vůdci mezi nimi mají $k=0$ (kromě čísla 3), takže jsou $\le512$,
  nebo jsou tvaru $3^j+1$. Pro ten je $\delta=1-3\log_3(1+3^{-j})$ a $3\log_3(1+x)\le3x/\ln3$. Proto $\delta<\alpha$ vynutí
  $3^j<3/((1-\alpha)\ln3)<2{,}731/(1-\alpha)$.
- *$T_\alpha$:* jeho prvky splňují $1/(n-1)>3^{(1-\alpha)/3}-1\ge(1-\alpha)\ln3/3$, tedy $n<1+2{,}731/(1-\alpha)$. ∎

**Lemma W2 (hmota koeficientů).** Pro $(f,C)\in S_{k,\alpha}$ je $f(1,\dots,1)\le3^{c_\alpha k^2}$, kde $c_\alpha:=\log_3(\beta_\alpha t_\alpha)$.

*Důkaz* indukcí podle konstrukce. Označme $\mu=\log_3f(1,\dots,1)$. Všimněme si, že $c_\alpha\ge\log_3\beta_\alpha+1$, protože
$t_\alpha\ge3{,}73$.
- $S_1$: $\mu\le\log_3\beta_\alpha\le c_\alpha$.
- (1) $\mu\le c_\alpha(i^2+j^2)\le c_\alpha(k^2+4)\le c_\alpha(k+1)^2$ pro $k\ge2$ (při $i+j=k+2$, $i,j\ge2$ je $i^2+j^2\le4+k^2$). Pro
  $k+1=2$ je $\mu\le3\log_3\beta_\alpha\le4c_\alpha$.
- (2), (3): $b<2\cdot3^{(k+1)/3}$ (z $3\log_3b\le\|b\|$), takže
  $\mu\le c_\alpha k^2+(k+1)/3+1+\log_3\beta_\alpha\le c_\alpha k^2+2k+c_\alpha\le c_\alpha(k+1)^2$.
- (4), (5): $\mu\le\log_3(\beta_\alpha t_\alpha)=c_\alpha$. ∎

**Důkaz věty.**
1. Nechť $D=\delta(n)$ a $n=3^jm$ s vůdcem $m$. Pak $\delta(m)=D$ a $s(m)=s(n)$ (Prop. 2.6 tamtéž).
2. Zvolme $\alpha=1-1/(D+2)$ a $k=\lfloor D/\alpha\rfloor+1$. Pak $k\alpha>D$ a $k-1\le D/\alpha=D(D+2)/(D+1)\le D+1$.
3. Podle pokrytí je $m=\sum_Sc_S3^{e_S}$ s nejvýš $2^{k-1}$ monomy a $c_S\le f(1,\dots,1)\le3^{c_\alpha k^2}$.
4. Subaditivita ($s(x+y)\le s(x)+s(y)$, $s(c3^e)=s(c)$, $s(c)\le2\log_3c+2$) dává
   $$s(m)\le2^{k-1}\bigl(2c_\alpha k^2+2\bigr)\le2^{D+1}(2c_\alpha+1)(D+2)^2 .$$
5. Konečně $\beta_\alpha t_\alpha\le\max(512,3{,}231(D+2))\cdot3{,}231(D+2)$, protože $1+2{,}731(D+2)\le3{,}231(D+2)$. Odtud
   $c_\alpha\le6{,}75+1{,}262\log_2(D+2)$, a tedy $2c_\alpha+1\le14{,}5+2{,}53\log_2(D+2)$. ∎

**Proč to nekoliduje s T0022 §3 a T0026 Lemma 2.** Tam se váha $W(f)=\sum s(\text{koef.})$ odhadovala multiplikativně přes konstanty,
které mohou mít velký ciferný součet vůči svému defektu (např. $2^{15}$). Tady se ciferný součet koeficientu odhaduje přes jeho
*velikost* ($s(c)\le2\log_3c+2$). Velikost je ve stavebním pokrytí Altmana 2015 omezená: konstanty jsou z $B_\alpha$, $T_\alpha$ a
omezená $b$, a je jich $O(k)$. Pro zkrácené pokrytí z TCS 2016 by konstanty explicitní nebyly. Rozhodující je mez stupně
$k-1\approx\delta$ (počet monomů $\le2^{\delta+1}$) spolu s polynomiální hmotou $3^{O(k^2)}$.

## Důkaz Důsledků

*Důsledek 1.* $s(2^a3^b)=s(2^a)\ge N_3(2^a)$. Z Věty W:
$\log_2N_3(2^a)\le D+1+2\log_2(D+2)+\log_2(14{,}5+2{,}53\log_2(D+2))$ s $D=\delta(2^a3^b)$. Kdyby $D<\log_2N_3/2$, byla by pravá strana
pro velká $N_3$ menší než levá. Proto $D\ge\log_2N_3-(2+o(1))\log_2\log_2N_3$. Stewartova dolní mez je efektivní, takže je
efektivní i výsledek. Pro $q^a$ ($q\ne3$ prvočíslo) jsou báze $q$ a 3 multiplikativně nezávislé a $q^a$ má v bázi $q$ jedinou
nenulovou číslici. Stewartova věta tedy dává $N_3(q^a)\to\infty$ efektivně.

*Důsledek 2.* Doslova důkaz Věty 2 z T0022: Věta A používá ciferný odhad jen na třech místech (Lemma S (i), (ii) a Lemma 2.2′).
Místo H-0010 dosadíme Větu W:
- $s(y)\le M_W(\Lambda)$ a $s(d)s(f)\le M_W(\delta(d))M_W(\delta(f))\le2^{\Lambda+H+2}P(\Lambda+H)^2$, kde
  $M_W(D)=2^{D+1}P(D)$ a $P(D)=(D+2)^2(14{,}5+2{,}53\log_2(D+2))$ je neklesající;
- Lemma 2.2′ dostane $V_W(D)=\lfloor D/e\rfloor(B(D)+\lfloor M_W(D)/2\rfloor)$.

Všechny prahy jsou tedy $2^{\Lambda+O(\log(\Lambda+2))}$. Dolní mez $2^{\Lambda-1-o(1)}$ dává R-0329 (pro $a=1$).

*Důsledek 3.* Lemma 2.2′ s $V_W$: $K(n)\le V_W(\delta_{st}(n))=2^{\delta_{st}(n)+O(\log(\delta_{st}+2))}$. S R-0314
($\delta(n)\le0{,}5552\log_3n+o(\log n)$) dostaneme $K(n)\le n^{0{,}5552\ln2/\ln3+o(1)}=n^{0{,}3503+o(1)}$.

*Poznámka (náčrt, nepřezkoumáno řádek po řádku).* Stejná záměna v Lemmatu C(ii) a ve Větě 3 z T0028 by zlepšila konstantu hlavní
počítací věty z $0{,}155$ na $1/\ln2-\varepsilon\approx1{,}443$ (Poznámka 5 v T0028 bez podmínky H-0010). Strop této metody je asi
1,524 (T0028 Tvrzení 6). Řád $\exp(\Theta((\ln\ln X)^2))$ se nemění (viz T0032).

## Co to nedokazuje

- H-0010 s konstantou 3: chybí činitel $(\delta+2)^2\log\delta$.
- Nic lepšího než $\log\log a$ pro $\delta(2^a)$. To omezuje Stewartova mez, ne váhová mez.
- Žádné tvrzení o $\|2^a\|=2a$.
