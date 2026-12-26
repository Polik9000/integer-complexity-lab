# T0058 · Horní mez: má $U$ nulovou hustotu?

Úkol smyčky T0058 (`…/loop/tasks/T0058.md`). $U$ je množina nestabilních čísel: $n\in U$, právě když $C(3^kn)<C(n)+3k$ pro nějaké
$k$. $S$ je doplněk (stabilní čísla). Ptáme se, zda $\#U(X)=o(X)$, a obecněji na jakoukoli netriviální horní mez.

Značení:
- $C=\|\cdot\|$, $\delta(n)=C(n)-3\log_3n$, $C_*(n)=\lim_k(C(3^kn)-3k)$;
- $F_1=\{n: C(3n)\le C(n)+2\}$ (pokles v prvním kroku);
- $T_x=\{y: C(xy)=C(x)+C(y)\}$ (těsné násobky).

## Výsledek v jedné větě

$\#U(X)=o(X)$ jsme nedokázali ani nevyvrátili. Data a heuristický model (H-0016, `CONJECTURE`) naznačují, že neplatí.
Dokázali jsme, že známé metody rozhodují nanejvýš množinu hustoty 0: certifikáty typu R-0306/R-0307 a počítací mez
Konyagina–Oganesyana v omezeném počtu kroků (Tvrzení 2). Typické $\delta(n)$ dnes umíme sevřít jen s chybou řádu $\log n$.
**Outcome C** (překážka pro jmenované metody). Pozorování (`OBSERVATION`): ve středním pásmu relativního defektu
$z=\delta(n)-\overline\delta\in[0{,}4;\,2{,}2]$ pravděpodobnost poklesu přibližně nezávisí na velikosti čísla. Prošlo to předregistrovaným
interpolačním testem. Pro $z\le0$ ale hazard s velikostí roste.

## Verdikt

**Outcome C.**
1. **Tvrzení 1** (`PROVEN`, elementární): $U=\bigcup_k3^{-k}F_1$ a $U\supseteq xT_x$ pro každé $x\in U$. Z $\#U(X)=o(X)$ by tedy plynulo:
   - $d(F_1)=0$, tj. $C(3n)=C(n)+3$ pro skoro všechna $n$;
   - $d(T_x)=0$ pro každé nestabilní $x$; například pro $x=107$ by skoro všechna $y$ splňovala $C(107y)<16+C(y)$.

   V datech podíl $F_1$ roste (3,1 % v bloku $b=12$ → 6,3 % v neúplném bloku $b=30$) a podíl $T_{107}$ klesá jen pomalu (8,1 % → 5,8 %,
   $b=12\to24$).
2. **Tvrzení 2** (`PROVEN` relativně k `LITERATURE`): počítací dolní mez Konyagina–Oganesyana ($\delta>0{,}06\log_3n$ pro skoro všechna
   $n$) neumí rozhodnout nestabilitu v omezeném počtu kroků. Pro skoro všechna $n$ jsou $\delta(n)$ i $\delta(3^kn)$, $k\le K_0$,
   nad toutéž hranicí.
3. **Překážka** (`PROVEN` pro jmenované metody, jinak komentář). Certifikáty omezené úrovně a separační certifikáty (R-0306,
   R-0307, T0002) ani počítací mez KO v omezeném počtu kroků (Tvrzení 2) nerozhodnou stabilitu ani nestabilitu mimo množinu
   hustoty 0. Jinou metodu, která by to dávala, v přečtených zdrojích neznáme. Netriviální mez v kterémkoli směru je výrok o
   znaménku $C(n)-C_*(n)$ pro kladný podíl čísel; to je jen přeformulování otázky, ne další překážka. Typické $\delta$ přitom známe
   jen v okně $[0{,}06;\,0{,}556]\cdot\log_3n$ (Tvrzení 3). Nevyloučená zůstává agregátní cesta bez certifikace jednotlivých
   čísel (viz oddíl Překážka).
