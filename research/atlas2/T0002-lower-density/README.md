# T0002 · Kladná dolní hustota nestabilních čísel? Přesné no-go pro známé metody

Atlas II, stopa A. Úkol `…/loop/tasks/T0002.md`, výsledek `…/loop/results/T0002.md`. Navazuje na
[T0001](../T0001-density-base/README.md) (značení, Tvrzení 1–3) a [EXP-0011](../../../experiments/EXP-0011-unstable-density-4e9/README.md).

## Shrnutí

Kladnou dolní hustotu ani nulovou horní hustotu nedokazujeme. Dokazujeme, proč to nejde žádnou metodou, která
dolní meze $C$ odvozuje z pevné úrovně defektu (to jsou všechny metody, které dávají přesné hodnoty $C$ na nekonečných
množinách: klasifikace nízkodefektních čísel a afinní rekurence věty E). Takové certifikáty pokryjí do $X$ jen
$O_s((\log X)^{\lfloor s\rfloor+1})$ čísel, a to **v obou směrech** (nestabilita i stabilita).

## 1. Úroveň defektu a co certifikuje

$A_s=\{m:\delta(m)<s\}$. Certifikát nestability čísla $n$ je dvojice: horní mez $C(3^jn)\le u$ (výraz) a dolní mez
$C(n)>u-3j$. Říkáme, že je **úrovně $s$**, když dolní mez pochází z informace o $A_s$: buď $n\in A_s$ a $C(n)$ je známo
z klasifikace $A_s$, nebo $n\notin A_s$ a použije se $C(n)\ge3\log_3n+s$. Certifikát stability úrovně $s$ je
$\delta(3^jn)<s$ spolu s větou, že prvky $A_s$ až na známé výjimky jsou stabilní (např. Altman A45 Thm 9(2) pro
$s=\delta(107)$), a s přesnými hodnotami $L_0,\dots,L_j$.

**Lemma A (PROVEN).** Každé $n$ s certifikátem nestability nebo stability úrovně $s$ splňuje $\delta_{st}(n)<s$,
kde $\delta_{st}(n)=C_*(n)-3\log_3n$.

*Důkaz.* Nestabilita: je-li $n\notin A_s$, pak $u-3j<C(n)$ a zároveň $u-3j<3\log_3n+s$ musí platit, jinak by
dolní mez $3\log_3n+s$ nestačila; tedy $C_*(n)\le L_j(n)\le u-3j<3\log_3n+s$. Je-li $n\in A_s$, pak
$\delta_{st}(n)\le\delta(n)<s$. Stabilita: $\delta_{st}(n)\le\delta(3^jn)<s$. ∎

**Lemma B (PROVEN, s odkazem).** Pro pevné $s$ je $\#\{n\le X:\delta_{st}(n)<s\}=O_s((\log X)^{\lfloor s\rfloor+1})$.

*Důkaz.* (i) Pro $m=3^{K(n)}n$ je $\delta(m)=\delta_{st}(n)$. Důkaz Lemmatu 2.2 rukopisu (PR #30, `main.tex`,
„First attainment“) používá z předpokladu jen $\delta(m)\le D$ a první dosažení minima v $K$; dává tedy
$K(n)\le V(\delta_{st}(n))\le V(s)$ s $V$ z rovnice (7) rukopisu. (ii) Zobrazení $n\mapsto m$ je prosté pro pevné $K$
a $m\le3^{V(s)}X$, $m\in A_s$. (iii) Podle věty o konečném pokrytí (Altman–Zelinsky 2012 a Altman 2015, jak je shrnuje
Altman–Arias de Reyna v6, §1.2, s. 5: konečná množina nízkodefektních polynomů stupně $\le s$, každé $m$ s
$\delta(m)\le s$ je $f(3^{n_1},\dots,3^{n_d})3^{n_{d+1}}$; `LITERATURE`) je
$\#(A_s\cap[1,Y])\le|T_s|(\log_3Y+1)^{\lfloor s\rfloor+1}$, protože každý exponent je nejvýš $\log_3Y$.
Sečtením přes $K\le V(s)$ plyne tvrzení. ∎

**Důsledek C (PROVEN).** Pro každé pevné $s$ mají čísla, jejichž stabilitu nebo nestabilitu lze rozhodnout
certifikátem úrovně $s$, hustotu 0. Důkaz kladné dolní hustoty $U$ (nebo kladné dolní hustoty stabilních čísel,
tj. $\overline d(U)<1$) proto potřebuje úroveň $s=s(X)\to\infty$, tedy dolní meze $C$ pro čísla neomezeného defektu.
Známé dolní meze tohoto druhu jsou jen počítací a platí „pro skoro všechna $n$“ s mezí závislou jen na velikosti
(např. Konyagin–Oganesyan 2026, Thm 2, podle BIBLIOGRAPHY.md ◐); ty by musely odlišit $C(n)$ od $C_*(n)$, tedy
typicky určit $C(n)$ s chybou menší než 1 (u 95 % pozorovaně nestabilních je $\Delta_H=1$, T0001 §3), zatímco
dnešní rozpětí konstant v $C(n)\sim c\log_3n$ je řádu $0{,}4\log_3n$.

