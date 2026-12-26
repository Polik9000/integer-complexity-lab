# T0056 · (L1\*) pro $r=2$: stabilita hlav $3^\ell+3^{\ell_1}+11$ a lineární práh

Zadání `…/loop/tasks/T0056.md` (H-0013 pro $r=2$). Průběh `…/loop/progress/T0056.md`. Kód v tomto adresáři, experiment
[EXP-0019](../../../experiments/EXP-0019-r2-heads-stability/README.md).

Značení: $a=3^\ell+3^{\ell_1}+11$ s $3\le\ell_1<\ell$, $g=\ell-\ell_1\ge1$, $b=(a+1)/3$, $N=a3^k+b$. $C(n)=\|n\|$,
$L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $K(n)$ první index minima, $\delta(n)=C(n)-3\log_3n$, $s(n)$ trojkový ciferný
součet. Kalkul cest $F(a,b)$ je ten z rukopisu a z `lean/…/Atlas/Affine.lean` (`Path`): start $(c,0,C_*(c))$; přičtení
$(c,y,z)\to(c,x+y,C(x)+z)$ pro $x\ge1$; násobení $(c,y,z)\to(uc,3^ruy,L_r(u)+z)$ pro $y>0$, $3\nmid u$, $3^ru>1$;
$F(a,b)$ je nejmenší cena cesty končící v $(a,b,\cdot)$. Výjimečná množina
$$\mathcal E=\{(\ell,\ell_1):g=2\}\cup\{(4,3),(7,3)\}.$$

## Výsledky v kostce

| tvrzení | obsah | štítek |
|---|---|---|
| Lemma P | každá cesta stojí $\ge C_*(a)+{}$součet cen přičtení; pro $b\ge1$ dává cena přičtení $\le2$ jen offsety z $E(a)$ | `PROVEN` (elementární); `FORMALLY VERIFIED` (`Path.plus_cost`) |
| Důsledek P | pro *každého* člena rodiny $a=3^\ell+\sum_{i=1}^{r-1}3^{\ell_i}+11$ ($r\ge1$; $3\le\ell_1<\dots<\ell_{r-1}<\ell$; pro $r=1$ s $\ell\ge3$) je $F(a,b)\ge C_*(a)+3$ | `PROVEN` (elementární); `FORMALLY VERIFIED` pro $r\in\{1,2\}$; numericky ověřeno pro $a\le150$, $b\le300$ |
| Věta S | každé $a=3^\ell+3^{\ell_1}+11$ ($3\le\ell_1<\ell$) je stabilní; $C(a)=3\ell+3$ na $\mathcal E$, jinak $C(a)=3\ell+4$ | `PROVEN` za dvou podmínek: správnost pokrytí $S_{34}$ (INV$_{34}$, jako u R-0341, R-0344) a správnost počítačového kroku. Ten počítají dvě nezávislé implementace různými algoritmy se shodným výsledkem, s kontrolou hrubou silou. Nezávisle ho potvrzuje Algoritmus 7 pro $\ell\le50$ |
| Věta 1 | pro všechna $3\le\ell_1<\ell$ a $k\ge3\ell+c_0$, $c_0=4+2^{6+2\psi(6)}<5{,}12\cdot10^8$: $C(N)\ge3k+C(a)+3$, tedy $N$ je nestabilní | `PROVEN` za podmínek Věty S a Důsledku 5 z T0041 (R-0356 vůči `LITERATURE`) |
| H-0013 | práh $k\ge\ell+\ell_{r-1}$ neplatí: 5 výjimek s $\ell\le6$ (oddíl níže) | `REFUTED` (certifikáty `ATLAS2-T0056-H0013-*`, $C(a)$ přesně) |
| H-0015 | H-0013 pro $\ell\ge7$ | `CONJECTURE`; předregistrovaný test T1 prošel (slabý důkaz, heuristické hledání) |