4. **Data** (EXP-0021, `OBSERVATION`):
   - Těsnost $t_x$ klesá s velikostí pro všech 7 testovaných $x$ (P1).
   - Hazard roste s defektem (P2).
   - **Hazard při pevném defektu s velikostí klesá** (P3 selhala).
   - Ve středním pásmu relativního defektu $z=\delta-\overline\delta(b)$ se data přibližně skládají na jednu křivku $\varphi(z)$.
     Prošlo to interpolačním testem na lichých blocích (Q1, 10/10 buněk v poměru 0,92–1,14). Pro $z\le0$, kde leží asi
     polovina čísel, hazard při pevném $z$ s velikostí roste 1,3–2× (oponentura, jemná mřížka).
5. **Heuristika** (bez štítku): pokud se hazard prvního kroku jako funkce $z$ a rozdělení $z$ ustálí, má už $F_1$, a tedy i $U$,
   kladnou hustotu. V tomto modelu by $\#U(X)=o(X)$ neplatilo. Horní stranu (hustota pod 1) data nepodporují ani nevyvracejí,
   protože hazard při záporném $z$ i hazardy pozdějších kroků s velikostí rostou. Pozorovaný podíl nestabilních mezi $3\nmid n$
   je v dosažitelném rozsahu aspoň 7,87 % ($b=26$, $H=3$, T0001). Hypotéza H-0016 (`CONJECTURE`) s předregistrovaným trendem.

## Pro středoškoláka

Každé číslo zapíšeme jedničkami, sčítáním a násobením co nejúsporněji. Vynásobením trojkou cena obvykle stoupne o 3. U
„nestabilních“ čísel se ale někdy (třeba až po několika násobeních) najde levnější zápis. Otázka zní, jestli jsou nestabilní
čísla vzácná. Kdyby byla, tvořila by mezi všemi čísly nulový podíl.

Zjistili jsme tři věci:
- **Proč to neumíme dokázat.** O typickém velkém čísle víme jen přibližně, kolik jedniček potřebuje: někde mezi $3{,}06$ a
  $3{,}56$ krát $\log_3n$. Rozhodnout, zda je stabilní, ale obvykle znamená poznat cenu přesně, na jedničku. Dokázali jsme, že
  známé metody to pro „většinu“ čísel nedají.
- **Co ukazují data.** Do 4 miliard se podíl čísel s poklesem v prvním kroku zvyšuje (z 3 % na 6 %), jen čím dál pomaleji.
- **Přibližné pravidlo.** U čísel, která jsou dražší, než je pro jejich velikost obvyklé, závisí pravděpodobnost poklesu
  hlavně na tom, o kolik dražší jsou, a skoro vůbec na velikosti. Pravidlo jsme si zapsali dopředu a ověřili na velikostech,
  na které jsme se ještě nedívali (ležely mezi už viděnými). U „levných“ čísel pravidlo neplatí: tam pravděpodobnost s
  velikostí pomalu roste.

Model postavený na tom pravidle naznačuje, že nestabilních čísel je stálý kladný podíl. Mezi čísly nedělitelnými třemi do 4
miliard je jich aspoň 7,9 %. Kolik jich je pro obrovská čísla, nevíme; je to hypotéza, ne věta.

## Proč by úspěch byl kvalitativně nový

Horní mez pro $\#U(X)$ lepší než triviální by byla první informace o hustotě $U$ shora. Dnes jsou známé jen dolní meze, nejlepší
nepodmíněná je $\exp((0{,}15+o(1))(\ln\ln X)^2)$ (R-0317, R-0350). Žádná taková mez nevznikla. Úkol ale dokazuje, že ji
nedají známé metody (certifikáty R-0306/R-0307 a počítání KO v omezeném počtu kroků). Data a model navíc naznačují, že
přirozený cíl $\#U=o(X)$ je nepravdivý (H-0016).

## Tvrzení 1 (redukce)

**Tvrzení 1** (`PROVEN`).
- (a) $n\in U\iff\exists k\ge0:\ 3^kn\in F_1$. Proto $U=\bigcup_k\{n:3^kn\in F_1\}$ a $\overline d(U)\ge\overline d(F_1)$, $\underline d(U)\ge\underline d(F_1)$.
- (b) $S=\bigcap_{k\ge1}T_{3^k}$.
- (c) Je-li $x\in U$, je $xT_x\subseteq U$, a proto $\underline d(U)\ge\underline d(T_x)/x$.
- (d) Je-li $\#U(X)=o(X)$, pak $d(F_1)=0$ a $d(T_x)=0$ pro každé $x\in U$.

