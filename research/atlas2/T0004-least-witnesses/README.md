# T0004 · Nejmenší svědci malých vzorů: oboustranné meze s certifikáty

Atlas II, stopa B. Úkol `…/loop/tasks/T0004.md`, výsledek `…/loop/results/T0004.md`. Data: přesná tabulka
$C(1..4\cdot10^9)$ z [EXP-0011](../../../experiments/EXP-0011-unstable-density-4e9/README.md) (R-0303); program
`witnesses.c`, výstup `bounds-4e9.jsonl` (259 řádků, 80 CPU s).

## Tři druhy minima (metodika z předání Astry)

Pro vzor $d$ (konečný nosič, poslední kladný pokles v kroku $K$) je $w(d)$ nejmenší $n$ s $(d_j(n))_j=d$.

* **Pozorovaná realizace:** nejmenší $n$, jehož pozorované poklesy (do vlastního horizontu $J(n)=\max\{j:3^jn\le N\}$)
  jsou $d$ a pak nuly. Není to ani dolní, ani horní mez skutečného $w(d)$.
* **Minimum prefixu (dolní mez, bez cenzury):** každý svědek má prefix $(d_1,\dots,d_K,0^m)$ pro všechna $m$. Pro
  $n\le N/3^{K+m}$ je tento prefix vidět u **všech** menších čísel, takže nejmenší $n$ s tímto prefixem (nebo
  $\lfloor N/3^{K+m}\rfloor+1$, když žádné není) je dolní mez $w(d)$. Bereme maximum přes $m\le6-K$.
* **Certifikované (horní mez):** nejmenší $n$, jehož celý vzor je rozhodnutý: pro nějaké pozorované $r$ je
  $\delta(3^rn)<\delta(107)$, takže $3^rn$ je stabilní (Altman, Integers 18 (2018) A45, Thm 9(2), `LITERATURE`) a vzor
  je $d_1,\dots,d_r,0,0,\dots$ Porovnání $\delta(m)<\delta(107)$ je přesné v celých číslech.

Shodují-li se dolní a horní mez, je $w(d)$ **dokázané minimum celé trajektorie** (`COMPUTATIONALLY VERIFIED` z úplné
tabulky + `LITERATURE` Thm 9(2)).

Pro $K(n)=k$ a $\Delta(n)=d$ je dolní mez nejmenší $n$, které tuto hodnotu **může** mít: rozhodnuté $n$ s ní, nebo
nerozhodnuté $n$ s $K(n)\in\{K_{obs}\}\cup(J(n),\infty)$ a $\Delta(n)\in[\Delta_{obs},\lfloor\delta(n)-\delta(2049)\rfloor]$.
Horní mez $\Delta$ plyne z Altman Thm 9(3): nestabilní $n\ne1$ má $\delta_{st}(n)\ge\delta(2049)=2{,}17798\ldots$, tedy
$\Delta(n)=\delta(n)-\delta_{st}(n)\le\delta(n)-\delta(2049)$.

## Výsledky (všechna $n$; pro 3 ∤ n stejné až na $K=4$ a vzor $0001$: dolní mez 14 513, a vzor $0003$: dolní mez $>4\cdot10^9/81$, protože 44 812 401 je dělitelné 3)

**Přesně určené** (`COMPUTATIONALLY VERIFIED` + `LITERATURE`):

| cíl | $w$ | doklad |
|---|---:|---|
| vzor $(1)$, tj. $K=1,\Delta=1$ | 1; pro $n\ge2$: 107 | $C(3)=3$; 107 je nejmenší nestabilní $\ne1$ (Thm 9(1)), $\delta(321)<\delta(107)$ |
| vzor $(2)$; $\Delta(n)=2$ | **683** | $C(683)=22$, $C(2049)=23$; žádné $n<683$ nemá $d_1\ge2$ ani nemůže mít $\Delta=2$ (jediný menší kandidát podle meze $\delta(n)-\delta(2049)$ je 467 s $\delta\approx4{,}216$; po jednom poklesu má $\delta(3\cdot467)\approx3{,}216<\delta(107)$, takže je rozhodnutý s $\Delta(467)=1$ — jediné místo, kde mez $\delta(n)-\delta(2049)$ sama nestačí; doplněno po recenzi T0004); $\delta(2049)<\delta(107)$ |
| vzor $(3)$ | **166 571** | $C(166571)=39$, $C(499713)=39$; žádné menší $n$ nemá $d_1\ge3$; $\delta(499713)\approx3{,}16<\delta(107)$ |

