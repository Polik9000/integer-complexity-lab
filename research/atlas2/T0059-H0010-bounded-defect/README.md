# T0059 · H-0010 pro omezený defekt: přesná konstanta jen z literatury

Zadání `…/loop/tasks/T0059.md`. Hypotéza [H-0010](../../../hypotheses/H-0010-weight-exponent-one.md): $s(n)\le2^{\delta(n)+3}$,
kde $s$ je trojkový ciferný součet a $\delta(n)=\|n\|-3\log_3n$. Navazuje na T0022 (H-0010 pro $\delta<43\delta(2)\approx4{,}61$,
ale za podmínky, že jsou správná prořezávací pravidla našich pokrytí z T0015/T0020) a na T0031/T0035 (Altmanova konstrukce
pokrytí čtená doslova).

## Proč by úspěch byl kvalitativně nový

T0022 dal mez $\log_2s-\delta\le2{,}39267$ pro $\delta<4{,}61$. Opíral se ale o pokrytí, která jsme spočítali vlastním programem
s prořezávacími pravidly, a ta pravidla nejsou dokázaná v literatuře (podmínka (A2)). Tady stavíme pokrytí přímo podle
důkazu Altmanovy věty, bez jakéhokoli prořezávání, které by nebylo dokázané. Výsledek tak stojí jen na literatuře a na konečném
výpočtu. Navíc dostaneme **přesné** supremum, ne jen horní mez: horní mez a skutečně dosažená hodnota se shodují. Vyloučeno je
tím, že by H-0010 (a dokonce mez $2{,}3918852$) selhala pro nějaké $n$ s $\delta(n)<3{,}96$.

## Výsledek

Značení: $N_2=2^{15}$, $N_3=2^{15}(3^{10}+1)=1\,934\,950\,400$, $N_4=2^{15}(3^{10}+1)(3^{20}+1)=6\,746\,754\,873\,363\,660\,800$ a
$$c_2=45\log_32-26=2{,}3918389107155\ldots,\quad c_3=5-61+3\log_3N_3=2{,}3918851552677\ldots,\quad c_4=6-122+3\log_3N_4=2{,}3918851560508\ldots$$

**Věta 1 (`PROVEN` za předpokladu `LITERATURE` (L1), (L2), kde tvrzení jsme přečetli doslova a důkazy nepřepočítali; konečný
výpočetní krok (C) `COMPUTATIONALLY VERIFIED` dvěma nezávislými implementacemi).** Pro všechna $n\ge1$ platí
- je-li $\delta(n)<3{,}96$, pak $\log_2s(n)-\delta(n)\le c_4$;
- je-li $\delta(n)<2{,}97$, pak $\log_2s(n)-\delta(n)\le c_3$;
- je-li $\delta(n)<1{,}98$, pak $\log_2s(n)-\delta(n)\le c_2$.

Meze jsou nejlepší možné a nabývají se v $N_4$, $N_3$, $N_2$ (i v $3^jN_k$). Stačí k tomu jen horní meze složitosti z výrazů:
$\|N_2\|\le30$, $\|N_3\|\le61$, $\|N_4\|\le122$. Výraz pro $N_4$ je certifikát
[`ATLAS2-T0059-N4-122.json`](../../../certificates/atlas2/ATLAS2-T0059-N4-122.json), který `certificates/verify.py` přijme
(upravenou kopii se 121 jedničkami odmítne). Z nich plyne $\delta(N_k)\le1{,}6082;\ 2{,}6082;\ 3{,}6082$ (tedy $N_k$ leží
v rozsahu), $s(N_k)=16,32,64$ a $\log_2s(N_k)-\delta(N_k)\ge c_k$.

Speciálně $s(n)\le2^{\delta(n)+2{,}3918852}<2^{\delta(n)+3}$ pro všechna $n$ s $\delta(n)<3{,}96$, tedy **H-0010 platí pro
$\delta<3{,}96$** a konstanta $2{,}39188515605\ldots$ je tam nejlepší možná.

Podmínky:
- (L1) Altman, *Integer complexity and well-ordering*, Michigan Math. J. 64 (2015), arXiv:1310.2894v2 (PDF SHA-256
  `fd855da5…1dfe`, přečteno znovu 25. 12.): Prop. 2.6, Thm 2.7, Def. 2.8, Thm 2.9 (= Altman–Zelinsky 2012 Thm 4.4),
  Prop. 4.2 (polynomy jsou multilineární s nezápornými celými koeficienty), Prop. 4.5 ($\|f(3^e)\|\le C+3\sum e_i$),
  Def. 4.6–4.8, Prop. 4.9(1) a **Thm 4.10 s konstrukcí z důkazu**. Důkazy jsme nepřepočítávali.