*Důkaz.*
- (a) Posloupnost $C(3^kn)-3k$ je nerostoucí, protože $C(3m)\le C(m)+3$. Klesne tedy někde, právě když klesne v nějakém kroku,
  tj. $C(3^{k+1}n)\le C(3^kn)+2$, tj. $3^kn\in F_1$. Pro $k=0$ je $\{n:n\in F_1\}\subseteq U$, odtud meze hustot.
- (b) Plyne z $C(3^k)=3k$: $n\in S\iff C(3^kn)=3k+C(n)=C(3^k)+C(n)$ pro všechna $k$.
- (c) Je to R-0301: z $C(xy)=C(x)+C(y)$ a $x\in U$ plyne $xy\in U$. Zobrazení $y\mapsto xy$ je prosté a
  $\#\{m\le X:m\in xT_x\}=\#T_x(X/x)$.
- (d) Plyne z (a) a (c).

∎

Poznámka: (c) dává cestu ke kladné dolní hustotě $U$. Stačilo by jedno nestabilní $x$, jehož těsné násobky mají kladnou dolní
hustotu. Dokázat $\underline d(T_x)>0$ ale znamená dokázat dolní meze $C(xy)\ge C(x)+C(y)$ pro kladný podíl $y$. Je to stejný druh
výroku jako stabilita.

## Tvrzení 2 a 3 (okno a počítací bariéra)

**Tvrzení 3** (okno; `LITERATURE`, znění ověřeno ve zdroji, důkaz ne; Konyagin–Oganesyan 2026, arXiv:2603.20876v2, Thm 2 a
Cor. 1, BIBLIOGRAPHY ◐):
- pro skoro všechna $n$ je $\delta(n)>0{,}06\log_3n$;
- pro všechna velká $n$ je $C(n)\le(3{,}237+o(1))\ln n$, tedy $\delta(n)\le(0{,}556+o(1))\log_3n$.

V tabulce (`OBSERVATION`) je průměrné $\delta$ (pro $3\nmid n$) zhruba $0{,}31\log_3n+1{,}1$ (přírůstek 0,196–0,209 na zdvojnásobení pro $b=20..29$)
a směrodatná odchylka jen 0,73–0,80.

**Tvrzení 2** (`PROVEN` relativně k Tvrzení 3). Nechť $E=\{m:\delta(m)\le0{,}06\log_3m\}$ (hustota 0 podle KO). Pro každé pevné $K_0$ má
množina $\{n:\exists k\le K_0,\ \delta(3^kn)\le0{,}06\log_3n\}$ hustotu 0.

*Důkaz.* Pro $k\le K_0$ plyne z $\delta(3^kn)\le0{,}06\log_3n\le0{,}06\log_3(3^kn)$, že $3^kn\in E$. Zobrazení $n\mapsto3^kn$ je prosté, takže
$\#\{n\le X:3^kn\in E\}\le\#E(3^kX)=o(3^kX)=o(X)$ pro pevné $k$. Sjednocení přes $k\le K_0$ je konečné. ∎

*Čtení.* Důkaz kladné hustoty $U$ „konstrukce + počítací dolní mez“ by vypadal takto: pro kladný podíl $n$ najít $k$ a zápis
$3^kn$ s nejvýš $3k+3{,}06\log_3n-1$ jedničkami. Pak $C(3^kn)-3k<C(n)$ pro skoro všechna z nich. Podle Tvrzení 2 to pro omezené $k$ nejde.
Pro $k\to\infty$ by bylo potřeba vědět, že $C_*(n)\le C(n)-1$ pro kladný podíl $n$, a to je přesně otázka sama. Kvantitativní verze
KO s mocninnou úsporou by Tvrzení 2 rozšířila na $k\le c\log X$. Tu jsme ve zdroji neověřovali.

## Překážka (přesné znění)