Co to znamená: (L1\*) pro $r=2$ bylo dosud dokázané jen pro velkou horní mezeru $\ell\ge A_2+5\ell_1$ (T0028 Věta 3,
T0032 Tvrzení 3). Teď platí pro **všechny** dvojice $(\ell,\ell_1)$, i pro malé mezery (včetně $g=2$, kde je $C(a)$ o jedna
menší než Hornerova cena), s prahem lineárním v $\ell$ a absolutní konstantou. Práh H-0013 ($k\ge\ell+\ell_{r-1}$)
v zapsaném znění **neplatí**: malé členy ($\ell\le6$) mají výjimky přímo na prahu i za ním (nález oponentury, oddíl
„H-0013 na svém prahu“). Pro $\ell\ge7$ je to otevřená hypotéza H-0015. Mezi $\ell+\ell_1$ a $3\ell+c_0$ máme pro $r=2$
jen numeriku.

## Lemma P (cena přičtení)

**Lemma P.** Nechť $a\ge2$ a $3\nmid a$. (i) Každá cesta končící v $(a,b,z)$ má $z\ge C_*(a)+\sum_jC(x_j)$, kde $x_j$ jsou
přičtená čísla. (ii) Je-li $b\ge1$ a $F(a,b)\le C_*(a)+2$, pak $b\in E(a)$, kde
$$E(a)=\{3^rU,\ 2\cdot3^rU:\ U\mid a\}\cup\{3^{r_2}U_2(3^{r_1}U_1+1):\ U_1U_2\mid a\},\qquad r,r_1,r_2\ge0 .$$

*Důkaz.* (i) Cesta začíná hlavou $c_0$ a násobí činiteli $u_1,\dots,u_m$, takže $a=c_0u_1\cdots u_m$. Cena je
$C_*(c_0)+\sum_iL_{r_i}(u_i)+\sum_jC(x_j)$. Platí $L_r(u)\ge C_*(u)$ a $C_*(xy)\le C_*(x)+C_*(y)$ (z
$C(3^{i+j}xy)\le C(3^ix)+C(3^jy)$), takže první dva součty dají aspoň $C_*(a)$.
(ii) Podle (i) je součet cen přičtení nejvýš 2. Protože $b\ge1$, cesta aspoň jednou přičítá (bez přičtení zůstane offset 0).
Protože $C(x)=1$ jen pro $x=1$ a $C(x)=2$ jen pro $x=2$, cesta buď přičte jednou $x\in\{1,2\}$, nebo dvakrát $1$. Při offsetu 0 násobit nelze, takže první krok po startu je přičtení. Při jednom
přičtení je $b=x\cdot\prod_i3^{r_i}u_i=x3^rU$ s $U\mid a$. Při dvou je $b=(M_1+1)M_2$, kde $M_t=3^{r_t}U_t$ jsou součiny
násobení mezi přičteními a po nich ($M_1=1$, když mezi nimi nic není) a $U_1U_2\mid a$. ∎

**Důsledek P.** Nechť $a=3^\ell+\sum_{i=1}^{r-1}3^{\ell_i}+11$ ($r$ mocnin trojky včetně $3^\ell$) s
$3\le\ell_1<\dots<\ell_{r-1}<\ell$, pro $r=1$ navíc $\ell\ge3$, a $b=(a+1)/3$. Pak $F(a,b)\ge C_*(a)+3$.

*Důkaz.* $b=3^{\ell-1}+\sum_{i=1}^{r-1}3^{\ell_i-1}+4$ bez přenosů, protože $\ell-1,\ell_i-1\ge2$ a $4=11_3$ zabírá jen
číslice 0 a 1. Tedy $b\equiv1\pmod3$, $s(b)=r+2$ a
$\gcd(a,b)=1$ (dělí $3b-a=1$). Kdyby $b\in E(a)$:
- $b=3^rU$ nebo $2\cdot3^rU$: $3\nmid b$ dává $r=0$, z nesoudělnosti $U=1$, takže $b\in\{1,2\}$. To nejde, protože $b>2$.
- $b=3^{r_2}U_2(3^{r_1}U_1+1)$: $r_2=0$, $U_2\mid\gcd(a,b)$, tedy $U_2=1$ a $b-1=3^{r_1}U_1$ s $U_1\mid a$. Z
  $3^{r_1+1}U_1=a-2$ plyne $U_1\mid2$. Pak má $b-1$ jedinou nenulovou trojkovou číslici. Ale
  $b-1=3^{\ell-1}+\sum_{i=1}^{r-1}3^{\ell_i-1}+3$ jich má $r+1\ge2$. Spor.