Certifikáty horních mezí: `certificates/atlas2/ATLAS2-T0004-3P1x683.json`, `…-3P1x166571.json`, `…-3P2x3641.json`
(`certificates/verify.py` OK); dolní meze dává úplná tabulka.

**Oboustranné meze:**

| cíl | dolní mez | horní mez (certifikovaná) |
|---|---:|---:|
| vzor $(0,1)$; $K(n)=2$ | 3 019 | 3 641 |
| $\Delta(n)=3$ | 1 439 | 166 571 |
| $K(n)\ge3$, $\Delta(n)\ge4$, všechny další vzory | viz tabulka níže | žádný certifikovaný svědek do $4\cdot10^9/3$ |

3 019 má první pokles v kroku 2 a pak nuly do kroku 7, ale $\delta(3^j\cdot3019)>\delta(107)$ pro všechna pozorovaná
$j$; kdyby bylo $K(3019)=2$, bylo by $w((0,1))=3019$. Dolní mez 1 439 u $\Delta=3$ je číslo s velkým defektem, které
nejde vyloučit, ne pozorovaný svědek.

<a id="coverage"></a>

**Nalezená minima prefixů pro $1\le K,\Delta\le4$.** Pro délku $k$ a kladný poslední pokles je po odečtení jedničky
od poslední položky a přidání rezervy do součtu 3 celkem $\binom{k+3}{3}$ možností. Tabulka končí na $4\cdot10^9$.
Při délce $k$ tedy prohledáváme jen $n\le\lfloor4\cdot10^9/3^k\rfloor$.

| Délka | Možností | Nalezená minima prefixů | Bez prefixu v tabulce |
|---|---:|---:|---:|
| 1 | 4 | 4 | 0 |
| 2 | 10 | 10 | 0 |
| 3 | 20 | 11 | 9 |
| 4 | 35 | 9 | 26 |
| Celkem | 69 | 34 | 35 |

Následuje původních 31 nálezů vedle jednoprvkových 1, 2, 3 s minimy 1, 683, 166 571.
Shoda s pozorovaným koncem nedokazuje stabilní konec. Po T0018 zůstávají z těchto 34 jen prefixy 12, 22, 31 a 111 bez uzavřeného konce.