- (L2) Altman–Zelinsky 2012, Thm 1.6 (čísla s $\delta<1$), přes Lemma W1 z T0031: vůdci s $\delta<\alpha$ jsou $\le512$ nebo tvaru
  $3^j+1$ s $3^j<3/((1-\alpha)\ln3)$.
- (C) Konečný výpočet níže. Používá úplnou tabulku složitostí (dvě implementace: `algorithms/exact_table.py` a tabulka EXP-0011,
  na $[1,565\,258]$ bez rozdílu). Stavbu pokrytí i vyhodnocení máme ve dvou nezávislých implementacích: naše
  (`build_cover.py`, `bound.py`) a oponentury ([`red-team/reimpl/`](red-team/reimpl/)). Oponentura napsala vlastní kód přímo
  z textu článku, dřív než četla náš, a vyhodnocuje jinou metodou (větve a meze na krabicích). Množiny dvojic vyšly pro
  $k=2,3,4$ shodné (polynom v kanonickém tvaru i konstanta $C$) a suprema také.

Na prořezávacích pravidlech T0015/T0020 (podmínka (A2) z T0022) Věta 1 **nezávisí**.

**Důsledek 1 (R-0405).** Matematická implikace z Věty 1 a výrazu za 122 jedniček je `PROVEN` relativně k R-0404.
Rovnost $\|N_4\|=122$ plyne už z části pro $k=3$. Kdyby bylo $\|N_4\|\le121$, bylo by
$\delta(N_4)\le121-3\log_3N_4<2{,}61<2{,}97$ a $\log_2s(N_4)-\delta(N_4)>6-2{,}61=3{,}39>c_3$, což je spor.
**Registr podle B-6.** Horní mez $\le122$ je `COMPUTATIONALLY VERIFIED`. Pro přesnou hodnotu ponecháváme
`CONJECTURE`, protože chybí samostatný dolní certifikát přijatý kontrolorem s pevným tvrzením.
$N_4\approx6{,}7\cdot10^{18}$ leží daleko za tabulkou. $\|N_3\|=61$ je naproti tomu v úplné tabulce do $4\cdot10^9$ (R-0303).

**Důsledek 2** (štítek jako u Věty 1). H-0010 platí pro všechna $n<3^{62}\approx10^{29{,}6}$ a $s(n)\le2^{\delta(n)+2{,}3918852}$
pro všechna $n<3^{40}$. *Důkaz.* Je-li $\delta(n)<3{,}96$, jde o Větu 1. Jinak je $2^{\delta(n)+3}\ge2^{6{,}96}>124{,}4$, zatímco
$s(n)\le2(\lfloor\log_3n\rfloor+1)\le124$ pro $n<3^{62}$. Podobně $2^{3{,}96+c_4}>81{,}6$ a $s(n)\le80$ pro $n<3^{40}$. ∎
Dřívější R-0343 dávalo $3^{97}$, ale za podmínky (A2). Tato verze na (A2) nezávisí, a proto je kratší: $3{,}96<4{,}61$.

**Tvrzení 3 (`PROVEN`, elementární; dolní mez pro nejlepší konstantu v H-0010).** Pro $N_k=2^{15}\prod_{i=0}^{k-3}(3^{10\cdot2^i}+1)$
je $s(N_k)=2^{k+2}$ a $\|N_k\|\le30\cdot2^{k-2}+k-2$. Tedy
$\log_2s(N_k)-\delta(N_k)\ge c_2+3\log_3\frac{1-3^{-10\cdot2^{k-2}}}{1-3^{-10}}$, a to roste k
$c_\infty=c_2-3\log_3(1-3^{-10})=2{,}3918851560508589910\ldots$, zatímco $\delta(N_k)\to\infty$. Žádná konstanta
$c<c_\infty$ proto nesplňuje $s(n)\le2^{\delta(n)+c}$ pro všechna $n$. $c_\infty$ převyšuje $c_4$ jen o $2{,}2\cdot10^{-19}$.
*Důkaz.* $\prod_{i<k-2}(1+3^{10\cdot2^i})=\sum_{m<2^{k-2}}3^{10m}$ a $2^{15}<3^{10}$, takže se posunuté kopie $2^{15}$ ve trojkovém
zápisu nepřekrývají a $s=16\cdot2^{k-2}$. Výraz $2^{15}$ má 30 jedniček a $3^{10\cdot2^i}+1$ má $30\cdot2^i+1$. Zbytek je
součet geometrické řady. Z původní ciferné meze $s(n)\le2^{\delta(n)/\delta(2)}$ pak
$\delta(N_k)\ge(k+2)\delta(2)\to\infty$. Roste odvozená dolní mez. Rovnost pro všechna $k$
ani monotonii skutečných hodnot $\log_2s(N_k)-\delta(N_k)$ zde nepotřebujeme. ∎