Podle Lemmatu P(ii) je tedy $F(a,b)\ge C_*(a)+3$. ∎

Předpoklad $\ell\ge3$ pro $r=1$ je nutný: pro $a=20=3^2+11$, $b=7=3\cdot2+1\in E(20)$ je $F(20,7)=11=C_*(20)+2$ (cesta
$1\to\times(u=2,r=1)\to+1$) a $C(20\cdot3^k+7)=3k+C(20)+2$ pro $k=1..15$ (tabulka).

Srovnání: T0030 Lemma 4 a T0039 (`F_mu_lower`) dávají $F\ge C_*(a)+\min(s(b),1+\mu(a)+\gamma(a))$ a potřebují odhad $\mu$,
$\gamma$. Důsledek P je bez předpokladů. Pro stabilní $a$ hned plyne $F(a,b)\ge C(a)+3$, a případ (A) z T0039 tak vyžaduje
nestabilní $a$.

Numerická kontrola (`check_lemmaP.py`, přesné $F$ dynamickým programem `fpath.py` z tabulky): pro $2\le a\le150$,
$1\le b\le300$ ($44\,700$ dvojic) má $9\,453$ dvojic $F\le C_*(a)+2$ a všechny leží v $E(a)$; u členů rodiny s $\ell\le10$,
$r\le4$ je $\min(F-C_*)=3$ (dosaženo pro $r=1$, $\ell=4$). Asi 27 s.

## Věta S (stabilita hlav pro $r=2$)

**Věta S.** Za podmínky (INV$_{34}$) — každý vůdce $m$ s $\delta(m)<34\delta(2)\approx3{,}645$ je efektivně
3-reprezentován dvojicí z pokrytí $S_{34}$ (T0015) — platí pro všechna $3\le\ell_1<\ell$: $a$ je stabilní a
$C(a)=3\ell+3$ pro $(\ell,\ell_1)\in\mathcal E$, jinak $C(a)=3\ell+4$.

*Horní meze* (kontrolované striktním parserem `algorithms/expression.py` v `check_alg7.py`): Horner
$((3^g+1)3^{\ell_1-2}+1)3^2+2$ má $3\ell+4$ jedniček; pro $g=2$ je $a=(3^2+1)(3^{\ell_1}+1)+1$ ($3\ell+3$);
$119=7\cdot17$ ($6+9=15$); $2225=5\cdot(4\cdot37\cdot3+1)$ ($5+19=24$).

*Krok 1 (dolní mez pro $C(a)$).* Nechť $C(a)\le3\ell+3$. Protože $a>3^\ell$, je $\delta(a)<3<34\delta(2)$. Dále $3\nmid a$,
takže $a$ je vůdce. Podle (INV$_{34}$) je $a=3^if(3^{e_1},\dots,3^{e_d})$ s $(f,C)\in S_{34}$ a $C(a)=C+3\sum e+3i$, kde
$i=0$ (protože $3\nmid a$). Bod $(e,\ell_1,g,J=0)$ je tedy celočíselné řešení soustavy
$$f(3^{e})=3^J(3^{\ell_1+g}+3^{\ell_1}+11),\qquad C+3\textstyle\sum e\le3(\ell_1+g)+3J+3,\qquad e\ge0,\ \ell_1\ge3,\ g\ge1 \tag{$\Sigma$}$$
s $J=0$. Přesný řešič (níže) vrací všechna řešení $(\Sigma)$ jako konečně mnoho parametrických rodin. Pro $J=0$ leží
všechna na $\mathcal E$ a mají cenu přesně $3\ell+3$. Proto je $C(a)\ge3\ell+4$ mimo $\mathcal E$ a $C(a)\ge3\ell+3$ na $\mathcal E$.

