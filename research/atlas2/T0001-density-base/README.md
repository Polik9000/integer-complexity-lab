# T0001 · Hustota nestabilních čísel: přesná otázka, literatura a poctivá data

Atlas II, stopa A. Úkol `master-coordinator/projects/integer-complexity-lab/loop/tasks/T0001.md`,
výsledek `…/loop/results/T0001.md`. Experiment [EXP-0011](../../../experiments/EXP-0011-unstable-density-4e9/README.md),
hypotéza [H-0005](../../../hypotheses/H-0005-unstable-fraction-grows.md).

## Značení

$C(n)$ celočíselná složitost, $L_j(n)=C(3^jn)-3j$, $d_j=L_{j-1}-L_j\ge0$, $K(n)$ první index minima,
$\Delta(n)=C(n)-C_*(n)$, $\delta(n)=C(n)-3\log_3n$. $U=\{n\ge1: K(n)>0\}$ jsou nestabilní čísla
(včetně $n=1$, protože $C(3)=3<C(1)+3$). Blok $b$ je $[2^b,2^{b+1})$.

## 1. Přesná otázka

Altman, *Integers* 18 (2018) A45, §2.4, Question 2 (s. 10): „What is the natural density of the set of unstable
numbers?“ Disertace (2014): Question 5.1.11 (s. 121) totéž, Question 6.5.1 (s. 183) „Is there a natural density …?“.
Hledá se $\lim_{X\to\infty}\#(U\cap[1,X])/X$; slabší cíle jsou dolní a horní hustota a logaritmická hustota.

**Tvrzení 1 (redukce na čísla nesoudělná se 3; PROVEN, elementární).** Pro $3\nmid m$ a $i\ge0$ je
$K(3^im)=\max(K(m)-i,0)$, protože $L_j(3^im)=L_{i+j}(m)+3i$. Proto
$$U=\bigsqcup_{i\ge0}3^i V_i,\qquad V_i=\{m: 3\nmid m,\ K(m)>i\},\qquad \#U(X)=\sum_{i\ge0}\#V_i(X/3^i).$$
(a) Mají-li všechny $V_i$ přirozenou hustotu $v_i$, má ji i $U$ a $d(U)=\sum_i 3^{-i}v_i$ (ocas řady je nejvýš
$\sum_{i>I}3^{-i}$). (b) **$d(U)=1$ právě tehdy, když pro každé $i$ má množina $\{m:3\nmid m,\ K(m)\le i\}$ hustotu 0**,
tj. když $K\to\infty$ ve smyslu hustoty na číslech nesoudělných se 3. Důkaz: doplněk $U$ je
$\bigsqcup_i 3^iS_i$ s $S_i=\{m:3\nmid m,K(m)\le i\}$; nulová hustota doplňku dává nulovou hustotu každé $3^iS_i$,
a obráceně $\#(\text{doplněk})(X)\le\sum_{i\le I}\#S_i(X/3^i)+X3^{-I}/2$. (c) Triviálně
$\underline d(U)\ge\underline d(V_0)$ a $\overline d(U)\le\tfrac32\overline d(V_0)\le1$.

„Skoro všechna čísla jsou nestabilní“ je tedy mnohem silnější než „kladná hustota“: vyžaduje, aby i násobky
libovolně vysoké mocniny 3 byly skoro všechny nestabilní.

**Tvrzení 2 (dědičnost přes těsný součin; PROVEN).** Je-li $C(xy)=C(x)+C(y)$, pak
$L_j(xy)\le L_j(x)+C(y)$ pro všechna $j$, tedy $\Delta(xy)\ge\Delta(x)$ a $x\in U\Rightarrow xy\in U$.
(Z $C(3^jxy)\le C(3^jx)+C(y)$ a $C_*(xy)\le C_*(x)+C(y)$.)