## Důkaz Věty 1

**Krok 1 (na vůdce).** Podle Prop. 2.6 je každé $n$ s $\delta(n)<r$ tvaru $3^jm$, kde $m\in B_r$ je vůdce a $\delta(m)=\delta(n)$.
Protože $s(3^jm)=s(m)$, stačí Větu 1 dokázat pro vůdce.

**Krok 2 (pokrytí).** Pro $\alpha=99/100$ a $k\in\{2,3,4\}$ postavíme $S_{k,\alpha}$ přesně podle důkazu Thm 4.10, body (1)–(5)
(text je doslova v T0035 a v `build_cover.py`). Podle Thm 4.10 je každý vůdce $N$ s $\delta(N)<k\alpha$ efektivně
3-reprezentován nějakou dvojicí $(f,C)\in S_{k,\alpha}$: $N=f(3^{e_1},\dots,3^{e_d})$ a $\|N\|=C+3\sum e_i$, tedy
$\delta(N)=\delta_{f,C}(e):=C+3\sum e_i-3\log_3f(3^e)$.
- $B_{0{,}99}$ (20 vůdců): 2, 3, 4, 5, 7, 8, 10, 14, 16, 19, 20, 28, 32, 40, 64, 82, 128, 244, 256, 512. Číslo 13 tam není, protože
  $\delta(13)=0{,}9958$.
