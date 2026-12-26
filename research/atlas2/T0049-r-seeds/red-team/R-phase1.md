# R-phase1 · Slepý plán zobecnění na r seedů (psáno před otevřením HLAVY.md)

Oponent (red team), samostatný kontext. Před sepsáním jsem četl jen T0046 `README.md` (Věta 1, kroky (A)–(D)) a Lean:
`Atlas/Affine.lean` (`Path`, `F`, `stable_bound`, `Path.lower`), `Atlas/Factors.lean` (`Gap`, `transfer`, `Path.unit`,
`seed`), `Atlas/Separation.lean` (`sep_mul`, `cancel3`), `Atlas2/Family.lean` (`seed_explicit`), `Atlas2/Quadratic.lean`
(`gen_aux`, `F_gen_lower`, `wrap_upper`, `K_of_columns`) a `Atlas2/Cubic.lean` (`prod_head`, `two_aux`, `F_two_lower`,
`cubic_lower`, `cubic_family`). Soubory T0049 (README, NOTES, ZAROVNANI, HLAVY) ani staré zápisy oponentury T0049 jsem
nečetl.

## 0. Značení

* Seedy $a_k=3^{\ell_k}+c_k$, $3\nmid c_k$, $\sigma_k=s(c_k)$, $k\in[r]$. Pro $R\subseteq[r]$: $A_R=\prod_{k\in R}a_k$,
  $A_\emptyset=1$, $\sigma(R)=\sum_{k\in R}\sigma_k$, $\Sigma(R)=\sum_{k\in R}C_*(a_k)$.
* $\mathrm{def}(R)=\sum_{k\in R,\,k\ne\min R}\sigma_k$ (zadání), $\mathrm{def}(\emptyset)=0$.
* $S=\Sigma([r])$. Cíl ve sloupcích $j<h$: $F(A,3^jb)\ge S+g$ s $g=n+2$. Sloupec $h$: $F\le S+n+1$.
* Rozklad $A_R=uc$ ($u,c>1$) je *podsoučinový vůči $R$*, když $\{u,c\}=\{A_J,A_{R\setminus J}\}$ pro nějaké
  $\emptyset\ne J\subsetneq R$. Pozor: musí to být $J\subseteq R$. Čísla $A_J$ s $J\not\subseteq R$ mohou $A_R$ dělit
  (seedy nejsou nutně nesoudělné ani prvočísla, $\ell_m$ je volné za prahem). Takový rozklad je *nepodsoučinový*.

## 1. Co jsem si ověřil v Leanu pro r = 2

* `Gap a H` je ostrý: $C_*(d)+C_*(f)>C_*(a)+H$, tedy $\ge C_*(a)+H+1$.
* `sep_mul`: $0<a$, $k\ge2((3^D)^{13}+b)+a+b$, $0<d\le f$, $df=3^ka+b$, $C_*(d)+C_*(f)\le3k+D$ $\Rightarrow$ $d\mid b$ a
  $d\mid3^ka$. Platí jen pro *menší* činitel $d$.
* `cancel3`: $3\nmid d$, $d\mid3^ka\Rightarrow d\mid a$. V `prod_head` se $3\nmid d$ bere z $d\mid c_2a_1$ a $3\nmid c_2a_1$.
* `stable_bound`: eventuálně v $k$ je $3k+C_*(a)\le C_*(3^ka+b)\le3k+C_*(a)+s(b)$. V `prod_head` se bere stejnoměrně přes
  všechna $i\le a_1$, $v\le c_2a_1$ (`Ev.finite`).
* `prod_head` dává (i) $C_*(a)\ge3\ell_2+C_*(a_1)$, (ii) rozklad $uc$ s $u,c\ne a_1$ stojí
  $\ge C_*(a_1)+3\ell_2+\sigma_2+G$. Předpoklad $G+\sigma_2\le H_1$. Ostrost `Gap` dává +1 navíc, který se nevyužije.