**Tvrzení 3 (U není uzavřená na násobky; COMPUTATIONALLY VERIFIED + LITERATURE).** $299=13\cdot23\in U$:
$C(299)=19$, $C(897)=21<22$. Ale $598=2\cdot299\notin U$: $C(598)=20$ a $\delta(598)\approx2{,}55<\delta(107)\approx3{,}2398$,
takže 598 je stabilní podle Altman A45, Thm 9(2) („kromě 1 je 107 nestabilní číslo s nejmenším defektem“).
Dále $107\in U$, $856=8\cdot107\notin U$ ($C(856)=21$); triviálně $1\in U$, $2\notin U$ a $321=3\cdot107\notin U$.
Ve všech nalezených případech součin není těsný, jak musí být podle Tvrzení 2. Hodnoty dává úplná tabulka
(C a čistý Python `algorithms/exact_table.py` se shodují), výrazy prošly striktním parserem
(`algorithms/expression.py`). Program: `closure.py`.

## 2. Literatura (co jsme opravdu četli; podrobnosti v BIBLIOGRAPHY.md)

| Zdroj | Co obsahuje k hustotě |
|---|---|
| Altman, disertace 2014, Q 5.1.11 (s. 121), Q 6.5.1 (s. 183), Tab. 6.1 | otázka; „around 3 %“ z výpočtu do $3^{15}$, výslovně jen dolní meze |
| Altman, Integers 18 (2018) A45, §2.4 s. 9–11, Thm 9 s. 37–38 | Question 2; tentýž empirický údaj; Thm 9: 107 nejmenší nestabilní ≠ 1, nejmenší defekt nestabilního ≠ 1 je $\delta(107)$, nejmenší nenulový $\delta_{st}$ nestabilního je $\delta(2049)$ |
| Shriver, arXiv:1511.07842v2, Thm 2.1 | horní mez $f(n)<3{,}52\log_3n$ na množině logaritmické hustoty 1; o stabilitě nic |
| Altman–Arias de Reyna, arXiv:2111.00671v6 | definice $\Delta$, $K$ (Def. 2.9–2.10); textové hledání „densit“, „unstable“ nic o hustotě nenašlo |
| Arias de Reyna–van de Lune, arXiv:1404.1850v1, Q6 | „perhaps a set of positive density“ čísel s $C(n)\ge(3+c)\log_3n$ — o velikosti $C$, ne o stabilitě |

Hranice hledání: uvedené texty a dvě webová hledání 23. 12. 2026 („integer complexity“ + „unstable numbers“ + density;
Altman stability „natural density“). Žádný výsledek o hustotě nestabilních čísel jsme nenašli. To neznamená, že žádný není.

## 3. Data s ošetřením cenzury (EXP-0011)

Tabulka $C(1..4\cdot10^8)$ (SHA-256 `939a78d3…bc6f` = Atlas A a EXP-0001) a $C(1..4\cdot10^9)$ (SHA-256 `3e0f0db5…7284`);
obě prošly úplnou kontrolou rekurence `verify_table.c`. Pro horizont $H$ bereme jen $n\le N/3^H$ a jen kroky $j\le H$, takže všechny bloky mají stejný horizont.

Kategorie pro dané $H$: **certifikovaně nestabilní** (pokles v kroku $\le H$); **certifikovaně stabilní** (žádný pokles
do $j$ a $\delta(3^jn)<\delta(107)$ pro nějaké $j\le H$; Thm 9(2), porovnání přesně v celých číslech);
**nerozhodnuté** (ostatní). „Bez poklesu v horizontu $H$“ = stabilní + nerozhodnuté.

Podíl certifikovaně nestabilních (3 ∤ n), v %; do $b=25$ z tabulky $4\cdot10^8$, dál z $4\cdot10^9$
(v překryvu shodné):

