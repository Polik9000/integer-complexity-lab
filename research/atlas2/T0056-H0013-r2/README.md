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
| Lemma P | každá cesta stojí $\ge C_*(a)+{}$součet cen přičtení; cena přičtení $\le2$ dává jen offsety z $E(a)$ | `PROVEN` (elementární) |
| Důsledek P | pro *každého* člena rodiny $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ (libovolné $r\ge1$) je $F(a,b)\ge C_*(a)+3$ | `PROVEN` (elementární); numericky `COMPUTATIONALLY VERIFIED` pro $a\le150$, $b\le300$ |
| Věta S | každé $a=3^\ell+3^{\ell_1}+11$ ($3\le\ell_1<\ell$) je stabilní; $C(a)=3\ell+3$ na $\mathcal E$, jinak $C(a)=3\ell+4$ | `PROVEN` za podmínky správnosti pokrytí $S_{34}$ (jako R-0341, R-0344); konečný krok `COMPUTATIONALLY VERIFIED` (přesný řešič nad pokrytími obou implementací + nezávisle Algoritmus 7 pro $\ell\le50$) |
| Věta 1 | pro všechna $3\le\ell_1<\ell$ a $k\ge3\ell+c_0$, $c_0=4+2^{6+2\psi(6)}<5{,}12\cdot10^8$: $C(N)\ge3k+C(a)+3$, tedy $N$ je nestabilní | `PROVEN` za podmínek Věty S a Důsledku 5 z T0041 (R-0356 vůči `LITERATURE`) |

Co to znamená: (L1\*) pro $r=2$ bylo dosud dokázané jen pro velkou horní mezeru $\ell\ge A_2+5\ell_1$ (T0028 Věta 3,
T0032 Tvrzení 3). Teď platí pro **všechny** dvojice $(\ell,\ell_1)$, i pro malé mezery (včetně $g=2$, kde je $C(a)$ o jedna
menší než Hornerova cena), s prahem lineárním v $\ell$ a absolutní konstantou. Práh H-0013 ($k\ge\ell+\ell_1$) dokázaný
**není**; mezi $\ell+\ell_1$ a $3\ell+c_0$ zůstává jen numerika (EXP-0017, EXP-0018).

## Lemma P (cena přičtení)

**Lemma P.** Nechť $a\ge2$ a $3\nmid a$. (i) Každá cesta končící v $(a,b,z)$ má $z\ge C_*(a)+\sum_jC(x_j)$, kde $x_j$ jsou
přičtená čísla. (ii) Je-li $F(a,b)\le C_*(a)+2$, pak $b\in E(a)$, kde
$$E(a)=\{3^rU,\ 2\cdot3^rU:\ U\mid a\}\cup\{3^{r_2}U_2(3^{r_1}U_1+1):\ U_1U_2\mid a\},\qquad r,r_1,r_2\ge0 .$$

*Důkaz.* (i) Cesta začíná hlavou $c_0$ a násobí činiteli $u_1,\dots,u_m$, takže $a=c_0u_1\cdots u_m$. Cena je
$C_*(c_0)+\sum_iL_{r_i}(u_i)+\sum_jC(x_j)$. Platí $L_r(u)\ge C_*(u)$ a $C_*(xy)\le C_*(x)+C_*(y)$ (z
$C(3^{i+j}xy)\le C(3^ix)+C(3^jy)$), takže první dva součty dají aspoň $C_*(a)$.
(ii) Podle (i) je součet cen přičtení nejvýš 2. Protože $C(x)=1$ jen pro $x=1$ a $C(x)=2$ jen pro $x=2$, cesta buď přičte
jednou $x\in\{1,2\}$, nebo dvakrát $1$. Při offsetu 0 násobit nelze, takže první krok po startu je přičtení. Při jednom
přičtení je $b=x\cdot\prod_i3^{r_i}u_i=x3^rU$ s $U\mid a$. Při dvou je $b=(M_1+1)M_2$, kde $M_t=3^{r_t}U_t$ jsou součiny
násobení mezi přičteními a po nich ($M_1=1$, když mezi nimi nic není) a $U_1U_2\mid a$. ∎

**Důsledek P.** Pro $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ s $3\le\ell_0<\dots<\ell_{r-1}<\ell$ a $b=(a+1)/3$ je
$F(a,b)\ge C_*(a)+3$.

*Důkaz.* $b=3^{\ell-1}+\sum3^{\ell_i-1}+4$ (bez přenosů, protože $\ell_i-1\ge2$), tedy $b\equiv1\pmod3$, $s(b)=r+2$ a
$\gcd(a,b)=1$ (dělí $3b-a=1$). Kdyby $b\in E(a)$:
- $b=3^rU$ nebo $2\cdot3^rU$: $3\nmid b$ dává $r=0$, z nesoudělnosti $U=1$, takže $b\in\{1,2\}$. To nejde, protože $b>2$.
- $b=3^{r_2}U_2(3^{r_1}U_1+1)$: $r_2=0$, $U_2\mid\gcd(a,b)$, tedy $U_2=1$ a $b-1=3^{r_1}U_1$ s $U_1\mid a$. Z
  $3^{r_1+1}U_1=a-2$ plyne $U_1\mid2$. Pak má $b-1$ jedinou nenulovou trojkovou číslici. Ale
  $b-1=3^{\ell-1}+\sum3^{\ell_i-1}+3$ jich má $r+1\ge2$. Spor.