*Krok 2 (stabilita).* Nechť $a$ je nestabilní, $K=K(a)\ge1$ a $m=3^Ka$. Pak $C(m)=C_*(a)+3K\le C(a)+3K-1\le3\ell+3K+3$, a
tedy $\delta(m)<3$. $m$ je vůdce, protože $C(m/3)+3=L_{K-1}(a)+3K>L_K(a)+3K=C(m)$ ($K$ je *první* index minima). Podle
(INV$_{34}$) je $m=3^if(3^e)$ a $C(m)=C+3\sum e+3i$. Kdyby $i\ge1$, bylo by $C(m/3)\le C(m)-3$, což odporuje vlastnosti
vůdce. Takže $i=0$ a $(e,\ell_1,g,K)$ řeší $(\Sigma)$ s $J=K\ge1$ a cenou $\le C(a)+3K-1$. Řešič pro $J\ge1$ nad $S_{34}$
z T0015 žádné řešení $(\Sigma)$ nenajde. (Nad pokrytím T0020 najde 7 rodin, všechny pro $a=119$, $J=1$ s cenou přesně
$3\ell+3J+3=C(a)+3J$, takže žádná nemá cenu $\le C(a)+3J-1$.) Spor. ∎

### Přesný řešič `expsolve.py`

Rovnice $\sum_ic_i3^{L_i(x)}=0$ ($c_i\ne0$ celá čísla obou znamének, $L_i$ afinní formy s celými koeficienty) na celých
bodech mnohostěnu $P=\{x:Ax+b\ge0\}$. Algoritmus odlupuje nejnižší mocninu 3:
1. Sloučí členy se stejnou formou. Nezbyl-li žádný člen, rovnice platí na celém $P$ a zapíše se *rodina* (nerovnosti a
   dosazené rovnosti).
2. Najde formu $L_i$, která je na $P$ minimální (pro každé $k$ je soustava $P\wedge L_k\le L_i-1$ prázdná podle
   Fourierovy–Motzkinovy eliminace s celočíselným zaokrouhlením Chvátal–Gomory). Pokud taková forma není, existuje dvojice
   s nerozhodnutým pořadím a $P$ se podle ní rozdělí. Obě poloviny dávají dohromady $P$.
3. $D_k=L_k-L_i\ge0$. Členy s konstantním $D_k$ dají celé číslo $B=\sum c_k3^{D_k}$.
   - Je-li $B=0$, tyto členy se vyškrtnou.
   - Je-li $B\ne0$ a $G=\nu_3(B)+1$: kdyby všechna nekonstantní $D_k\ge G$, byla by levá strana $\equiv B\not\equiv0\pmod{3^G}$.
     Proto se disjunktně větví na $D_k=t$ pro $t<G$. Každá rovnost odstraní jednu proměnnou (musí mít koeficient $\pm1$).

Větev se zahodí jen ze tří důvodů, a každý platí pro celé body: (a) Fourierova–Motzkinova eliminace s celočíselným
zaokrouhlením dokáže, že větev nemá celý bod; (b) 3-adický spor z kroku 3; (c) rovnost, jejíž gcd koeficientů nedělí
absolutní člen. Proto každé celočíselné řešení leží v některé vrácené rodině. Selhání se projeví chybou, nikdy tichým
vynecháním. Rovnost bez koeficientu $\pm1$ i vyčerpaný limit uzlů ukončí běh výjimkou (`stab_r2.py` ji nezachytává). Doběhnutý
běh s návratovým kódem 0 tedy dokládá, že nic z toho nenastalo. Výpočet končí, protože každý krok ubere člen nebo dimenzi,
případně rozhodne jedno porovnání.

`stab_r2.py` sestaví $(\Sigma)$ pro každou dvojici pokrytí. Proměnné jsou $e_1..e_d,\ell_1,g,J$ ($d\le3$ v obou
pokrytích). Dvojice s rohovým defektem $C-3\log_3f(1,\dots,1)\ge3$ (přesný celočíselný test) se přeskočí, protože defekt
reprezentace $C+3\sum e-3\log_3f(3^e)$ je neklesající v každém $e_i$ ($f$ je multilineární s kladnými koeficienty, takže
$f(3^{e+\mathbf 1_i})\le3f(3^e)$). Každá vrácená rodina se ověří v bodech (dosazení do rovnice a ceny). Úplnost se kontroluje
hrubou silou: všechna řešení s exponenty $\le7$ ($\le8$ při volnějším rozpočtu) musí ležet v některé rodině. S `--brute` se
hrubou silou prochází i každá přeskočená dvojice, která nesmí mít žádné řešení (doplněno po oponentuře).