| H \ b | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 25 | 26 | 27 | 28 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3,15 | 3,81 | 4,07 | 4,51 | 4,93 | 5,27 | 5,57 | 5,71 | 5,84 | 5,97 | 6,09 | 6,20 |
| 2 | 3,55 | 4,31 | 4,64 | 5,28 | 5,89 | 6,40 | 6,85 | 7,06 | 7,26 | 7,45 | – | – |
| 3 | 3,77 | 4,54 | 4,91 | 5,63 | 6,31 | 6,88 | 7,39 | 7,63 | 7,87 | – | – | – |
| 5 | 3,84 | 4,57 | 4,96 | 5,71 | 6,43 | 7,04 | – | – | – | – | – | – |

Řádek H = 1 roste ostře pro $12\le b\le29$, řádek H = 2 pro $12\le b\le27$. Přírůstky řádku H = 1 jsou do $b=18$
nepravidelné (0,03 až 0,40), od $b=19$ nerostou (0,177; 0,173; 0,172; 0,154; 0,140; 0,140; 0,132; 0,129; 0,121; 0,115 p. b.
pro $b=19\to20$ až $28\to29$) a od $b=24$ ostře klesají. Předpovědi P1–P6 pro bloky 26–29, zapsané před během (EXP-0011, commit 54457d8),
**všechny prošly**.

Podíl certifikovaně stabilních (3 ∤ n, H = 1): 42,8 % (b = 12), 20,8 % (14), 8,0 % (16), 2,6 % (18), 0,8 % (20),
0,27 % (22), 0,07 % (24), 0,003 % (29). Nerozhodnutých je nad $b=20$ přes 93 %. **Horní odhad podílu nestabilních je
proto pro velká $n$ prakticky triviální; data dávají jen dolní meze.**

Hazard prvního poklesu v kroku $j$ (podíl s prvním poklesem právě v $j$ mezi čísly bez poklesu před $j$, 3 ∤ n), v %:

| j \ b | 12 | 16 | 20 | 22 | 24 | 26 | 27 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3,15 | 4,07 | 4,93 | 5,27 | 5,57 | 5,84 | 5,97 | 6,20 |
| 2 | 0,42 | 0,59 | 1,02 | 1,19 | 1,36 | 1,51 | 1,58 | – |
| 3 | 0,23 | 0,28 | 0,45 | 0,51 | 0,59 | 0,66 | – | – |
| 4 | 0,00 | 0,02 | 0,08 | 0,10 | 0,13 | – | – | – |
| 5 | 0,08 | 0,03 | 0,05 | 0,07 | – | – | – | – |

Hazard roste s velikostí čísla ostře v těchto rozsazích (opraveno po recenzi T0001): $j=1$ pro $12\le b\le29$,
$j=2$ pro $16\le b\le27$, $j=3$ pro $16\le b\le26$, $j=4$ pro $14\le b\le24$ (0 až 13 660 prvních poklesů v bloku),
$j=5$ jen pro $18\le b\le22$ (63 až 1 796), $j=6$ pro $16\le b\le21$ (1 až 161 případů, tedy šum). Pozdější poklesy
získávají relativně (h₂/h₁ z 0,13 při $b=12$ na 0,26 při $b=27$). Mezi násobky 3 je pozorovaně nestabilních mnohem méně (např. H = 2, b = 24: asi 1,2 % proti 6,9 %),
v souladu s Tvrzením 1.

**Pozdní poklesy (vedlejší nález).** Nejmenší $n$ s prvním pozorovaným poklesem v kroku 6, 7, 8 jsou 38 249, 249 779
a 217 697. Pro 217 697: $C(n)=40$, $C(3^7n)=61$ (žádný pokles do kroku 7) a $3^8n$ má výraz s 63 jedničkami
(`certificates/atlas2/ATLAS2-T0001-3P8x217697.json`), takže **$K(217\,697)\ge8$**. Altman (A45 s. 10) z dat do $3^{15}$
uvádí nejvýš $K\ge5$ (od 3643), Atlas C nejvýš první pokles v kroku 6.