Podle Lemmatu P(ii) je tedy $F(a,b)\ge C_*(a)+3$. ∎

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
     Proto se disjunktně větví na $D_k=t$ pro $t<G$. Každá rovnost odstraní jednu proměnnou (koeficient $\pm1$, jinak
     řešič skončí chybou; nestalo se).

Větev se zahodí jen při prázdné racionální relaxaci nebo při 3-adickém sporu. Proto každé celočíselné řešení leží v některé
vrácené rodině. Výpočet končí, protože každý krok ubere člen nebo dimenzi, případně rozhodne jedno porovnání.

`stab_r2.py` sestaví $(\Sigma)$ pro každou dvojici pokrytí. Proměnné jsou $e_1..e_d,\ell_1,g,J$ ($d\le3$ v obou
pokrytích). Dvojice s rohovým defektem $C-3\log_3f(1,\dots,1)\ge3$ (přesný celočíselný test) se přeskočí, protože defekt
reprezentace $C+3\sum e-3\log_3f(3^e)$ je neklesající v každém $e_i$ ($f$ je multilineární s kladnými koeficienty, takže
$f(3^{e+\mathbf 1_i})\le3f(3^e)$). Každá vrácená rodina se ověří v bodech (dosazení do rovnice a ceny). Úplnost se kontroluje
hrubou silou: všechna řešení s exponenty $\le7$ ($\le8$ při volnějším rozpočtu) musí ležet v některé rodině.

| běh | dvojic | přeskočeno | rodin | chybějících (hrubá síla) | čas |
|---|---:|---:|---:|---:|---:|
| $S_{34}$ T0015, $J=0$, cena $\le3\ell+3$ | 8 280 | 5 720 | 10 (vše na $\mathcal E$, cena $=3\ell+3$) | 0 | 13 s |
| $S_{34}$ T0015, $J\ge1$, cena $\le3\ell+3J+3$ | 8 280 | 5 720 | **0** | 0 | 8 s |
| $S_{34}$ T0020, $J=0$ | 42 653 | 25 412 | 42 (vše na $\mathcal E$, cena $=3\ell+3$) | 0 | 36 s |
| $S_{34}$ T0020, $J\ge1$ | 42 653 | 25 412 | 7 (vše $a=119$, $J=1$, cena $=C(a)+3$) | 0 | 28 s |
| T0015 i T0020, $J\ge1$, cena $\le3\ell+3J+2$ | | | **0** | | |
| zátěžový test: rozpočet $+5$ a $+7$ (T0015), $J=0$ / $J\ge1$ | 8 280 | 0 | 19 / 15 | 0 | 13–19 s |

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

Stejným postupem jde pro libovolné pevné $r$ dokázat: **je-li $a$ stabilní**, platí (L1\*) od
$k\ge3\ell+4+2^{r+4+2\psi(r+4)}$ (Důsledek P je pro všechna $r$, $\delta(a)<r+2$). Pro $r\ge3$ chybí stabilita $a$:
$\delta(a)$ se blíží $r+2>3{,}645$ a pokrytí $S_{34}$ nestačí.

## Co ověřeno a co ne

- Ověřeno: Lemma P a Důsledek P (elementární důkaz + numerika), Věta S za (INV$_{34}$) přes dvě nezávislé metody (symbolický
  řešič pro všechna $\ell$ nad pokrytími obou implementací; Algoritmus 7 pro $\ell\le50$), Věta 1 jako kombinace.
- Podmínky: správnost pokrytí $S_{34}$ (literatura a prořezávací pravidla jako u R-0332, oponentura G), TCS Prop. 2.14 (zde
  není potřeba, monotonie je dokázaná přímo), Důsledek 5 z T0041 (Věta 4 a Věta W = R-0356 vůči `LITERATURE`).
- Neověřeno: práh H-0013 ($k\ge\ell+\ell_1$). Věta 1 je od něj daleko (aditivní konstanta $5\cdot10^8$). Lean jen pro Lemma P
  (viz níže), Věta S stojí na výpočtu a pokrytí.
- Řešič je nový kód. Úplnost proti hrubé síle je testovaná jen na malých exponentech. Úplnost obecně stojí na důkazu
  v hlavičce `expsolve.py` a na oponentuře.

## Reprodukce

```
export ICL_COST_BIN=/path/to/cost.bin          # tabulka EXP-0011 (SHA-256 939a78d3…bc6f)
python3 check_lemmaP.py 150 300                 # Lemma P numericky, ~27 s
python3 stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode a    --brute 7     # 13 s
python3 stab_r2.py ../T0015-alg8-certificate/covering_S34.txt --mode lead --brute 7     # 8 s
python3 stab_r2.py S34_t0020_alt.txt --mode a    --brute 7                               # 36 s
python3 stab_r2.py S34_t0020_alt.txt --mode lead --brute 7                               # 28 s
python3 stab_r2.py <covering> --mode lead --budget-extra 2                               # 0 rodin u obou
python3 check_alg7.py 50                                                                 # 57 s, 1 128 členů
```
`S34_t0020_alt.txt`: `python3 ../T0020-second-implementation/build.py 34` (23 s, `S34.txt` SHA-256 `a95eee43…c0b168`, shodné
se záznamem T0020), pak `python3 ../T0022-weight-bound/conv_t0020.py S34.txt > S34_t0020_alt.txt` (SHA-256
`49a566ec…55a8`). Prostředí: 4 vCPU, Python 3.13, jen standardní knihovna. Návratový kód `stab_r2.py` a `check_alg7.py`
je 1 při chybě.
