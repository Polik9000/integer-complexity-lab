# T0002 · Kladná dolní hustota nestabilních čísel? Přesné no-go pro známé metody

Atlas II, stopa A. Úkol `…/loop/tasks/T0002.md`, výsledek `…/loop/results/T0002.md`. Navazuje na
[T0001](../T0001-density-base/README.md) (značení, Tvrzení 1–3) a [EXP-0011](../../../experiments/EXP-0011-unstable-density-4e9/README.md).

## Shrnutí

Kladnou dolní hustotu ani nulovou horní hustotu nedokazujeme. Dokazujeme, proč to nejde žádnou metodou, která
dolní meze $C$ odvozuje z pevné úrovně defektu (to jsou všechny metody, které dávají přesné hodnoty $C$ na nekonečných
množinách: klasifikace nízkodefektních čísel a afinní rekurence věty E). Takové certifikáty pokryjí do $X$ jen
$O_s((\log X)^{\lfloor s\rfloor+1})$ čísel, a to **v obou směrech** (nestabilita i stabilita).

## 1. Úroveň certifikátu a co certifikuje

Certifikát nestability čísla $n$ je trojice $(j,u,L)$: výraz dokazující $C(3^jn)\le u$, důkaz dolní meze $C(n)\ge L$
a nerovnost $u-3j<L$. Jeho **úroveň** je $\lambda=L-3\log_3n$, tj. defekt, který dolní mez zaručuje. Certifikát
stability je soubor dolních mezí $C(3^jn)\ge L_j$ pro všechna $j\ge1$ s $L_j-3j\ge C(n)$ (a horní mez $C(n)$);
jeho úroveň je $\inf_j(L_j-3j)-3\log_3n$.

**Lemma A (PROVEN, elementární).** Certifikát nestability úrovně $\lambda$ existuje jen pro $n$ s
$\delta_{st}(n)<\lambda$; certifikát stability úrovně $\lambda$ jen pro $n$ s $\delta_{st}(n)\le\lambda$.

*Důkaz.* $C_*(n)\le L_j(n)\le u-3j<L$, tedy $\delta_{st}(n)<L-3\log_3n$. U stability je $C_*(n)=C(n)\le L_j-3j$ pro
všechna $j$. ∎

Úroveň je omezená pro všechny známé metody, které dávají dolní meze na nekonečných množinách: klasifikace čísel
s $\delta<s$ nízkodefektními polynomy (Altman–Zelinsky, Altman) dává pro $m\notin A_s$ jen $C(m)\ge3\log_3m+s$
a pro $m\in A_s$ přesnou hodnotu, tedy úroveň $<s$ (u $m\in A_s$ je zaručený defekt $\delta(m)<s$); afinní rekurence
věty E (Prop. 3.2 rukopisu) určuje $C(a3^k+b)$ přes separační lemma pro čísla s defektem nejvýš $D=C(a)+C(b)$, takže
zaručený defekt je $<D$; Altmanova Thm 9(2) je certifikát stability úrovně $<\delta(107)$. *Poznámka (bez úplného
důkazu):* řetězení s triviálními nerovnostmi $C(n)\ge C(m)-c$, kde $m$ vznikne z $n$ operacemi s konstantami ceny $c$
(např. $C(n)\ge C(3n)-3$, $C(n)\ge C(n+1)-1$), úroveň nad $s$ nezvedne, protože $3\log_3m\le3\log_3n+c$ pro $n\ge3$.

**Lemma B (PROVEN, s odkazem).** Pro pevné $s$ je $\#\{n\le X:\delta_{st}(n)<s\}=O_s((\log X)^{\lfloor s\rfloor+1})$.

*Důkaz.* (i) Pro $n\ne1$ a $m=3^{K(n)}n$ je $\delta(m)=\delta_{st}(n)$. Důkaz Lemmatu 2.2 rukopisu (PR #30, `main.tex`,
„First attainment“) používá v případě $m>3$ z předpokladu jen $\delta(m)\le D$ (počet terminálních činitelů, jejich
defekty a valuace) a první dosažení minima v $K$; dává tedy $K(n)\le V(\delta_{st}(n))\le V(s)$ s neklesající
funkcí $V$ z rovnice (7) rukopisu. Výjimka $n=1$ ($m=3$, $\delta_{st}(1)=0$, $K(1)=1>V(0)=0$) je nutná:
rukopis tento případ řeší přes $\delta(1)=1$. (ii) Zobrazení $n\mapsto m$ je pro pevné $K$ prosté, $m\le3^{V(s)}X$,
$m\in A_s$. (iii) Podle věty o konečném pokrytí (Altman–Zelinsky 2012 a Altman 2015, jak je shrnuje Altman–Arias
de Reyna v6, §1.2, s. 5: konečná množina $T_s$ nízkodefektních polynomů stupně $\le s$, každé $m$ s $\delta(m)\le s$ je
$f(3^{n_1},\dots,3^{n_d})3^{n_{d+1}}$; `LITERATURE`) a z $f(3^{n_1},\dots)\ge3^{n_1+\dots+n_d}$ (nezáporné koeficienty,
nenulový vedoucí, Prop. 2.15 tamtéž) je $\#(A_s\cap[1,Y])\le|T_s|(\log_3Y+1)^{\lfloor s\rfloor+1}$. Sečtením přes
$K\le V(s)$ plyne tvrzení. ∎