| běh | dvojic | přeskočeno | rodin s body / bez bodu v krabici | chybějících (hrubá síla, i přeskočené) | čas |
|---|---:|---:|---:|---:|---:|
| $S_{34}$ T0015, $J=0$, cena $\le3\ell+3$ | 8 280 | 5 720 | 10 / 0 (vše na $\mathcal E$, cena $=3\ell+3$) | 0 | 14 s |
| $S_{34}$ T0015, $J\ge1$, cena $\le3\ell+3J+3$ | 8 280 | 5 720 | **0** / 0 | 0 | 9 s |
| $S_{34}$ T0020, $J=0$ | 42 653 | 25 412 | 42 / 0 (vše na $\mathcal E$, cena $=3\ell+3$) | 0 | 35 s |
| $S_{34}$ T0020, $J\ge1$ | 42 653 | 25 412 | 7 / 0 (vše $a=119$, $J=1$, cena $=C(a)+3$) | 0 | 30 s |
| T0015 i T0020, $J\ge1$, cena $\le3\ell+3J+2$ | | | **0** | | |
| zátěžový test: rozpočet $+5$ a $+7$ (T0015), $J=0$ / $J\ge1$ | 8 280 | 0 | 19 / 15 | 0 | 13–19 s |
| druhá implementace `red-team/reimpl/clusolve.py`, T0015, bez přeskakování, $J=0$ / $J\ge1$ | 8 280 | 0 | 29 surových (14 po sloučení) / **0** | 0 (exponenty do 80/40/14) | 39 + 37 s |

**Množina řešení pro $J=0$** (cena $\le3\ell+3$, pokrytí T0015, rodiny sloučené na maximální, $e$ v pořadí proměnných
`t_poly`). Obě implementace dávají tutéž množinu. `expsolve` ji dělí do 10 rodin (odděluje $\ell_1=3$), `clusolve` do 14.
- `(((3)3^_+1)((3)3^_+1))3^_+1 : 9`, $f=9xyz+3yz+3xz+z+1$: $e=(1,\ell_1-1,0)$ a $e=(\ell_1-1,1,0)$, $g=2$, všechna $\ell_1\ge3$;
- `(2((3)3^_+1)((4)3^_+1))3^_+1 : 12`, $f=24xyz+8yz+6xz+2z+1$: $e=(\ell_1-1,0,0)$, $g=2$, všechna $\ell_1\ge3$;
- izolované body: `((4((3)3^_+1))3^_+1)((6)3^_+1) : 15`, $e=0$, $(\ell,\ell_1)=(4,3)$, $a=119$;
  `((4)3^_+1)((4((4)3^_+1))3^_+1) : 15`, $e=(0,2,1)$, $(7,3)$, $a=2225$; pro $(5,3)$ (tj. $g=2$) ještě
  `(4((3)3^_+1)((6)3^_+1))3^_+1 : 15` s $e=(1,0,0)$, `(70((3)3^_+1))3^_+1 : 18` s $e=(0,0)$ a
  `(8((4)3^_+1)((6)3^_+1))3^_+1 : 18` s $e=(0,0,0)$.

Všechna řešení mají cenu přesně $3\ell+3$. Pro $J\ge1$ je množina prázdná. Bez cenové meze má rovnice pro $J\ge1$ přesně
15 izolovaných řešení, všechna s $\ell\le5$ a cenou $3\ell+3J+4$ (např. $357=3\cdot119$ za 19 při $C(357)=18$).

V zátěžovém testu řešič najde netriviální rodiny, například Hornerovu $(((4)x+1)y+1)z+1$ pro $g=1$ se všemi $\ell_1$, a hrubá
síla nenajde nic navíc.

**Nezávislá kontrola Algoritmem 7** (`check_alg7.py`; řešič `alg7.py` z T0015, nepoužívá `expsolve.py`): pro
$4\le\ell\le50$ a všechna $3\le\ell_1<\ell$ ($1\,128$ členů) je minimum $C+3\sum e+3i-3k$ přes všechna řešení
$3^ka=3^if(3^e)$ nad $S_{34}$ aspoň $v$, kde $v$ je počet jedniček explicitního výrazu. Princip certifikátu T0015 dává
$C_*(a)\ge v\ge C(a)$, tedy stabilitu a $C(a)=v$. Selhání: 0. Čas 57 s. (Faktorizace Pollardovým rho s deterministickým
Millerovým–Rabinovým testem, součin se kontroluje.)