* `two_aux`: případy `stop` (`hal`), `plus` ($s(T+3^wx')\le s(T)+s(x')\le s(T)+C(x')$), `times` s $u=1$ (posun se
  vstřebá do $w$), $c=1$ (`hbe`, `Path.unit`, `star_le`), $u=a_1$ (pak $c=a_2$, `gen_aux` na $a_2$ s cílem $G-s(T)$), $c=a_1$
  (symetricky) a ostatní (`hrel`, `Path.lower`). Podmínky `hG1`, `hG2`: $G\le H_i+1$.
* `seed_explicit` dává `Gap` i $L_j(a_k)=3\ell_k+\sigma_k$ pro všechna $j$, tedy $C_*(a_k)=C(a_k)=3\ell_k+\sigma_k$. **Bez
  prahu seedu to neplatí.** Dolní mez $C_*(a_k)\ge3\ell_k+\sigma_k$ i rovnost $C=C_*$ (potřebná v `wrap_upper`, který má $C(a)$,
  ne $C_*(a)$) jsou až za prahem.
* `K_of_columns`: stačí $z+1\le F(a,3^jb)$ pro $j<h$ a $F(a,3^hb)\le z$, a $3^z\le3^Ea^3$. Sloupce $j>h$ se nekontrolují
  (zvětšují jen $K$).

## 2. Zobecnění (A): Lemma P pro součin r seedů

Musí platit **pro každou neprázdnou hlavu $A_R$, $R\subseteq[r]$**, ne jen pro $A_{[r]}$. Po částečném odloupnutí totiž
cesta pokračuje na hlavě $A_{R\setminus J}$.

**(P-i)** $C_*(A_R)\ge\Sigma(R)-\mathrm{def}(R)$. Důkaz: $m=\max R$, $A'=A_{R\setminus m}$, $A_R=3^{\ell_m}A'+c_mA'$,
`stable_bound` pro $(A',c_mA')$ dá $C_*(A_R)\ge3\ell_m+C_*(A')$. Indukcí až k $C_*(a_{\min R})=3\ell_{\min R}+\sigma_{\min R}$.
Ztrácí se $\sigma_m$ za každý prvek kromě nejmenšího, proto přesně $\mathrm{def}(R)$. Práh na $\ell_m$ závisí na $A'$ pro všechna
$R'\subseteq[m-1]$ (konečně mnoho), tedy jen na dříve zvolených $\ell$.

**(P-ii) relativní okraj.** Každý *nepodsoučinový* rozklad $A_R=uc$ ($u,c>1$) má $C_*(u)+C_*(c)\ge\Sigma(R)+G_R$, kde
$$G_R=H_{\min R}+1-\mathrm{def}(R).$$
Důkaz indukcí odebráním $m=\max R$. Bez újmy $d\le f$, $df=A_R$.
* Drahý případ $C_*(d)+C_*(f)>3\ell_m+D$ s $D:=\Sigma(R\setminus m)+\sigma_m+G_R$ (pevné před volbou $\ell_m$): hotovo.
* Levný: `sep_mul` ($a=A'$, $b=c_mA'$, $k=\ell_m$) dá $d\mid c_mA'$, $d\mid3^{\ell_m}A'$; $3\nmid c_mA'$ dá $3\nmid d$;
  `cancel3` dá $A'=di$. Pak $f=a_mi$ a stejnoměrný `stable_bound` dá $C_*(f)\ge3\ell_m+C_*(i)$.
  - $i=1$: $\{d,f\}=\{A',a_m\}$ je podsoučinový. Spor s předpokladem.
  - $\{d,i\}$ podsoučinový vůči $R\setminus m$, tj. $\{A_J,A_{R'\setminus J}\}$: pak $\{d,f\}$ je podsoučinový vůči $R$
    ($f=a_mA_{\cdot}$). Spor.
  - Jinak indukce: $C_*(d)+C_*(i)\ge\Sigma(R')+G_{R'}$, tedy
    $C_*(d)+C_*(f)\ge\Sigma(R)-\sigma_m+G_{R'}=\Sigma(R)+G_R$, protože $\min R'=\min R$ a $\mathrm{def}(R)=\mathrm{def}(R')+\sigma_m$.
* Báze $R=\{k\}$: ostrý `Gap` $a_k$ $H_k$ dá $G_{\{k\}}=H_k+1$.

Logika je správným směrem i bez předpokladu, že čísla $A_J$ jsou různá a že $a_m>A'$. Třída „podsoučinový vůči $R$“ je
uzavřená na krok indukce. Pro $r=2$ to dává $G_{\{1,2\}}=H_1+1-\sigma_2$, s $H_1=n+2+q_2$ tedy $n+3\ge n+2$ (souhlasí s
`prod_head`, který +1 zahazuje).

**Horní mez:** $C_*(A_R)\le C(A_R)\le\sum_{k\in R}C(a_k)=\Sigma(R)$ (`cm`, seedy za prahem).

## 3. Zobecnění (C): Lemma F (r úrovní)

Indukce vnější přes $|R|$ (hlava $A_R$), vnitřní přes `Path`, jako `two_aux` volá `gen_aux`. Tvrzení:
pro cíl $g$ a offset $x$ platí $F(A_R,x)\ge\Sigma(R)+g$, jestliže

1. (okraj) $G_R\ge g$,
2. (stop) $s(x)\ge g+\mathrm{def}(R)$,
3. (odloupnutí) pro každé $\emptyset\ne J\subseteq R$ a $x=T+3^vA_Jy$, $y>0$:
   * $J=R$ (konec, $c=1$): $s(T)+s(y)\ge g+\mathrm{def}(R)$;
   * $J\ne R$: rekurzivně podmínky 1–3 pro hlavu $A_{R\setminus J}$, offset $y$ a cíl $g'=g+\mathrm{def}(J)\dot-\,s(T)$.

Případy `Path`:
* `stop`: $z=C_*(A_R)\ge\Sigma(R)-\mathrm{def}(R)$ (P-i) a $T=x$.
* `plus`: $T\mapsto T+3^wx'$, $C(x')\ge s(x')$.
* `times`, $u=1$: $L(1,r)\ge0$, posun do $w$ (Path vyžaduje $r\ge1$).
* `times`, $c=1$: $u=A_R$, $L(u,r)\ge C_*(A_R)\ge\Sigma(R)-\mathrm{def}(R)$, `Path.unit`: $z\ge s(y)$.
* `times`, $u=A_J$, $J\ne\emptyset,R$: $L(u,r)\ge C_*(A_J)\ge\Sigma(J)-\mathrm{def}(J)$, zbytek indukce na $A_{R\setminus J}$ s
  cílem $g'$. Při $s(T)\ge g+\mathrm{def}(J)$ je $g'=0$ a stačí $C_*(A_{R\setminus J})$-mez (P-i)… pozor, ta dává jen
  $\Sigma-\mathrm{def}$, takže i pro $g'=0$ je třeba, aby rekurze na nižší úrovni vracela $\ge\Sigma(R\setminus J)+0$, ne
  $\Sigma-\mathrm{def}$. To zajistí podmínky 2–3 na nižší úrovni (obsahují $+\mathrm{def}$). Tedy i s nulovým cílem se
  musí ciferná podmínka na podřetězcích ověřit.
* `times`, nepodsoučinový $u$ (včetně $u=A_J$ s $J\not\subseteq R$, $u\mid a_k$ vlastní dělitel ap.): (P-ii) a
  `Path.lower` dají $\ge\Sigma(R)+G_R\ge\Sigma(R)+g'$. Proto potřeba (1) na každé dosažitelné hlavě s *aktuálním* cílem.
* Poznámka: $u$ je podsoučin vůči $R$ právě když $c$ je (kofaktor $A_J$ v $A_R$ je $A_{R\setminus J}$).

**Okraj musí růst s historií.** Na hlavu $A_R$ se cesta dostane s historií bloků $J_1,\dots,J_t$ (rozklad $[r]\setminus R$)
a cílem až $g+\sum_i\mathrm{def}(J_i)$ (když jsou $s(T_i)=0$). Protože $\mathrm{def}$ je nadaditivní
($\mathrm{def}(J\cup J')=\mathrm{def}(J)+\mathrm{def}(J')+\sigma_{\text{větší z minim}}$), nejhorší je jeden blok:
potřeba $H_{\min R}+1-\mathrm{def}(R)\ge g+\mathrm{def}([r]\setminus R)$ pro všechna $R$. Postačí
$$H_k\ \ge\ g+\sigma([r])\quad\text{pro všechna }k .$$
Pro $r=2$: $H_1\ge n+1+q_2$, $H_2\ge n+1$ (T0046 má $n+2+q_2$ a $n+1$). Okraje tedy rostou lineárně s $r$ (přes
$\sigma([r])$), ale závisí jen na parametrech, ne na $\ell$. Seed práh `seed_explicit` je pak
$2\cdot3^{13(\sigma_k+H_k+4)}+\dots$, astronomický, ale explicitní.

**Ciferná podmínka (N) pro řetězce.** Rozbalením rekurze: pro každý uspořádaný rozklad $(J_1,\dots,J_p)$ množiny $[r]$
na neprázdné bloky a každý řetězec
$x=T_0+3^{v_1}A_{J_1}y_1$, $y_i=T_i+3^{v_{i+1}}A_{J_{i+1}}y_{i+1}$ ($y_i>0$):
* konec odloupnutím posledního bloku: $\sum_{i=0}^{p-1}s(T_i)+s(y_p)\ge g+\sum_{i=1}^p\mathrm{def}(J_i)$;
* konec zastavením na hlavě $A_{J_p}$: $\sum_{i=0}^{p-2}s(T_i)+s(y_{p-1})\ge g+\sum_{i=1}^p\mathrm{def}(J_i)$.

Pro $r=2$ je to přesně šest případů (α), (β), (δ1a), (δ1b), (δ2a), (δ2b) z T0046 (3 uspořádané rozklady × 2 konce). Pro
obecné $r$ je to Fubiniho číslo × 2 typů řetězců. Každý musí být pokryt.

## 4. Věta pro r seedů (moje očekávání)

* $U=(3^n-1)/2$, $c_1=2R(q_1;n)$, $c_k=R(q_k;Q_{k-1}n)$ s $Q_k=q_1\cdots q_k$. Pak $\prod c_k=2R(Q_r;n)$ a
  $U\prod c_k+1=3^h$, $h=nQ_r$. $\sigma_1=2q_1$, $\sigma_k=q_k$.
* $b=(UA+1)/3^h$ je celé právě tehdy, když $A\equiv\prod c_k\pmod{3^h}$; stačí $\ell_k\ge h$ pro všechna $k$.
* Sloupec $h$: `wrap_upper` ($1<A$, $3\nmid A$, $U>0$): $F(A,UA+1)\le C(A)+n+1\le S+n+1$.
* Sloupce $j<h$: Lemma F s $g=n+2$ a (N) pro $x=3^jb$.
* `K_of_columns` se $z=S+n+1$, $E=\sigma([r])+n+1$: $3^z=3^E3^{3\sum\ell_k}\le3^EA^3$. Tedy $K(N)\ge h$ a
  $\delta_{st}(N)\le\sigma([r])+n+1$.
* Případ bez odloupnutí (α): $s(b)=1+\sum_{J\subsetneq[r]}s(Uc_J)$ (bloky se nepřekrývají při oddělených $\ell$), s
  $s(Uc_J)=n\prod_{k\in J}q'_k$, $q'_1=2q_1$, $q'_k=q_k$. Snadno $\ge n+2+\mathrm{def}([r])$.

**Důsledek (očekávání):** $n=3$, $q_1=1$, $q_k=3$: $h=3^r$, $\sigma+n+1=2+3(r-1)+4=3r+3$. Tedy
$K_{\max}(3r+3)\ge3^r$ a s monotonií $K_{\max}$ v $D$: $K_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro $\lfloor D/3\rfloor-1\ge2$,
tj. $D\ge9$. Báze $3^{1/3}\approx1{,}442$. Pro $r=2$ je to v rozsahu `cubic_family` ($q_2=3\ge2q_1+1$, $q_2+1=4\le6$).

## 5. Kde se zobecnění může zlomit (kontrolní seznam pro fázi 2)

1. **Nepodsoučinové rozklady.** Složené seedy, společní dělitelé, $A_J\mid A_R$ s $J\not\subseteq R$. Relativní okraj musí
   vylučovat jen podsoučiny *vůči $R$*. Indukce musí odebírat $\max R$ (aby `sep_mul` měl tvar $3^{\ell_m}A'+c_mA'$ s
   pevným $A'$) a musí se ztrácet $\sigma_m$ na úroveň.
2. **Hlavy po částečném odloupnutí.** P a F pro všechna $R$, prahy pro všech $2^{m-1}$ podmnožin před $\ell_m$.
3. **Rovnost čísel $A_J=A_{J'}$.** Neškodí, pokud se tvrdí „pro nějaké $J$ s $u=A_J$“ a (N) platí pro všechny řetězce.
   Jinak je potřeba rozlišitelnost (z oddělení $\ell$).
4. **Posun $u=1$.** Musí se vstřebat do exponentu, ne do $T$.
5. **Přičítání.** $s(T+3^wx')\le s(T)+s(x')$, $s\le C$.
6. **Odloupnutí všeho ($c=1$).** Platí $L(A_R,r)\ge C_*(A_R)$, jen $\Sigma(R)-\mathrm{def}(R)$, ne $\Sigma(R)$. Ciferná
   podmínka musí mít $+\mathrm{def}(R)$.
7. **Ostrost `Gap`.** $G_{\{k\}}=H_k+1$; když autor ztratí +1, nic se nerozbije, jen konstanty.
8. **Pořadí voleb.** $H_k$ závisí na $g$ a všech $\sigma_j$ (parametry). Prahy `sep_mul`/`stable_bound` pro $\ell_m$ závisí
   na $a_1,\dots,a_{m-1}$ a na $G_R$ (neexplicitní, z `Ev`). Ciferné oddělovací podmínky ($\ell_{k+1}-\ell_k\ge f(h,n)$,
   „rozestup hladin“) nesmí záviset na pozdějších $\ell$. Kdyby (N) vyžadovala něco o $\ell_k$ v závislosti na $\ell_{k+1}$,
   je to kruh.
9. **$C_*(a_k)=3\ell_k+\sigma_k$** a $C(a_k)=C_*(a_k)$ potřebuje práh seedu.
10. **Mez $\delta_{st}$.** Potřebuje $C(A)\le S$ (ne jen $C_*$) a $E=\sigma+n+1$. Žádná dolní mez $\delta_{st}$ se
    netvrdí.
11. **Okraj na hlavě po odloupnutí** musí pokrýt cíl zvýšený o $\mathrm{def}$ odloupnutých bloků (bod 3 výše). Snadno se
    přehlédne, protože pro $r=2$ je $\mathrm{def}$ jednoprvkového bloku 0.
12. **Ciferná podmínka (N)** pro všechny uspořádané rozklady, ne jen pro „rostoucí“ pořadí. Typ „zastav“ i „odloupni“.
13. **$K_{\max}$:** monotonie v $D$ je triviální (množina $\{\delta_{st}\le D\}$ roste). Důsledek potřebuje $r\ge2$, tedy
    $D\ge9$, a celočíselnou formu $3^{C_*(N)}\le3^DN^3$.
14. **Konzistence:** báze $3^{1/3}\approx1{,}442<2$ neodporuje horní mezi $K\le2^{\delta_{st}+O(\log\delta_{st})}$. Ale
    $3^{1/3}>2^{1/2}\approx1{,}414$. Pokud nějaká věta v `RESULTS.md` (R-0385, bariéra T0052) říká něco o bázích pod
    $2^{1/2}$, je nutné zkontrolovat, že se netýká této rodiny (nebo že jde o bariéru pro jinou metodu).
