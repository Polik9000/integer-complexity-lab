# T0008 · Řád exp((log log X)²) je pro metodu věty E přesný

Atlas II, stopa A, vlastní úkol (`…/loop/tasks/T0008-self.md`). Navazuje na T0002 (Důsledek C′) a T0007.

## Výsledek

**Věta 1 (PROVEN, elementární).** Pro každé $s\ge0$ a $X\ge1$ je
$$\#\{n\le X:\delta(n)\le s\}\ \le\ \Bigl(\frac se+1\Bigr)\bigl(8\cdot3^{s/3}\bigr)^{s/e}\bigl(\log_3X+1\bigr)^{s/e+1},
\qquad e=2-3\log_32 .$$

**Důsledek 2 (PROVEN, s T0002 C′).** Nechť $S_{sep}(X)$ je množina $n\le X$ tvaru $n=a3^k+b$ s
$k\ge\kappa_B(a,b)$ (Důsledek B z T0003), tedy čísel, jejichž přesnou složitost dokládá afinní rekurence přes separační
lemma při splněné podmínce šířky (upřesněno po recenzi T0008 a v T0012; Prop. 3.2 rukopisu práh explicitně neuvádí). Pak
$$\#S_{sep}(X)\le\exp\bigl((\beta+o(1))(\ln\ln X)^2\bigr),\qquad \beta=\frac{\ln2+e\ln3/3}{(\ln2)^2}\approx1{,}524 .$$
Spolu s T0007 ($\#(U\cap S_{sep})(X)\ge\exp((0{,}0773-\varepsilon)(\ln\ln X)^2)$, svědci T0007 jsou certifikováni
afinní rekurencí) je řád $\exp(\Theta((\ln\ln X)^2))$ pro počet nestabilních čísel dosažitelných touto metodou **přesný**;
otevřená je jen konstanta v exponentu, v intervalu $[0{,}077;\,1{,}525]$.

## Důkaz Věty 1

*Kostra.* Pro $n\ge1$ definujme rekurzivně kostru. Rozlož $n$ opakovaně podél těsných součinů, dokud žádný činitel
nemá těsný součin (jako v důkazu Lemmatu 2.2 rukopisu; skončí, protože činitelé klesají). Pro $n=1$ je kostra prázdný strom ($k=0$, žádní činitelé). Mocniny 3 se tím rozpadnou
na trojky ($C(3^r)=3r$), sloučíme je do $3^k$. Zbylí terminální činitelé $w_1,\dots,w_t$ jsou $\ge2$, $\ne3$, nemají
těsný součin, takže kořen jejich optimální formule je součet: zvol těsný součet $w_i=x_i+y_i$, $x_i\le y_i$, a
rekurzivně kostru $y_i$. Kostra je tedy kořenový strom, jehož **součinové uzly** nesou exponent $k$ a **součtové
uzly** (hrany k dítěti $y_i$) nesou malý sčítanec $x_i$. Hodnota $n=3^k\prod_i(x_i+y_i)$ je kostrou určena.

*Defekty.* Těsné součiny sčítají defekty a $\delta(3^k)=0$, tedy $\delta(n)=\sum_i\delta(w_i)$. Každé $w_i$ není
mocninou 3, takže $\delta(w_i)\ge e$ (Lemma 2.1 rukopisu). Pro $w_i\ge4$ je $\delta(y_i)\le\delta(w_i)-e$ (přírůstek
u těsného součtu, Lemma 2.1); pro $w_i=2$ je $y_i=1$.

*Počet součtových uzlů.* Nechť $N_+(n)$ je počet součtových uzlů kostry. Indukcí podle $n$: $N_+(n)\le\delta(n)/e$.
Pro mocniny 3 (včetně 1) je $N_+=0$. Jinak $N_+(n)=\sum_i(1+N_+(y_i))$; pro $w_i\ge4$ je $1+N_+(y_i)\le1+\delta(y_i)/e
\le\delta(w_i)/e$, pro $w_i=2$ je $1+N_+(1)=1=\delta(2)/e$. Sečtením $N_+(n)\le\sum_i\delta(w_i)/e=\delta(n)/e$.