Netriviální výrok o hustotě $U$ v kterémkoli směru je výrok o znaménku $C(n)-C_*(n)\in\{0,1,2,\dots\}$ pro kladný podíl $n\le X$
(Tvrzení 1). To je jen přeformulování; překážkou jsou až následující body.
- `PROVEN` (R-0306, R-0307): certifikáty omezené úrovně ani separační certifikáty znaménko neurčí mimo množinu hustoty 0.
- `PROVEN` relativně ke KO (Tvrzení 2): počítací mez KO ho neurčí v omezeném počtu kroků.
- `COMPUTATIONALLY VERIFIED` (T0001 §3): rozdíl, který je třeba rozlišit, je typicky 1. Asi 94 % pozorovaných poklesů má
  velikost 1 (7,09 % ze 7,51 %, $H=4$, $b=24$). U jednotlivého čísla tedy stačí chyba menší než velikost poklesu, v praxi
  obvykle menší než 1.
- Komentář: okno, ve kterém $\delta(n)$ typického čísla známe, má šířku asi $0{,}5\log_3n$ (Tvrzení 3). V přečtených zdrojích nevíme
  o metodě, která by pro kladný podíl čísel určila $C(n)$ přesně nebo jen prokázala $C(n)>C_*(n)$.

**Agregátní cesta (nevyloučená).** Hustotu $F_1$ by šlo dostat i bez certifikace jednotlivých čísel. Kdyby například
$\#\{n\in[X,2X]: C(3n)\le v+2\}\ge\#\{n\in[X,2X]: C(n)\le v\}+\varepsilon X$ pro vhodné $v$, plynulo by $\overline d(F_1)>0$.
Taková cesta by potřebovala znát počty čísel na jednotlivých hladinách $C=v$ na $[X,2X]$ i na $[3X,6X]$ s chybou $o(X)$, tedy
rozdělení $C$ s rozlišením jedné hladiny. Nepotřebovala by ale znát $C$ jednotlivých čísel. Takovou znalost v přečtených zdrojích
nemáme; Tvrzení 2 ani R-0306/R-0307 tuto cestu nevylučují.

## Data (EXP-0021)

Výpočet byl jeden průchod přesnou tabulkou $C(1..4\cdot10^9)$ (R-0303, SHA-256 znovu ověřena), 21 s CPU. Předpovědi P1–P5 jsou
zapsány před během (commit d894ec6), test Q1 před pohledem na liché bloky (commit 91881a1). Všechna čísla v tabulkách níže jsou
`COMPUTATIONALLY VERIFIED` (konečné počty, jedna implementace). Trendy jsou `OBSERVATION`.

**Těsnost** $t_x(b)$ (podíl $3\nmid n$ v bloku $[2^b,2^{b+1})$ s $C(xn)=C(x)+C(n)$), v %:

| $x$ | $b=16$ | $b=20$ | $b=24$ | poslední plný blok |
|---|---:|---:|---:|---|
| 2 | 91,22 | 90,65 | 90,14 | 89,72 ($b=29$) |
| 4 | 86,78 | 85,68 | 84,80 | 84,18 (28) |
| 5 | 70,05 | 68,61 | 67,67 | 66,98 (28) |
| 7 | 71,76 | 69,80 | 68,49 | 67,56 (28) |
| 8 | 83,54 | 82,06 | 80,93 | 80,30 (27) |
| 10 | 63,84 | 61,78 | 60,47 | 59,72 (27) |
| 11 | 35,72 | 34,14 | 32,97 | 32,32 (27) |
| 107 | 7,32 | 6,40 | 5,83 | 5,83 (24) |

P1 (ostrý pokles pro $x\in\{2,4,5,7,8,10,11\}$ přes plné bloky $b\ge20$) **prošla**.

**Hazard prvního kroku podle defektu** $h(b,d)$ (podíl $F_1$ mezi $3\nmid n$ s $\lfloor\delta(n)\rfloor=d$), v %:

| $b$ \ $d$ | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| 20 | 0,37 | 3,78 | 22,06 | 63,97 | – | – |
| 24 | 0,10 | 0,84 | 6,32 | 27,99 | 68,92 | – |
| 28 | 0,05 | 0,24 | 1,62 | 9,65 | 36,67 | 78,33 |