## Věta 1 ((L1\*) pro všechny členy $r=2$ s lineárním prahem)

**Věta 1.** Za podmínek Věty S a Důsledku 5 z T0041 platí pro všechna $3\le\ell_1<\ell$ a
$$k\ \ge\ 3\ell+c_0,\qquad c_0=4+2^{6+2\psi(6)}=4+2^6\cdot4\cdot8^4\,(14{,}5+3\cdot2{,}53)^2<5{,}12\cdot10^8,$$
nerovnost $C(N)\ge3k+C(a)+3$. Proto je $N=a3^k+b$ nestabilní.

*Důkaz.* Nechť $C(N)\le3k+C(a)+2$. Pak $\delta(N)\le\delta(a)+2<6$, protože $\delta(a)\le3\ell+4-3\log_3a<4$. Funkce
$D\mapsto2^{D+2\psi(D)}$ roste, takže $k\ge3\ell+4+2^{\delta(N)+2\psi(\delta(N))}$. Dále $3^\ell\le a<3^{\ell+1}$ a
$b<3^\ell$. Důsledek 5 z T0041 dává $C(N)\ge3k+F(a,b)$. Důsledek P a Věta S dávají $F(a,b)\ge C_*(a)+3=C(a)+3$. Spor.
Nestabilita: $3N=a(3^{k+1}+1)+1$, takže $L_1(N)\le C(a)+3(k+1)+2-3=3k+C(a)+2<C(N)$. ∎

Stejným postupem jde pro libovolné pevné $r$ ($r$ mocnin včetně $3^\ell$, pro $r=1$ s $\ell\ge3$) dokázat: **je-li $a$
stabilní**, platí (L1\*) od $k\ge3\ell+4+2^{r+4+2\psi(r+4)}$. Důsledek P platí pro všechna $r$ a $\delta(a)<r+2$ plyne
z Hornerovy ceny $3\ell+r+2$. Pro $r\ge3$ chybí stabilita $a$: $\delta(a)$ se blíží $r+2>3{,}645$ a pokrytí $S_{34}$
nestačí. (Návrh, neověřeno: pro $r=3$ je Hornerova cena $3\ell+5$, takže vůdce $m$ z Kroku 2 má
$\delta(m)\le\delta(a)-1<4<43\delta(2)\approx4{,}61$ a stejný postup by mohl jít nad pokrytím $S_{43}$.)

## H-0013 na svém prahu (nález oponentury F1) a H-0015

H-0013 tvrdí $C(a3^k+b)\ge3k+C(a)+3$ pro **každé** $k\ge\ell+\ell_{r-1}$ ($\ell_0:=2$ pro $r=1$). V přesné tabulce
($N\le4\cdot10^8$) je takových dvojic (člen, $k$) 66 (33/24/8/1 pro $r=1..4$; pro $r=1$ s $\ell\ge3$ jako v T0025, při
$\ell=2$, tj. $a=20$, by přibylo 12 dalších výjimek) a pět z nich prahem neprojde
(`h0013_refute.py`, výstup `h0013_refute.out`):

| $r$ | $a$ | $(\ell,\ell_1)$ | $C(a)$ | $k$ (práh) | $N$ | $C(N)$ | $3k+C(a)+3$ |
|---|---:|---|---:|---|---:|---:|---:|
| 1 | 38 | $(3,-)$ | 11 | 5 (5) | 9 247 | 28 | 29 |
| 1 | 254 | $(5,-)$ | 17 | 7 (7) | 555 583 | 40 | 41 |
| 2 | 335 | $(5,4)$ | 19 | 9 (9) | 6 593 917 | 48 | 49 |
| 2 | 767 | $(6,3)$ | 22 | 9 (9) | 15 097 117 | 51 | 52 |
| 2 | 767 | $(6,3)$ | 22 | 11 (9) | 135 872 005 | 57 | 58 |

