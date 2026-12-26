# Horní mez podle stabilního defektu

Pro $m>0$ a $\delta_{\mathrm{st}}(m)=C_*(m)-3\log_3 m$ dává `upper_pointwise`

$$
K(m) \le 2^{\delta_{\mathrm{st}}(m)+2\log_2(\delta_{\mathrm{st}}(m)+2)+12}.
$$

Současně pro reálné $D\ge0$ dává `upper_real`

$$
K_{\max}(D)
\ \le\ 4096(D+2)^2\,2^D
\ =\ 2^{D+2\log_2(D+2)+12}.
$$

[AtlasReal.lean](../../lean-real/AtlasReal.lean) obsahuje oba reálné výroky. Celočíselný důkaz je ve dvou souborech [Accounting.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Accounting.lean) a [Packing.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Packing.lean). Vychází z rozkladu optimálního výrazu. Dolní mez R-0399 při odhadu shora nepoužíváme. Naopak její důkaz omezenosti suprema používá starší hrubou mez v projektu.

## Vztah k rukopisu a literatuře

Doložena je část R-0358 o délce stabilizace $K\le2^{\delta_{\mathrm{st}}+O(\log(\delta_{\mathrm{st}}+2))}$. Odhad má vlastní explicitní konstantu a navíc dává odhad ciferného součtu pro obyčejný defekt. Jde o samostatnou variantu důkazu určenou k další odborné kontrole. O prioritě nic netvrdíme.