- P2 (růst v $d$) **prošla**.
- P3 (růst v $b$ při pevném $d$) **selhala**: při pevném $d$ hazard s velikostí výrazně klesá.
- Celkový podíl $F_1$ přesto roste, protože průměrné $\delta$ roste o 0,2 na blok.
- P4 (přírůstky průměrného $\delta$ v $[0{,}02;\,0{,}25]$) **prošla**: přírůstky jsou 0,209 až 0,196 a pomalu klesají.

**Složení na relativní defekt.** S $z=d+\tfrac12-\overline\delta(b)$ dávají bloky 20, 24, 28 jednu rostoucí posloupnost $\varphi$: 3,8 %
($z=0{,}34$), 6,3 % (0,52), 9,7 % (0,72), 22 % (1,34), 28 % (1,52), 37 % (1,72), 69 % (2,52), 78 % (2,72). Těchto osm bodů nemá
společné $z$, takže samy ukazují jen monotonii; dokladem kolapsu je až Q1. Test **Q1** (liché bloky 21–29, buňky s $\ge10^5$ čísly,
$z$ v rozsahu bodů) **prošel**: 10/10 buněk v poměru $h/\varphi\in[0{,}92;\,1{,}14]$ (`q1.txt`). V bloku 29 jsou poměry mírně nad 1
(1,04–1,14), takže křivka se možná pomalu posouvá nahoru.

Výhrady (oponentura):
- Q1 je **interpolační** test. Liché bloky leží mezi viděnými bloky 20/24/28/30 a jejich celkové podíly $F_1$ (R-0305) i průměrné
  $\delta$ byly známé. Ostrý je v rychlosti posunu: projde jen pro posun 0,18–0,20 na blok, skutečné přírůstky jsou 0,196–0,209.
- Pásmo $z\in[0{,}3;\,2{,}8]$ jsem zvolil až po pohledu na bloky 20/24/28.
- $z$ podle středu binu se od skutečného průměru $z$ v binu liší až o 0,3. Osa $z$ u $\varphi$ je tedy posunutá.
- Částečný blok 30 (viděný před registrací Q1) má v pásmu buňku s poměrem 1,52 ($d=7$, $z=0{,}41$). Na jemné mřížce jde převážně
  o artefakt středů binů (při $z\approx0{,}4$: 7,64 % proti 7,00 % v bloku 29).

**Jemná mřížka** (oponentura, `red-team/indep_check.txt`: $z$ počítané pro každé číslo, šířka 0,2, buňky $\ge10^5$):
- Ve středním pásmu $z\in[0{,}4;\,2{,}2]$ drží kolaps v rozmezí asi ±7 % pro $b=28$–30. Blok 25 je při $z<1$ o 10–17 % níž.
- Pro $z\le0$ hazard při pevném $z$ s velikostí roste. Například pro $z\in[-0{,}4;-0{,}2)$ je to 0,87 / 1,18 / 1,28 / 1,33 % pro
  $b=25$ / 28 / 29 / 30. Do tohoto pásma patří asi polovina čísel ($b=29$: 181 M z 358 M).
- Hypotéza „hazard závisí jen na $z$“ tedy platí jen přibližně a jen ve středním pásmu.

**Svědci.** Součtoví svědci $C(3n-j)+C(j)\le C(n)+2$, $j\le100$, vysvětlují 49,5 % poklesů v blocích 24–29. Vždy jde o $j=1$:
žádný případ s $j\ge2$, kde by $j=1$ nestačilo, se nevyskytl. Podíl klesá z 59 % ($b=12$) na 49 % ($b=30$). P5 (≥ 50 %) těsně
**selhala**. Zbylé poklesy jsou součinové nebo součtové s $j>100$; to jsme nerozlišovali.

**Model** (`model.py`, heuristika bez štítku): hazard v kroku $j$ je $\varphi(z-sj)$, kde $s\approx0{,}32$ je růst $\overline\delta$ na
násobek 3, protože bez poklesu zůstává $\delta(3^jn)=\delta(n)$. Srovnání s pozorovanými podíly z T0001:

| | model | pozorováno |
|---|---:|---:|
| $b=26$, $H=1$ | 5,28 % | 5,84 % |
| $b=26$, $H=2$ | 7,88 % | 7,26 % |
| $b=26$, $H=3$ | 9,07 % | 7,87 % |
| $b=26$, $H=40$ | 9,86 % | – |