Každý řádek má certifikát horní meze `certificates/atlas2/ATLAS2-T0056-H0013-*.json` (výraz složený z optimálních rozkladů
tabulky). `certificates/verify.py` ho přijme a upravené kopie (jiný počet jedniček, jiné $n$) odmítne. $C(a)$ pochází
z přesné tabulky a znovu z vlastního prostého DP nad $[1,767]$. Vyvrácení tedy potřebuje jen horní mez pro $C(N)$
a přesnou hodnotu malého $C(a)$. Proč to EXP-0017 minul: skenoval až od $k=\ell+6$, takže pro $\ell_{r-1}\le5$ okno
$[\ell+\ell_{r-1},\ell+5]$ vynechal. EXP-0018 měl jen $\ell\ge17$. Bod $(5,4,9)$ uvádí už README T0025 (§1) a její
oponentura (`T0025-gapped-members/red-team/phase1.md`) jako vyvrácení konstant $(1,1,1)$. §2 tam (`lstar.py`, tabulka
$4\cdot10^9$) dává pro $r=1$ největší porušující $k-\ell=2$, tedy přesně práh. Proti H-0013 to nikdo nezkontroloval. V tabulce mají
všechny výjimky na prahu nebo za ním $\ell\le6$. Z dvojic s $\ell\ge7$ leží v tabulce na prahu nebo za ním jen 6.

**H-0015** (`hypotheses/H-0015-family-margin-gap-l7.md`): H-0013 pro $\ell\ge7$. Formulována po vyvrácení, tedy data výše
pro ni nejsou důkazem. Test T1 byl zaregistrován před spuštěním (commit ad5be47). První start spadl u $\ell\in\{20,21\}$,
protože tam $a$ leží mimo tabulku. R1 do té doby proběhla pro 77 z 80 členů bez porušení. Doplněk ba3f423 mění jen to, jak
se získá $C(a)$, a byl zaregistrován před během R2 a P. Pak proběhl celý T1 znovu:

| oblast | obsah | dvojic | porušení |
|---|---|---:|---:|
| R1 | $\ell\in[7,16]$, všichni členové s $\ell_{r-1}\le5$, $k\in[\ell+\ell_{r-1},\ell+5]$ (okno mimo EXP-0017/0018; 6 dvojic už viděl sken tabulky $4\cdot10^8$, 23 leží v rozsahu tabulky $4\cdot10^9$ z T0025) | 150 | **0** |
| R2 | $\ell\in\{20,21\}$, všichni členové s $r\le2$, $k\in[\ell+\ell_{r-1},\ell+\ell_{r-1}+4]$ | 185 | **0** |
| P (kontrola síly) | $r=2$, $\ell\in\{20,21\}$, $\ell_1\in\{\ell-3,\ell-2\}$, $k\in[\ell+\ell_1-4,\ell+\ell_1-1]$ | 16 | 4 |

Kontrola síly našla výjimky jen pod prahem, přesně tam, kde je čeká křížící mechanismus z EXP-0017: $k=\ell+\ell_1-1$ pro
$\ell_1=\ell-3$ a $k=\ell+\ell_1-3$ pro $\ell_1=\ell-2$. Všechny čtyři přepočítal striktní parser (`ub2expr.py`
a `evaluate`), počet jedniček je přesně $3k+C(a)+2$. Předpověď (R1 ∪ R2 bez porušení, v P aspoň jedna výjimka) **vyšla**.
Je to slabý důkaz, protože hledání je heuristické. $C(a)$ pro $a>4\cdot10^8$ je certifikované Algoritmem 7 nad $S_{34}$
(za INV$_{34}$). Výpočet trval 3 s. Záznam je [EXP-0020](../../../experiments/EXP-0020-H0015-T1/README.md).

## Lean

`lean/IntegerComplexity/Atlas2/PlusCost.lean` (commit 008bfcf) nad `Path` z `Atlas/Affine.lean`:
- `Path.plus_cost`: každá cesta do $(a,b,z)$ spadá do jednoho ze čtyř případů. Buď $b=0$ a $z\ge C_*(a)$, nebo
  $b\in$ `PlusOne` a $z\ge C_*(a)+1$, nebo $b\in$ `PlusTwo` a $z\ge C_*(a)+2$, nebo $z\ge C_*(a)+3$. To je Lemma P
  včetně případu $b=0$.
- `Path.plus_three`: z $3b=a+1$, $3\nmid b$, $b>2$ a $b\ne3^rU+1$ pro $U\le2$ plyne, že každá cesta stojí $\ge C_*(a)+3$.
- `plus_three_r2` ($3\le\ell_1<\ell$) a `plus_three_r1` ($\ell\ge3$): Důsledek P pro $r=2$ a $r=1$.

