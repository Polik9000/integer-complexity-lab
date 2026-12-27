# Posudek: nová horní mez $K_{\max}(D)\le4096(D+2)^2\,2^D$ (PR #34)

Oponent: agent `review-upper` týmu auditu Atlas II D, 2026-12-26 (UTC).
Posuzovaná revize: PR #34, větev `research/atlas2-exponential-lean`, hlava `afaa260b3f3eb2186c1112396678a887c81560f2`.
Srovnání: PR #32 (`55a658676d225ed96fc865cfdc28e9222249f496`), PR #33 (`63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35`), společná báze `ec0eee3`.
Kontrolní kód a výstupy: [`../kontroly/horni/`](../kontroly/horni/) (popis a kontrolní součty v [README](../kontroly/horni/README.md)).

Značení v posudku: **ověřeno** = sám jsem spustil příkaz nebo přečetl uvedený soubor a řádek; **neověřeno** = nedělal
jsem; **nelze ověřit** = s dostupnými prostředky to nejde. Statusy podle CLAUDE.md §4.

## 0. Shrnutí

1. **Formální výsledek je správný a odpovídá zadání.** `upper_integer` (Packing.lean:186), `upper_real`
   (AtlasReal.lean:35) a `upper_pointwise` (AtlasReal.lean:61) dokazují pro každé $m>0$ a reálné $D\ge0$ s
   $\delta_{\rm st}(m)\le D$ nerovnost $K(m)\le\mathrm{envelope}(\lceil D\rceil)\le4096(D+2)^2\,2^D$. Uzávěr axiomů je
   přesně `propext`, `Classical.choice`, `Quot.sound` (ověřeno vlastním skriptem). Doporučený status:
   `FORMALLY VERIFIED` pro všechny tři věty.
2. **Matematický text `UPPER.md` je v každém kroku, který jsem prošel, správný.** Je to ale velmi zhuštěný průvodce
   formálním důkazem, ne samostatný důkaz pro recenzenta. Nenašel jsem žádnou chybu, která by ohrožovala výsledek, jen
   pět nepřesností nebo neúplností (oddíl 2.11). Po doplnění by text odpovídal statusu `PROVEN`.
3. **Nezávislost na klasifikačních a pokrývacích větách potvrzuji na úrovni konstant jádra.** Uzávěr `upper_integer`
   tvoří 275 konstant jmenného prostoru `IntegerComplexity` z 11 modulů. Neobsahuje nic z modulů dolní meze ani z
   modulů s katalogy (T0031/T0048, Altman, Altman–Zelinsky). Jediným netriviálním číselně-teoretickým vstupem je
   Selfridgeova mez $n^3\le3^{C(n)}$, formalizovaná v projektu. Negativní kontroly ukazují, že detektor závislostí funguje.
4. **Výhrada k nezávislosti:** `upper_pointwise` jde přes `indices_bounded`, a tím přes starou hrubou mez
   `uniform_star` ($K\le3^{13(\lceil D\rceil+2)}$). Ta je také bez klasifikací, ale `UPPER.md` to neuvádí. Závislost je
   zbytečná. Soubor [`UpperPointwiseDirect.lean`](../kontroly/horni/UpperPointwiseDirect.lean) dokazuje totéž bodové
   tvrzení bez ní.
5. **Numerické kontroly prošly.** Prověřil jsem všech 160 374 965 optimálních součtů $n=x+y\le3^{18}$ a celou indukci
   `estimate` pro $n\le2\cdot10^5$ při dvou volbách rozkladu. Samotnou horní mez **nelze numericky testovat**: pro každé
   $m$, které není mocninou 3, je $\lceil\delta_{\rm st}(m)\rceil\ge1$, tedy mez je aspoň $\mathrm{envelope}(1)=6920$,
   zatímco tabulka do $3^{18}$ vidí jen $K_{\rm obs}\le6$. *(Opraveno podle protiověření H11: původně zde stálo „$\le18$“,
   což je jen strop okna; pozorované maximum je 6.)*
6. **Mez je velmi hrubá, ale má správný tvar.** Odpovídá tvaru $2^{\delta_{\rm st}+O(\log(\delta_{\rm st}+2))}$
   z R-0358. Je však 36krát až 160krát větší než mez T0048 Věta 1 (R-0381, `PROVEN` vůči `LITERATURE`) pro
   $1\le D\le50$. Menší bude až pro $\log_2(D+2)>1613$. Uvnitř téže metody lze konstantu snížit asi o dva řády.