- $T_{0{,}99}$ (71 čísel $\le271$) podle Def. 2.8.
- Pevná $b$: pro úrovně 2 a 3 jen $b=1$, pro úroveň 4 $b\in\{1,6\}$ (pevná čísla s $\|b\|<k\alpha+3\log_32$).
- Porovnání $\delta<\alpha$ a podmínka velikosti v $T_\alpha$ se počítají v celých číslech ($\alpha=p/q$).
- Tyto tři množiny kontroluje přímo `tests/test_t0059_cover_sets.py`: druhý výpočet z definic s vlastní tabulkou složitostí.
- Duplicitní polynomy (stejné až na přejmenování proměnných) si necháváme jen s nejmenším $C$. *Proč to smí.* Mějme
  $C'>C$. Podle Prop. 4.5 je $\|f(3^e)\|\le C+3\sum e<C'+3\sum e$, takže $(f,C')$ efektivně nereprezentuje nic. Další operace
  závisí jen na polynomu a k $C$ přičítají, takže totéž platí pro každého potomka $(f,C')$.

**Krok 3 (prořezání, `PROVEN`, elementární).** Nechť $\delta_{\min}(f,C)=C-3\log_3f(1,\dots,1)$ je minimum funkce $\delta_{f,C}$
(ta roste v každé proměnné, krok 4). Dvojici s $f(1,\dots,1)\ge3$ a $\delta_{\min}\ge k\alpha$ lze vynechat i se vším, co z ní
konstrukce vyrobí. Platí totiž:
- $\delta_{\min}(g)\ge0$ pro každou dvojici (Prop. 4.5 v bodě $e=0$ a $\|m\|\ge3\log_3m$) a $\delta(v)\ge0$;
- $\delta_{\min}(f\otimes g)=\delta_{\min}(f)+\delta_{\min}(g)$;
- $\delta_{\min}(vh)=\delta_{\min}(h)+\delta(v)$;
- $\delta_{\min}(f\otimes x+b)-\delta_{\min}(f)=\|b\|-3\log_3(1+b/f(1))>0$ pro $f(1)\ge3$ a pevné $b$. Pro $b=1$ je to
  $\ge1-3\log_3(4/3)>0$, pro $b\ge2$ plyne kladnost z $\|b\|\ge3\log_3b>3\log_3(1+b/3)$;
- potomci mají v bodě $(1,\dots,1)$ zase hodnotu $\ge3$.

Cyklus součinů (úrovně $\ge3$) navíc končí, jakmile $\delta_{\min}(f)+\delta_{\min}(g)\ge k\alpha$. Součet je přesný, protože
$\delta_{\min}$ je při $\otimes$ aditivní. Hodnotu $<3$ v $(1,\dots,1)$ mají jen dvojice $(1,1)$, $(2,2)$ a $(x+1,2)$, a ty mají
$\delta_{\min}\le1$. Pro $k\alpha>2$ (to program kontroluje) tak řez nikdy nevynechá součin, na který se prořezávací pravidlo
nevztahuje.

Přepínač `--no-prune` vypne prořezávání v `add()`, řez v cyklu součinů zůstává. Výsledné množiny jsou s ním i bez něj
bajt po bajtu stejné. Neprořezaná mezivýsledková úroveň má pro $k=3$ 74 068 dvojic. Pro $k=4$ má úroveň 4 celkem 7 879 029
dvojic (207 s) a výsledek je opět 1 346 459 dvojic se SHA-256 `746748c9…816b`. Oponentura nezávisle postavila $S_3$ doslova bez
jakéhokoli řezu: 2 251 a 632 613 dvojic, po filtraci totéž, 31 561. $S_4$ postavila doslova s filtrací na konci a s přesným
odhadem poklesu $\delta_{\min}$ a vyšlo jí totéž, 1 346 459. Menší pokrytí s prořezáním na $i\alpha$ v každé úrovni
(28 797 a 1 149 312 dvojic) dávají stejná suprema.

**Krok 4 (mez na oblasti, `PROVEN`; Lean `lin_pow_mono`, `s_two_terms`, `s_sum_terms`).** Pro dvojici $(f,C)$ s $d$ proměnnými
a řez $E\ge0$ rozdělme $\mathbb N^d$ na oblasti: množina $L$ „velkých“ proměnných ($e_i\ge E+1$) a pevné hodnoty $0..E$
ostatních. Na oblasti platí:
- $s(f(3^e))\le\sum_{S\subseteq L}s(P_S)$, kde $f=\sum_Sx_L^SP_S(x_{\text{malé}})$, ze subaditivity $s$ a $s(3a)=s(a)$;
- $\delta_{f,C}(e)\ge\delta_{f,C}(\text{malé},E+1,\dots,E+1)$, protože pro $f=A x_i+B$ (s $A,B\ge0$ podle Prop. 4.2) platí
  $f(3^{m+j})\le3^jf(3^m)$.

Oblasti, kde je dolní mez defektu $\ge k\alpha$, neobsahují žádné číslo s defektem $<k\alpha$ a vynechají se. Výpočet bere
rezervu $10^{-9}$ v bezpečném směru. Pro $L=\emptyset$ je oblast jediný bod a obě veličiny jsou přesné. Každé $E$ dává platnou
mez, bereme nejmenší z rozvrhu $E\in\{0,1,2,3,5,8,12,16,20,24\}$.

**Krok 5 (výpočet, `COMPUTATIONALLY VERIFIED`).** `bound.py` vrací pro každou dvojici horní mez $U_P$ a největší dosaženou bodovou
hodnotu $A_P$ v krabici $[0,E]^d$. Bod se do $A_P$ počítá jen při $\delta_{f,C}(e)<k\alpha-10^{-9}$. Pro všechny tři úrovně je
$\max_PU_P=\max_PA_P$:

| $k$ | rozsah | dvojic | $\max U_P=\max A_P$ | kde | čas |
|---|---|---:|---|---|---:|
| 2 | $\delta<1{,}98$ | 628 | 2,391838910716 | $2^{15}$ | < 1 s |
| 3 | $\delta<2{,}97$ | 31 561 | 2,391885155268 | $2^{15}(3^{10}+1)$, $e=9$ | 1 s |
| 4 | $\delta<3{,}96$ | 1 346 459 | 2,391885156051 | $2^{15}(3^{10}+1)(3^{20}+1)$, $e=(9,19)$ | 109 s |

Dvojice, jejichž mez je v plovoucí čárce do $10^{-6}$ od maxima (2, 5 a 53), jsme přepočítali v 60místné desetinné
aritmetice s řezem $E+4$ a s přesným testem $\delta_{f,C}(e)<k\alpha$. Maxima jsou vždy v jediném bodě a globální maximum se
rovná $c_k$ ve všech vypsaných číslicích ($c_4=2{,}39188515605085899081691615494\ldots$).

Druhá implementace (oponentura, `red-team/reimpl/bnb.py` a `verify.py`) dělí krabice $\prod[l_i,h_i]$ (i nekonečné) metodou větví
a mezí. Dává tytéž hodnoty. Při pevném prahu $A-10^{-10}$ je největší mez odříznutého listu pro $k=4$ rovna
$2{,}391885155529<A-10^{-10}$. Všechny body nad prahem jsou $3^jN_k$ a v 60místné aritmetice mají hodnotu $c_k$.

**Krok 6 (rovnost).** Dosažená hodnota $A_P$ v bodě $e$ je dolní mez pro skutečné $\log_2s(N)-\delta(N)$, protože podle Prop. 4.9(1)
je $\delta(N)\le\delta_{f,C}(e)<k\alpha$. Pro $N_k$ to jsou přímo výrazy s 30, 61 a 122 jedničkami (výše). Horní mez je rovna
dolní, takže supremum je přesně $c_k$ a nabývá se. ∎

## Porovnání s tabulkou

Podle R-0303 (tabulka do $4\cdot10^9$, T0017, T0022) je maximum $\log_2s-\delta$ rovno $2{,}391885$ v $n=1\,934\,950\,400=N_3$.
To je přesně $c_3$: pro $\delta<2{,}97$ tabulka maximum už obsahuje. Oponentura prošla tabulku EXP-0011 do $4\cdot10^8$:
maximum je tam $c_2$ (v $2^{15}\cdot3^j$) a žádné $n$ nemá hodnotu nad $c_2$, což s Větou 1 souhlasí. Pro $\delta<3{,}96$ je
supremum o $7{,}8\cdot10^{-10}$ větší než $c_3$ a nabývá se až v $N_4\approx6{,}7\cdot10^{18}$. Rodina $N_k$ z Tvrzení 3
přidává s každým činitelem defekt skoro 1 a hodnotu $3\log_3(1+3^{-10\cdot2^{k-3}})$. Dolní meze tak rostou k
$c_\infty\approx2{,}39188515605$, daleko pod 3.

## Kontroly

- **Pokrytí proti tabulce** (`cover_check.py`, $X=10^7$): každý vůdce $N\le10^7$ s $\delta(N)<k\alpha$, včetně $N=1$, je
  efektivně 3-reprezentován nějakou dvojicí naší množiny. Pro $k=2$ to je 970 vůdců, pro $k=3$ 22 855 a pro $k=4$ 290 338,
  a ani jeden nechybí (běhy asi 4, 4 a 7 min). Oponentura totéž ověřila vlastním programem v C do $4\cdot10^8$: 1 277,
  41 794 a 815 238 vůdců, nikdo nechybí. Na chyby v $T_\alpha$, v prvku 244 množiny $B_\alpha$ a v pevném $b=6$ úrovně 4 je ale
  tahle kontrola slepá: oponentura je jednotlivě odebrala a do $4\cdot10^8$ nezmizel žádný vůdce. Tyto části proto kontroluje
  přímo `tests/test_t0059_cover_sets.py` a obě implementace se v nich shodují.
- **Druhá stavba a druhý vyhodnocovač** (oponentura, `red-team/reimpl/`): viz (C) a krok 5.
- **Třetí vyhodnocovač** (`xcheck_t0022.py`): mez z T0022 (`cover_weight2.pair_bound`). Rozvoj polynomu je stejný algoritmus
  (`ldp.t_poly`), kód mezí je jiný, bez omezení defektu a s $E\le10$. Na týchž souborech dává 2,391838910716 (shoda),
  2,391890293590 a 2,391895431912. Bez omezení defektu a s hrubšími řezy musí vycházet $\ge c_k$, a vychází. Potvrzuje tedy
  mez $<2{,}3919$, přesnost $c_k$ ne.
- Stavba je deterministická. SHA-256 souborů pokrytí: $S_2$ `fe5c570d…3d27` (7 196 B), $S_3$ `8b639ef1…3f36`
  (582 108 B), $S_4$ `746748c9…816b` (35 456 774 B, necommitujeme). Oponentura je nezávisle reprodukovala.

## Co ověřeno a co ne

- Ověřeno: Věta 1 za podmínek (L1), (L2). Stavba pokrytí i vyhodnocení horní a dolní meze jsou ve dvou nezávislých
  implementacích se shodnými výsledky. Třetí vyhodnocovač potvrzuje horní mez $<2{,}3919$. Výpočetní krok tedy pokládáme
  za spolehlivý.
- Neověřeno: důkazy Altmanových vět (čteny, ne odvozeny). Dolní mez $\|N_4\|\ge122$ nemá certifikát podle B-6.
- $k=5$ jsme nepočítali. Pro $\alpha=0{,}93$ ($\delta<4{,}65$, tedy víc než 4,61 z T0022) dává `build_cover.py 5 93 100 … --count`
  2 430 171 dvojic jiného typu a 201 466 589 kandidátních součinů. Součiny jsou počítané před deduplikací a po řezu
  $\delta_{\min}$, takže jde o horní odhad, ne o velikost $S_5$. V Pythonu se to do rozpočtu nevejde, potřeba by byla
  implementace v C s předběžným odhadem součinů. Pro $\alpha=0{,}99$ zabrala samotná úroveň 4 jako mezikrok přes 4 GB paměti
  a běh jsme ukončili (neúspěšný pokus, zapsaný i v RESEARCH_LOG).
- Rozsah $\delta<3{,}96$ není $\delta<4$: každé $\alpha<1$ dává jen $4\alpha<4$. Celé $\delta<4$ by potřebovalo limitní argument
  přes $\alpha\to1$, kde rostou $B_\alpha$ i $T_\alpha$.
- Asymptotická H-0010 ($\delta\to\infty$) zůstává otevřená. Věta 1 o ní nic neříká, Tvrzení 3 jen ukazuje, že konstanta
  nemůže klesnout pod $c_\infty$.

## Oponentura

Tři posudky, každý s nezávislým ověřovatelem: nezávislá reimplementace, kontrola důkazu proti zdroji a audit kódu.
Žádná věcná chyba se nenašla. Opravili jsme hlavně tvrzení o důkazech a jejich štítky: věta o „druhé stavbě“, která v době
zápisu neexistovala, chybějící štítky, Důsledek 1 podle B-6, $\delta(13)$, $n=1$ v `cover_check.py` a slepá místa kontroly
pokrytí. Podrobnosti jsou v [`red-team/README.md`](red-team/README.md).

## Lean

`lean/IntegerComplexity/Atlas2/DefectMono.lean`:
- `lin_pow_mono`: $A\cdot3^{m+j}+B\le3^j(A\cdot3^m+B)$, tedy celočíselná monotonie $\delta_{f,C}$;
- `s_two_terms`: $s(P_1 3^e+P_0)\le s(P_1)+s(P_0)$.

Spolu s `s_sum_terms` (Weight.lean, T0035) jde o kombinatorickou část kroku 4. Axiomy: `lin_pow_mono` [propext,
Classical.choice, Quot.sound], `s_two_terms` [propext, Quot.sound]. Bez `sorry` a bez `native_decide`. Stavba pokrytí a výpočet
formalizované nejsou.

## Reprodukce

```
cd research/atlas2/T0059-H0010-bounded-defect
python3 build_cover.py 2 99 100 S2.txt --cross /path/to/cost.bin   # < 1 s; tabulka EXP-0011 jen pro křížovou kontrolu
python3 build_cover.py 3 99 100 S3.txt                              # 2 s
python3 build_cover.py 4 99 100 S4.txt                              # asi 100 s, < 1 GB
python3 build_cover.py 4 99 100 S4np.txt --no-prune                 # 207 s, výsledek totožný s S4.txt
python3 bound.py S2.txt 198 100 2.0 24                              # < 1 s
python3 bound.py S3.txt 297 100 2.0 24                              # 1 s
python3 bound.py S4.txt 396 100 2.0 24                              # 110 s
python3 xcheck_t0022.py S4.txt                                      # 75 s
python3 cover_check.py S4.txt 4 99 100 /path/to/cost.bin 10000000   # 7 min
python3 build_cover.py 5 93 100 S5.txt --count                      # odhad pro S_5 (asi 8 min, 1 GB)
python3 -m pytest -q ../../../tests/test_t0059_cover_sets.py        # B, T a pevná b proti druhému výpočtu
python3 ../../../certificates/verify.py ../../../certificates/atlas2/ATLAS2-T0059-N4-122.json
```
Druhá implementace se spouští z prázdného adresáře:
`ICL_COST_BIN=/path/to/cost.bin PYTHONPATH=…/red-team/reimpl python3 …/cover.py 4 litcut`, potom `bnb.py 4 litcut` a
`verify.py 4 litcut 1e-10` (k=4 asi 3 min). Výstupy `bound.py` a `cover_check.py` jsou v `out/`. Python 3.13, jeden CPU,
bez dalších knihoven (druhá implementace potřebuje numpy).