Rozdělení pozorovaných $K_H$ a $\Delta_H$ (dolní meze; H = 4, 3 ∤ n, b = 24): $K_H=1,2,3,4$: 5,52 / 1,30 / 0,57 / 0,13 %;
$\Delta_H=1,2,3,\ge4$: 7,09 / 0,41 / 0,010 / 0,00005 %; v blocích 22–24 už $\Delta_H=4$.

**Konzistence s Thm 9 (COMPUTATIONALLY VERIFIED):** v tabulce do $4\cdot10^9$ nemá pozorovaný pokles žádné $n\in[2,106]$,
žádné $n\le N/3$, $n\ne1$, s $\delta(n)<\delta(107)$ (takových $n$ je 556 413) a žádné pozorovaně nestabilní $n\ne1$ s
$L_J(n)-3\log_3n<\delta(2049)$. To větu neověřuje (data jsou cenzurovaná), jen jí neodporuje.

## 4. Zděděná a vlastní nestabilita

První pokles $n$ (3 ∤ n) v kroku $f$ je **zděděný**, když existuje těsný součin $n=xy$, $1<x\le y$, jehož některý činitel
má pokles nejpozději v kroku $f$ (pak je pokles $n$ vynucen Tvrzením 2). Jinak je **vlastní**. Podíl zděděných mezi
prvními poklesy v kroku 1: 40,7 % (b = 12), 45,8 % (16), 48,8 % (20), 50,8 % (24), 51,6 % (26), 52,6 % (29); v kroku 2: 27 % (b = 12) → 44,9 % (b = 27).
Nejmenší vlastní / zděděný první pokles v kroku $f$: $f=1$: 107 / 214; $f=2$: 3019 / 6038; $f=3$: 1787 / 8230;
$f=4$: 14513 / 87394; $f=5$: 3643 / 7286; $f=6$: 38249 / 76498; $f=7$: 249779 / 499558; $f=8$: 217697 / 435394.

## 5. Altmanova „asi 3 %“

Postupem z A45 s. 10 (tabulka do $3^{15}=14\,348\,907$, kontrola $C(3^kn)$, dokud stačí data) má pozorovaný pokles
179 187 čísel: **3,75 %** čísel $n\le3^{14}$ (tj. těch, která mají aspoň jednu kontrolu), 1,25 % všech $n\le3^{15}$;
mezi 3 ∤ n 5,26 % resp. 1,75 %. Zdroj jmenovatel neurčuje. Údaj míchá různé horizonty a je to dolní mez; s pevným
horizontem podíl s velikostí roste (oddíl 3).

## Reprodukce

```bash
gcc -O3 -o ctab algorithms/c/complexity_table.c && ./ctab 400000000 c400m.bin       # 37 s
gcc -O3 -o density research/atlas2/T0001-density-base/density.c && ./density c400m.bin > d400m.jsonl
gcc -O3 -o inherit research/atlas2/T0001-density-base/inherit.c && ./inherit c400m.bin > inh400m.jsonl
gcc -O3 -o kdelta  research/atlas2/T0001-density-base/kdelta.c  && ./kdelta  c400m.bin 4 > kd4.jsonl
gcc -O3 -o thm9    research/atlas2/T0001-density-base/thm9check.c && ./thm9 c400m.bin
python3 research/atlas2/T0001-density-base/altman3.py c400m.bin
python3 research/atlas2/T0001-density-base/closure.py c400m.bin
```
Rozšíření na $4\cdot10^9$: `experiments/EXP-0011-unstable-density-4e9/run.sh WORKDIR`.

## Co není ukázáno

Žádná hustota (přirozená, dolní, horní ani logaritmická); konečný podíl do $X$ není hustota. Pozorované podíly jsou
dolní meze kvůli cenzuře. Tvrzení 1–2 jsou elementární a nepotřebují data.
