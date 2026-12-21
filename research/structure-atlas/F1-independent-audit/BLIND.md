# F1 — slepý nezávislý posudek důkazu věty E (fáze 1)

**Posuzovaný text:** `research/structure-atlas/E-synthesis/PROOF.md`, PR #27, větev
`research/structure-atlas-e-synthesis`, SHA `6dfb0af8a752e8113a3c94cca9c653ac443e9076`
(335 řádků).
**Datum:** 2026-12-21.
**Posuzovatel:** Claude Code (Anthropic) — jiná rodina modelů a jiná konverzace než ChatGPT
použitý v Atlasu A–E.
**Stav tohoto souboru:** napsán a commitnut **před** fází 2. Po fázi 2 se nemění; pozdější
poznatky jsou jen v `REPORT.md`, `PROOF-CHECK.md`, `ISSUES.md`, `DEPENDENCIES.md`,
`RECOMMENDATIONS.md`.

## 0. Co jsem četl a co ne

| Zdroj | Stav |
|---|---|
| `E-synthesis/PROOF.md` @ 6dfb0af | přečten celý, opakovaně |
| Seznam názvů souborů v `E-synthesis/` (`git ls-tree`) | viděl jsem jen názvy |
| `E-synthesis/REPORT.md`, ostatní soubory E, kontroly E (`checks/`, `evidence/`) | **nečteno** |
| PR #23 (C), #24 (D2), #25 (D1), #26 (D3) | **nečteno** (jen jejich názvy a SHA z API) |
| práce F2 | nečteno |
| Altman a další literatura | v této fázi nebylo potřeba; PROOF.md je samonosný |
| `algorithms/c/complexity_table.c` z `main` | použit jen jako černá skříňka pro křížovou kontrolu mé tabulky |

Důkaz jsem rekonstruoval sám, krok za krokem, vlastními odvozeními (zde zapsanými), a
nezávisle jsem napsal numerické kontroly (`checks/ctable.c`, `checks/f1_checks.py`).
Numerika nic nedokazuje; slouží jen k hledání protipříkladů ke konečným důsledkům.

## 1. Shrnutí fáze 1

* **Hlavní věta E je podle mé rekonstrukce pravdivá a důkaz v PROOF.md je ve všech
  podstatných krocích matematicky správný.** Nenašel jsem protipříklad, kruhový argument
  ani chybějící případ, který by větu E ohrožoval.
* Kritické oddíly 3, 6 a 8 jsem zrekonstruoval podrobně (níže, §3, §6, §8 tohoto
  posudku). Ve všech třech je argument úplný, ale **velmi zhuštěný**; na několika
  místech jsou klíčové mezikroky ponechány čtenáři (sledování přenosů v §3, formalizace
  „cesty“ v rekurenci v §4/§6, poziční invarianty číslic v §8.2).
* Nalezené problémy jsou typu *drobná oprava / doplnění*, žádný není matematickou
  chybou ve větě E. Nejvážnější jsou: (i) neformální pojem cesty v rekurenci, na němž
  stojí §4–§6; (ii) zhuštěný argument „sledování jednotek přes přenosy“ v separačním
  lemmatu; (iii) silné přetěžování symbolů; (iv) evidenční status „PROVEN“ dosud
  podložený jen kontrolami AI.
* **Důležitá interpretační poznámka:** všechny prahy („eventually“) jsou explicitní,
  ale astronomické, a to nejen v odhadech, ale i reálně: např. pro $(a,b)=(1,17)$ dává
  rekurence $F(1,17)=s(17)=5$, kdežto $C(3^k+17)-3k$ osciluje mezi 4 a 5 pro všechna
  $k\le 17$ (tabulka do $3^{18}$). Separační práh důkazu je pro tento pár řádově $2^{94}$ (se zostřenou mezí defektu
  stále $\approx10^{14}$). Věta E je proto čistě existenční; žádnou konkrétní realizaci
  nelze ověřit výpočtem a počet číslic konstruovaných vstupů se v každé z $R$ fází
  zhruba zdvojnásobí ($a_i\approx a_{i-1}^2$).
* **Předběžný verdikt fáze 1: ACCEPT MINOR CORRECTIONS** (matematika v pořádku,
  text před externí lidskou recenzí potřebuje rozvést zhuštěná místa a sjednotit
  značení). Konečný verdikt je v `REPORT.md`.

## 2. Věta a normalizace (PROOF §1)

Značení: $C(n)$ celočíselná složitost, $L_j(n)=C(3^jn)-3j$, $d_j(n)=L_{j-1}(n)-L_j(n)$.

