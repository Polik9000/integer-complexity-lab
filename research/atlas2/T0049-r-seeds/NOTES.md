# T0049-self pracovní poznámky (nejsou výsledek)

Konstrukce: $a_k=3^{\ell_k}+c_k$, $c_1=2R(q_1;n)$, $c_k=R(q_k;nQ_{k-1})$, $Q_k=q_1\cdots q_k$, $h=nQ_r$, $c_1\cdots c_r=2R(Q_r;n)$,
$Uc_0+1=3^h$, $a=\prod a_k$, $3^hb=Ua+1$. $\ell_k$ superrostoucí ($\ell_k\ge2\sum_{j<k}\ell_j+2h+2n+\dots$), jinak se bloky
$3^{\ell([r]\setminus I)}c_Im$ překrývají (první pokus s aritmetickými rozestupy: 46 odchylek ze 72).

1. `zfull_r.py`: $3^iZ=am+1\Rightarrow s(Z)=\sum_{I\subsetneq[r]}s(c_Im)+s(W)$, $3^iW=c_0m+1$. $r\le4$: 72 instancí, 0 odchylek.
2. `chains.py`: čistě ciferná nerovnost (vnořená mez $s(Z)\le\sum_ts(A_{R_t})\tau_t$ proti zfull) selhává pro pořadí, kde
   malý index jde až po větším ('2|1' už pro $r=2$, to je (δ2b) z T0046), a pro skupiny s deficitem.