`lake build` projde bez chyb, bez `sorry` a bez `native_decide`. `#print axioms` dává u všech čtyř vět `[propext,
Classical.choice, Quot.sound]` (řádky v `lean/scripts/CheckAxioms.lean`). Věta S a Věta 1 formalizované nejsou, protože stojí
na pokrytí, řešiči a T0041.

## Oponentura

Shrnutí je v [`red-team/README.md`](red-team/README.md): šest agentů v nových kontextech (důkaz, řešič, nezávislá
reimplementace, každý s ověřovatelem). Fatální chyba se nenašla. Jeden major nález (H-0013, výše), dva minor
(indexace Důsledku P, $b\ge1$ v Lemmatu P) a poznámky ke štítkům a dokumentaci. Všechny jsou zapracované.
Druhá implementace finálního kroku je v `red-team/reimpl/`.

## Co ověřeno a co ne

- Ověřeno: Lemma P a Důsledek P (elementární důkaz, Lean pro $r\le2$, numerika, nezávislé $F$ oponenta). Věta S za
  (INV$_{34}$) třemi nezávislými cestami: symbolický řešič `expsolve.py` pro všechna $\ell$ nad pokrytími obou implementací,
  druhý řešič `clusolve.py` s jiným algoritmem nad pokrytím T0015 a Algoritmus 7 pro $\ell\le50$. Věta 1 jako kombinace.
  Vyvrácení H-0013 je doloženo certifikáty.
- Podmínky: správnost pokrytí $S_{34}$ (literatura a prořezávací pravidla jako u R-0332, oponentura G). Správnost
  počítačového kroku Věty S: dvě implementace, kontrola hrubou silou a oponentura, ale bez formálního důkazu programu.
  Důsledek 5 z T0041 (Věta 4 a Věta W = R-0356 vůči `LITERATURE`). TCS Prop. 2.14 zde potřeba není, monotonii jsme dokázali přímo.
- Neověřeno: H-0015 (práh $\ell+\ell_{r-1}$ pro $\ell\ge7$). Pro $r=2$ je mezi $\ell+\ell_1$ a $3\ell+c_0$ jen numerika
  (EXP-0017, EXP-0018, EXP-0020). Konstanta $c_0\approx5\cdot10^8$ je daleko od čehokoli, co data naznačují.
- Recenzenti jsou AI v nových kontextech, žádný člověk výsledek nečetl.

## Reprodukce

```
export ICL_COST_BIN=/path/to/cost.bin          # prefix EXP-0011 do 400 000 000 včetně indexu 0
# 400 000 001 bajtů, SHA-256 939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f
# Plný soubor má 4 000 000 001 bajtů, SHA-256 3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284.
# Pro reprodukci h0013_refute.out použijte první variantu (5/66, v celé tabulce 5/123 nad prahem).
python3 check_lemmaP.py 150 300                 # Lemma P numericky, ~27 s
python3 stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode a    --brute 7     # 14 s
python3 stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode lead --brute 7     # 9 s
python3 stab_r2.py S34_t0020_alt.txt --mode a    --brute 7                               # 35 s
python3 stab_r2.py S34_t0020_alt.txt --mode lead --brute 7                               # 30 s
python3 stab_r2.py <covering> --mode lead --budget-extra 2                               # 0 rodin u obou
python3 check_alg7.py 50                                                                 # 57 s, 1 128 členů
python3 h0013_refute.py --write-certs           # sken tabulky + 5 certifikátů H-0013, ~2 s
python3 scan_h0013_repair.py OUT.jsonl          # test T1 hypotézy H-0015 (EXP-0020), 3 s
```
`S34_t0020_alt.txt`: `python3 ../T0020-second-implementation/build.py 34` (23 s, `S34.txt` SHA-256 `a95eee43…c0b168`, shodné
se záznamem T0020), pak `python3 ../T0022-weight-bound/conv_t0020.py S34.txt > S34_t0020_alt.txt` (SHA-256
`49a566ec…55a8`). Druhá implementace: viz `red-team/README.md`. Prostředí: 4 vCPU, Python 3.13, jen standardní knihovna.
Návratový kód `stab_r2.py` a `check_alg7.py` je 1 při chybě.