**Nutnost.** $C(3m)\le C(m)+3$ dává $d_j\ge 0$; $C(m)\ge 3\log_3 m$ dává
$L_j(n)\ge 3\log_3 n$, takže nerostoucí celočíselná posloupnost $L_j$ se ustálí a
$(d_j)$ má konečný nosič. ✔

**Mez $n\le 3^{P(n)/3}$** (Selfridge). Indukce přes strom: součin násobí meze;
$x+y\le xy$ pro $2\le x\le y$; $1+y\le \tfrac43 y<3^{1/3}y$ pro $y\ge 3$; hodnoty 2, 3
pokrývá báze. Platí i pro $I$ (součty jen s operandem 1). ✔ Odtud $P(3^r)=3r$.

**Stabilní složitost.** $P_*(3^rn)=P_*(n)+3r$ (posun indexu nerostoucí posloupnosti),
$P_*(xy)\le P_*(x)+P_*(y)$ (součin minimalizujících formulí pro $3^ix$, $3^jy$). ✔
$P_*(1)=0$, $K(1)=1$. ✔ Identity $\Delta(n)=\sum_j d_j(n)$ a
$K(n)=\max(\{0\}\cup\{j:d_j>0\})$ jsou okamžité. ✔

## 3. Defekty, číslice, uniformita (PROOF §2) — rekonstrukce

$e=2-3\log_3 2\approx 0{,}1072$.

* $s(x+y)\le s(x)+s(y)$, $s(xy)\le s(x)s(y)$, $s(3x)=s(x)$. ✔
* $s(x)\le P(x)$, rovnost jen pro $x\in\{1,2\}$: délka $l\ge4$ dává $2l<3(l-1)\le P$;
  $l=3$: $s\le 6\le P$ a rovnost by vyžadovala $P(x)=6$, tj. $x\le 9$, tedy $x=9$, ale
  $s(9)=1$; $l=2$: přímo. ✔
* **Lemma o číslicích** $s(x)\le 2^{\delta_P(x)/e}$ a mezera $\delta_P(x)\ge e$ mimo
  $3^r$ ($r\ge1$). Indukce přes kořen optimální formule (každý podstrom optima je
  optimální; součin s 1 není těsný). Těsný součin: defekty se sčítají, váhy
  submultiplikativní; mezera: aspoň jeden činitel není mocnina 3. Těsný součet
  $n=x+y\ge4$, $x\le y$:
  $\delta(n)-\delta(y)=P(x)-3\log_3(1+x/y)$. Pro $x=1$, $y\ge3$: $\ge 4-3\log_3 4=2e$ a
  $s(n)\le 1+s(y)\le 2s(y)$. Pro $x\ge2$: $\delta(n)-\delta(y)\ge 2-3\log_3 2=e$ a
  $\delta(n)-\delta(x)=P(y)-3\log_3\frac{x+y}{x}\ge 3\log_3\frac{xy}{x+y}$, což je
  $\ge3\log_3\frac65>e$ kromě $x=y=2$, kde přímo $\delta(4)-\delta(2)=e$. Pak
  $s(n)\le 2^{\delta(x)/e}+2^{\delta(y)/e}\le 2\cdot 2^{(\delta(n)-e)/e}$. ✔ (ověřil jsem
  všechny konstanty: $1-3\log_3\frac43=2e$, $3\log_3\frac65\approx0{,}498$.)
* Stabilní verze: aplikace v $3^Kx$. ✔ Odhad menšího sčítance: $xy\le 3^{P(n)/3}$,
  $y\ge n/2$ $\Rightarrow$ $x\le 2\cdot3^{\delta(n)/3}$. ✔
* **Lemma o uniformitě** ($K_P(n)\le V(D)$ při $\delta_P(n)\le D$). Pro $m=3^Kn$, $K>0$:
  $\delta(m)=\delta_*(n)\le D$. Rozkládám $m$ rekurzivně těsnými součiny (jakýmkoli
  činitelem $w$, který má těsný součinový rozklad). Faktor 3 by dal
  $P(m/3)\le P(m)-3$, tj. $L_{K-1}(n)=L_K(n)$, spor s prvním dosažením; $3^r$, $r\ge2$,
  se dále rozloží. Koncové činitele nejsou mocniny 3, mají těsný součet, defekt $\ge e$,
  a defekty se sčítají, tedy je jich $\le\lfloor D/e\rfloor$. Pro $w=x+y$: $x\le T(D)\le
  3^{B(D)}$, $s(y)\le M(D)$ (protože $\delta(y)<\delta(w)\le D$). Je-li $v=\nu_3(w)>B$,
  posledních $v$ číslic $y$ je $3^v-x$, s ciferným součtem $2v-s(x-1)\ge 2v-2B$. Tedy
  $v\le B+\lfloor M/2\rfloor$ a $K\le\nu_3(m)\le V(D)$. ✔
  *Poznámka:* formulace „expansion by tight product roots … until no tight product
  remains“ je nejednoznačná (pevný strom optimální formule vs. libovolné těsné rozklady);
  argument funguje pro obě čtení, ale mělo by to být řečeno (ISSUES F1-07).

