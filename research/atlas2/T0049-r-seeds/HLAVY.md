# T0049-self, 25. 12. 2026: Věta R (r semínek: z (N) mez na K) a Důsledek E (exponenciální dolní mez pro $K_{\max}^{st}$)

Značení je stejné jako v `README.md` a `ZAROVNANI.md`. Parametr $g$ z `README.md` (volnost superrůstu) zde nepoužíváme;
$g$ níže je cíl v Lemmatu F. Rozdíly typu $g+\Delta-\Sigma$ čteme v $\mathbb Z$.

**Stav** (oponentura `red-team/R-phase1.md`, `R-phase2.md`: správně s opravami, zapracováno):
- Lemma P a Lemma F jsou `PROVEN` (ruční důkaz pro obecné $r$). Pro $r=2$ jim odpovídají formálně ověřené `prod_head` a `two_aux`/`F_two_lower`.
- Věta R a Důsledek E jsou `PROVEN` relativně k Důsledku N\* (`ZAROVNANI.md`, oponentura správně s opravami). Pro $r\ge3$ na N\*
  stojí celé.
- Lean vyžaduje $n,q_1\ge1$ a $2q_1+1\le q_2\le2q_1n-1$. Specializace pro $9\le D<12$ je `FORMALLY VERIFIED`: `cubic_family` s $n=3$, $q_1=1$, $q_2=3$ dává
  $K\ge9$ a $\delta_{st}\le9$.