Kumulativní podíly se liší o 8–20 %, ale hazardy jednotlivých kroků víc (oponentura):
- v krocích 2 a 3 model nadhodnocuje 1,8–2,1× ($b=26$: 2,74 % proti 1,51 % a 1,29 % proti 0,66 %; $b=22$: 2,48 % proti 1,19 %);
- krok 1 podhodnocuje o 6–10 % (extrapolace pod $z=0{,}34$).

Čísla, která v kroku 1 neklesla, mají menší hazard, než odpovídá jejich $z$. Předpoklad „markovský jen v $z$“ tedy data
vyvracejí. Hodnota 9–10 % pro $H=40$ podložená není. Pozorovaná dolní mez je 7,87 % mezi $3\nmid n$ ($b=26$, $H=3$). Mezi všemi
$n$ je podíl menší, protože násobků 3 je nestabilních asi 1,2 % (T0001).

## Hypotéza H-0016 a předregistrovaný trend

`hypotheses/H-0016-U-positive-density.md` (`CONJECTURE`):
- (a) $U$ má kladnou dolní hustotu, tedy $\#U(X)=o(X)$ neplatí;
- (b) hazard prvního poklesu je funkcí relativního defektu.

Předpovědi pro budoucí tabulku (do $\ge1{,}3\cdot10^{10}$ pro $b=31$, do $\ge5{,}15\cdot10^{10}$ pro plný blok $b=33$), zapsané teď:
- $p_1(b)$ (podíl $F_1$, $3\nmid n$) ostře roste pro $b=30..33$;
- $p_1(31)\in[6{,}33;\,6{,}50]$ %, $p_1(32)\in[6{,}38;\,6{,}62]$ %, $p_1(33)\in[6{,}43;\,6{,}75]$ %;
- přírůstky $\overline\delta$ leží v $[0{,}17;\,0{,}21]$ na blok;
- směrodatná odchylka $\delta$ leží v $[0{,}77;\,0{,}84]$;
- Q1 platí i pro $b=31..33$ se stejnou křivkou $\varphi$ a tolerancí $[0{,}8;\,1{,}25]$.

Hustotu konečná tabulka nevyvrátí. Hypotézu (b) by oslabilo, kdyby $h/\varphi$ v nových blocích vyšlo mimo toleranci. Předpovědi
jsou zapsané před oponenturou. Ta ukázala, že (b) platí jen přibližně a jen ve středním pásmu (viz Oponentura); předpověď Q1
se týká jen tohoto pásma ($z\in[0{,}3;\,2{,}8]$ podle středů binů).

## Jak reprodukovat

Adresář `experiments/EXP-0021-T0058-tightness-hazard/`, tabulka `cost.bin` z EXP-0011 (4 GB, SHA-256 `3e0f0db5…7284`, regenerace
podle EXP-0011):
```
cc -O2 -Wall -o stats stats.c -lm
./stats cost.bin > stats.jsonl          # 21 s, 1 vlákno
python3 score.py stats.jsonl > score.txt
python3 q1.py stats.jsonl > q1.txt
python3 model.py stats.jsonl > model.txt
```

## Co ověřeno a co ne

- Ověřeno: Tvrzení 1 a 2 (elementární důkazy; Tvrzení 2 relativně ke KO Thm 2); konečné počty EXP-0021 (jedna implementace,
  sanity hodnoty souhlasí s R-0302, podíly $F_1$ souhlasí s R-0305 na všech blocích).
- Neověřeno: důkaz KO Thm 2 a Cor. 1 (jen znění); přesná hodnota $C_{avg}$ (v BIBLIOGRAPHY označena k přečtení znovu); model a H-0016 jsou
  heuristika.
- Oponentura proběhla (oddíl níže); všechna čísla EXP-0021 reprodukovala bajt po bajtu a nezávislým kódem na pěti blocích.

## Oponentura

Nezávislý red team (Claude, oddělený kontext), dvě fáze: `red-team/phase1.md` (naslepo, před čtením tohoto textu) a
`red-team/phase2.md` (nálezy). Kontrolní skripty jsou `red-team/check_jsonl.py` a `red-team/indep_check.py` s výstupy `.txt`.
**Verdikt: správně s opravami.**