## 4. Oddíl 3 PROOF — kritická rekonstrukce

### 4.1 Separační lemma
$N=a3^k+b$, $D=P(a)+P(b)$ ($I$: $P(a)+b$). Pro všechna $k\ge0$:
$\delta(N)\le P(a)+3k+P(b)-3\log_3(a3^k)\le D$. ✔ (Odhad platí stejnoměrně v $k$, což je
podstatné pro „one onset“.)

*Součty.* Těsný součet $x+y$, $x\le y$: $x\le T(D)$. Kdyby $x>b$, pak
$y=a3^k-(x-b)$ s $1\le x-b\le T(D)<3^k$, takže posledních $k$ číslic $y$ je
$3^k-(x-b)$ a $s(y)\ge 2k-s(x-b-1)\ge 2k-2B(D)$; to je $>M(D)\ge s(y)$ pro
$2k-2B>M$. ✔ (Potřebuje $N\ge4$ kvůli $\delta(y)<\delta(N)$.)

*Součiny.* $N=df$, $1<d\le f$, těsný nebo se stabilním přebytkem $\le H$. Pak
$s(d)s(f)\le M'=M(D+H)$ (pro přebytek: $\delta_*(d)+\delta_*(f)\le\delta_*(N)+H\le
D+H$). ✔ Podmínka $k>2(M'+L)+\log_3(a+b)$ implikuje $k-M'-L>\tfrac12\log_3N$: ověřeno
($\log_3N\le k+\log_3(a+b)$). ✔

*Argument přenosů* — zrekonstruoval jsem ho takto (v PROOF je jednou větou):
1. $df=\sum_{\alpha,\beta}3^{\alpha+\beta}$ přes jednotky $d$ a $f$ (číslice 2 = dvě
   jednotky): nejvýš $M'$ jednotek.
2. Normalizace: dokud je na některé pozici $\ge3$ jednotek, slij tři v jednu o pozici
   výš. Každé slití sníží počet o 2, tedy slití je $\le (M'-1)/2<M'$. Výsledek je
   ternární zápis $N$ (jednoznačnost).
3. „Linie“ jednotky stoupá o 1 při každém slití, kterého se účastní, tedy celkem o
   $<M'$. Koncové pozice jsou $\le L$ nebo $\ge k$ (zde je potřeba $3^k>b$).
4. Linie s počáteční pozicí $\alpha$ a koncovou $\varphi\in[\alpha,\alpha+M')$: je-li
   $\varphi\le L$, je $\alpha\le L$; je-li $\varphi\ge k$, je $\alpha>k-M'$. Protože
   $k-M'>L$ (plyne z $k-M'-L>\tfrac12\log_3N>0$), dělí se linie na *nízké*
   (všechny jejich pozice leží v $[0,L]$) a *vysoké* (všechny pozice $>k-M'>L$).
   Nízké a vysoké linie tedy nikdy nesdílejí pozici a nikdy se neslijí dohromady;
   slévání zachovává hodnotu, takže součet nízkých počátečních jednotek je přesně
   hodnota nízkých koncových číslic, tj. $b$. ✔
5. Blok $d3^r$ (pro jednotku $3^r$ činitele $f$) má rozpětí pozic
   $\le\lfloor\log_3 d\rfloor\le\tfrac12\log_3N<k-M'-L$, nemůže tedy mít jednotku na obou
   stranách mezery. Takže $b=d\cdot\sum_{\text{nízké bloky}}3^r$ a $a3^k=N-b$ je
   rovněž dělitelné $d$. ✔

Argument je správný a pokrývá shodné činitele, přenosy i remízy. Ve formulaci
„at most $M'$ places higher“ je odhad hrubší než nutné, ale pravdivý. K publikaci je
třeba kroky 2–4 napsat explicitně (ISSUES F1-02).

### 4.2 Věta A (afinní rekurence)
Definice $F_P(a,0)=P_*(a)$ a dvou typů štítků je korektní (konečně mnoho štítků,
oba typy zmenšují offset; u součinu $b/d\ge1$). Indukce podle $b$ pro všechna $a$:

* *Horní mez* (každý štítek je pro velké $k$ legální formule): součtový potomek
  $a3^k+(b-x)$; součinový potomek
  $N/d=(a/u)3^{k-r}+b/d$ (potřebuje $k\ge r$), cena $P(d)+3(k-r)+F(a/u,b/d)$. ✔
* *Dolní mez*: kořen optimální formule je těsná operace; separace dává buď součet s
  $x\le b$, nebo součin s $d\mid b$, $d\mid a3^k$; pro $d=3^ru$, $3\nmid u$ to je
  $u\mid a$, $3^r\mid b$. ✔ Takže každé optimum je štítek.
* Práh: maximum konečně mnoha prahů potomků (+$r$ u součinů), $K_P(a)$ u $b-x=0$,
  separace, $3^k>b$, $N\ge4$. Všechny podmínky jsou monotónní v $k$. ✔

**Jeden práh pro celou trajektorii.** $3^jN=a3^{k+j}+3^jb$ dává
$L_j(N)-3k=F(a,3^jb)$ pro $k\ge k_0(a,3^jb)-j$. Pro $j>V$: zvolím jedno $k$ platné pro
sloupce $j$ i $V$; uniformita ($K_P(N)\le V$ pro **každé** $k$, protože $\delta(N)\le D$
stejnoměrně) dává $L_j(N)=L_V(N)$, tedy $F(a,3^jb)=F(a,3^Vb)$ — identita nezávislá na
$k$. Pak stačí maximum prahů pro $0\le j\le V$. ✔ Pořadí kvantifikátorů
$\exists k_0\,\forall k\ge k_0\,\forall j$ je tím korektně dosaženo; nejde o maximum přes
nekonečně mnoho prahů. Stabilní vzorec $P_*(N)-3k=\min_{i\le V}F(a,3^ib)$ ✔.

*Tvrzení o remízách* („minimizing labels give exactly all unordered optimal root
operations“) je správné, ale pro větu E se nepoužívá.

## 5. Oddíl 4 PROOF

* (1) dolní mez indukcí: $P(3^ru)-3r\ge P_*(u)$ a $P_*(u)+P_*(a/u)\ge P_*(a)$. ✔
  Horní mez: „čisté“ cesty (násobitele $3^r$, cena 0) — potenciál
  $s(\text{offset})+\text{dosavadní cena}$ neklesá (protože $P(x)\ge s(x)\ge
  s(b)-s(b-x)$), a strategie „odečti jednotky, vyděl 3“ ho drží konstantní. ✔
  Odtud $F_P(1,b)=s(b)$ (jiné než čisté násobitele neexistují). ✔
* $\gamma(a)$ a odhad „první nečistý násobitel s vlastním dělitelem stojí
  $\ge C_*(a)+\gamma(a)$“: předchozí kroky $\ge0$, násobitel $\ge C_*(d)$, zbytek
  $\ge C_*(a/d)$ podle (1). ✔
* **Transfer (2).** Při $\gamma(N)\le H$ pro libovolně velká $k$ dává separace s
  přebytkem $H$ dělitele $d\mid b$, $d\mid a3^k$; $3\nmid b\Rightarrow 3\nmid d\Rightarrow
  d\mid a$; $d\le b<a$ ⇒ vlastní dělitel. Stabilní vzorec a (1) pro konečně mnoho $d$:
  přebytek $\ge \gamma(a)-s(b)>H$. ✔ Nesoudělnost $a,b$ opravdu není potřeba.
* (3) $3^\ell+c$ je nakonec stabilní s cenou $3\ell+s(c)$ (věta o trajektorii pro
  $a=1$) a pro $3\nmid c$ je $\gamma\to\infty$ (separace by dala $d\mid\gcd(c,3^\ell)=1$).
  ✔

## 6. Oddíl 5 PROOF (jediný pokles)

Ověřeno: $3\nmid a$, $b=3^{\ell-h}+B_0$, $s(b)=G+2$; pro $j<h$ je $3^jb<a$; násobitel
$a3^v$ vyžaduje předchozí odečtení, protože $\gcd(a,b)\mid\gcd(a,a+1)=1$ a $3\nmid a$
(PROOF píše jen $a\nmid 3^{j-h}(a+1)$, což pokrývá jen případ bez dělení navíc; obecně
je třeba $a\nmid 3^xb$ pro všechna $x$, což plyne z téhož) — drobnost, ISSUES F1-10.
Výsledek $L_j-3k=C(a)+G+2$ pro $j<h$ a $C(a)+2$ pro $j\ge h$. ✔ Oddíl 5 není pro větu E
potřeba.

## 7. Oddíl 6 PROOF — vkládací lemma, kritická rekonstrukce

Předpoklady: $h\ge1$, $t$ stabilní, $B=\lceil S/3\rceil$, $a>3^B$,
$a\ge t3^{B+\lfloor WS/2\rfloor}$, $3\nmid a$, $s(a)\le W$, $3^hb=a+t$, $s(b)=S$,
$\gamma(a)>S$. Tvrzení (4):
$F(a,3^jb)=\min\{C_*(a)+S,\;1+C(t)+\min_{0\le v\le j-h}C(3^va)\}$ pro všechna $j$.

Moje rekonstrukce:

1. *Horní meze.* $3^{h+v}N=(3^va)(3^{k+h}+1)+3^vt$, $C(3^{k+h}+1)=3(k+h)+1$,
   $C(3^vt)=C(t)+3v$ ⇒ $L_{h+v}(N)-3k\le C(3^va)+1+C(t)$; $L_j$ nerostoucí. První
   skóre z (1). ✔ (Platí pro všechna $k$.)
2. *Redukce na $F$.* Podle §3 je $L_j(N)-3k=F(a,3^jb)$ pro všechna $j$ při jednom
   prahu, takže (4) je identita o $F$, nezávislá na $k$. ✔
3. *Klasifikace cest s cenou $\le C_*(a)+S$.* Čisté cesty stojí $\ge C_*(a)+S$;
   první nečistý násobitel s vlastním dělitelem stojí $>C_*(a)+S$ ($\gamma(a)>S$);
   zbývá násobitel $a3^v$ (koeficient pak 1, zbytek stojí přesně $s(y)$). Pro
   $j<h$: offset $\le3^{h-1}b=(a+t)/3<a$ (potřebuje $t<2a$; plyne z $a\ge 3t$). ✔
4. *Identita podél cesty.* Indukcí podél cesty (offset v původním měřítku):
   $3^{j-h}(a+t)=a3^ry+\sum_i3^{r_i}x_i$, $0\le r_i\le r-v$, kde $r$ je celkový
   exponent 3 vydělený až po násobitel včetně jeho $3^v$. ✔ $a3^r\le
   3^{j-h}(a+t)<2a3^{j-h}$ ⇒ $r\le j-h$. ✔ $w=(a+t)3^u-ay=\sum_i3^{r_i-r}x_i$ je celé
   a $\ge0$; $w=0$ by dalo $a\mid t3^u$, tj. $a\mid t$ ($3\nmid a$), spor s $0<t<a$. ✔
5. *Rozpočet.* Cena $\ge\sum C(x_i)+C_*(a)+s(y)$, tedy $\sum C(x_i)+s(y)\le S$ a
   $1\le w\le\sum x_i\le 3^{\sum C(x_i)/3}\le 3^{S/3}\le3^B<a$. ✔
6. *Vynucení podílu.* $y=3^u+z$, $az=t3^u-w$, odtud $-1<z<3^u$ (protože $w<a$, $t<a$).
   Je-li $z>0$: $3^u>a/t\ge3^{B+\lfloor WS/2\rfloor}$, tedy $u\ge
   B+\lfloor WS/2\rfloor+1$ a $3^u>w$; posledních $u$ číslic $az$ je $3^u-w$, takže
   $s(az)\ge 2u-s(w-1)\ge 2u-2B\ge 2\lfloor WS/2\rfloor+2>WS\ge s(a)s(z)\ge s(az)$
   (zde $s(z)=s(y)-1\le S$). Spor, tedy $y=3^u$, $w=t3^u$. ✔ Případ lichého $WS$ je
   pokryt. Předpoklady o velikosti jsou stejnoměrné přes cesty i $j$. ✔
7. *Účtování.* $t3^{u+r}=\sum_i3^{r_i}x_i$; Hornerovo schéma od nejvyššího obsazeného
   exponentu ($\le r-v$) dává formuli s $\le3(r-v)+\sum C(x_i)$ jedničkami, stabilita
   $t$: $C(t)+3(u+r)\le 3(r-v)+\sum C(x_i)$, tedy $\sum C(x_i)\ge C(t)+3u+3v$. Cena
   cesty $\ge C(3^va)-3v+1+C(t)+3u+3v\ge 1+C(t)+C(3^va)$ s $v\le j-h$. ✔ Klíčové je, že
   exponenty odečtení jsou omezeny $r-v$, ne $r$ — přesně to kompenzuje $-3v$ v ceně
   násobitele.

**Závěr k §6:** lemma (4) platí; důkaz je úplný. Jediná výtka: proměnné $r, r_i, x_i,
y, v$ jsou zavedeny slovně („total exponent of three divided out through that
multiplier, including $v$“) a identita v kroku 4 je ponechána čtenáři. Pro lidského
recenzenta je třeba definovat cestu formálně (posloupnost štítků) a identitu dokázat
indukcí (ISSUES F1-01). Konstantnost pravé strany od $h+K(a)$ ✔.

## 8. Oddíl 7 PROOF (zpětné plánování)

* Při starých párech s $f>3q$ je běžná cena $c(v)=C(3^va)$ mezi poklesy rostoucí o 3
  a v koncových bodech klesá o $f-3q>0$ pod předchozí minimum; běžící minimum
  $m(v)=\min_{v'\le v}c(v')$ se mění **přesně** v koncových bodech. ✔
* Je-li $g=S-1-C(t)-\Delta(a)>0$, pak $\Phi(j)$ z (4) je konstantní pro $j<h$, klesne
  o $g$ v $j=h$ a dále je rovno $1+C(t)+m(j-h)$ (druhé skóre zůstává pod prvním). Nový
  seznam: $(h,g)$, pak $(q,f-3q)$. Nuly mezi poklesy i za posledním jsou zachovány. ✔
* Zpětné plánování (6): ve fázi $i$ zděděné velikosti
  $G_\ell+3(R-i+1)h_\ell>3h_\ell$, po vložení $G_\ell+3(R-i)h_\ell$; nová
  $g_i=G_i+3(R-i)h_i\ge1$; $\Delta(a_i)=D_i$. Ve fázi $R$ dostanu přesně
  $(h_R,G_R),\dots,(h_1,G_1)$ chronologicky. ✔ Příklad $(2,1),(3,4)$ ✔.
* Numericky (orákulum = vzorec (4)): všech 1 884 seznamů s $R\le3$, $h\le3$, $G\le4$ a
  4 000 náhodných ($R\le7$, $h\le6$, $G\le30$): 0 selhání.

## 9. Oddíl 8 PROOF — kritická rekonstrukce digitální konstrukce

**8.1 (formální volby).** $Q_R=1$, $Q_{i-1}=h_i+Q_i+3$; $\epsilon_i$ jednoznačné, protože
2 je invertibilní mod 3. ✔ $s(r_i)=h_i+2\epsilon_i$ (disjunktní pozice $[0,h)$ a
$[p_i,p_i+\epsilon_i)$, $p_i=h+Q_i>h$). ✔ $W_i=2W_{i-1}+1-h_i=2^im+O(1)$,
$z_i=2^{i-1}m/3+O(1)$ s chybou omezenou nezávisle na $m$ (včetně změn $\epsilon_i$). ✔
Pro velké $m$: $Q_0+H<z_1<\dots<z_R<M-H$, $S_i>0$, $z_i>0$. ✔ Stabilita $t_i=3^{z_i}+r_i$
s cenou $3z_i+h_i+2\epsilon_i$: pro každé $i$ jen tři možné $r_i$, $z_i\to\infty$, (3). ✔
Identita $S_i-1-C(t_i)-D_{i-1}=g_i$ přímým dosazením. ✔ **Pořadí:** seznam → $m$ → $t_i$
(pevné) → $\ell$ → $k_1$ → … → $k_R$; každá volba závisí jen na dřívějších. ✔

**8.2 (číslice).** Rekonstruoval jsem invariant, který PROOF používá implicitně:

> $(\mathrm I_i)$ V zápisu $a_i$: pozice $[0,Q_i)$ tvoří $U_{Q_i}+1$; všechny změny
> „nízké oblasti“ leží pod $Q_0$; na pozicích $[Q_0,\,M-H)$ jsou přesně jednotky na
> pozicích $z_l-\sum_{l'=l}^{i}h_{l'}$ ($l\le i$), navzájem různé (rozdíly
> $z_{l+1}-z_l+h_l>0$) a $>Q_0$ (protože $z_1>Q_0+H$); vše ostatní leží na pozicích
> $\ge M-H$ (počáteční vysoký blok a kopie posunuté o $k_j>M+H$, po nejvýš $H$ posunech
> doprava).

Z $(\mathrm I_{i-1})$: pozice $z_i$ je v $a_{i-1}$ nulová ($z_i<M-H$, $z_i>Q_0$, starší
jednotky leží níž), přičtení $3^{z_i}$ je bez přenosu. Nízký blok: $(U_h+1)+U_h=3^h$
($h$ přenosů), číslice na pozici $h$ z 1 na 2; v $[p_i,p_i+3)$ samé jedničky, přičtení
$0,2,8=22_3$ dá $0,1,2$ přenosy, výsledné číslice $(1,1,1)$, $(0,2,1)$, $(0,1,2)$, žádný
přenos na $Q_{i-1}$. ✔ $s(a+t_i)=W_{i-1}+(1+h+2\epsilon_i)-2(h+\epsilon_i)=S_i$ a
$s(b_i)=S_i$. ✔ Po vydělení $3^h$: nízký blok $U_{Q_i}+1$, $3\nmid b_i$. ✔ $3^{k_i}>b_i$
⇒ disjunktní kusy, $s(a_i)=W_i$, $(\mathrm I_i)$. ✔

Numericky (velká celá čísla, konkrétní minimální $m$, $\ell$, $k_i$ splňující pouze
číslicové nerovnosti): viz §11.

**8.3 (existence v pořadí).** Invariant $\gamma(a_{i-1})>\sum_{l\ge i}S_l$ se přenáší
transferem s přebytkem $\sum_{l>i}S_l$ (potřebuje $3\nmid b_i$, $0<b_i<a_{i-1}$ — obojí
plyne z číslic a $a_{i-1}>t_i$). ✔ Podmínky velikosti pro další fázi jsou monotónní v
$k_i$. ✔ Ve fázi $R$ dává (4) celou rodinu $n=a_{R-1}3^k+b_R$, $k\ge k_0$. ✔

**Prázdná posloupnost.** $n=3^k+1$: $3\log_3(3^jn)>3(j+k)$ a konstrukce
$3^{j+k}+1$ ⇒ $C(3^jn)=3(j+k)+1$. ✔ $a=b=1$, $3\nmid1$. Poznámka o $n=1$ ($d_1(1)=1$) ✔.

## 10. Kontrolní seznam zadání

| Bod | Výsledek |
|---|---|
| úplnost důkazových závislostí | úplné; graf v `DEPENDENCIES.md`; žádná kruhovost |
| dolní meze složitosti | Selfridge, lemma o číslicích, mezera $e$: ✔ |
| vyloučení alternativních optim | separace (§3) + klasifikace cest (§4, §6): ✔ |
| rekurence běžné a stabilní složitosti | věta A + stabilní vzorec: ✔ |
| asymptotická uniformita | lemma o uniformitě, použito stejnoměrně v $k$: ✔ |
| pořadí kvantifikátorů | $\exists a,b,k_0\,\forall k\ge k_0\,\forall j$: ✔ (jeden práh) |
| závislosti parametrů, společná volba | $m\to t_i\to\ell\to k_1\to\dots\to k_R$: ✔ |
| digitální konstrukce | ✔ (invariant $(\mathrm I_i)$ je v PROOF jen naznačen) |
| indukce a zpětné plánování | ✔ |
| zachování nulových poklesů | ✔ (běžící minimum se mění jen v koncových bodech) |
| přesný nekonečný stabilní konec | ✔ (jeden práh pro všechna $j$) |
| současná platnost pro všechna $j$ | ✔ |
| nekonečnost realizací | ✔ (všechna $k\ge k_0$) |
| nesoudělnost se třemi | ✔ ($3\nmid b$ ⇒ $3\nmid n$ pro $k\ge1$) |
| prázdná posloupnost | ✔ |

## 11. Numerické kontroly (vlastní kód)

Tabulka $C(n)$ pro $n\le 3^{18}=387\,420\,489$ vlastním programem `checks/ctable.c`,
byte po bytu shodná s nezávislým `algorithms/c/complexity_table.c`
(SHA-256 `2d196bed70e8ef1edda1357f3be95097f91bf22bbb7dd55eca824991d4450e0c`).
Podrobnosti a příkazy: `checks/README.md`. Status všech výsledků: `COMPUTATIONALLY
VERIFIED` pro konečný rozsah / `OBSERVATION`; nic z toho nedokazuje asymptotická
tvrzení.

| Kontrola | Rozsah | Výsledek |
|---|---|---|
| §2 lemma o číslicích, mezera $e$, $s\le C$ | všechna $n\le3^{18}$ | 0 porušení; $s=C$ jen pro $n=1,2$ |
| §3 věta A, horní mez $C(a3^k+b)\le 3k+F(a,b)$ | $a,b\le60$, $k\ge6$ | 0 porušení |
| §3 věta A, rovnost v největším dostupném $k$ | 3 600 párů | 3 479 shod; 121 párů **pod** $F$ s oscilující trajektorií (před nástupem) |
| §3 remízy | 397 párů | 393 shod, 4 s remízujícími součiny navíc (před nástupem) |
| §4 $C(3^\ell+c)\le 3\ell+s(c)$ | $c\le400$ | 0 porušení; 109 hodnot $c$ dosud pod $s(c)$ |
| §7 zpětné plánování (orákulum (4)) | 5 884 seznamů | 0 selhání |
| §8 číslice, váhy, přenosy, (5)–(8) | 939 konstrukcí, čísla až ~$10^5$ číslic | 0 problémů |
| §6 vzorec (4) na úrovni $F$ | 46 + 18 sad (18 se skutečným poklesem $g=2$) | 0 selhání |
| §5 jediný pokles na úrovni $F$ | 3 sady | 0 selhání |

Interpretace: žádný protipříklad. Hodnoty pod $F$ jsou v souladu s tvrzením
„eventually“ (horní mez platí vždy, dolní až od prahu). Současně ukazují, že ani pro
$a=1$, $b=17$ nelze nástup asymptotiky v dosažitelném rozsahu pozorovat: hodnoty
$C(3^k+17)-3k$ pro $k=0..17$ jsou $8,6,4,3,2,2,3,3,3,3,4,4,5,4,4,5,5,4$, přičemž
$F(1,17)=5$. Separační práh důkazu pro tento pár je s mezí $D=C(1)+C(17)=10$ z PROOF
řádu $2^{94}$; i se zostřenou mezí $\delta(N)<5$ je to $k>2M(5)\approx2{,}2\cdot10^{14}$. Kontroly §6 používají $C_*$ a $\gamma$ odhadnuté z
tabulky.

## 12. Nálezy fáze 1 (souhrn; úplný seznam v `ISSUES.md`)

| ID | Závažnost | Místo | Nález |
|---|---|---|---|
| F1-01 | střední (rigor) | §4, §6 | „Cesta“ v rekurenci a rovnost $F=\min$ cen cest nejsou formálně zavedeny; identita v §6 ponechána čtenáři. Správné, ale pro recenzi nutno doplnit. |
| F1-02 | střední (rigor) | §3 | Sledování jednotek přes přenosy je jednou větou; chybí model slévání, odhad počtu slití a fakt, že nízké a vysoké linie se nikdy nesetkají. Správné. |
| F1-03 | střední (prezentace) | celý text | Přetížené symboly: $M$ ($M(D)$ vs $M=(2^R+2)m$), $H$ (přebytek vs $\sum h_i$), $B$ ($B(D)$, $\lceil S/3\rceil$, $B_0$), $L$ ($\lfloor\log_3b\rfloor$ vs $L_j$), $D$ (mez defektu vs $D_i$), $r$/$r_i$, $k$/$K$/$k_0$/$k_i$. |
| F1-04 | střední (evidence) | hlavička | „PROVEN“ před nezávislou lidskou kontrolou; podle CLAUDE.md §4 je doporučeno uvést, kdo důkaz zkontroloval. |
| F1-05 | nízká (interpretace) | §3–§8 | Prahy jsou explicitní, ale astronomické i reálně (příklad $(1,17)$); žádnou realizaci nelze ověřit výpočtem; to by mělo být v textu řečeno. |
| F1-06 | nízká | §8.2 | Invariant pozic (můj $(\mathrm I_i)$) je naznačen větou „regard division … as a right shift“; doporučeno napsat explicitně. |
| F1-07 | nízká | §2 | Nejednoznačné „expansion by tight product roots“. |
| F1-08 | nízká | §6 | Implicitní $S\ge1\Rightarrow B\ge1\Rightarrow a\ge3t>t$ a $t<2a$. |
| F1-09 | nízká | §3 | Tvrzení o remízách ve větě A není pro E potřeba; numericky se ustaluje později než cena. |
| F1-10 | nízká | §5 | „$a\nmid3^{j-h}(a+1)$“ pokrývá jen část případů; správně $\gcd(a,b)=1$. |

## 13. Předběžný verdikt fáze 1

**ACCEPT MINOR CORRECTIONS.** Věta E je podle mé nezávislé rekonstrukce dokázána.
Nenašel jsem matematickou chybu, kterou by bylo třeba opravit; „nejsilnější přežívající
výrok“ je věta E v plném znění PROOF.md (včetně rodinného tvaru a $3\nmid b$). Text je
však na hranici čitelnosti pro lidského recenzenta: před externí recenzí doporučuji
rozvést F1-01, F1-02, F1-06 a sjednotit značení (F1-03).