*Štítky.* Pro těsný součet je $x\le2\cdot3^{\delta(w)/3}$ (Lemma 2.1) a $\delta(w)\le\delta(n)\le s$, tedy
$x\le2\cdot3^{s/3}$. (Defekt podél stromu neroste, s jedinou výjimkou hrany $w=2\to y=1$, kde $\delta(1)=1>e=\delta(2)$;
pod $y=1$ už ale žádný štítek není, takže odhad to neovlivní. Doplněno v T0012.) Každý součinový uzel má hodnotu $\le n\le X$, tedy $k\le\log_3X$. Kostra s $m$ součtovými uzly má
$m+1$ součinových uzlů.

*Počítání.* Kostry s $m$ hranami jsou (uspořádané) kořenové stromy, jichž je nejvýš $\mathrm{Cat}(m)\le4^m$; štítků je
nejvýš $(2\cdot3^{s/3})^m(\log_3X+1)^{m+1}$. Protože $n\mapsto$ (jedna zvolená) kostra je prosté, a $m\le s/e$,
$$\#\{n\le X:\delta(n)\le s\}\le\sum_{m\le s/e}4^m(2\cdot3^{s/3})^m(\log_3X+1)^{m+1}
\le\Bigl(\frac se+1\Bigr)(8\cdot3^{s/3})^{s/e}(\log_3X+1)^{s/e+1}. \ ∎$$

## Důkaz Důsledku 2

Podle T0002 C′ má každé $n\in S_{sep}(X)$ defekt $\delta(n)<e(\log_2\log_3n-1)\le e\lambda$, $\lambda=\log_2\log_3X$.
Věta 1 s $s=e\lambda$ ($s/e=\lambda$):
$\ln\#S_{sep}(X)\le\ln(\lambda+1)+\lambda\ln8+\tfrac{e\ln3}{3}\lambda^2+(\lambda+1)\ln(\log_3X+1)$. Protože
$\ln\log_3X=\lambda\ln2$, je to $(\ln2+\tfrac{e\ln3}3)\lambda^2(1+o(1))$, a $\lambda=(\ln\ln X)/\ln2\,(1+o(1))$. ∎

## Poznámky

* Pro pevné $s$ dává Věta 1 jen $O_s((\log X)^{s/e+1})$, slabší než Altman–Zelinsky $\asymp_s(\log X)^{\lfloor s\rfloor+1}$
  (citováno v Konyagin–Oganesyan §3); přínosem je **stejnoměrnost v $s$** s explicitní závislostí $\exp(O(s^2))$.
  Zda je podobný stejnoměrný odhad v literatuře, nevíme (nehledali jsme systematicky); nový ho nenazýváme.
* Kontrola (`lowcount.c`, tabulka do $4\cdot10^8$): $\#\{\delta\le s\}=86, 421, 2395, 10552, 215632, 3084529$ pro
  $s=0{,}5;1;1{,}5;2;3;4$, mez je vždy splněna s velkou rezervou. Číslo 421 pro $s=1$ je 420 čísel s $\delta<1$
  (Altman–Zelinsky Thm 1.6, R-0006) plus $n=1$ ($\delta(1)=1$).
* Konstanta: dolní mez $0{,}0773$ (T0007) proti horní $1{,}525$; součiny $\prod(3^{k_i}+1)$ ukazují, že čísel s
  $\delta<e\lambda$ je podle oponenta T0007 (nepřepočítáno, různost hodnot neověřena) aspoň $\exp((0{,}1546-o(1))(\ln\ln X)^2)$ ($e/\ln2=0{,}15467$; dříve zaokrouhleno nahoru na 0,155, u dolní meze chybně), takže pro samotnou množinu nízkého defektu
  je pravda v $[0{,}1546;\,1{,}525]$.