3. **Přesná bloková identita** (nahrazuje `blockA5`): cesta $\Rightarrow\sum_t3^{i+V_t}A_{R_t}T_t=am+1$, $R_t$ řetězec.
   Ať $t^*$ je první krok s $r\in R_t$. Pak $X_{low}:=\sum_{t<t^*}(\dots)$ a $Y':=\sum_{t\ge t^*}3^{i+V_t}A_{R_t\setminus r}T_t$ splňují
   $X_{low}+a_rY'=a_rA'm+1$ ($A'=A_{[r-1]}$), tedy $X_{low}=a_rD+1$, $Y'=A'm-D$ a $1\le D\le A'm$ ($D=0$ dává
   $X_{low}=1$, spor s $3\mid X_{low}$). Případ s výpůjčkou z T0046 (δ2b) proto nenastává; tam je jen navíc.
   - Odloupnutí $\{r\}$ napřed: $\tau_1\ge s(D)+1$ a $s(A'm)\le s(D)+s(Y'')$, tedy $\tau_1+s(Y'')\ge s(A'm)+1$.
   - Rekurze: pro $Y''$ vychází rovnice $3^{e}Y''=A'm-D$ se znaménkem minus. Tvar „$+1$“ se nezachová, takže je potřeba
     obecnější induktivní lemma.

## Znovu odvozeno 2026-12-25 ~03:20 UTC (původní papírový důkaz Věty T se nezachoval)

**Lemma R (násobky repunitu).** Pro $q,L\ge1$ a $c=R(q;L)=(3^{qL}-1)/(3^L-1)$ má každý kladný násobek $x$ čísla $c$
ciferný součet $s(x)\ge q$; pro $c=2R(q;L)$ platí $s(x)\ge2q$.
*Důkaz.* Skládání exponentů modulo $qL$ zachovává hodnotu modulo $3^{qL}-1$ a nezvětšuje ciferný součet (přenosy ho jen
zmenšují). Dokud je hodnota $\ge3^{qL}$, skládání ji zmenší, takže skončíme v $F\in[1,3^{qL}-1]$ s $F\equiv x\pmod{3^{qL}-1}$
a $s(F)\le s(x)$. Protože $c\mid3^{qL}-1$, je $c\mid F$, tedy $F=cD'$ s $1\le D'\le3^L-1$. Bloky $3^{jL}D'$ se nepřekrývají,
proto $s(F)=q\,s(D')\ge q$. Pro $2R$: $F=R\cdot2D''$ s $2D''<3^L$, tedy $s(F)=q\,s(2D'')\ge2q$ ($s(2D'')$ je sudé a kladné). ∎
Speciálně $s(c_kD)\ge\sigma_k=s(c_k)$ pro každé $D\ge1$ a každý seed $k$.

**D-rekurence s obecným začátkem.** $3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}$ ($t=1..p+1$), $D_{p+1}=U$, $R_{p+1}$ = zbytek (může
být prázdný, $A_\emptyset=1$), $T_t\ge0$, $D_t\ge1$ pro $1\le t\le p$. Původní úloha má $D_0=-1$.

**Věta T (shora dolů; `PROVEN` zde, ruční důkaz, kontrola jen AI).** Je-li každé $P_t=R_1\cup\dots\cup R_t$ horní úsek
$\{r-|P_t|+1,\dots,r\}$, pak
- (i) pro $D_0\ge1$: $\sum_ts(T_t)\ge n-s(D_0)+\sum_{t=1}^{p+1}\sigma(R_t)$, kde $\sigma(R)=\sum_{k\in R}\sigma_k$;
- (ii) pro $D_0=-1$: $\sum_ts(T_t)\ge n+1+\sum_t\mathrm{def}(R_t)+\sum_{t\ge1,\ (t,|R_t|)\ne(1,1)}\sigma_{\min R_t}\ge n+2+\sum_t\mathrm{def}(R_t)$ pro $r\ge2$.

*Důkaz.*
- *Krátkost.* Z rovnice $t+1$ je $D_t\le A_{R_{t+1}}D_{t+1}\le\dots\le A_{[r]\setminus P_t}U$. Množina $[r]\setminus P_t$ je dolní
  úsek pod $\min R_t$, a díky superrostoucím $\ell_k$ je $c_JD_t<3^{\ell_{\min R_t}}$ pro všechna $J\subseteq R_t$. Bloky
  $3^{\ell(I)}c_{R_t\setminus I}D_t$ ($I\subseteq R_t$) se proto nepřekrývají a $s(A_{R_t}D_t)=\sum_{J\subseteq R_t}s(c_JD_t)$.
- *Krok.* Pro $D_{t-1}\ge1$ plyne z $3^{i_{t-1}}T_t+D_{t-1}=A_{R_t}D_t$ subaditivitou $s(T_t)\ge s(A_{R_t}D_t)-s(D_{t-1})$.
  Pro $D_0=-1$ je $3^{i_0}T_1=A_{R_1}D_1+1$. Dolní blok $c_{R_1}D_1+1$ je menší než $3^{\ell_{\min R_1}}$ a je dělitelný $3^{i_0}$
  (vyšší bloky leží nad $\ell_1\ge h\ge i_0$), takže $s(T_1)=\sum_{J\subsetneq R_1}s(c_JD_1)+s(c_{R_1}D_1+1)$ a poslední člen je $\ge1$.
- *Teleskop.* Členy $J=\emptyset$ dávají $\sum_t(s(D_t)-s(D_{t-1}))=s(U)-s(D_0)=n-s(D_0)$ (pro $D_0=-1$ člen $s(D_1)$ z $T_1$).
  Zbylé členy jsou $\sum_t\sum_{\emptyset\ne J\subseteq R_t}s(c_JD_t)$ (pro $D_0=-1$ bez $J=R_1$ v $t=1$). Jednoprvkové $J=\{k\}$ dávají
  podle Lemmatu R aspoň $\sigma_k$.
- Pro (ii): $\sum_{k\in R}\sigma_k=\mathrm{def}(R)+\sigma_{\min R}$. V $t=1$ s $|R_1|=1$ je $\mathrm{def}=0$ a příspěvek chybí. Pro $r\ge2$
  existuje další skupina (další $R_t$ nebo neprázdný zbytek) a dává $\ge\sigma_{\min}\ge1$. ∎

Věta T nepotřebuje žádnou podmínku na $q_k$. Překážka (vnitřní vícečlenné běhy) je jinde: tam je $D_t$ dlouhé vůči
$\ell_{\min R_t}$, bloky v $A_{R_t}D_t$ se překrývají a krok „Krátkost“ selže.