Lean pojmy z T0044/T0046 (`Atlas/Affine.lean`, `Atlas/Factors.lean`, `Atlas2/Quadratic.lean`, `Atlas2/Cubic.lean`):
- $\star(m)=C_*(m)$ je stabilní složitost.
- $F(a,x)$ je nejlevnější cesta (`Path`) z hlavy $a$ s posunem $x$. Kroky cesty:
  - `stop`: posun 0, cena $\star(a)$;
  - `plus`: přičtení $x'$ za $C(x')\ge s(x')$;
  - `times`: hlava $a=u\cdot c$, posun $3^\rho uy$, cena $L(u,\rho)\ge\star(u)$, dál hlava $c$ s posunem $y>0$; přitom $3\nmid u$.
- Platí `Path.lower` (cesta z hlavy $c$ stojí $\ge\star(c)$) a `Path.unit` (z hlavy 1 stojí $\ge s(y)$).
- $\mathrm{Gap}(a,H)$: každý rozklad $a=df$ s $d,f>1$ má $\star(d)+\star(f)>\star(a)+H$.

Pro neprázdné $S\subseteq[r]$:
- $\Lambda_S:=\sum_{k\in S}\star(a_k)$;
- $\mathrm{def}(S)=\sum_{k\in S,\,k\ne\min S}\sigma_k$.

Pořadí $R_1,\dots,R_p$ se zbytkem $R_{p+1}$ je jako v `README.md`.

## Volba parametrů

Dáno je $r\ge2$ a $n,q_1,\dots,q_r\ge1$ (podmínka (Q2) z první verze odpadla spolu s ní v `ZAROVNANI.md`). Položme:
- $G=n+2$;
- $H^*=G+\sigma([r])$;
- $C_0=n+1+\sum_{k\ge2}\sigma_k$;
- $\Gamma=\Gamma_0(C_0)$ z `ZAROVNANI.md`.

Úrovně $\ell_1<\ell_2<\dots<\ell_r$ volíme postupně tak, aby platilo:
- **(L1)** $\ell_k$ je za explicitním prahem `seed_explicit` pro $(c_k,H^*)$. Pak $\mathrm{Gap}(a_k,H^*)$ a
  $\star(a_k)=C(a_k)=3\ell_k+\sigma_k$. Přitom $3\nmid c_k$, protože $c_1\equiv2$ a $c_k\equiv1\pmod3$.
- **(L2)** $\ell_k$ je za prahem Lemmatu P pro všechna $B=A_{S'}$, $\emptyset\ne S'\subseteq[k-1]$, s $c=c_k$. Prahy závisí jen na
  $\ell_1,\dots,\ell_{k-1}$, takže postupná volba je možná.
- **(L3)** $\ell_1\ge\Gamma$ a $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma$, tedy $(S_\Gamma)$. Z toho plyne i superrostoucí podmínka z `README.md`, protože
  $\Gamma\ge2h+2n$.

## Lemma P (relativní okraj součinu; zobecnění `prod_head`)

**Relativní okraj.** $\mathrm{RelGap}(S,H)$ znamená: každý rozklad $A_S=uv$ s $u,v>1$, který není **semínkový** (tj.
$\{u,v\}\ne\{A_J,A_{S\setminus J}\}$ pro všechna $\emptyset\ne J\subsetneq S$), má $\star(u)+\star(v)>\Lambda_S+H$.
- Pro $|S|=1$ je to $\mathrm{Gap}(a_k,H)$.
- Semínkovost se posuzuje jen vůči $S$. Rozklad $A_S=uv$ s $u=A_J$ pro $J\not\subseteq S$ (seed může dělit jiný seed nebo jejich
  součin, `red-team/R-example.txt`) je nesemínkový a RelGap ho pokrývá. Různost čísel $A_J$ potřeba není.

**Lemma P.** Za (L1), (L2) platí pro každé neprázdné $S\subseteq[r]$:
- (i) $\star(A_S)\ge\Lambda_S-\mathrm{def}(S)$;
- (ii) $\mathrm{RelGap}(S,H^*-\mathrm{def}(S))$.

*Důkaz* (indukcí podle $|S|$; pro $|S|=1$ jde o (L1)). Ať $m=\max S$, $S'=S\setminus\{m\}\ne\emptyset$, $B=A_{S'}$ a $c=c_m$, takže
$A_S=(3^{\ell_m}+c)B$. Podle indukce platí (i), (ii) pro $S'$. Položme $H'=H^*-\mathrm{def}(S')$ a $D=\Lambda_{S'}+H'$.

Pro $\ell_m$ za prahem (stejné odhady jako v `prod_head`):
- `stable_bound` a `Ev.bound` přes všechna $i\le B$ a $v\le cB$ dávají $\star(3^{\ell_m}i+v)\ge3\ell_m+\star(i)$;
- `sep_mul` platí s $a:=B$, $b:=cB$ a $D$.

(i): Volbou $i=B$, $v=cB$ dostaneme $\star(A_S)\ge3\ell_m+\star(B)\ge3\ell_m+\Lambda_{S'}-\mathrm{def}(S')$. To je
$\Lambda_S-\mathrm{def}(S)$, protože $\Lambda_S=\Lambda_{S'}+3\ell_m+\sigma_m$ a $\mathrm{def}(S)=\mathrm{def}(S')+\sigma_m$.

(ii): Ať $A_S=uv$, $1<u\le v$, a ať rozklad není semínkový. Předpokládejme sporem $\star(u)+\star(v)\le3\ell_m+D$.
- `sep_mul` dá $u\mid cB$ a $u\mid3^{\ell_m}B$.
- Protože $3\nmid A_S$, je $3\nmid u$ a podle `cancel3` platí $u\mid B$. Píšeme $B=ui$ a $v=(3^{\ell_m}+c)i$.
- Pro $i=1$ je $\{u,v\}=\{A_{S'},a_m\}$, a to je semínkový rozklad ($J=S'$).
- Pro $i>1$ je $\star(v)\ge3\ell_m+\star(i)$, kde $u,i>1$ a $ui=B$.
  - Kdyby $\{u,i\}=\{A_J,A_{S'\setminus J}\}$, bylo by $\{u,v\}=\{A_J,A_{S\setminus J}\}$ nebo $\{A_{S'\setminus J},A_{S\setminus(S'\setminus J)}\}$,
    tedy semínkový rozklad.
  - Jinak podle $\mathrm{RelGap}(S',H')$ platí $\star(u)+\star(i)>\Lambda_{S'}+H'$, tedy $\star(u)+\star(v)>3\ell_m+D$, což je spor.

Proto $\star(u)+\star(v)>3\ell_m+\Lambda_{S'}+H'=\Lambda_S+(H'-\sigma_m)=\Lambda_S+H^*-\mathrm{def}(S)$. ∎

## Lemma F (víceúrovňový odhad cest; zobecnění `two_aux`/`F_two_lower`)

**Řetězová podmínka** $\mathrm{CC}(x,g)$: pro každé $p\ge0$, každé disjunktní neprázdné $R_1,\dots,R_p\subseteq[r]$ a každé rozklady
$$x=T_1+3^{v_1}A_{R_1}y_1,\quad y_{t-1}=T_t+3^{v_t}A_{R_t}y_t\ (2\le t\le p),\qquad T_t\ge0,\ y_t\ge1,\ v_t\ge0$$
platí $\sum_{t=1}^{p+1}s(T_t)\ge g+\sum_{t=1}^{p+1}\mathrm{def}(R_t)$. Zde $T_{p+1}:=y_p$, $y_0:=x$ a $R_{p+1}=[r]\setminus\bigcup_{t\le p}R_t$
(pro $p=0$ je to $s(x)\ge g+\mathrm{def}([r])$; $\mathrm{def}(\emptyset)=0$).

**Lemma F.** Platí-li (i), (ii) Lemmatu P pro všechna neprázdná $S$, $H^*\ge g+\sigma([r])$ a $\mathrm{CC}(x,g)$, pak
$F(A_{[r]},x)\ge\Lambda_{[r]}+g$.

*Důkaz.*

**Historie** je začátek řetězu z $\mathrm{CC}$, tj. $(R_u,T_u,v_u,y_u)_{u\le t}$. Značíme:
- $S=[r]\setminus\bigcup_{u\le t}R_u$ (současná hlava $A_S$, $A_\emptyset=1$);
- $y:=y_t$ (současný posun);
- $\Sigma_h=\sum_{u\le t}s(T_u)$ a $\Delta_h=\sum_{u\le t}\mathrm{def}(R_u)$.

**Tvrzení($S$).** Pro každou historii se současnou hlavou $A_S$, každou cestu $\mathrm{Path}(A_S,y',z)$ a každá $T,w$ s
$y=T+3^wy'$ platí
$$\Lambda_S+g+\Delta_h-\Sigma_h\le s(T)+z\qquad(\Lambda_\emptyset=0).$$
Lemma F je Tvrzení($[r]$) pro prázdnou historii, $T=0$, $w=0$ a nejlepší cestu.

*$S=\emptyset$.* Je $z\ge s(y')$ (`Path.unit`), tedy $s(T)+z\ge s(T+3^wy')=s(y)$. Podmínka $\mathrm{CC}$ pro řetěz „historie + konec“
($R_{p+1}=\emptyset$, $T_{p+1}=y$) dává $\Sigma_h+s(y)\ge g+\Delta_h$.

*$S\ne\emptyset$* (indukce podle $|S|$, uvnitř indukce podle cesty).
- `stop`: $y'=0$, $y=T$ a $z=\star(A_S)\ge\Lambda_S-\mathrm{def}(S)$. Podmínka $\mathrm{CC}$ pro řetěz „historie + konec se zbytkem $S$“ dává
  $\Sigma_h+s(y)\ge g+\Delta_h+\mathrm{def}(S)$.
- `plus` $x'$: Indukci použijeme s $T':=T+3^wx'$. Pak $s(T')\le s(T)+s(x')\le s(T)+C(x')$.
- `times` $u,c,\rho,y''$ ($A_S=uc$, $y'=3^\rho uy''$, $z=L(u,\rho)+z''$):
  - $u=1$: indukce s $w+\rho$.
  - $c=1$, tedy $u=A_S$: rozšíříme historii o $(S,T,w+\rho,y'')$ a použijeme Tvrzení($\emptyset$) s nulovým $T$. Pak
    $z''\ge g+\Delta_h+\mathrm{def}(S)-\Sigma_h-s(T)$ a $L(u,\rho)\ge\star(A_S)\ge\Lambda_S-\mathrm{def}(S)$. Sečtením dostaneme tvrzení.
  - $u=A_J$ pro nějaké $\emptyset\ne J\subsetneq S$, tedy $c=A_{S\setminus J}$: rozšíříme historii o $(J,T,w+\rho,y'')$ a použijeme
    Tvrzení($S\setminus J$). Dostaneme $z''\ge\Lambda_{S\setminus J}+g+\Delta_h+\mathrm{def}(J)-\Sigma_h-s(T)$, a dále
    $L(u,\rho)\ge\Lambda_J-\mathrm{def}(J)$. Sečtením vyjde tvrzení, protože $\Lambda_J+\Lambda_{S\setminus J}=\Lambda_S$.
  - Jinak $u,c>1$ a rozklad není semínkový. Pak $z\ge\star(u)+\star(c)>\Lambda_S+H^*-\mathrm{def}(S)$ (Lemma P(ii), `Path.lower`).
    Stačí $H^*-\mathrm{def}(S)+1\ge g+\Delta_h$. To platí, protože skupiny historie rozkládají $[r]\setminus S$, takže
    $\Delta_h+\mathrm{def}(S)\le\sigma([r])$. ∎

## Věta R

**Věta R.** Za volby parametrů výše položme $A=A_{[r]}$ a $b=(UA+1)/3^h$ (celé číslo, protože $UA+1\equiv Uc_{[r]}+1=3^h\pmod{3^{\ell_1}}$
a $\ell_1\ge h$). Pro všechna dost velká $k$ má $N=3^kA+b$:
$$K(N)\ \ge\ h=n\textstyle\prod_kq_k,\qquad 3^{C_*(N)}\le3^{\sigma([r])+n+1}N^3,\ \text{tj.}\ \delta_{st}(N)\le\sigma([r])+n+1=2q_1+\sum_{k\ge2}q_k+n+1 .$$

*Důkaz.*
- **Sloupec $h$** (`wrap_upper`): $F(A,3^hb)=F(A,UA+1)\le C(A)+s(U)+1\le\sum_kC(a_k)+n+1=\Lambda_{[r]}+n+1$, podle (L1).
- **Sloupce $j<h$:** $F(A,3^jb)\ge\Lambda_{[r]}+n+2$. Podle Lemmatu F (s $g=G=n+2$; $H^*=G+\sigma([r])$) stačí $\mathrm{CC}(3^jb,G)$.
  - *$p=0$.* Je $x=3^jb=\sum_{K\ne\emptyset}3^{\ell(K)-i}c_{[r]\setminus K}U+3^j$ s $i=h-j\ge1$. Bloky se nepřekrývají ((L3);
    $c_IU<3^{h+n}$). Tedy $s(x)=1+\sum_{I\subsetneq[r]}s(c_IU)\ge1+n+n\sigma([r])\ge n+2+\mathrm{def}([r])$; viz Věta C pro
    $s(c_IU)=n\prod_{k\in I}\sigma_k$.
  - *$p\ge1$.* Řetěz z $\mathrm{CC}$ dává D-rekurenci (`README.md`, `NOTES.md` bod 3). Položme $i_0=i$, $i_t=i_{t-1}+v_t$ a
    $D_t:=UA_{S_t}-3^{i_t}y_t$ ($0\le t\le p$), $D_{p+1}:=U$.
    - $D_0=UA-3^ix=-1$. Dosazením $y_{t-1}=T_t+3^{v_t}A_{R_t}y_t$ a $A_{S_{t-1}}=A_{R_t}A_{S_t}$ vyjde $3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}$.
      Pro $t=p+1$ (s $T_{p+1}=y_p$ a $S_p=R_{p+1}$) je to $3^{i_p}y_p=A_{R_{p+1}}U-D_p$.
    - $D_t\ge1$ pro $1\le t\le p$: kdyby $D_t\le0$, dávaly by rovnice $t,t-1,\dots$ (z $T\ge0$) postupně $D_{t-1}\le A_{R_t}D_t\le0$, …,
      $D_1\le0$. Pak by $0\le3^{i_0}T_1=A_{R_1}D_1+1\le1$ a $3\mid3^{i_0}T_1$, tedy $A_{R_1}D_1=-1$, což je spor s $A_{R_1}\ge2$.
    - Tedy $X_t:=3^{i_{t-1}}T_t$ tvoří uvolněný řetěz ($3\mid X_t$, protože $i_{t-1}\ge1$) se stejnou cenou $\sum_ts(T_t)$.
    - Důsledek N\* (`ZAROVNANI.md`) dává (N), tj. $\sum_{t=1}^{p+1}s(T_t)\ge n+2+\sum_{t=1}^{p+1}\mathrm{def}(R_t)$.
- **Sestavení** (`K_of_columns`): $z=\Lambda_{[r]}+n+1$, $E=\sigma([r])+n+1$. Platí $3^z=3^{3\ell([r])}3^E\le3^EA^3$, protože
  $A\ge3^{\ell([r])}$. ∎

## Důsledek E (exponenciální dolní mez)

**Důsledek E.** Pro každé $r\ge2$ existují libovolně velká $N$ s $K(N)\ge3^r$ a $\delta_{st}(N)\le3r+3$. Tedy
$$K_{\max}^{st}(D):=\sup\{K(m):\delta_{st}(m)\le D\}\ \ge\ 3^{\lfloor D/3\rfloor-1}\qquad(D\ge9).$$
Spolu s R-0358 ($K\le2^{\delta_{st}+O(\log\delta_{st})}$) platí
$$3^{D/3-O(1)}\le K_{\max}^{st}(D)\le2^{D+O(\log D)} .$$
Pro reálné $D\ge9$ je $3^{\lfloor D/3\rfloor-1}\ge 2^{D\log_2(3)/3-2\log_2(3)}$.
Tedy $3^{1/3}\le\liminf_{D\to\infty}K_{\max}^{st}(D)^{1/D}\le\limsup_{D\to\infty}K_{\max}^{st}(D)^{1/D}\le2$.
Existence limity zůstává otevřená.

*Důkaz.* Ve Větě R zvolíme $n=3$, $q_1=1$ a $q_k=3$ ($k\ge2$). Pak $h=3\cdot3^{r-1}=3^r$. Dále
$\sigma([r])+n+1=2+3(r-1)+4=3r+3$. Funkce $K_{\max}^{st}$ je neklesající, takže pro $D\ge9$ a $r=\lfloor D/3\rfloor-1\ge2$ platí
$K_{\max}^{st}(D)\ge K_{\max}^{st}(3r+3)\ge3^r$. ∎

*Poznámka k volbě.* Činitel $q$ stojí $q$ jednotek defektu. Nejlepší poměr $q^{1/q}$ mezi celými čísly dává $q=3$, protože
$3^{1/3}>2^{1/2}=4^{1/4}$. Činitel $n$ stojí totéž, kdežto $q_1$ stojí $2q_1$. Proto $q_1=1$, $n=3$ a $q_k=3$. Pro tuto konstrukci a
dokázanou mez $\delta_{st}\le\sigma([r])+n+1$ je $3^{1/3}$ nejlepší základ. Skutečné $\delta_{st}$ pro $r\ge3$ neznáme (dolní mez jsme nedokazovali).

## Na čem to stojí

1. Věta Z, Věta C′ a Důsledek N\* (`ZAROVNANI.md`; oponentura `red-team/Z-phase1.md`, `Z-phase2.md`: správně s opravami).
2. D-rekurence (`README.md`, ověřená oponenturou T0049), Věta C (`README.md`, `PROVEN`) a $s(c_IU)=n\prod\sigma_k$.
3. Lemma P a Lemma F: přímé zobecnění `prod_head` a `two_aux`/`F_two_lower` (Lean pro $r=2$ v `Atlas2/Cubic.lean`). Pro obecné
   $r$ zatím jen na papíře.
4. Formalizované nástroje T0044/T0046: `seed_explicit`, `stable_bound`, `sep_mul`, `cancel3`, `wrap_upper`, `K_of_columns`,
   `trajectory` (Lean). Ty nepotřebují nic nového.

Prahy (L2) a $k$ jsou neexplicitní, stejně jako v T0046 (pocházejí z `Ev`).
