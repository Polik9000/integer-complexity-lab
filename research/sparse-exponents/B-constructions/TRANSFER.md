# Přenos přes předpony a podíly

První pomocné lemma k [reportu](REPORT.md). Matematická část platí
pro libovolně dlouhé exponenty. Číselné konstanty v aplikaci používají
konečný výpočet. Stav obecných důkazů podle konvence výchozího §7 je
`CONJECTURE` do nezávislé revize, výpočet má stav
`COMPUTATIONALLY VERIFIED`. Žádný krok nevyžaduje H-0004.

## Lemma 1 · Přesný vztah k nekonečným předponám

Uvažujme nekonečný proud bitů s vedoucí 1 a dalšími nezávislými
bity s pravděpodobností jedničky $1/3$. Jeho zákon označme $\mu$.
Nechť $\mathcal T$ je libovolná množina neprázdných slov začínajících
jedničkou uzavřená na neprázdné předpony. Nechť $A_m$ je událost,
že prvních $m$ bitů leží v $\mathcal T$. Pak

$$
 \limsup_{r\to\infty}
 \frac{\#(\mathcal T\cap S_r)}{\# S_r}
 = \mu\left(\bigcap_{m\ge1} A_m\right).
 \tag{1}
$$

Pro $m=3a$, $r\ge a\ge1$ navíc platí

$$
 \frac{\#(\mathcal T\cap S_r)}{\# S_r}
 \le R(r,a)\,\mu(A_{3a}),\qquad
 R(r,a)=\prod_{x=r-a+1}^r
 \frac{9x(2x-1)}{2(3x-1)(3x-2)}.
 \tag{2}
$$

V (2) stačí libovolná **nadmnožina** $A_{3a}$ určená prvními $3a$
bity. Pro skutečnou rovnost vezmeme do $\mathcal T$ slovo 1 a slova
pro $k\ge2$ s $C(M_k)=2k+B(k)$. Přísná úspora na předponě by se
přenesla na celé slovo. Tím je splněn předpoklad o předponách.
V (1) je pak vlevo přesně hledaný horní limit.

### Důkaz konečné nerovnosti a horního směru

Nechť $J_r$ je událost, že v prvních $3r$ bitech je přesně $r$
jedniček. Podmíněné rozdělení slov je na $S_r$ rovnoměrné.
Konkrétní slovo délky $m$ s $j$ jedničkami má při tomto podmínění
pravděpodobnost

$$
 \binom{3r-m}{r-j}\Big/\binom{3r-1}{r-1},
$$

s nulou pro nemožné váhy. Nepodmíněná pravděpodobnost slova je
$2^{m-j}/3^{m-1}$. Podíl těchto dvou pravděpodobností označme $R_j$.
Pro pevné $m,j$ jde k 1, jak je vidět rozepsáním faktoriálů. Na
intervalu přípustných vah platí
$R_{j+1}/R_j=2(r-j)/(2r-m+j+1)$, pokud jsou obě váhy přípustné.
Pro $m=3a$ dosáhne tedy $R_j$ maxima při $j=a$.
Po zkrácení faktoriálů dostáváme součin (2). Každý činitel s $x$
klesá. Rozdíl hodnot při $x$ a $x+1$ má po převedení na společný
kladný jmenovatel čitatel $162x^2+18x-36>0$. Pro pevné $a$ jde
součin k 1. Sečteme přes všechna dosud přípustná slova a následně
necháme $a\to\infty$. Události $A_{3a}$ klesají k průniku v (1).

### Proč platí i obrácený směr pro limsup

Není obecně bezpečné podmínit událost o nekonečné posloupnosti na
přesnou váhu stále delšího slova a zaměnit limity. Použijeme součet
návratů. Pišme $p_r=\mu(J_r)$ a $Z_N=\sum_{r=1}^N\mathbf1_{J_r}$.
Hodnota $p_r$ je stejná jako u $3r$ nezávislých bitů i bez vynucení
prvního bitu, protože při váze $r$ je pravděpodobnost jedničky
na první pozici právě $1/3$. Je to největší člen binomického rozdělení,
takže $p_r\ge1/(3r+1)$ a $D_N=\mathbb E Z_N\to\infty$.
Pro $s<r$ platí $\mu(J_s\cap J_r)=p_s p_{r-s}$ nezávislostí nového
úseku. Tedy $\mathbb E Z_N^2\le D_N+2D_N^2$.

Pro pevné $m$ je $\mathbb E[\mathbf1_{A_m}Z_N]/D_N\to\mu(A_m)$,
neboť jde o průměr $\mu(A_m\mid J_r)$ s vahami $p_r$ a pro každý
pevný prefix jsme právě dokázali konvergenci. Nahradíme-li $A_m$
průnikem $A_\infty$, změní se tento průměr podle Cauchyovy–Schwarzovy
nerovnosti nejvýše o
$\sqrt{(2+1/D_N)\mu(A_m\setminus A_\infty)}$.
Pro $m\to\infty$ chyba mizí. Proto

$$
 \liminf_{N\to\infty}
 \frac{\sum_{r\le N}p_r\mu(A_{3r}\mid J_r)}{D_N}
 \ge \lim_{N\to\infty}\frac{\mathbb E[\mathbf1_{A_\infty}Z_N]}{D_N}
 =\mu(A_\infty).
$$

Horní limit jednotlivých podílů je alespoň tento dolní limit
průměrů. S horním směrem to dává (1). Netvrdíme existenci běžné
limity pro každý strom. $\square$

Pro vyřešení otázky stačí a je nutné, aby s pravděpodobností 1
některá konečná předpona měla přísně levnější výraz. Postačí to
pro kteroukoli konkrétní rodinu výrazů, nutnost platí pro sjednocení
všech legálních výrazů. Tvrzení (1) by vyvrátil protipříklad mezi
stromy předpon, (2) lze navíc kontrolovat přímo na poměrech slov.

## Konstrukce pokračování

Pro předponu $n$ sledujme $q_i=\lfloor n/3^i\rfloor$ pro $0\le i\le J$
s $q_J\ge2$. Nechť $a_i$ je přebytek **ceny konkrétního výrazu**
pro $M_{q_i}$. Při $i<J$ píšeme $t_i=q_i\bmod3$ a

$$
 g_i=a_{i+1}+2+t_i-a_i.
$$

Inicializace gramatickým minimem dává $g_i\ge0$. Začínáme
s $a_0=B(n)$, protože levnější předpony rovnou vyřadíme.
Připojíme bit $x_0$. Potom

$$
 x_{i+1}=\lfloor(2t_i+x_i)/3\rfloor,\quad
 q'_i=2q_i+x_i,\quad t'_i=2t_i+x_i-3x_{i+1}.
$$

Každý $x_i$ je bit. Na nejhlubší úrovni bereme binární pokračování.
Pak jdeme zpět k úrovni 0 a porovnáváme dvě skutečné konstrukce

$$
 a'_J=a_J+1+x_J,\qquad
 a'_i=\min\{a_i+1+x_i,\ a'_{i+1}+2+t'_i\}.
 \tag{3}
$$

Zde je u každé ceny k dispozici celý výraz pro daný podíl. Při
volbě druhé alternativy použijeme tento výraz a aplikujeme $F_3$
a $t'_i$ přírůstků z [odvození](DERIVATION.md). První alternativa
používá $F_2$ a $x_i$ přírůstků. Při rovnosti lze volit první.
Jedná se o alternativní stromy. Žádné listy se nesdílejí.

Označme $s_i=a_i+1+x_i-a'_i$. Odečtení obou možností v (3) dává

$$
 s_J=0,\qquad e_i=g_i+t_i-2x_{i+1}-s_{i+1},\qquad
 (g'_i,s_i)=(\max(e_i,0),\max(-e_i,0)).
 \tag{4}
$$

Pokud $s_0>0$, máme přísnou úsporu na celé nové předponě a na všech
jejích pokračováních. Jinak $a'_0=B(2n+x_0)$ a k dalšímu kroku
stačí nový zbytek modulo $3^J$ a vektor $g'$. Tyto údaje rozhodují
stejně pro každého reprezentanta stavu. Zkrácení vektoru na prvních
$j\ge1$ složek a redukce zbytku modulo $3^j$ ponechají všechny již
sestrojené výrazy do úrovně $j$. Může se ztratit budoucí zlepšení.
Žádný případ se tím nevyřadí.

### Pokračování s jedním podílem

Při $J=1$ označme $d=g_0$, $t=t_0$, $x=x_0$. Než dojde k první
úspoře, vypadá kandidátní rozdíl $e_0$ takto.

| $t$ | bit 0 | bit 1 |
|---|---:|---:|
| 0 | $d$ | $d$ |
| 1 | $d+1$ | $d-1$ |
| 2 | $d$ | $d$ |

To je přesná podmínka pro vnitřní blok. V některé jeho předponě
musí počet jedniček přečtených **ve stavu 1** převýšit počet nul
přečtených ve stejném stavu alespoň o $d+1$. Po prvním úspěchu
můžeme číst zbylé bity binárně. Z libovolného $t$ se lze dostat
do stavu 1 nejvýše jedním bitem (z 0 bitem 1, ze 2 bitem 0).
Pak slovo $(11)^{d+1}$ zaručí přísnost. Délka závisí na $d$.

Pod $\mu$ se stav 1 vrací skoro jistě nekonečně často. Z 0 či 2
je v každém kroku šance na návrat aspoň $1/3$. O výběru okamžiku
rozhodují předchozí bity, takže právě čtený bit má podmíněně stále
původní zákon. Při návratech se $d$ mění o $+1$ s pravděpodobností
$2/3$ a o $-1$ s pravděpodobností $1/3$. Pravděpodobnost dosáhnout
$-1$ dříve než $L>d$ je
$(2^{-d}-2^{-L})/(2-2^{-L})$. Vzorec splňuje obě hraniční hodnoty
i rekurenci pro první krok. Absorpce na konečném intervalu nastane
skoro jistě, například díky možnosti dostatečně dlouhé řady nul.
Po přechodu $L\to\infty$ zůstává pravděpodobnost úspěchu
$2^{-d-1}$. Proto pro horní limit z (1) smíme každou zbývající
hmotnost násobit $1-2^{-d-1}$. Tento faktor nepoužíváme přímo
pro pevné $r$.

### Konečný certifikát

**`COMPUTATIONALLY VERIFIED`.** [Záznam](projection.json) lze
obnovit podle [protokolu](SOURCES.md). Pro výpočet s archivem
postupujeme následovně.

1. Pro každou 18bitovou předponu spočteme ceny $a_i$ z gramatiky
   s archivem pro $i=0,\ldots,8$. Platí $q_8\ge19$. Zůstane 1 163
   předpon s $a_0=B(n)$. Každá má celočíselnou váhu $2^{18-H(n)}$,
   společný jmenovatel je $3^{17}$. Sloučíme shodné stavy.
2. V čase $u=0,\ldots,120$ je jmenovatel $D=3^{17+u}$. Od hloubky
   8 po 2 převedeme každý stav váhy $w$ s $2000000w<D$ do hloubky
   o jednu nižší. Přičteme **celou** váhu. Před testem nové hloubky
   sečteme všechny příchody. Práh je volba pro omezení paměti.
3. Pro $u<120$ aplikujeme (4) pro oba bity. Větve mají váhy $2w,w$.
   Vyřadíme jen ty s $s_0>0$, zbytek sečteme podle nového stavu.
   [Druhá implementace](check_transfer.py) místo rozdílů $g_i$
   ukládá $a_i-a_0$ a používá přímo (3).

Po 120 krocích je celková zbylá váha

$$
 W=9037492703911616748410162715472499081323823867510512475908358016.
$$

V (2) lze tedy vzít $a=46$ a místo $\mu(A_{138})$ použít
$P=W/3^{137}$. Přesné porovnání dává
$P<39/1000$ a $P R(1000,46)<1/25$. To platí i po zvětšení $r$,
protože $R$ klesá. Kontrola druhé implementace při $r=1000$
počítá všech 138 poměrů přímo z binomických koeficientů.

Pro (1) navíc pokračujme navždy s prvním podílem. Součet
$\sum w(1-2^{-g_0-1})/3^{137}$ přes zbývající stavy je

$$
 \frac{8984322910661959380657148691061857622073072282330637174675919136}
 {232066203043628532565045340531182604896544238770765380550355483363}
 <\frac{38715}{10^6}.
$$

Jde o horní mez na podíl možných rovností v horní limitě. K výpočtu
hmotnosti jsme použili nezávislé bity jen v pomocném prostoru $\mu$.
Přechod k pevnému počtu jedniček zajišťují (1) a (2).