**Důsledek C (PROVEN).** Pro každé pevné $s$ mají čísla, jejichž stabilitu nebo nestabilitu lze rozhodnout
certifikátem úrovně $\le s$, hustotu 0. Důkaz kladné dolní hustoty $U$ (nebo kladné dolní hustoty stabilních čísel,
tj. $\overline d(U)<1$) proto potřebuje úroveň $s=s(X)\to\infty$, tedy dolní meze $C$ pro čísla neomezeného defektu.
Známé dolní meze tohoto druhu jsou jen počítací a platí „pro skoro všechna $n$“ s mezí závislou jen na velikosti
(např. Konyagin–Oganesyan 2026, Thm 2, podle BIBLIOGRAPHY.md ◐); ty by musely odlišit $C(n)$ od $C_*(n)$, tedy
typicky určit $C(n)$ s chybou menší než 1 (u 95 % pozorovaně nestabilních je $\Delta_H=1$, T0001 §3), zatímco
dnešní rozpětí konstant v $C(n)\sim c\log_3n$ je řádu $0{,}4\log_3n$.

**Důsledek C′ (PROVEN s odkazem; doplněno po předběžných požadavcích recenze T0001).** Každý certifikát, jehož dolní mez
pro $C(n)$ je přesná hodnota z afinní rekurence doložená **přes separační lemma při splněné podmínce šířky**, tj. pro
$n=N=a3^k+b$ s $k>2M(\Lambda)$ a $\Lambda\ge\delta(N)$ (tak je tomu v Prop. 3.2 rukopisu i ve Větě A z T0003), pro nějakou
rodinu **s libovolnými $a,b$**, splňuje $\delta(n)<e(\log_2\log_3n-1)$. *(Upřesněno po recenzi T0002, O1: vzorec
$C(N)=3k+F(a,b)$ často platí mnohem dřív a jde doložit i jinak, např. tabulkou; takové certifikáty C′ nepokrývá.)* Množina takto certifikovatelných čísel má proto hustotu 0
(Konyagin–Oganesyan 2026, Thm 2: skoro všechna $n$ mají $\delta(n)>0{,}06\log_3n$; `LITERATURE`, znění ověřeno ve zdroji,
důkaz ne). To platí i pro spočetné sjednocení rodin s neomezenou úrovní.

*Důkaz.* Separační lemma (Lemma 3.1 rukopisu, Lemma S v T0003) je jediné místo, kde rekurence dostává dolní mez, a potřebuje
$k>2M(D)$ s $D\ge\delta(N)$ (podmínka šířky (9), v rukopisu s $D=C(a)+C(b)$, ve Větě A s $\Lambda$). Protože $M$ je
neklesající a $N\ge3^k$, je $\log_3N\ge k>2M(\delta(N))\ge2^{\delta(N)/e+1}$. ∎

**Vymezení třídy metod (požadavek 1).** Úrovně známých nekonečných metod: (a) klasifikace $A_s$ nízkodefektními polynomy
(Altman–Zelinsky, Altman) s pevným $s$: úroveň $<s$, Lemma A–B; (b) afinní rekurence věty E a všechny její varianty,
jednotlivě i sjednoceně: Důsledek C′; (c) Altman A45 Thm 9(2): certifikát stability úrovně $<\delta(107)$, Lemma A.
**Výpočty (požadavek 2)** mají úroveň neomezenou: tabulka do $4\cdot10^9$ nebo Altmanův Algoritmus 8 rozhodnou o každém
jednotlivém čísle (dolní mez je přesná hodnota, úroveň $\delta(n)$). Rozhodují ale jen konečně mnoho čísel za cenu
rostoucí s $n$, takže o hustotě nic neříkají; no-go se jich netýká.

**Proč $K(n)\le V(\delta_{st}(n))$ (požadavek 3).** Důkaz Lemmatu 2.2 rukopisu pracuje jen s $m=3^{K}n$, $K=K(n)$:
(1) první dosažení v $K$ znamená $C(m/3)>C(m)-3$, a proto v rozkladu $m$ na terminální činitele přes těsné součiny není
odkrytý činitel 3; (2) těsné součiny sčítají defekty, terminální činitelé $w$ mají těsný součet a $\delta(w)\ge e$, tedy
jich je nejvýš $\lfloor\delta(m)/e\rfloor$; (3) pro každý $w=x+y$ (těsný) je $x\le T(\delta(w))$ a $s(y)\le M(\delta(w))$
(Lemma 2.1) s $\delta(w)\le\delta(m)$, tedy $\nu_3(w)\le B(\delta(m))+\lfloor M(\delta(m))/2\rfloor$; (4)
$K\le\nu_3(m)=\sum\nu_3(w)$. Předpoklad $\delta(n)\le D$ se použije jen přes $\delta(m)\le\delta(n)$. Protože
$\delta(m)=C(3^Kn)-3K-3\log_3n=\delta_{st}(n)$, dostaneme $K(n)\le V(\delta_{st}(n))$ pro $m>3$, tj. $n\ne1$.

**Věta E nepomůže ani spočetným sjednocením.** Afinní rekurence (Prop. 3.2 rukopisu) dokazuje $C(a3^k+b)=3k+F(a,b)$
přes separační lemma s úrovní $D+H$, $D=C(a)+C(b)$; je to certifikát úrovně $<D$. Každá rodina leží v
$\{\delta_{st}<D\}$ a sjednocení rodin s omezeným $D$ je polylogaritmické (Lemma B). Rodiny s rostoucím $D$
mají práh $k_0$ polynomiální v $2^{(D+H)/e}$, tj. v $(ab)^{c}$ s $c\approx18$–$20$ (podmínka šířky (9) rukopisu), takže do $X$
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