| Vstup dřívějšího postupu | Role v rukopisu | Stav v tomto důkazu |
|---|---|---|
| [Altman, Integer complexity and well-ordering, věta 4.10 a její důkaz](https://arxiv.org/pdf/1310.2894#page=13) | Konečné pokrytí vůdců pomocí nízkodefektních dvojic s omezeným stupněm. [T0031](../atlas2/T0031-effective-defect/README.md) využívá i způsob konstrukce množin. | Pro každé jednotlivé číslo se dokazuje existence stromu `Pack` přímo indukcí podle hodnoty. Stačí jeho hloubka a omezení koeficientů. |
| [Altman a Zelinsky, Numbers with integer complexity close to the lower bound, věta 4.4](https://arxiv.org/pdf/1207.4841#page=11) | Rozklad vůdců používaný při induktivním pokrytí. | Rozlišení optimálního součtu a součinu poskytuje `root`. Odhady `Score` se skládají v těchto dvou případech. |
| [Tamtéž, věta 1.6](https://arxiv.org/pdf/1207.4841#page=3) | Klasifikace čísel s defektem pod jedničkou, použitá mj. k omezení konstant v T0031 a počtu činitelů v [T0048](../atlas2/T0048-K-upper/README.md). | Celkovou šířku řídí `Score.size`. V indukci stačí zvlášť ošetřit $1,2,3$ a malé součty. |

Žádná z těchto tří vět není v Leanu předpokladem. Jejich vlastní znění zde neformalizujeme. Také nedokazujeme původní číselné konstanty věty W v R-0356 a vzorce $P(D)(2^D+10{,}1D)+15{,}7D$ z T0048, práh afinní věty v další části R-0358 ani převod na mocninu velikosti vstupu pomocí vnějšího odhadu $C(m)$. Přímá mez s faktorem $4096(D+2)^2$ může být pro konkrétní $D$ větší než dřívější meze.

## 1. Dvě ceny optimálního výrazu

V této části je $D$ **nezáporné celé číslo**. Rozpočet obyčejného defektu pro $n>0$ je `DefectLe n D`, tedy $3^{C(n)}\le3^D n^3$. Položme $d=D+2$, $w=24d$, $\rho(n)=3^{C(n)}/n^3$. Poměr je alespoň 1 podle `cube`. `Score n e z` zapisuje $z\le\rho(n)^e$ po vynásobení kladným jmenovatelem.

Silná indukce `estimate` dává čísla $j,t\ge0$, pro která `Estimate D n j t` současně dokládá

$$
3^{(D+1)j}\le\rho(n)^d,\qquad
2^t\le\rho(n)^6,\qquad
\mathrm{Pack}(n,j,wt).
$$

Čtvrtá položka je odhad dělitelnosti z oddílu 3. Z prvních dvou nerovností dostaneme

$$
(D+1)j\le D(D+2)=(D+1)^2-1,\qquad
2^t\le3^{6D}\le2^{12D}.
$$

`Score.count` používá dostačující $j\le D+1$ a `Score.size` dává $t\le12D$. První číslo omezuje hloubku součtů, druhé omezuje šířku koeficientů.

`Pack n j L` je strom součtů hloubky nejvýše $j$ s listy $3^ka$, $a\le3^L$. Součin dvou stromů se rozvine distributivitou, takže lze sečíst meze na hloubku i na šířku (`Pack.mul`). `Pack.weight` dává

$$
s(n)\le2^j\cdot 2(L+1)
$$

z nejvýše $2^j$ listů, invariance ciferného součtu vůči posunu a subaditivity. Žádné omezení na velikost posunů $k$ se nevyžaduje.

## 2. Indukční kroky

Používáme pouze rozklady s $C(n)=C(x)+C(y)$, $0<x\le y$. Při $n=xy$ jsou oba činitelé větší než 1, poměry $\rho$ se násobí a každý činitel dědí rozpočet. Parametry $j,t$ se sčítají.

Pro $n=x+y\ge4$ dává `gains` v [Defect.lean](../../lean/IntegerComplexity/Atlas/Defect.lean) nerovnost $9n^3\le8\cdot3^{C(x)}y^3$. To jednak přenáší rozpočet na $y$, jednak z $(9/8)^6\ge2$ plyne $\rho(n)^6\ge2\rho(y)^6$. `Score.tick` tedy umožní zvětšit $t$ o 1.

- Pokud $y<12d$, platí $n<24d=w$. Stačí celý součet považovat za jediný koeficient s $j=0,t=1$. Hodnoty 1 a 2 se ověřují přímo. Pro $3=3^1\cdot1$ stačí $j=t=0$.
- Pokud $y\ge12d$, rozvíjíme pouze $y$. U $x$ plyne z `tight_sum_small` v [Bridge.lean](../../lean/IntegerComplexity/Atlas2/Bridge.lean) mez $3\,\mathrm{len}_3(x)\le D+4$, takže v nové šířce lze přidat $x$ jako jediný list. Parametry $j,t$ se oba zvětší o jednu.

Aby druhý případ neztratil správnou exponenciální bázi, je důležitý přesný odhad `large_addition`

$$
3^{d-1}(n^3)^d\le(3^{C(x)})^d(y^3)^d.
$$

Pro $x\le2$ dává `geometric` indukcí $n^{m+1}\le n y^m+mx n^m$. Při $m=3d$ je $2mx\le n$, odkud $n^m\le2y^m$. Stačí $C(x)\ge1$. Pro $x\ge3$ máme $C(x)\ge3$ a $n\le2y$, tedy $3n^3\le24y^3\le3^{C(x)}y^3$. V obou případech lze podle `Score.add` násobit první sledovanou cenu faktorem $3^{d-1}=3^{D+1}$.

## 3. Dělitelnost a první minimum

`Reduced n` znamená $C(n)<C(u)+3$ při každém $n=3u$, $u>0$. Čtvrtá položka `Estimate.val` pro redukované $n\ne3$ a $3^i\mid n$ dává $i\le2^j\,2wt$.

- U malých čísel stačí $i<3^i\le n$. Trojka má samostatnou větev.
- Redukovaný optimální součin má redukované činitele a žádný není 3. Pomocí `distribute` rozdělíme exponent $i$ na obě části. `cap_add` složí jejich odhady.
- U velkého součtu dává `sum_bridge` z výpůjčky v trojkové soustavě $2i\le s(y)+2\,\mathrm{len}_3(x)$. Zde stačí `Pack.weight` pro $y$, které nemusí být redukované. `cap_next` uzavře odhad po zvýšení $j,t$.

`weight_and_valuation` tak dává společnou mez pro $s(n)$ a za podmínky redukovanosti s výjimkou 3 i pro $i$

$$
\mathrm{envelope}(D)=2^{D+1}\cdot 2\big(24(D+2)\cdot12D+1\big).
$$

Pro původní $m$ s $3^{C_*(m)}\le3^D m^3$ vezmeme $n=3^{K(m)}m$. Má obyčejný defekt $\delta_{\mathrm{st}}(m)$, protože $C(n)=C_*(m)+3K(m)$. Případ $K(m)=0$ je okamžitý. Jinak je $n$ redukované, neboť rovnost po odebrání trojky by dala minimum už v $K(m)-1$. Pokud $n=3$, stačí $K(m)\le1$. V ostatních případech dosadíme $i=K(m)$ do odhadu dělitelnosti. Tím je dokázáno `upper_integer`.

## 4. Reálný parametr

Pro reálné $D\ge0$ volí `upper_ceil` celočíselný rozpočet $E=\lceil D\rceil$. Množina v supremu je neprázdná, neboť $\delta_{\mathrm{st}}(1)=0$. Z $E<D+1$ vyplývá $2^{E+1}\le4\cdot2^D$ a $E(E+2)\le(D+1)(D+3)$. `envelope_bound` odtud dokazuje $\mathrm{envelope}(E)\le4096(D+2)^2\,2^D$. `upper_real` provede převod na exponent s logaritmem. `stableDefect_nonneg` opravňuje dosazení $D=\delta_{\mathrm{st}}(m)$ do `upper_pointwise` pro každé $m>0$.