Ověřeno:
- důkazy Tvrzení 1 (a)–(d) a Tvrzení 2 (správné a úplné), konstanty Tvrzení 3;
- $107\in F_1$ ($C(107)=16$, $C(321)=18$);
- `stats.c` znovu spuštěný dal bajtově shodný `stats.jsonl`, stejně tak `score.py`, `q1.py`, `model.py`;
- SHA-256 tabulky souhlasí;
- nezávislý skript v numpy na blocích 21, 25, 28, 29, 30 dal stejné počty, průměry, podíly $F_1$, $t_2$ a všechny jednotkové biny;
- vlastní DP pro $n\le20\,000$ dal 0 neshod;
- skripty se po předregistraci neměnily (prázdný `git diff` proti d894ec6 a 91881a1).

| # | závažnost | nález | oprava |
|---|---|---|---|
| 1 | needs fix | heuristika podaná jako fakt (Verdikt 5 tučně, oddíl pro středoškoláka: „asi desetina“, „ani většina“) | přepsáno jako model / H-0016; „desetina“ nahrazena pozorovanou dolní mezí 7,87 % |
| 2 | needs fix | „hazard závisí jen na $z$“ neplatí pro $z\le0$ (jemná mřížka: roste s velikostí 1,3–2×) | omezeno na střední pásmo, protidoklad uveden (Data, H-0016 (b)) |
| 3 | needs fix | části heuristiky „hustota < 1“ a „≈ 1/2“ nepodložené | vypuštěny; ponecháno jen „> 0“ |
| 4 | needs fix | „model nadhodnocuje o 10–15 %“ zavádějící; po krocích 1,8–2,1× | uvedeny poměry po krocích, „markovský v $z$“ označen za vyvrácený |
| 5 | needs fix | meta-tvrzení o nemožnosti nedokázaná, oddíl Překážka bez štítku; agregátní cesta nevyloučená | překážka zúžena na jmenované metody, štítky doplněny, agregátní cesta popsána |
| 6 | cosmetic | Q1 je interpolační test (ostrý v rychlosti posunu) | uvedeno |
| 7 | needs fix (malé) | buňka bloku 30 s poměrem 1,52 neuvedena | uvedena s vysvětlením |
| 8 | cosmetic | $z$ podle středu binu posunuté až o 0,3 | uvedeno; jemná mřížka z oponentury citována |
| 9 | cosmetic | text Q1 „nine points“, kód bere osm | poznámka v EXP-0021 (závazný je kód) |
| 10 | cosmetic | `stats.jsonl` popsán jako commitnutý, i když nebyl; pořadí běhu z gitu nedoložitelné | opraveno v EXP-0021; výstupy commitnuty |
| 11 | cosmetic | „3,1 → 6,3 %“ končí v částečném bloku 30; $T_{107}$ začíná na $b=12$ | bloky uvedeny |
| 12 | cosmetic | plný blok 33 potřebuje $N\ge5{,}15\cdot10^{10}$ | opraveno |
| 13 | cosmetic | „nové pozorování“ bez rešerše; průměr $\delta$ bez štítku; 8 bodů nemá společné $z$ | „nové“ vypuštěno; `OBSERVATION` doplněn; dokladem je Q1 |

Oponent navíc zmiňuje typ překážky „dva konzistentní modely funkce $C$“ (phase1.md (c)), který tento text nemá. Je to návrh
na další práci.

## Návrh dalšího kroku

Smyčka končí; pro záznam:
1. Tabulka do $5{,}15\cdot10^{10}$ (plán a schválení nutné; asi 50 GB) by otestovala H-0016 (předregistrováno výše).
2. Kvantitativní KO (mocninná úspora výjimečné množiny) by rozšířila Tvrzení 2 na $k\le c\log X$.
3. Hazard pro násobky 3 a součinové svědky, aby šel model zpřesnit.
4. Agregátní cesta (oddíl Překážka): rozdělení $C$ na dyadických blocích s rozlišením jedné hladiny.
5. Překážka typu „dva modely“ (phase1.md (c)): funkce $C'$ splňující všechny použité vstupy, jednou s $d(U')=0$, jednou s $d(U')>0$.