**Věta E nepomůže ani spočetným sjednocením.** Afinní rekurence (Prop. 3.2 rukopisu) dokazuje $C(a3^k+b)=3k+F(a,b)$
přes separační lemma s úrovní $D+H$, $D=C(a)+C(b)$; je to certifikát úrovně $D+H$. Každá rodina leží v
$\{\delta_{st}<D+H+O(1)\}$ a sjednocení rodin s omezeným $D$ je polylogaritmické (Lemma B). Rodiny s rostoucím $D$
mají práh $k_0$ polynomiální v $2^{(D+H)/e}$, tj. v $(ab)^{c}$ s $c\approx20$ (podmínka šířky (9)), takže do $X$
přispějí jen dvojice $(a,b)$ s $ab\le(\log X)^{1/c}$.

## 2. Co je o počtu $\#U(X)$ rigorózně známo

$\#U(X)\gg\log X$ (jedna rodina věty E nebo $107(3^k+1)$ přes Altman–Arias de Reyna v6, Cor. 5.4/5.5, deduktivně
rukopis §1.1). Mezi $\log X$ a $X$ žádnou rigorózní mez neznáme. Vícerozměrné rodiny $x\prod(3^{k_i}+1)$ by
mohly dát $(\log X)^r$, ale výjimečná množina substanciálních polynomů je v v6 malá jen ve smyslu ordinálního typu
(Prop. 4.3, s. 22 PDF); silnější verzi autoři slibují v práci [9]. Z toho počet nevyplývá.

## 3. Empirická struktura (EXP-0011, OBSERVATION)

Pravděpodobnost poklesu v kroku 1 (3 ∤ n) při **pevném** defektu $\delta$ s velikostí čísla klesá: nestabilní
jsou hlavně čísla nezvykle drahá na svou velikost. Po standardizaci $z=(\delta-\mu_b)/\sigma_b$ v bloku se křivky
pro $b\ge22$ (tabulka $4\cdot10^9$) téměř kryjí ve všech třídách, menší bloky leží pod nimi jen pro $z\le0{,}5$.
Podíl s $d_1>0$ v %:

| $z$ \ $b$ | 14 | 18 | 22 | 26 | 28 | 29 |
|---|---:|---:|---:|---:|---:|---:|
| $[-0{,}5;0)$ | – | 0,58 | 0,91 | 1,57 | 1,64 | 1,58 |
| $[0;0{,}5)$ | 1,18 | 1,98 | 2,46 | 3,77 | 3,87 | 3,31 |
| $[0{,}5;1)$ | – | 4,23 | 6,65 | 8,14 | 7,81 | 6,86 |
| $[1;1{,}5)$ | – | 14,31 | 13,55 | 16,30 | 15,92 | 17,64 |
| $[1{,}5;2)$ | – | 27,01 | 28,73 | 28,73 | 29,06 | 29,91 |
| $[2;2{,}5)$ | – | 41,81 | 49,26 | 45,18 | 42,32 | 45,53 |
| $[2{,}5;3)$ | – | – | 61,41 | 60,77 | 67,35 | 66,90 |

(Třídy defektu mají šířku 0,25, tj. asi 0,32 σ, odtud kolísání.) Průměr defektu v bloku roste o 0,20 na zdvojnásobení
(3,845 při $b=14$, 6,977 při $b=29$), směrodatná odchylka jen málo (0,740 → 0,788). Program `bydefect.c`
(binární přesnost stačí, jde o statistiku, ne o prahová rozhodnutí).

**Heuristika s pojmenovanou mezerou.** Má-li rozdělení $z$ limitní tvar a podmíněná pravděpodobnost $F_X(z)$ limitu
$F_\infty(z)$, pak podíl s $d_1>0$ konverguje k $\int F_\infty\,d\Phi_\infty\in(0,1)$ a $U$ by mělo kladnou hustotu
menší než 1 (Tvrzení 1 z T0001: hustota 1 by navíc vyžadovala $K\to\infty$ ve smyslu hustoty). Data do $2^{30}$ jsou
s tím v souladu ($F_X$ se pro $b\ge22$ zdá ustálená, $\sigma_b$ roste pomalu). **Mezera:** ani limitní tvar rozdělení
defektu, ani existence $F_\infty$ nejsou známy a obojí je mimo dosah dnešních metod (Důsledek C).

## Co není ukázáno

Žádná hustota. Lemma A–B a Důsledek C se týkají jen certifikátů úrovně $s$; jiné, dosud neznámé dolní meze vylučovány
nejsou.