7. **Původnost.** Kostra indukce, tedy rozklad optimálního výrazu, výpůjčka ve trojkové soustavě, `distribute`, redukovanost a
   zvláštní případ $n=3$, je v projektu dávno (`Atlas/Defect.lean`: `defect`, `uniform`, F3/PR #29). Nové jsou dvě
   oddělené ceny (`Score` s exponenty $D+2$ a $6$) a strom `Pack`. Dohromady dávají bázi 2 bez Altmanova pokrytí.
   Jde o elementární bodovou variantu Altmanovy metody nízkodefektních polynomů. Literaturu posuzuje
   [`puvodnost.md`](puvodnost.md), jeho závěry jsem neověřoval.

## 1. Co je formálně dokázáno

| Věta | Místo | Znění (zkráceně) |
|---|---|---|
| `estimate` | Packing.lean:139 | $n>0$, `DefectLe n D` ($3^{C(n)}\le3^Dn^3$, $D\in\mathbb N$) $\Rightarrow\exists j,t$: `Estimate D n j t` |
| `weight_and_valuation` | Packing.lean:172 | $s(n)\le\mathrm{envelope}(D)$ a pro redukované $n\ne3$, $3^i\mid n$: $i\le\mathrm{envelope}(D)$ |
| `upper_integer` | Packing.lean:186 | $n>0$, $3^{C_*(n)}\le3^Dn^3$ $\Rightarrow K(n)\le\mathrm{envelope}(D)$, $D\in\mathbb N$ |
| `upper_ceil` | AtlasReal.lean:8 | $D\ge0$ reálné $\Rightarrow K_{\max}(D)\le\mathrm{envelope}(\lceil D\rceil)$ |
| `envelope_bound` | AtlasReal.lean:15 | $\mathrm{envelope}(\lceil D\rceil)\le2^D\cdot4096(D+2)^2$ |
| `upper_real` | AtlasReal.lean:35 | $K_{\max}(D)\le2^{D+2\log_2(D+2)+12}$ |
| `upper_pointwise` | AtlasReal.lean:61 | $K(n)\le2^{\delta_{\rm st}(n)+2\log_2(\delta_{\rm st}(n)+2)+12}$ pro každé $n>0$ |

$\mathrm{envelope}(D)=2^{D+1}\cdot2\,(24(D+2)\cdot12D+1)$ (Packing.lean:167). Odpovídá vzorci v `UPPER.md`.

**Junk hodnoty.** `Kmax D` je `sSup` v $\mathbb R$. Kdyby množina byla neomezená, byla by hodnota 0 a nerovnost
`Kmax D ≤ X` by byla prázdná. `upper_ceil` ale používá `csSup_le`, jehož předpoklad je mez pro **každý** prvek.
Důkaz tedy dává skutečnou bodovou mez a s ní i omezenost. Pro čtenáře formálních výroků je přesto lepší bodové znění.
To je `upper_pointwise`, moje `upper_pointwise_poly` a připnutý výrok `upper_all` v `lean-audit`. Pro článek doporučuji
tvrzení formulovat bodově: $\forall m>0:\ \delta_{\rm st}(m)\le D\Rightarrow K(m)\le4096(D+2)^22^D$.

## 2. Část A: matematický důkaz v `UPPER.md`

Text jsem četl jako důkaz v článku a každý krok porovnal s Lean kódem. Řádky odkazují na hlavu `afaa260`.

### 2.1 Rozpočet a ceny (oddíl 1)
`DefectLe n D` znamená $3^{C(n)}\le3^Dn^3$ (Onset.lean:13). Dále $\rho(n)=3^{C(n)}/n^3\ge1$ (`cube`, Stable.lean:17,
Selfridge). `Score n e z` je $z\,(n^3)^e\le(3^{C(n)})^e$ (Accounting.lean:64). Text i Lean sedí. **Ověřeno.**
Drobnost: text výslovně neříká, že `estimate` předpokládá `DefectLe n D`. Plyne to z kontextu.

### 2.2 Nerovnost `gains` (Defect.lean:65)
**Přesné předpoklady:** $0<x\le y$ a $x+y\ge4$. **Optimalita se nepředpokládá.** Pro $x=1$ se použije $C(1)=1$:
$9(1+y)^3\le24y^3$ platí právě pro $y\ge3$. Pro $x\ge2$ je $C(x)\ge2$ (Selfridge, $3<8\le x^3$) a $x+y\le2y$.
Optimalita $C(n)=C(x)+C(y)$ je potřeba až pro důsledky. Jsou to přenos rozpočtu $\Rightarrow$ `DefectLe y D` (`DefectLe.sum`,
Onset.lean:35) a $\rho(n)\ge\frac98\rho(y)$. Předpoklad $n\ge4$ je nutný: pro $n=3=1+2$ dostaneme $243>192$.
Konstanta $9/8$ je ostrá. Rovnost nastává pro $n=4=2+2$, což je optimální součet. Numericky je minimum
$3^{C(x)}y^3/n^3$ přes všech $1{,}6\cdot10^8$ optimálních součtů $n\le3^{18}$ přesně $1{,}125$ v $n=4$, $x=2$ (oddíl 3).
**Ověřeno.**

### 2.3 $(9/8)^6\ge2$
$9^6=531441$, $2\cdot8^6=524288$. Lean: `gap` (Defect.lean:59), $9p\le8q\Rightarrow2p^6\le q^6$. Rezerva je jen
$1{,}4\,\%$. Proto `Estimate.small` pro $n=2$ právě projde ($2\cdot8^6\le9^6$). **Ověřeno.**

### 2.4 `large_addition` (Accounting.lean:37)
Předpoklady: $0<x\le y$, $d\ge1$, $y\ge12d$. Ani tu se optimalita nepředpokládá. Pro $x\le2$ se použije
`geometric`, tedy $n^{m+1}\le ny^m+mxn^m$, což je Bernoulliova nerovnost vynásobená $n$. Při $m=3d$ je
$2mx=6dx\le12d\le y<n$, odkud $n^{3d}\le2y^{3d}$ (`close_sum`). Pak stačí $3^{d-1}\cdot2\le3^d\le3^{C(x)d}$. Pro
$x\ge3$ je $C(x)\ge3$ a $3n^3\le24y^3\le3^{C(x)}y^3$, takže podmínka $y\ge12d$ tu potřeba není. Text odpovídá
Leanu. **Ověřeno.** Poznámka: práh $12d$ je asi čtyřikrát větší, než je nutné. Pro $x=1$ stačí přibližně
$y\ge3d/\ln3$, pro $x=2$ už $y\ge5$. To ovlivní jen konstantu.

### 2.5 Z cen k $j$ a $t$ (`Score.count`, `Score.size`, Accounting.lean:96, 105)
Z $\rho\le3^D$ plyne $3^{(D+1)j}\le\rho^{D+2}\le3^{D(D+2)}$, tedy $(D+1)j\le D(D+2)=(D+1)^2-1$. **Odtud plyne
$j\le D$**, protože $j=D+1$ by dalo $(D+1)^2\le(D+1)^2-1$. Lean i text používají slabší $j\le D+1$ („dostačující“).
Je to korektní, ale ztrácí se tím činitel 2. Dále $2^t\le\rho^6\le3^{6D}\le4^{6D}$, takže $t\le12D$. Ve skutečnosti
platí $t\le\lfloor6D\log_23\rfloor\approx9{,}51D$. **Ověřeno.** Přehrání indukce (oddíl 3) skutečně dává vždy
$j\le D$, viz sloupec `#(j>D)` = 0.

### 2.6 Strom `Pack` a `Pack.weight` (Packing.lean:10, 37)
Atom je $3^ka$ s $a\le3^L$ a libovolnou hloubkou, sčítání zvyšuje hloubku o 1. `Pack.mul` sčítá hloubky i šířky.
Je to distributivita, kde se atom násobí atomem na posunu $3^{k+r}$. Odhad $s(n)\le2^j\cdot2(L+1)$ plyne z
$\le2^j$ listů, z $s(3^ka)=s(a)$ (`sp`), z $s(a)\le2(L+1)$ pro $a<3^{L+1}$ (`sl`) a ze subaditivity (`sa`).
Omezení posunů $k$ není potřeba. **Ověřeno.**

### 2.7 Indukční kroky (`estimate`, Packing.lean:139–164)
- $n=1,2$: `Estimate.small` s $j=0$, $t=1$. Potřebné $2\le\rho(n)^6$ platí, protože $\rho(1)=3$ a $\rho(2)=9/8$.
- $n=3$: `Estimate.three` s $j=t=0$ a atomem $3^1\cdot1$. Položka `val` je pro $3$ vyloučena. Je to nutné,
  protože $\mathrm{cap}(0,0)=0<1=v_3(3)$, a přitom $3$ je redukované ($C(3)=3<C(1)+3$).
- **Malý součet** $y<12d$: $n\le2y<24d=w$, takže $n$ je jediný list šířky $w$. Hodnotu $t=1$ zdůvodňuje `Score.tick`
  aplikované na $\rho(y)^6\ge1$. Text to říká jen nepřímo („`Score.tick` tedy umožní zvětšit $t$ o 1“).
- **Velký součet** $y\ge12d$: indukce na $y<n$ s `DefectLe y D`. List $x$ má $3\,\mathrm{len}_3(x)\le D+4\le w$
  (`tight_sum_small`, oddíl 4.3). Hloubková cena roste přes `large_addition` o faktor $3^{d-1}=3^{D+1}$ ($j+1$), šířková přes `tick` o faktor 2 ($t+1$).
- **Součin** $n=xy$, $1<x\le y$: oba činitelé dědí rozpočet (`DefectLe.prod`, a pro $x$ symetricky). Ceny se
  násobí, protože $C(n)=C(x)+C(y)$. Parametry $j$ a $t$ se sčítají.

Důležité pro pochopení, ale v textu jen implicitní: **$j$ není hloubka výrazového stromu.** Je to celkový počet velkých
součtů ve stromu, kde se u součtu sestupuje jen do $y$ a u součinu do obou činitelů. Sčítá se přes větve součinu.
Hloubkou se $j$ stává až ve stromu `Pack` po roznásobení. **Ověřeno.**

### 2.8 Odhad dělitelnosti (`Estimate.val`)
- Malá čísla ($n\le w$, také $n=1,2$): $i<3^i\le n\le w\le\mathrm{cap}(0,w)=2w$.
- Součin: redukované $n=xy$ s optimálním rozkladem má redukované činitele (`reduced_factor`, Defect.lean:155).
  Žádný činitel není $3$: kdyby $x=3$, pak $C(n)=3+C(y)\not<C(y)+3$. `distribute` rozdělí $3^i$ a `cap_add` sečte
  odhady. Text tvrzení „žádný není 3“ neodůvodňuje. Recenzent by potřeboval ten jeden řádek.
- Velký součet: `sum_bridge` (Bridge.lean:21) přes `borrow` (Digits.lean:108) dává $2i\le s(y)+2\,\mathrm{len}_3(x)$.
  Z $x+y=3^ia$ plyne $y+(x-1)=3^i(a-1)+(3^i-1)$, tedy $s(y)+s(x-1)\ge s(3^i-1)=2i$. Dále
  $s(x-1)\le2\,\mathrm{len}_3(x)$. S $s(y)\le2^j\cdot2(wt+1)$ dává `cap_next` nerovnost
  $2i\le\mathrm{cap}(j+1,w(t+1))$. Redukovanost $y$ není potřeba. Text výpůjčku jen jmenuje.

**Ověřeno**, přehráno i numericky (oddíl 3).

### 2.9 Přechod k $K(m)$ (`upper_integer`)
$n=3^{K(m)}m$ má $C(n)=C_*(m)+3K(m)$ (`price`, `attains`), takže obyčejný defekt $n$ je $\delta_{\rm st}(m)$ a platí
`DefectLe n D`. Pro $K\ge1$ je $n$ redukované. Kdyby totiž $C(n)\ge C(n/3)+3$, bylo by
$L_{K-1}(m)\le C(n)-3K=C_*(m)$, a minimum by se nabývalo už v $K-1$. To je v rozporu s `first`. Případ $n=3$
nastává jen pro $m=1$, $K=1$, a pak stačí $K\le1\le\mathrm{envelope}(D)$. Nakonec $3^K\mid n\Rightarrow
K\le\mathrm{envelope}(D)$. **Ověřeno.** Text formuluje redukovanost jako „rovnost po odebrání trojky“. Je to správně,
protože vždy $C(n)\le C(n/3)+3$, ale stálo by to za výslovnou zmínku.

### 2.10 Reálný parametr (`upper_ceil`, `envelope_bound`)
Pro $E=\lceil D\rceil$, $D\ge0$: $E<D+1$ dává $2^{E+1}\le4\cdot2^D$ a $E(E+2)\le(D+1)(D+3)$. Pak
$\mathrm{envelope}(E)\le2^D\,(2304(D+2)^2-2296)\le4096(D+2)^22^D$. **Ověřeno ručně i přesně v racionálních číslech.**
Na $(k-1,k]$ je levá strana konstantní, $\mathrm{envelope}(k)$, a pravá roste. Nerovnost je proto ekvivalentní
s $\mathrm{envelope}(k)\le4096(k+1)^22^{k-1}$, což je limita $D\to(k-1)^+$. To jsem ověřil přesně pro $k\le2000$.
Pro $D=0$ je $4\le16384$, pro $D\in(0,1)$ je $6920\le16384$. Supremum poměru levé a pravé strany je $2304/4096=0{,}5625$
(těsně nad celými čísly). V celých $D\ge1$ je poměr jen $0{,}09$–$0{,}28$. Výrok tedy platí s rezervou aspoň $1{,}78$.

### 2.11 Mezery mezi textem a formálním důkazem, nepřesné věty
1. *„Naopak její důkaz omezenosti suprema používá starší hrubou mez v projektu.“* Věta je pravdivá, ale neúplná.
   Stejnou hrubou mez (`indices_bounded` $\to$ `uniform_star` $\to$ `defect`) používá i **`upper_pointwise`** (oddíl 4.2).
   Nic to nemění na správnosti ani na absenci klasifikací. Odporuje to však dojmu, že bodová horní mez je samostatná.
   Oprava je v [`UpperPointwiseDirect.lean`](../kontroly/horni/UpperPointwiseDirect.lean).
2. *„Score.count používá dostačující $j\le D+1$.“* Výrok je správný, ale přímo plyne $j\le D$, což mez zlepší dvakrát (2.5).
3. *„Přímá mez s faktorem $4096(D+2)^2$ může být pro konkrétní $D$ větší než dřívější meze.“* Formulace je příliš slabá.
   Proti T0048 Věta 1 ($K\le P(D)(2^D+10{,}1D)+15{,}7D$, $P(D)=(D+2)^2(14{,}5+2{,}53\log_2(D+2))$,
   T0048 README:90, R-0381) je nová mez větší **pro všechna** $D$ s $\log_2(D+2)<1613{,}2$. Poměr je 36, 74 a 158
   pro $D=1,5,10$. Proti T0031 Důsledek 3 ($V_W\approx9{,}33D\,2^DP(D)$, přibližný tvar z T0048 README:92) je nová
   mez menší zhruba od $D\approx18$. Asymptoticky je nová mez o činitel $\Theta(\log D)$ lepší než T0048. Text by
   měl tato čísla uvést.
4. *„Celočíselný důkaz je ve dvou souborech Accounting.lean a Packing.lean.“* Nové části ano. Důkaz ale používá
   lemmata z devíti starších modulů (oddíl 4.1), mimo jiné `root`, `gains`, `gap`, `distribute`, `reduced_factor`,
   `borrow`, `sum_bridge`, `tight_sum_small` a `DefectLe.sum/prod`. Text jmenuje jen některá.
5. Text nikde neříká, že `gains`, `large_addition` a `tight_sum_small` **nevyžadují** optimalitu, kdežto jejich důsledky
   ano. Neříká ani, proč je u `Kmax` jako `sSup` v $\mathbb R$ důležitá mez všech prvků. Obojí by recenzent chtěl vidět.

Žádnou nepravdivou matematickou větu jsem v `UPPER.md` nenašel.

### 2.12 Přesvědčil by text sám recenzenta?
Jako průvodce kontrolovanou formalizací ano. Jmenuje všechny klíčové kroky ve správném pořadí a s přesnými
konstantami. Jako samostatný důkaz v článku ne. Chybí znění hlavního lemmatu (`Estimate` se čtyřmi položkami a
předpokladem `DefectLe n D`) a důkazy `gains`, `tight_sum_small` a výpůjčky (`borrow`/`sum_bridge`). Chybí také
zdůvodnění, proč činitel redukovaného součinu není 3, a vysvětlení, že $j$ počítá velké součty přes celý strom. Vše
je elementární a rozsah textu by vzrostl asi na 3–4 strany. Riziko je tedy v čitelnosti, ne ve správnosti.

## 3. Část B: numerické kontroly

Prostředí: Intel Xeon @ 2,30 GHz (4 jádra sdílená s dalšími agenty), Linux 6.18.44, gcc 13.3.0, Python 3.13.18,
NumPy 2.5.3. Celý běh `spust.sh` trvá 80 s (`exit=0`). Příkazy, SHA-256 a výstupy jsou v
[`../kontroly/horni/README.md`](../kontroly/horni/README.md).

**Tabulka.** $C(n)$ pro $n\le3^{18}=387\,420\,489$ jsem spočítal programem `algorithms/c/complexity_table.c`
(57 s, 387 MB, SHA-256 `2d196bed…450e0c`, do repozitáře se nedává). Nezávislá implementace
`algorithms.exact_table.complexity_table` dává pro $n\le10^5$ 0 neshod. S literaturou souhlasí tři hodnoty:
107 je nejmenší nestabilní číslo $>1$, $\delta(107)=3{,}2398$ a $\delta_{\rm st}(683)=\delta(2049)=2{,}177985$.
Je to Altman 2018, Thm 9, podle záznamu v BIBLIOGRAPHY.md (`LITERATURE`). Moje data to `COMPUTATIONALLY VERIFIED`
potvrzují na úrovni pozorovaných minim.

**Všechny optimální součty $n=x+y\le3^{18}$** (`optsum.c`, 64 s). Výčet je úplný díky Selfridgeově ořezávání. Je jich
160 374 965, z toho 142 419 889 s $x=1$ a 17 581 393 s $x=2$.

| Kontrola (přesná aritmetika, není-li uvedeno jinak) | Porušení | Extrém |
|---|---|---|
| `gains`: $9n^3\le8\cdot3^{C(x)}y^3$ | 0 | $\min 3^{C(x)}y^3/n^3=1{,}125$ v $n=4$, $x=2$ (ostré) |
| `DefectLe.sum` s $D=D_{\min}(n)$ | 0 | |
| `tight_sum_small`: $3\,\mathrm{len}_3(x)\le D_{\min}(n)+4$ | 0 | $\max(3\,\mathrm{len}_3x-D_{\min}-4)=-2$ |
| `sum_bridge`: $2v_3(n)\le s(y)+2\,\mathrm{len}_3(x)$ | 0 | $\max=-3$ |
| `large_addition`, $d=D_{\min}+2$, $y\ge12d$ (long double, $d$-tá odmocnina) | 0 | min. rezerva $0{,}078$ (přir. log.), žádný případ pod $10^{-9}$ |

$D_{\min}(n)$ je nejmenší celé $D\ge0$ s $3^{C(n)}\le3^Dn^3$. Pro $n\le3^{18}$ je nejvýše 12.

**Přehrání indukce `estimate`** (`analyza.py`, oddíl C) pro každé $n\le2\cdot10^5$, $D=D_{\min}(n)$. Použil jsem dvě
politiky volby optimálního rozkladu, „nejprve součet“ a „nejprve součin“, protože Lean `root` volí neurčitě. Pro
všech 362 433, resp. 320 291 navštívených dvojic $(n,D)$ jsem přesně ověřil obě nerovnosti `Score`, strom `Pack`
(součet listů $=n$, počet listů $\le2^j$, koeficienty $\le3^{wt}$) a `Pack.weight`. Dále $s(n)\le\mathrm{envelope}(D)$,
$j\le D+1$, $t\le12D$ a pro redukovaná $n\ne3$ nerovnost $v_3(n)\le\mathrm{cap}(j,wt)$. **0 selhání.** Pozorováno:
$j\le D$ vždy, $t\le20$ (při $12D$ až 96) a $s(n)/\mathrm{envelope}(D)\le1{,}2\cdot10^{-3}$ pro $D\ge1$.

**Stabilizace** (`analyza.py`, oddíl D) pro 1 062 882 čísel $m\le3^{13}$, $3\nmid m$, s indexy $j\le J(m)$,
$3^{J(m)}m\le3^{18}$, $J\ge5$. Přesně platí dvě nerovnosti: $K(m)\ge K_{\rm obs}(m)$ (první minimum mezi dostupnými
indexy) a $\delta_{\rm st}(m)\le\delta_{\rm obs}(m)$. Proto $\max\{K_{\rm obs}:\delta_{\rm obs}\le D\}$ je **přesná dolní
mez** $K_{\max}(D)$. Skutečné $K(m)$ z konečné tabulky obecně určit nelze. Minimum je jistě nalezeno jen u 28 čísel,
kde dosahuje Selfridgeovy podlahy $\lceil3\log_3m\rceil$.

| $D$ | $\max K_{\rm obs}$ (svědek) | $3^{\lfloor D/3\rfloor-1}$ (R-0399) | $4096(D+2)^22^D$ |
|---|---|---|---|
| 0–2,5 | 1 ($m=1$) | – | $1{,}6\cdot10^4$–$4{,}7\cdot10^5$ |
| 3 | 2 ($m=3641$) | – | $8{,}2\cdot10^5$ |
| 4 | 5 ($m=3643$) | – | $2{,}4\cdot10^6$ |
| 5–15 | 6 ($m=38249$) | 9 / 27 / 81 pro $D=9,12,15$ | $6{,}4\cdot10^6$–$3{,}9\cdot10^{10}$ |

Horní mez tu numericky ověřit nelze. Pro $m$, které není mocninou 3, je $\lceil\delta_{\rm st}\rceil\ge1$, takže mez je
$\ge6920$, a $K(m)$ shora neznáme. Svědci R-0399 ($3^kA+b$ s obrovským $k$) leží daleko mimo tabulku. Data jen ukazují,
jak velká je mezera: v dosažitelném okně jsou známé hodnoty $K$ o 4 až 10 řádů pod horní mezí. Status závěrů
z této části: `COMPUTATIONALLY VERIFIED` pro konečná tvrzení výše, nic víc.

## 4. Část C: nezávislost horní meze

### 4.1 Uzávěr závislostí
Skript [`UpperClosure.lean`](../kontroly/horni/UpperClosure.lean) jsem spustil příkazem
`lake env lean --run` v nedotčené sestavené kopii PR #34 (`git archive afaa260`), čas 8 s, `exit=0`. Prochází typy i
těla všech konstant, tedy důkazy, definice, konstruktory a rekurzory. Výstup je
[`vystupy/closure.out`](../kontroly/horni/vystupy/closure.out).

| Kořen | Konstanty celkem | v `IntegerComplexity` | Moduly | Axiomy |
|---|---|---|---|---|
| `upper_integer` | 2182 | 275 | 11 | `propext`, `Classical.choice`, `Quot.sound` |
| `upper_real` | 17272 | 285 | 13 | totéž |
| `upper_pointwise` | 17328 | 337 | 13 | totéž |

Moduly uzávěru `upper_integer` a použitá lemmata (bez pomocných `_proof_*`):

- `Basic`: `Expr`, `eval`, `ones`, `UpperBound`, `LowerBound`, `HasComplexity`.
- `PoC.Selfridge`: `Expr.selfridge` a `lowerBound_of_cube`, tedy Selfridgeova mez $n^3\le3^{\#1}$.
- `Atlas.Spec`: `C` jako nejmenší počet jedniček, `exactC`, `leC`, `C_le`, `expression_min`.
- `Atlas.Stable`: `L`, `star` ($C_*$), `K`, `price`, `attains`, `first`, `star_le`, `cube`, `ca`, `cm`, `cu`, `cp`.
- `Atlas.Digits`: `s`, `sp` (invariance vůči posunu), `sa` (subaditivita), `sl`, `full`, `borrow`.
- `Atlas.Defect`: `root` (kořen optimálního výrazu), `gains`, `gap`, `distribute`, `three_mul`, `Reduced`,
  `reduced_factor`.
- `Atlas2.Width`: `len3` a lemmata o něm.
- `Atlas2.Onset`: `DefectLe`, `DefectLe.sum`, `DefectLe.prod`, `pow_cancel`.
- `Atlas2.Bridge`: pouze `sum_bridge` a `tight_sum_small`.
- `Exponential.Accounting` a `Exponential.Packing`: nová část.

`upper_real` přidává z `AtlasReal.Lower` jen definice `stableDefect`, `indices`, `Kmax` a lemma `defect_iff`. Dále
přidává `star_one` a z `AtlasReal` věty `upper_ceil` a `envelope_bound`.

**Závěr.** Žádná konstanta z modulů dolní meze (`Exponential.Core/Heads/Windows/Weight/Chain/Paper/Paths/Constants/
Family/Recurrence/Regression`) a žádná z modulů s katalogy (`Atlas2.Weight` pro T0031, `Atlas2.Leader` pro T0048,
`Atlas2.DefectMono`). Žádný axiom navíc, tedy ani `sorryAx`. Žádná konstanta, jejíž znění by bylo klasifikací čísel
malého defektu nebo pokrytím: AZ Thm 1.6/4.4, Altman Thm 4.10, stroj T0031/T0048 ani vzorce Věty W tam nejsou.
**Ověřeno.**

**Negativní kontroly** (týž skript): uzávěr `R0399` zasáhne 9 modulů dolní meze. Uzávěr `s_terms_bound`
(Atlas2/Weight.lean, kombinatorický krok Věty W) zasáhne modul s katalogem. Detektor tedy není slepý.

### 4.2 `upper_pointwise` a `indices_bounded`
`upper_pointwise` volá `le_csSup (indices_bounded _)`. `indices_bounded` (Lower.lean:70) používá `pow_conv` a
`uniform_star` (Onset.lean:61), tedy starou mez $K\le(3^{\lceil D\rceil+2})^{13}$. Ta vychází z rozpočtu s exponentem
13 v `Atlas/Defect.lean:168` (`defect`). Rozdíl uzávěrů `upper_pointwise` a `upper_real` je 52 konstant: `Budget*`,
`baseB`, `defect`, `sum_budget`, `uniform_star`, `pow_conv`, `sm`, `sw` a další. Všechny leží ve stejných modulech
a žádná není klasifikace. Tvrzení „bez klasifikačních vět“ tedy platí i pro `upper_pointwise`. Tvrzení, že bodová
horní mez je samostatná, ale formálně neplatí.

Závislost je zbytečná. [`UpperPointwiseDirect.lean`](../kontroly/horni/UpperPointwiseDirect.lean) dokazuje
`indices_bdd_direct`, tedy omezenost přímo z `upper_integer`. Dále dokazuje `upper_pointwise_direct` (totéž znění jako
`upper_pointwise`) a `upper_pointwise_poly` ($K(n)\le4096(\delta_{\rm st}+2)^22^{\delta_{\rm st}}$). Skript `run_cmd`
v souboru selže, pokud uzávěr obsahuje `uniform_star`, `defect`, `indices_bounded` nebo `Budget`. Pozitivní kontrolou
ověří, že původní `upper_pointwise` `uniform_star` obsahuje. Výsledek: `exit=0`, uzávěr má 17 277 konstant proti
17 328, axiomy jsou standardní tři. Totéž by šlo udělat pro `attained_max`. S novou mezí plyne dosažení maxima pro
**každé** $D\ge0$ bez `uniform_star`. To jsem neformalizoval.

### 4.3 Na čem stojí `tight_sum_small` (Bridge.lean:269)
Znění: $0<x\le y$, `DefectLe (x+y) D`, $C(x+y)=C(x)+C(y)\Rightarrow3\,\mathrm{len}_3(x)\le D+4$. Důkaz:
$x^3y^3\le3^{C(x)}3^{C(y)}\le3^D(x+y)^3\le3^D8y^3$, takže $x^3\le8\cdot3^D<3^{D+2}$. Spolu s
$3^{3(\mathrm{len}_3x-1)}\le x^3$ to dává tvrzení. Používá jen `cube` (Selfridge), `len3_lower`, `pp` a aritmetiku `Nat`.
Ověřeno čtením a uzávěrem. Z `Bridge.lean` jde do uzávěru jen `sum_bridge` a `tight_sum_small`. Docstring modulu sice
mluví o Větě W a T0041 Důsledku 5, ale tato dvě lemmata jsou elementární.

### 4.4 Úroveň modulů
Importní uzávěr `Exponential.Packing` má 26 modulů projektu, mimo jiné `MuBound`, `Runs`, `Count`, `Family` a
`Primes`, ač konstanty jsou jen z 11. `AtlasReal` importuje `AtlasReal.Lower`, a tím celou dolní mez. Sestavení
horní meze tedy vyžaduje překlad nepoužitých modulů. Logická nezávislost platí na úrovni jádra, ne na úrovni souborů.
Doporučuji přesunout `sum_bridge` a `tight_sum_small` do malého modulu a definice `stableDefect/indices/Kmax/defect_iff`
oddělit od dolní meze. Jde o kosmetiku.

### 4.5 Kompatibilita s opravami PR #32
Všech devět starších souborů uzávěru jsem porovnal příkazem `git diff`. Basic, Selfridge, Spec, Stable, Digits,
Defect, Width, Onset a Bridge jsou v `55a6586` (PR #32) a `afaa260` (PR #34) shodné. Jedinou výjimkou je řádek 263
v Bridge.lean (`simp [len3] at hk` → `simp at hk` v `len3_le_of_lt`), a to lemma v uzávěru není. Změny PR #32 proti
`ec0eee3` se týkají souborů Cubic, Dichotomy, Reduction, SubCount, `lean/README.md` a `scripts/CheckAxioms.lean`. Do
uzávěru horní meze nepatří žádný z nich. Opravy PR #32 a PR #33 (CORRECTIONS.md) se horní meze netýkají, s jednou
výjimkou: doporučení PR #33 neoznačovat stejnou zkratkou $K_{\max}$ maximum podle velikosti vstupu a podle defektu.
Sloučený strom PR #32 + PR #34 jsem **nesestavoval**.

## 5. Původnost přístupu

- **Co bylo v projektu před PR #34.** `Atlas/Defect.lean` (F3, PR #29, viz T0010 PLAN.md) obsahuje `defect` a
  `uniform`, tedy $K\le3^{13D}$. Je tam stejná kostra: indukce přes `root`, u součtů `gains` a `borrow`, u součinů
  `distribute` a `reduced_factor`, výjimka $n=3$ a redukovanost $3^Km$. I stará hrubá mez je bez klasifikací. Novost
  PR #34 tedy není v tom, že se obejde bez klasifikace. Je v **bázi 2**: nahrazuje $3^{13D}\approx2^{20{,}6D}$ mezí
  $2^{D+O(\log D)}$ bez Altmanova pokrytí.
- **Co je nové.** Jediný multiplikativní rozpočet nahrazují dvě oddělené ceny. Hloubková cena s exponentem $d=D+2$
  účtuje každý velký součet faktorem $3^{(D+1)/(D+2)}$, tedy defektem $1-\frac1{D+2}$. Šířková cena s exponentem 6
  účtuje každý součet faktorem $2^{1/6}$ díky ostrému $9/8$. Strom `Pack` převádí hloubku na počet monomů $2^j$.
  Parametr $1-1/(D+2)$ je přesně $\alpha=1-1/(\delta+2)$ z důkazu Věty W v T0031 (R-0356) přes Altmanovo pokrytí.
  Kombinatorický krok „$s\le\#$monomů$\cdot2B$“ je formalizován už v `Atlas2/Weight.lean` (`s_terms_bound`). Nový
  důkaz je tedy bodová, induktivní a na katalogu nezávislá varianta Altmanovy metody nízkodefektních polynomů pro
  pevné $n$. Malé součty ($y<12(D+2)$) pohlcuje jako konstanty místo použití klasifikace AZ Thm 1.6.
- **Vedlejší výsledek.** `weight_and_valuation` dává formálně také $s(n)\le\mathrm{envelope}(\lceil\delta(n)\rceil)
  \le4096(\delta+2)^22^{\delta}$. Je to varianta Věty W (R-0356, `PROVEN` vůči `LITERATURE`) s horší konstantou, bez
  logaritmického činitele a bez literatury. PR #34 ji v reálném tvaru nevyslovuje.
- **Literatura.** Moje rychlé hledání (arXiv API, abstrakty šesti prací Altmana a spol., výstup není v repozitáři)
  a záznam `Altman2018` v BIBLIOGRAPHY.md ukazují totéž. Altman 2018 (arXiv:1606.03635) uvádí $K(n)$ jako
  vyčíslitelné a explicitní horní mez jako otevřenou otázku. Podrobnou kontrolu literatury má
  [`puvodnost.md`](puvodnost.md), jeho závěry jsem neověřoval. `UPPER.md` o prioritě nic netvrdí, což je správné.

## 6. Doporučení

Pro PR #34, bez zásahu do původního výzkumu, jen jako návrh autorům:
1. V `UPPER.md` doplnit, že `upper_pointwise` používá `indices_bounded`/`uniform_star`. Lepší je převzít důkaz z
   `UpperPointwiseDirect.lean` a podobně upravit `attained_max` pro všechna $D\ge0$.
2. Uvést konkrétní srovnání s T0048 Věta 1 a T0031 Důsledek 3 (2.11, bod 3) místo „může být větší“.
3. Výslovně uvést předpoklady `gains`, `large_addition` a `tight_sum_small` a to, že nepotřebují optimalitu (2.2, 2.4).

Pro odborný článek:
1. Hlavní větu formulovat bodově: $K(m)\le C_0(\delta_{\rm st}(m)+2)^22^{\delta_{\rm st}(m)}$ pro všechna $m\ge1$.
   Supremum $K^{\rm st}_{\max}(D)$ pojmenovat odlišně od maxima podle velikosti vstupu, jak radí PR #33.
2. Konstantu buď uvést jako $4096$ s odkazem na formální důkaz, nebo ji zlepšit. Uvnitř téže metody to jde bez nových
   myšlenek. Vychází mi to z ručního rozboru, **neformalizováno a nekontrolováno recenzentem**: (a) $j\le D$ dává
   činitel 2; (b) $t\le\lfloor6D\log_23\rfloor$ dává činitel 1,26; (c) šířka listu $w'=\max(\lceil(D+4)/3\rceil,
   \lceil\log_3(24(D+2))\rceil+1)$ místo $24(D+2)$ stačí pro malé součty, `tight_sum_small` i odhad dělitelnosti a dává
   asymptoticky činitel asi 72. Případně zmenšit práh $12d$ (2.4). Polynomiální řád $(D+2)^2$ se tím nemění.
3. Do článku dát úplný důkaz `Estimate`, tedy 3–4 strany podle oddílu 2.12. Vedlejší odhad ciferného součtu uvést jako
   samostatný důsledek.
4. Postavení výsledku popsat přesně: explicitní a formálně ověřená mez tvaru $2^{D+2\log_2(D+2)+12}$. Ta je numericky
   slabší než mez T0048 opřená o literaturu, asymptoticky o $\log D$ silnější. Mezera k dolní mezi
   $3^{\lfloor D/3\rfloor-1}$ zůstává v bázi $2$ proti $3^{1/3}$.
5. Status: `upper_integer`, `upper_real`, `upper_pointwise` mohou nést `FORMALLY VERIFIED`. Text `UPPER.md` po doplnění
   podle 2.11/2.12 může nést `PROVEN`. Tvrzení o původnosti zůstává `UNVERIFIED`, dokud se neuzavře rešerše
   v `puvodnost.md`.

## 7. Co jsem nekontroloval

- Čisté sestavení `lean` a `lean-real`, `leanchecker` a přehrání v prázdném jádru jsem sám **nespouštěl**. Opírám se
  o běh `check.sh` v nedotčené kopii, který podle zadání týmu prošel (63 + 2115 úloh, 20/20 kontrol axiomů, 18 233
  deklarací). Moje skripty jen načítají hotové `.olean` s `trustLevel := 0` a procházejí uzávěr.
- Shodu definic $C$, $L$, $C_*$, $K$, $\delta_{\rm st}$, $K_{\max}$ se zadáním jsem prošel jen čtením (Spec.lean,
  Stable.lean, Lower.lean:7–13). Formální důkaz shody (`lean-audit`, `Pinned.lean`) dělají jiní členové týmu.
- Skutečné $K(m)$ jsem numericky neurčoval. Altmanův algoritmus (T0018/T0020) jsem nepoužil.
- Sloučení PR #32 a PR #34 jsem nesestavoval (4.5).
- Literaturu jsem prošel jen na úrovni abstraktů a záznamů v BIBLIOGRAPHY.md (oddíl 5).
