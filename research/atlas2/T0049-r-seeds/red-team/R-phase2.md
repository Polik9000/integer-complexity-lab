# R-phase2 · Oponentura HLAVY.md (Věta R, Důsledek E)

Oponent (red team), samostatný kontext, stejný model. Fáze 1 je v `R-phase1.md` (psáno před otevřením `HLAVY.md`).
Přečteno: `HLAVY.md` celé, `README.md` (D-rekurence, Věta C, Lemma R), `NOTES.md`, z `ZAROVNANI.md` jen předpoklady,
definice uvolněného řetězce a znění Důsledku N\*, Lean viz `R-phase1.md`, `RESULTS.md` (R-0344, R-0358, R-0373, R-0377,
R-0381, R-0385, R-0390), T0052 a T0048 (definice $W_{\mathrm{neg}}$, Důsledek 3).

**Rozsah.** Důsledek N\* (ciferná nerovnost (N) pro všechny řetězce za (Q2) a $(S_\Gamma)$, $\Gamma\ge\Gamma_0(C_0)$) jsem bral
jako **černou skříňku**. Nekontroloval jsem Větu Z, Větu C′ ani nic jiného v `ZAROVNANI.md`. Kontroloval jsem jen, že
předpoklady N\* jsou splněné a že N\* dává přesně to, co Věta R potřebuje. Všechny závěry níže jsou tedy podmíněné
správností N\*.

## Verdikt

**Správně s opravami** (redukce z (N) na $K(N)\ge h$ a $\delta_{st}(N)\le\sigma([r])+n+1$ i Důsledek E). Žádný fatální nález.
Lemma P a Lemma F jsem rekonstruoval nezávisle ve fázi 1 a shodují se s `HLAVY.md` až na značení. Opravy se týkají
evidenčních štítků, zastaralého `README.md` a několika chybějících vět.

## Srovnání s plánem z fáze 1

| bod z `R-phase1.md` | v `HLAVY.md` | stav |
|---|---|---|
| relativní okraj vůči podsoučinům *vzhledem k $S$* | „semínkový“ rozklad je definován vůči $S$ ($J\subsetneq S$) | v pořádku |
| P pro všechny hlavy $A_S$, prahy pro všechna $S'\subseteq[k-1]$ | Lemma P pro každé neprázdné $S$, (L2) | v pořádku |
| ztráta $\sigma_m$ na úroveň, okraj $H_{\min S}+1-\mathrm{def}(S)$ | $\mathrm{RelGap}(S,H^*-\mathrm{def}(S))$, ostrá nerovnost drží +1 | v pořádku (jednotné $H^*$) |
| okraj musí krýt cíl zvýšený o $\mathrm{def}$ historie | $H^*-\mathrm{def}(S)+1\ge g+\Delta_h$ z $\Delta_h+\mathrm{def}(S)\le\sigma([r])$ | v pořádku |
| ciferná podmínka pro všechny uspořádané rozklady, oba konce | $\mathrm{CC}(x,g)$ s $T_{p+1}=y_p$, $R_{p+1}$ = zbytek | v pořádku (sjednocený tvar) |
| $u=1$, přičítání, $c=1$, nepodsoučinový $u$ | všechny případy v důkazu Tvrzení($S$) | v pořádku |
| $C_*(a_k)=C(a_k)=3\ell_k+\sigma_k$ jen za prahem seedu | (L1) přes `seed_explicit` | v pořádku |
| pořadí voleb | (L1)–(L3) závisí jen na parametrech a dřívějších $\ell$; $\Gamma_0$ na $\ell$ nezávisí | v pořádku |
| mez $\delta_{st}$ přes $C(A)\le\sum C(a_k)$ | `wrap_upper` + (L1) | v pořádku |
| konzistence s R-0385 (báze $>2^{1/2}$) | nezmíněno | nález 8 |

## Kontrola řádek po řádku

### Volba parametrů
* $3\nmid c_k$: $R(q;L)\equiv1\pmod3$ pro $L\ge1$, tedy $c_1\equiv2$, $c_k\equiv1$. Správně.
* (L1): `seed_explicit (c_k) (H^*)` dává `Gap` a $L_j(a_k)=3\ell_k+\sigma_k$ pro všechna $j$, tedy $C_*=C=3\ell_k+\sigma_k$.
  Předpoklad `¬3 ∣ c` splněn.