**H-0006, konečná část `REFUTED`.** Pro 004 je třeba prohlédnout i posledních 50 milionů cen do $27\cdot150\,000\,000$.
[Program extend.cpp](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/extend.cpp)
doplňuje tuto část a u všech $n\le150\,000\,000$ kontroluje rozdíly ze čtyř cen $C(n),C(3n),C(9n),C(27n)$.
[Výstup 004 0](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/extend.txt#L4)
znamená absenci prefixu v tomto rozsahu. Při opakování v PR #32 shodný výstup. Z toho plyne $w((0,0,4))>150\,000\,000$.

**Původní tabulka nalezených prefixů**

| vzor | dolní mez | vzor | dolní mez | vzor | dolní mez |
|---|---:|---|---:|---|---:|
| 4 | 4 721 323 | 001 | 1 787 | 0001 | 10 929 |
| 01 | 3 019 | 002 | 85 523 | 0002 | 229 553 |
| 02 | 55 997 | 003 | 6 586 523 | 0003 | 44 812 401 |
| 03 | 2 657 849 | 011 | 670 739 | 0011 | 2 671 367 |
| 04 | 40 324 589 | 012 | 11 553 779 | 0012 | 36 727 331 |
| 11 | 22 643 | 021 | 30 450 419 | 0101 | 1 902 899 |
| 12 | 1 081 079 | 101 | 127 507 | 1001 | 153 071 |
| 13 | 93 019 847 | 102 | 2 272 463 | 1002 | 9 224 819 |
| 21 | 203 999 | 111 | 21 336 179 | 2001 | 1 377 359 |
| 22 | 95 661 719 | 201 | 1 150 763 | | |
| 31 | 142 990 559 | 202 | 54 208 439 | | |

$K(n)=k$: dolní meze 1 787, 10 929, 3 643, 38 249, 249 779, 217 697 pro $k=3..8$; $\Delta(n)=d$: 11 807, 98 999,
590 399 pro $d=4,5,6$ (kandidáti s velkým defektem). Shoda s literaturou: Altman A45, Tab. 1 (s. 11) uvádí
4721323 (vzor 4), 1081079 (1,2), 203999 a 1328219 (2,1), 153071 a 169199 (1,0,0,1); naše minima prefixu jsou právě
nejmenší z nich, a dokazují, že menší čísla tyto prefixy nemají. Atlas C (prefix 04 jen u 40 324 589) souhlasí.

**Horní meze z teorie:** pro jediný pokles dává Věta D z T0003 explicitní (dvojitě exponenciální) horní mez, pro obecný
vzor Věta E′; jsou nepoužitelně velké, ale dokázané.

## Proč víc nejde a co by pomohlo

Certifikát stability (Thm 9(2)) potřebuje $\delta(3^rn)<3{,}24$; do $4\cdot10^9/3$ je takových rozhodnutých čísel jen
557 107 z 1 333 333 333. Svědci vzorů s $K\ge2$ nebo $\Delta\ge4$ mají defekt větší. Lepší by bylo spustit Altmanův
Algoritmus 8 (výpočet $K(n)$) pro jednotlivé kandidáty; jeho cena roste s defektem a pro $\delta\approx4$–6 ji neumíme
odhadnout bez pilotu (kód `hjaltman/lowdefect`, nečteno). Návrh na samostatný úkol.

## Otevřená asymptotika H-0006 (OBSERVATION)

[`hypotheses/H-0006-least-witnesses-single-exponential.md`](../../../hypotheses/H-0006-least-witnesses-single-exponential.md):
pracovní odhad je jednoexponenciální růst. V datech $\log_3(\text{nejmenší }n\text{ s }d_1\ge G)\approx4{,}1G-2$ ($G\le5$) a
$\log_3(\text{nejmenší }n\text{ s prvním poklesem v }h)\le h+5{,}3$ ($h\le8$), zatímco dokázané horní meze (T0003) jsou
dvojitě a trojitě exponenciální.

## Reprodukce

```bash
gcc -O3 -o witnesses research/atlas2/T0004-least-witnesses/witnesses.c
./witnesses cost.bin > bounds.jsonl        # cost.bin z EXP-0011 run.sh; 80 CPU s, 4 GB RAM
```

## Doplněk z T0009 (2026-12-23)

Altmanův Algoritmus 8 (program `stabinfo` z `lowdefect`, jeden běh, viz `research/atlas2/T0009-altman-alg8/`) rozhodl
1 787, 3 643 a 10 929: všechny poklesy jsou $(3,1)$, $(5,1)$ a $(4,1)$. Spolu s dolními mezemi z tabulky tedy
$w((0,0,1))=1787$, $w((0,0,0,1))=10929$ a $w((0,0,0,0,1))=3643$, a to jsou zároveň nejmenší $n$ s $K(n)=3,4,5$.
Štítek: `CONJECTURE` podle B-6 (jeden program třetí strany), dolní meze `COMPUTATIONALLY VERIFIED`. Čísla 3 019,
14 513 a 38 249 za 15 minut nedoběhla.

## Doplněk z T0015 (2026-12-24)

Vlastní certifikáty stabilní složitosti (`research/atlas2/T0015-alg8-certificate/`) uzavírají interval pro vzor $(0,1)$:
$C_*(3019)=26$, $K(3019)=2$, tedy **$w((0,1))=3019$** a nejmenší $n$ s $K=2$ je 3 019. Dále $w((0,0,0,0,0,1))=38249$ a
$w((0,0,0,0,0,0,1))=249779$, což jsou zároveň nejmenší $n$ s $K=6$ a $K=7$. Štítek `COMPUTATIONALLY VERIFIED` podle B-6
je podmíněný literaturou a pravidly prořezávání (R-0332).

## Doplněk z T0018 (2026-12-24)

Certifikáty z T0015 v hromadném režimu udělaly z 23 dolních mezí v tabulce výše přesné hodnoty $w(d)$ (vzory 01, 02, 03, 04,
11, 13, 21, 001, 002, 003, 011, 012, 021, 101, 102, 201, 0001, 0002, 0003, 1001, 1002, 2001, 4). Mimo dosah $S_{40}$ zůstávají
12, 22, 31, 111, 202, 0011, 0012, 0101. Nejmenší $n$ s $\Delta=3$ je v {98 999, 103 319, 166 571} a s $\Delta=4$
v $[590\,399,\ 4\,721\,323]$. Viz `research/atlas2/T0018-certified-minima/` (R-0335).
EXP-0013 doplnil vzory 202, 0012, 0011, 0101 (celkem 27 z 31) a ukázal, že **nejmenší $n$ s $\Delta(n)=3$ je 166 571** (R-0336).