* (L2): práh závisí na $B=A_{S'}$, $c_k$ a $D=\Lambda_{S'}+H^*-\mathrm{def}(S')$, tedy jen na $\ell_j$, $j<k$, a na $H^*$. Postupná
  volba je možná.
* (L3): $\Gamma_0(C)=w_*+2h+3\delta_1+\dots$ a $w_*\ge w_0=h+n$, tedy $\Gamma_0\ge3h+2n\ge2h+2n$. Tvrzení „$\Gamma\ge2h+2n$“ platí.
  Superrostoucí podmínka z `README.md` je tím splněná s tamním parametrem $g=0$ (pozor na kolizi značení, nález 5).

### Lemma P
* `sep_mul` (přesné předpoklady z `Separation.lean`): $0<a$, $k\ge2((3^D)^{13}+b)+a+b$, $0<d\le f$, $df=3^ka+b$,
  $C_*(d)+C_*(f)\le3k+D$. V důkazu: $a=B>0$, $b=cB$, $k=\ell_m$ za prahem, $d=u\le f=v$, $uv=3^{\ell_m}B+cB$, sporný předpoklad
  $C_*(u)+C_*(v)\le3\ell_m+D$. Vše sedí.
* `cancel3`: $3\nmid u$ plyne z $u\mid A_S$ a $3\nmid A_S$ (každé $a_k\equiv c_k\not\equiv0$, protože $\ell_k\ge1$). Správně (v
  `prod_head` se to bere z $u\mid c_2a_1$, obojí funguje).
* `stable_bound` stejnoměrně přes $i\le B$, $v\le cB$ (`Ev.finite`/`Ev.bound` jako v `prod_head`). Použito s $i\mid B$ a $ci\le cB$.
  Správně.
* (i): $C_*(A_S)\ge3\ell_m+C_*(B)$ a $\Lambda_S=\Lambda_{S'}+3\ell_m+\sigma_m$ (zde je potřeba (L1) pro $a_m$),
  $\mathrm{def}(S)=\mathrm{def}(S')+\sigma_m$, protože $m=\max S\ne\min S$. Správně.
* (ii), případ $i=1$: $\{B,a_m\}$, $J=S'$ je neprázdná vlastní podmnožina. Správně.
* (ii), případ $i>1$, $\{u,i\}$ semínkový vůči $S'$: oba podpřípady ($u=A_J$ nebo $u=A_{S'\setminus J}$) dávají semínkový rozklad
  vůči $S$. Správně. Směr implikace je ten potřebný (nesemínkový vůči $S$ ⇒ nesemínkový vůči $S'$), bez předpokladu, že čísla
  $A_J$ jsou různá.
* (ii), jinak: $\mathrm{RelGap}(S',H')$ a $C_*(v)\ge3\ell_m+C_*(i)$ dají $>3\ell_m+D$, spor. Závěr
  $>\Lambda_S+H^*-\mathrm{def}(S)$: aritmetika v $\mathbb N$ je v pořádku, protože $H^*\ge\sigma([r])\ge\mathrm{def}(S')+\sigma_m$.
* Báze $|S|=1$: $\mathrm{RelGap}(\{k\},H^*)=\mathrm{Gap}(a_k,H^*)$, (i) triviálně. Správně.
* Ověřil jsem, že případ $A_J\mid A_S$ s $J\not\subseteq S$ skutečně nastává: seed může dělit jiný seed (`R-example.txt`, např.
  $11\mid3^5+R(2;2)$, $29\mid3^{13}+R(2;2)$, 36 instancí). Dělitelnost závisí jen na $\ell_3\bmod\mathrm{ord}_{a_1}(3)$, takže
  nastává i pro libovolně velká $\ell_3$ za všemi prahy. Na hlavě $A_{\{2,3\}}$ pak cesta smí odloupnout $u=a_1$. Definice vůči
  $S$ to zařadí mezi nesemínkové a Lemma P(ii) to pokryje. V pořádku, ale stojí za jednu větu (nález 4).

### Lemma F
* $\mathrm{CC}(x,g)$ se shoduje s mou podmínkou (N) z fáze 1: konec „odloupnutím“ je $R_{p+1}=\emptyset$, konec „zastavením“ je
  $R_{p+1}\ne\emptyset$, v obou případech $T_{p+1}=y_p$. Pro $r=2$ to je šest případů (α)–(δ2b) z T0046.
* `stop`: $y'=0$, tedy $y=T$; $z=C_*(A_S)\ge\Lambda_S-\mathrm{def}(S)$ (P(i)); CC se zbytkem $S$. Správně.
* `plus`: $s(T+3^wx')\le s(T)+s(x')\le s(T)+C(x')$ (`sa`, `sp`, `sC`, $x'>0$). Správně.
* `times`, $u=1$: $c=A_S$, $L(1,\rho)\ge0$, posun do $w+\rho$. Správně.
* `times`, $c=1$: $L(A_S,\rho)\ge C_*(A_S)$ (`star_le`) $\ge\Lambda_S-\mathrm{def}(S)$; Tvrzení($\emptyset$) přes `Path.unit`.
  Nový člen historie $(S,T,w+\rho,y'')$ má tvar řetězu z CC: $y=T+3^{w+\rho}A_Sy''$, $y''\ge1$ (`hy`). Správně.
* `times`, $u=A_J$, $\emptyset\ne J\subsetneq S$: $c=A_{S\setminus J}$, $L(u,\rho)\ge\Lambda_J-\mathrm{def}(J)$ (P(i) pro $J$), vnější
  indukce na $|S\setminus J|<|S|$. Sečtení: $\Lambda_J+\Lambda_{S\setminus J}=\Lambda_S$, $\mathrm{def}(J)$ se odečte. Správně.
  Pokud $u=A_J=A_{J'}$ pro dvě různá $J$, stačí vybrat libovolné, protože CC platí pro všechny řetězy.
* `times`, jinak: $u,c>1$ a $u$ není podsoučin vůči $S$; pak ani $c$ není (kofaktor $A_J$ je $A_{S\setminus J}$), tedy rozklad je
  nesemínkový. $z\ge C_*(u)+C_*(c)\ge\Lambda_S+H^*-\mathrm{def}(S)+1$ (P(ii), `star_le`, `Path.lower`). Okraj
  $H^*-\mathrm{def}(S)+1\ge g+\Delta_h$ plyne z $\Delta_h+\mathrm{def}(S)\le\sigma([r])$, protože bloky historie a $S$ jsou
  disjunktní a $\mathrm{def}(R)\le\sigma(R)$. Správně. Kombinatorika ověřena (`R-checks.txt`, část 3): přesné maximum je
  $\sigma([r])-\sigma_1$, takže $H^*$ má rezervu $\sigma_1+1$ (beze změny výsledku).
* $S=\emptyset$: `Path.unit` a CC s $R_{p+1}=\emptyset$. Správně.
* Vnitřní indukce přes `Path` musí mít motiv zobecněný přes hlavu (jako `gen_aux`, `two_aux`: `a' = a →`). Na papíře je to
  implicitní, v pořádku.
* Nerovnost Tvrzení($S$) obsahuje odčítání $-\Sigma_h$. Čtena v $\mathbb Z$ je správně. S oříznutým odčítáním v $\mathbb N$ také
  projde (ověřil jsem oba podpřípady v kroku $u=A_J$), ale text by to měl říct (nález 5).

### Věta R
* Celočíselnost $b$: $A\equiv\prod c_k\pmod{3^{\ell_1}}$, $\ell_1\ge\Gamma\ge h$. Správně. Numericky `R-checks.txt` část 1.
* Sloupec $h$: `wrap_upper` potřebuje $1<A$, $3\nmid A$, $U>0$ (vše platí, v textu nevyjmenováno). $C(A)\le\sum C(a_k)$ iterací
  `cm`, $\sum C(a_k)=\Lambda_{[r]}$ z (L1), $s(U)=n$. Správně.
* Případ $p=0$: rozvoj $x=3^jb=\sum_{K\ne\emptyset}3^{\ell(K)-i}c_{[r]\setminus K}U+3^j$ je správně (z $Uc_{[r]}+1=3^h$). Bloky
  se nepřekrývají: rozestupy $\ge\Gamma\ge h+n$, kusy $<3^{h+n}$, nejnižší blok na pozici $\ge\ell_1-h>h>j$. Odhad
  $s(x)\ge1+n+n\sigma([r])$ potřebuje, aby jednoprvková $\{k\}$ byla vlastní podmnožina, tedy $r\ge2$ (je v předpokladech). Pak
  $n\sigma([r])\ge\sigma([r])=\mathrm{def}([r])+\sigma_1\ge\mathrm{def}([r])+1$. Správně. Vzorec $s(c_IU)=n\prod_{k\in I}\sigma_k$ i
  přesný vzorec pro $s(b)$ ověřen numericky pro 11 sad parametrů, $r\le5$ (`R-checks.txt`, část 1).
* Případ $p\ge1$, D-rekurence: s $D_t:=UA_{S_t}-3^{i_t}y_t$ dosazením
  $3^{i_{t-1}}y_{t-1}=3^{i_{t-1}}T_t+A_{R_t}3^{i_t}y_t$ vyjde $3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}$ pro $t\le p$, a pro $t=p+1$ s
  $D_{p+1}=U$, $T_{p+1}=y_p$. $D_0=UA-3^ix=-1$. $D_t\ge1$: z $T_t\ge0$ je $3^{i_t}A_{R_t}y_t\le UA_{S_{t-1}}-D_{t-1}$, odtud
  $D_t\ge0$ (pro $t=1$ díky $A_{R_1}\ge2$); $D_t=0$ dá $3^{i_{t-1}}T_t=-D_{t-1}$, tj. $=1$ pro $t=1$ (spor s $i_0\ge1$) nebo $<0$
  pro $t\ge2$. Správně, ale v `HLAVY.md` jen citováno (nález 3; totéž ověřila první oponentura T0049 v `phase1.md`).
  Numericky: 44 000 náhodných řetězů z $x=3^jb$, identita, $D_t\ge1$, $X_t\ge0$, $3\mid X_t$ a $\sum s(X_t)=\sum s(T_t)$ bez
  jediného selhání (`R-checks.txt`, část 2).
* Uvolněný řetězec: $X_t=3^{i_{t-1}}T_t\ge0$, $3\mid X_t$ (protože $i_{t-1}\ge i_0=h-j\ge1$), $D_1,\dots,D_p\ge1$, $D_0=-1$,
  $D_{p+1}=U$, $R_1,\dots,R_p$ neprázdné. To je přesně definice z `ZAROVNANI.md`. Předpoklady N\*: (Q2) z volby $q_k\ge2$,
  $r\ge2$, $(S_\Gamma)$ z (L3) s $\Gamma=\Gamma_0(C_0)$ a stejné $C_0=n+1+\sum_{k\ge2}\sigma_k$. Závěr N\* je (N) s
  $n+2+\sum_t\mathrm{def}(R_t)$, což je $\mathrm{CC}(3^jb,n+2)$. Shoda úplná.
* `K_of_columns`: $0<A$; $z=\Lambda_{[r]}+n+1=3\ell([r])+\sigma([r])+n+1$, takže $3^z=3^E3^{3\ell([r])}\le3^EA^3$ z
  $A\ge3^{\ell([r])}$; `hlow` je Lemma F s $g=n+2$; `hup` je sloupec $h$. Závěr $h\le K(N)$ a $3^{C_*(N)}\le3^EN^3$ pro
  $N=3^kA+b$, $k$ za prahem `trajectory`. Správně.

### Důsledek E
* $n=3$, $q_1=1$, $q_k=3$: (Q2) platí, $h=3\cdot3^{r-1}=3^r$, $\sigma([r])+n+1=2+3(r-1)+4=3r+3$. Správně.
* $K_{\max}$ je neklesající (množina $\{\delta_{st}\le D\}$ roste). Pro $D\ge9$ je $r=\lfloor D/3\rfloor-1\ge2$ a $3r+3\le D$.
  Tedy $K_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}\ge3^{D/3-5/3}$. Správně (`R-checks.txt`, část 5, $D\le400$, $r\le40$).
* Pro $r=2$ (tj. $D=9,10,11$) to už je `FORMALLY VERIFIED`: `cubic_family` s $n=3$, $q_1=1$, $q_2=3$ ($2q_1+1=3\le q_2$,
  $q_2+1=4\le2q_1n=6$) dává $K\ge9$, $\delta_{st}\le9$. Od $D=12$ je E silnější než nejlepší kubická volba (27 proti 20, při
  $D=30$ 19 683 proti 440; `R-checks.txt`).
* Poznámka k volbě: $\max_qq^{1/q}$ přes celá čísla je v $q=3$ a $3^{1/3}>2^{1/2}=4^{1/4}$. Platí ale jen vůči dokázané horní
  mezi $\delta_{st}\le\sigma+n+1$; skutečné $\delta_{st}$ těchto $N$ pro $r\ge3$ neznáme (nález 6).

### Konzistence s `RESULTS.md`
* **R-0358/R-0381** ($K\le2^{\delta_{st}+O(\log\delta_{st})}$): $3^{1/3}\approx1{,}442<2$. Bez rozporu.
* **R-0385 (T0052)**: (a) říká, že horní mez $K_{\max}(d)\le A2^{\beta d}d^k$ (nebo totéž pro $W_{\mathrm{neg}}$) s $\beta<1/2$ by
  vynutila složenost $a_m$. Důsledek E dává $K_{\max}(D)\ge2^{0{,}5283D-2{,}65}$, takže předpoklad (a) je pro $K_{\max}$
  **nepravdivý** a (a) je prázdná implikace. Přes T0048 Důsledek 3(b′) navíc
  $W_{\mathrm{neg}}(d)\ge(e/d)\,3^{\lfloor d/3\rfloor-1}-1{,}06d-2{,}64$ pro velká $d$, takže totéž platí pro $W_{\mathrm{neg}}$ a „cíl 1“
  T0052 ($W_{\mathrm{neg}}\le\mathrm{poly}$) je vyvrácen. (a′) pro $\beta\ge\log_23/3\approx0{,}528$ a heuristická bariéra $2^{2/3}\approx1{,}587$
  zůstávají smysluplné: E je pod nimi. **Rozpor to není**, ale záznamy je potřeba upravit (nález 8).
* **R-0373, R-0377**: „superpolynomiální dolní mez zůstává podmíněná (H-0014)“. E by to nahradila (relativně k N\*).
* **R-0344** ($\delta_{st}<4{,}61\Rightarrow K\le7$): pro $N$ z E je $K\ge9$, tedy z R-0344 plyne $\delta_{st}(N)\ge4{,}61$. Pro $r=2$
  to potvrzuje i T0057 ($\delta_{st}\ge2q_1+q_2-o(1)=5-o(1)$). Bez rozporu.
* R-0314 (meze v $N$) a T0046/T0044 rodiny: bez rozporu (E je silnější od $D=12$).

## Nálezy

| # | závažnost | místo | popis | oprava |
|---|---|---|---|---|
| 1 | needs fix | `HLAVY.md`, celé | Lemma P, Lemma F, Věta R a Důsledek E nemají evidenční štítek (CLAUDE.md §3.2, §4). Důsledek E je „nepodmíněný“ jen ve smyslu bez H-0014 a bez prvočísel; stojí na N\*, který prochází oponenturou. | Lemma P, F: `PROVEN` (ruční důkaz, obecné $r$; pro $r=2$ `FORMALLY VERIFIED` jako `prod_head`, `two_aux`). Věta R, Důsledek E: `PROVEN` relativně k Důsledku N\* (do jeho přijetí výslovně podmíněně). Pro $r=2$ / $D\in\{9,10,11\}$ `FORMALLY VERIFIED` (`cubic_family`). |
| 2 | needs fix | `README.md` T0049; `ZAROVNANI.md` ř. 4 | README je v rozporu s `HLAVY.md`: Verdikt „Outcome B“, „(N) obecně neověřeno“, „Ani jedno netvrdíme“, zobecnění `prod_head`/`F_two_lower` „nezačato“. `ZAROVNANI.md` odkazuje na oddíl README „Věta Z a Důsledek N\*“, který neexistuje. | Aktualizovat README (verdikt, odkazy na `ZAROVNANI.md` a `HLAVY.md`, stavy), případně `RESULTS.md` při zápisu. |
| 3 | cosmetic | Věta R, $p\ge1$ | Odvození D-rekurence z CC a hlavně $D_t\ge1$ jen citováno. Je správné (ověřeno ručně i numericky), ale `HLAVY.md` se prohlašuje za důkaz. | Doplnit 3–4 řádky: dosazení, $D_t\ge0$ z $T_t\ge0$ a $A_{R_t}\ge2$, $D_t=0$ vede ke sporu s $3\mid X_1$ resp. $T_t\ge0$. |
| 4 | cosmetic | Lemma P, definice RelGap | Definice „semínkový vůči $S$“ je správná, ale text neříká, že $A_J\mid A_S$ s $J\not\subseteq S$ skutečně nastává (seed dělí jiný seed, `R-example.txt`) a že to pokrývá právě RelGap. Případný čtenář by mohl namítnout opak. | Jedna věta: tyto rozklady jsou nesemínkové a důkaz (ii) je pokrývá; různost čísel $A_J$ není potřeba. |
| 5 | cosmetic | značení | $g$ v `README.md` (volný parametr superrůstu, $\lambda=h+2n+g-1$) koliduje s cílem $g$ v Lemmatu F. V Lemmatu P je $v$ jednou kofaktor, jednou mez posunu ve `stable_bound`; $c$ je $c_m$ i kofaktor v `Path`. Tvrzení($S$) obsahuje odčítání, které je třeba číst v $\mathbb Z$. | Přejmenovat (např. $g_{\rm README}\to\gamma$, mez posunu $v\to t$), říct „v $\mathbb Z$“. |
| 6 | cosmetic | Důsledek E, poznámka k volbě | „Pro tuto konstrukci je $3^{1/3}$ nejlepší základ“ platí vůči dokázané horní mezi $\delta_{st}\le\sigma+n+1$, ne vůči skutečnému $\delta_{st}$, které pro $r\ge3$ neznáme. | „Pro tuto konstrukci a tuto mez na $\delta_{st}$ …“ |
| 7 | cosmetic | Důsledek E | Chybí zmínka, že případ $r=2$ ($D=9,10,11$) je už formálně ověřený přes `cubic_family` ($n=3,q_1=1,q_2=3$). Je to užitečná nezávislá kontrola konstant. | Doplnit větu. |
| 8 | needs fix (při zápisu) | `RESULTS.md` R-0385, R-0373, R-0377; T0052 | Přijetím E se předpoklad R-0385 (a) ($\beta<1/2$) stane nepravdivým pro $K_{\max}$ i (přes T0048 Důsledek 3(b′)) pro $W_{\mathrm{neg}}$; „cíl 1“ T0052 ($W_{\mathrm{neg}}\le\mathrm{poly}$) je vyvrácen; věta „superpolynomiální dolní mez zůstává podmíněná (H-0014)“ v R-0373/R-0377 je překonaná. Nejde o rozpor, jen o důsledky. | Při zápisu R-záznamu pro E uvést tyto důsledky (relativně k N\*) a upravit kontext v R-0385/T0052. |

Bez nálezu (zkontrolováno a v pořádku): celočíselnost $b$; sloupec $h$; případ $p=0$; hypotézy `sep_mul`, `cancel3`,
`stable_bound`, `seed_explicit`, `wrap_upper`, `K_of_columns`; všechny případy `Path` v Lemmatu F; okrajová nerovnost
$H^*-\mathrm{def}(S)+1\ge g+\Delta_h$; báze $S=\emptyset$; pořadí voleb $\ell_k$; shoda předpokladů a závěru N\* s CC;
aritmetika a monotonie v Důsledku E.

## Co tato oponentura neukazuje

* Nic o správnosti Důsledku N\* (Věta Z, Věta C′). Bez N\* nestojí Věta R ani Důsledek E pro $r\ge3$.
* Lemma P a Lemma F pro obecné $r$ jsou jen na papíře. Kontroloval jsem je ručně proti Lean důkazům pro $r=2$; nic jsem
  neformalizoval.
* Numerické kontroly (`R-checks.py`) ověřují jen identity konstrukce, převod řetězu na D-rekurenci a kombinatoriku okraje, na
  malých parametrech a s úrovněmi pod $\Gamma_0$ (identity na tom nezávisí). Hodnoty $C$, $C_*$, $F$ pro tato čísla spočítat nejde.
  Minimální rezerva (N) na náhodných řetězech (1) je jen `OBSERVATION` bez síly pro N\*.

## Reprodukce

Z adresáře `research/atlas2/T0049-r-seeds/red-team/`, Python 3.13, jen standardní knihovna:
```
python3 -I R-checks.py > R-checks.txt    # asi 6,5 min (ciferné součty 3000místných čísel v části 2)
python3 -I R-example.py > R-example.txt  # < 1 s
```
Prostředí: 4 vlákna, Linux. Celkem asi 7 CPU-minut.
