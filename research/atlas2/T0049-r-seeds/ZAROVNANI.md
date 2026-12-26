# T0049-self, 25. 12. 2026: Věta Z (levné řetězce jsou čisté) a Důsledek N* ((N) pro rozprostřené úrovně)

Značení je stejné jako v `README.md` (seedy $a_k=3^{\ell_k}+c_k$, $U$, $h$, $\sigma_k$, $A_R$, $P_t$, $S_t$, (N), Lemma R,
Věta C). Tento soubor je samostatný důkaz. Stav je v `README.md` (Verdikt) a v oddíle „Druhá oponentura“ tamtéž.

## Předpoklady a značení

- Parametry $n,q_1,\dots,q_r\ge1$ jsou libovolné. Všechna $c_P:=\prod_{k\in P}c_k$ jsou nesoudělná s 3 a menší než $3^h$,
  protože $c_{[r]}<3^h$.
  - *Historie.* První verze předpokládala (Q2): $q_k\ge2$ pro $k\ge2$. Oponentura (nález 1) ukázala, že (Q2) není potřeba: Krok 8
    níže je její zjednodušení.
- Pro vektor $m\in\{0,1,2\}^r$ je $\ell(m)=\sum_km_k\ell_k$. Pro $K\subseteq[r]$ je $\ell(K)=\ell(\mathbf 1_K)$.
- **Rozprostření $(S_\Gamma)$.** $\ell_1\ge\Gamma$ a $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma$ pro $k\ge2$.
  - Pro různá $m\ne m'$ z $\{0,1,2\}^r$ pak platí $|\ell(m)-\ell(m')|\ge\Gamma$.
  - Důkaz: nechť $k$ je nejvyšší index s $m_k\ne m'_k$. Rozdíl je aspoň $\ell_k-2\sum_{j<k}\ell_j\ge\Gamma$.
- **Uvolněný řetězec** (pro dané pořadí $R_1,\dots,R_p$ a zbytek $R_{p+1}$) jsou celá čísla $D_0=-1$, $D_1,\dots,D_p\ge1$ a
  $D_{p+1}=U$ taková, že $X_t:=A_{R_t}D_t-D_{t-1}\ge0$ a $3\mid X_t$ pro $t=1,\dots,p+1$.
  - Řetězec D-rekurence ($X_t=3^{i_{t-1}}T_t$, $i_{t-1}\ge1$) je uvolněný řetězec se stejnou cenou $\sum_{t=1}^{p+1}s(X_t)=\sum_{t=1}^{p+1}s(T_t)$.
  - Včetně C′ a N\* je poslední krok povinný i pro $R_{p+1}=\emptyset$. Tehdy $X_{p+1}=U-D_p$,
    $s(X_{p+1})\ge n-s(D_p)$ a $\mathrm{def}(\emptyset)=0$. Minimum indexu používáme jen pro neprázdné skupiny.
- **Konstanty.** Pro mez ceny $C\ge1$ položme:
  - $w_0=h+n$, $N_a=2^rC$, $B=2N_a(h+1)$;
  - $\delta_0=\lceil(C+B)/2\rceil+2$, $\lambda_a=h+2+\lceil\log_3N_a\rceil$, $\Lambda=N_a\lambda_a$;
  - $\delta_1=\delta_0+\Lambda$, $w_1=w_0+\delta_1$, $w_*=w_1+r(h+\delta_1)+n$;
  - $\Gamma_0(C)=w_*+2h+3\delta_1+\lceil\log_3(r+1)\rceil+4$.
- **Okna.**
  - Báze: $b_\emptyset=0$ a $b_K=\ell(K)-\delta_1$ pro $K\ne\emptyset$.
  - Číslo $Y$ je **$\mathcal F$-čisté s šířkou $w$** (pro rodinu $\mathcal F$ podmnožin $[r]$), když $Y=\sum_{K\in\mathcal F}3^{b_K}y_K$
    s celými $0\le y_K<3^w$.
  - Pro $w\le\Gamma-\delta_1-1$ se úseky $[b_K,b_K+w)$ nepřekrývají, protože báze jsou od sebe aspoň $\Gamma-\delta_1$. Rozklad je pak
    jednoznačný, $y_K$ je „kus“ čísla $Y$ v okně $K$ a $s(Y)=\sum_Ks(y_K)$.
  - Bez udání rodiny znamená „čisté“ rodinu všech podmnožin $[r]$.

**Lemma U.** Nechť $\sum_K3^{b_K}v_K=0$ s celými $|v_K|<3^{w}$ a $w<\Gamma-\delta_1$. Pak jsou všechna $v_K=0$.

*Důkaz.* Nechť $K$ má nejmenší bázi s $v_K\ne0$. Všechny členy s větší bází jsou dělitelné $3^{b'}$, kde $b'\ge b_K+\Gamma-\delta_1$ je
nejbližší vyšší báze. Přitom $0<|3^{b_K}v_K|<3^{b'}$, takže součet není dělitelný $3^{b'}$. To je spor. ∎

**Lemma M.** Nechť $Y$ je $\mathcal F$-čisté s šířkou $w$ a $R\cap M=\emptyset$ pro všechna $M\in\mathcal F$. Pak je $A_RY$ čisté pro rodinu
$\{J\cup M:\ J\subseteq R,\ M\in\mathcal F\}$, a to se šířkou $w+h+\delta_1$. Jeho kus v okně $K=J\cup M$ je
$c_{R\setminus J}\,y_M\cdot3^{\delta_1[M=\emptyset\ne J]}$.

*Důkaz.* Rozepíšeme $A_R=\sum_{J\subseteq R}3^{\ell(J)}c_{R\setminus J}$.
- Pro $M\ne\emptyset$ je $\ell(J)+b_M=b_{J\cup M}$.
- Pro $M=\emptyset\ne J$ je $\ell(J)=b_J+\delta_1$.
- Okno $K$ určuje dvojici jednoznačně: $J=K\cap R$ a $M=K\setminus R$.
- Kus je menší než $3^{h+w+\delta_1}$. ∎

## Věta Z

**Věta Z.** Předpokládejme $(S_\Gamma)$ s $\Gamma\ge\Gamma_0(C)$. Pak v každém uvolněném řetězci (libovolné pořadí) s cenou
$\sum_ts(X_t)\le C$ je každé $D_t$, $1\le t\le p+1$, čisté pro rodinu podmnožin $S_t$, a to se šířkou nejvýš $w_*$.

*Důkaz.*

**Krok 1 (identita).** Pro $0\le t\le p+1$ položme $Z_t:=\sum_{u=1}^{t}A_{P_{u-1}}X_u$. Pak $Z_t=A_{P_t}D_t+1$, protože součet
teleskopuje: $A_{P_{u-1}}X_u=A_{P_u}D_u-A_{P_{u-1}}D_{u-1}$ a $D_0=-1$. Speciálně $Z_{p+1}=AU+1=:\Omega$, kde $A=A_{[r]}$.

**Krok 2 (tvar $\Omega$).**
- $\Omega=\sum_{K\subseteq[r]}3^{\ell(K)}\omega_K$, kde $\omega_K=c_{[r]\setminus K}U$ pro $K\ne\emptyset$ a $\omega_\emptyset=c_{[r]}U+1=3^h$.
  Všechna $\omega_K$ leží v $[1,3^{w_0})$.
- Okna $W_K=[\ell(K),\ell(K)+w_0)$ jsou disjunktní a nenulové cifry $\Omega$ leží v jejich sjednocení.
- **Mezera** je maximální interval pozic v $[0,\ell([r])+w_0)$ mimo všechna okna. Každá mezera $G=[a_G,b_G)$ má $b_G=\ell(K')$ pro
  nějaké $K'\ne\emptyset$ a délku aspoň $\Gamma-w_0>\delta_0$.

**Krok 3 (atomy).** Položme $\Xi:=\Omega-X_1=\sum_{t=2}^{p+1}A_{P_{t-1}}X_t\ge0$.
- Rozepíšeme $X_t=\sum_ex_{t,e}3^e$ do cifer a $A_{P_{t-1}}=\sum_{J\subseteq P_{t-1}}3^{\ell(J)}c_{P_{t-1}\setminus J}$.
- Pak $\Xi$ je součet **atomů** $\alpha=3^fv$, kde $f=e+\ell(J)$ a $v=c_{P_{t-1}\setminus J}x_{t,e}\in[1,3^{h+1})$.
- Atomů je nejvýš $\sum_t2^{|P_{t-1}|}\#\{e:x_{t,e}\ne0\}\le2^rC=N_a$.
- Dále $s(\Xi)\le\sum_\alpha s(v)\le N_a\cdot2(h+1)=B$.

**Krok 4 (Lemma A: odčítání $X_1=\Omega-\Xi$).** V každé mezeře $G$ nemá $\Xi$ nenulovou cifru na pozicích $[a_G,b_G-\delta_0)$ a do
pozice $a_G$ nepřichází výpůjčka.

*Důkaz.*
- Odčítáme po cifrách s výpůjčkami $\beta_j\in\{0,1\}$, kde $\beta_0=0$: $\omega_j-\xi_j-\beta_j=x_j-3\beta_{j+1}$.
- Pro $j\in G$ je $\omega_j=0$. Proto $\beta_{j+1}=1$, právě když $\xi_j+\beta_j\ge1$.
- Nechť $j_0$ je nejmenší $j\in G$ s $\xi_j+\beta_j\ge1$. Pak $\beta_j=1$ pro $j\in(j_0,b_G]$ a $x_j=2-\xi_j$ pro $j\in(j_0,b_G)$.
- Tedy $C\ge s(X_1)\ge2(b_G-j_0-1)-B$, takže $j_0>b_G-\delta_0$.
- Výpůjčka do $a_G$ by dala $j_0=a_G\le b_G-(\Gamma-w_0)<b_G-\delta_0$. ∎

*Důsledek.* Na pozicích $[a_G,b_G-\delta_0)$ každé mezery jsou cifry $X_1$ nulové a nad nejvyšším oknem také. Tedy $X_1$ je
čisté se šířkou $w_1$: kus v okně $K\ne\emptyset$ začíná nejníž na $\ell(K)-\delta_0\ge b_K$.

**Krok 5 (Lemma B: atomy začínají u oken).** Každý atom $3^fv$ má $f\in W_K^+:=[b_K,\ell(K)+w_0)$ pro nějaké $K\subseteq[r]$.

*Důkaz.*
- Je $f<\ell([r])+w_0$, protože atom je nejvýš $\Xi\le\Omega<3^{\ell([r])+w_0}$.
- Seskupíme atomy do shluků: seřadíme je podle $f$ a atom přidáme k aktuálnímu shluku, pokud je jeho $f$ menší než konec shluku.
  Konec shluku je $\max f+\lambda_a$ přes jeho atomy. Jinak atom založí nový shluk.
- Součet shluku leží v $[3^{\min f},\ N_a3^{\max f+h+1})\subseteq[3^{\min f},3^{\max f+\lambda_a})$. Jeho cifry proto leží v jeho rozpětí
  $[\min f,\ \max f+\lambda_a)$, které má délku nejvýš $N_a\lambda_a=\Lambda$.
- Rozpětí různých shluků jsou disjunktní, takže cifry $\Xi$ jsou sjednocením cifer součtů shluků.
- Leželo-li by $f$ v mezeře $G$ s $f<b_G-\delta_1$: shluk atomu má součet $\ge3^f$. Jeho nejvyšší nenulová cifra proto leží na pozici $\ge f$, a zároveň pod
  $\max f+\lambda_a\le\min f+\Lambda\le f+\Lambda$, tedy v $[f,f+\Lambda)$. Tato pozice
  leží v $[a_G,b_G-\delta_0)$, což je spor s Lemmatem A.
- Jinak $f$ leží v okně $W_K$, nebo v $[b_G-\delta_1,b_G)\subseteq W_{K'}^+$. ∎

**Krok 6 (Lemma C: zarovnání).** Pro $t\ge2$ leží každá nenulová cifra $X_t$ (pozice $e$) v $W_{K}^+$ pro nějaké $K\subseteq S_{t-1}$. Tedy
$X_t$ je čisté pro rodinu podmnožin $S_{t-1}$, se šířkou $w_1$.

*Důkaz.*
- Pro každé $J\subseteq P_{t-1}$ je $3^{e+\ell(J)}c_{P_{t-1}\setminus J}x_{t,e}$ atom. Podle Lemmatu B tedy
  $\ell(K_J)-\delta_1\le e+\ell(J)<\ell(K_J)+w_0$ pro nějaké $K_J$.
- Pro $J=\emptyset$ máme $\ell(K_\emptyset)-\delta_1\le e<\ell(K_\emptyset)+w_0$.
- Odečtením dostaneme $|\ell(K_J)-\ell(\mathbf 1_{K_\emptyset}+\mathbf 1_J)|<w_0+\delta_1<\Gamma$. Podle $(S_\Gamma)$ je proto
  $\mathbf 1_{K_\emptyset}+\mathbf 1_J=\mathbf 1_{K_J}$, takže $K_\emptyset\cap J=\emptyset$.
- Pro $J=P_{t-1}$ vychází $K_\emptyset\subseteq S_{t-1}$. ∎

**Krok 7 ($Z_t$ jsou čistá).** Pro $1\le t\le p+1$ je $Z_t=X_1+\sum_{2\le u\le t}A_{P_{u-1}}X_u$ čisté se šířkou
$w_Z=w_1+h+\delta_1+\lceil\log_3(r+1)\rceil+1$.
- $X_1$ je čisté podle Kroku 4.
- Pro $u\ge2$ je $A_{P_{u-1}}X_u$ čisté podle Lemmatu C a Lemmatu M, protože $S_{u-1}\cap P_{u-1}=\emptyset$.
- Kusy se sčítají a součet je menší než $(r+1)3^{w_1+h+\delta_1}$.

**Krok 8 (indukce shora).** *Tvrzení($t$):* $D_t$ je čisté pro podmnožiny $S_t$ se šířkou $w^{(t)}$, kde $w^{(p+1)}=n$ a
$w^{(t-1)}=w^{(t)}+h+\delta_1$, takže $w^{(t)}\le n+r(h+\delta_1)\le w_*$.

*Základ.* $D_{p+1}=U<3^n$ a $S_{p+1}=\emptyset$, takže jediný kus leží v okně $\emptyset$.

*Krok $t\to t-1$ ($t\ge2$).*
- Podle Lemmatu M je $E_t:=A_{R_t}D_t$ čisté pro podmnožiny $R_t\cup S_t=S_{t-1}$. Jeho kusy označíme $e_{t,K}$.
- Podle Lemmatu C je $X_t$ čisté pro podmnožiny $S_{t-1}$. Jeho kusy označíme $x_{t,K}$.
- Platí identita $Z_{t-1}-1+A_{P_{t-1}}X_t=A_{P_{t-1}}E_t$, protože obě strany se rovnají $A_{P_t}D_t$.
- Pravá strana je podle Lemmatu M (s $R=P_t$, uzly $D_t$ jsou v $S_t$) čistá se šířkou $w^{(t)}+h+\delta_1$. Její kus v okně
  $K=J\cup M$ ($J=K\cap P_t$, $M=K\setminus P_t$) je $c_{P_t\setminus J}d_{t,M}3^{\delta_1[M=\emptyset\ne J]}$.
- Pro $K\subseteq S_{t-1}$ je kus $A_{P_{t-1}}X_t$ v okně $K$ roven $c_{P_{t-1}}x_{t,K}$ (Lemma M s $J=K\cap P_{t-1}=\emptyset$). Kus
  $A_{P_{t-1}}E_t$ v okně $K\subseteq S_{t-1}$ je $c_{P_{t-1}}e_{t,K}$, protože $J=K\cap R_t$ a $c_{P_t\setminus J}=c_{P_{t-1}}c_{R_t\setminus J}$.
- *Rozklad po kusech.* Všechny tři členy identity jsou čisté (pro $Z_{t-1}-1$ připouštíme v okně $\emptyset$ kus
  $z_{t-1,\emptyset}-1\ge-1$). Jejich šířky jsou nejvýš $w_*+2h+2\delta_1$, takže součet tří kusů je v absolutní hodnotě menší než
  $3^{w_*+2h+2\delta_1+1}$ a $w_*+2h+2\delta_1+1<\Gamma-\delta_1$. Podle Lemmatu U (záporné kusy připouští) platí identita po kusech.
- *Okno $K=P_{t-1}$* (neprázdné, protože $t\ge2$). Tady má $Z_{t-1}-1$ kus $z_{t-1,P_{t-1}}\ge0$ ($-1$ se týká jen okna $\emptyset$).
  Člen $A_{P_{t-1}}X_t$ má podle Lemmatu M ($J=P_{t-1}$, $M=\emptyset$) kus $3^{\delta_1}x_{t,\emptyset}$ a pravá strana ($J=P_{t-1}$,
  $M=\emptyset$) kus $c_{R_t}d_{t,\emptyset}3^{\delta_1}=3^{\delta_1}e_{t,\emptyset}$. Tedy $z_{t-1,P_{t-1}}=3^{\delta_1}(e_{t,\emptyset}-x_{t,\emptyset})$, a proto
  $e_{t,\emptyset}\ge x_{t,\emptyset}$.
- *Okna $\emptyset\ne K\subseteq S_{t-1}$.* Tady $c_{P_{t-1}}(e_{t,K}-x_{t,K})=z_{t-1,K}\ge0$, tedy $e_{t,K}\ge x_{t,K}$.
- Proto $D_{t-1}=E_t-X_t=\sum_{K\subseteq S_{t-1}}3^{b_K}(e_{t,K}-x_{t,K})$ s nezápornými kusy $e_{t,K}-x_{t,K}\le e_{t,K}<3^{w^{(t)}+h+\delta_1}$.
  To je Tvrzení($t-1$). (Okno $\emptyset$ navíc dává $z_{t-1,\emptyset}-1=c_{P_{t-1}}(e_{t,\emptyset}-x_{t,\emptyset})\ge0$, takže $z_{t-1,\emptyset}\ge1$.) ∎

*Původní verze* rozlišovala $z_{t-1,\emptyset}\ge1$ a $z_{t-1,\emptyset}=0$. Druhý případ vedl na $c_{P_{t-1}}(x_{t,\emptyset}-e_{t,\emptyset})=1$ a k vyloučení
potřebovala $c_{P_{t-1}}\ge2$, tedy (Q2). Porovnání v okně $P_{t-1}$ (oponentura, nález 1) tento případ vylučuje přímo.

## Důsledek N*

**Věta C′ (Věta C s obecnou šířkou).** Nechť $\Gamma>w+h+\delta_1$ a $\ell_1-\delta_1>w+h+1$. Je-li v uvolněném řetězci každé $D_t$
($1\le t\le p$) čisté pro podmnožiny $S_t$ se šířkou $w$, platí vzorec Věty C, a pro $r\ge2$ tedy (N).

*Důkaz.* Je to doslova důkaz Věty C z `README.md`, s $3^{\ell(K)}$ nahrazeným $3^{b_K}$. Používá jen tři vlastnosti:
1. Kusy $3^{\ell(J)+b_K}c_{R_t\setminus J}d_{t,K}$ ($J\subseteq R_t$, $K\subseteq S_t$) se nepřekrývají. Jejich pozice jsou $b_{J\cup K}$,
   případně $b_J+\delta_1$, a jsou od sebe aspoň $\Gamma-\delta_1$. Kusy jsou menší než $3^{w+h}$.
2. V kroku $t=1$ leží všechny kusy kromě nejnižšího na pozicích $\ge\ell_1-\delta_1\ge1$. Nejnižší kus
   $B=c_{R_1}d_{1,\emptyset}+1<3^{\ell_1-\delta_1}$ je proto dělitelný třemi (z $3\mid X_1$), tedy $d_{1,\emptyset}\ne0$ a $s(B)\ge1$.
3. Lemma R a $s(c_JU)=n\prod_{k\in J}\sigma_k$. Ty na úrovních nezávisí. ∎

**Důsledek N\*.** Nechť $r\ge2$ a $(S_\Gamma)$ s $\Gamma\ge\Gamma_0(C_0)$, kde $C_0=n+1+\sum_{k\ge2}\sigma_k$. Pak (N) platí pro každé
pořadí a každý řetězec D-rekurence, včetně řetězců s výpůjčkami.

*Důkaz.*
- Mez (N) pro dané pořadí je $n+2+\sum_{t=1}^{p+1}\mathrm{def}(R_t)\le C_0+1$.
- Kdyby měl řetězec cenu nejvýš $n+1+\sum_{t=1}^{p+1}\mathrm{def}(R_t)\le C_0$, byla by podle Věty Z všechna $D_t$ čistá pro podmnožiny $S_t$ se
  šířkou $w_*$.
- Podmínky Věty C′ plynou z $\Gamma\ge\Gamma_0$. Věta C′ pak dává cenu aspoň $n+2+\sum_{t=1}^{p+1}\mathrm{def}(R_t)$, což je spor. ∎

## Poznámky

- **Seedy s $c_k=1$.** Pro $q_k=1$ ($k\ge2$) je $a_k(3^{\ell_k}-1)+1=3^{2\ell_k}$. Jde o levný *jednotlivý krok* s nečistým
  $D_1=3^{\ell_k}-1$, ne o levný řetězec: $X_1=3^{2\ell_k}$ má cifru hluboko v mezeře $\Omega$, což Krok 4 v řetězci s cenou $\le C$
  vylučuje (oponentura, nález 6).
- **Numerika.** Přesný test (N) výčtem všech řetězců pod mezí: `exact/lowcost.py` (`exact/run_r3.sh`, `exact/run_r4.sh`; výstupy
  `exact/r3.txt`, `exact/r4.txt`; kontrola hrubou silou `exact/brute_check.txt`, 110/110). Instance mají malé úrovně a podmínku
  $(S_\Gamma)$ nesplňují, takže jde o nezávislá konečná data, ne o test konstant. Čistota levných řetězců s rozprostřenými
  úrovněmi: `exact/clean_check.py` (`exact/clean.txt`) a nezávisle oponentura (`red-team/Z-enum.py`, `Z-lemmas.py`,
  `Z-q2fix.py`). Štítek `OBSERVATION`.
- **Proč rozprostření.** Konstanty $\Gamma_0$ jsou polynomiální v $2^r$, $C_0$ a $h$ a na $\ell$ nezávisí. Úrovně $\ell_k$ lze volat
  libovolně velké, takže podmínka konstrukci neomezuje: $K\ge h$ ani mez $\delta_{st}\le\sum\sigma_k+n+1$ na $\ell$ nezávisí.
- **Velikost $\Gamma_0$** (oponentura): $\Gamma_0(C_0)=1001$ pro $n=1$, $q=(1,2)$; $5107$ pro $q=(1,2,2)$; $41128$ pro $q=(2,2,2,2)$. V řeči
  `README.md` to je $g\ge\Gamma_0(C_0)-2h-2n$, mnohem víc než předpoklad Vět T a C.
- **Co z toho neplyne samo.** (N) je jen ciferná část. Mez na $K$ dává až `HLAVY.md` (zobecnění `prod_head` a `F_two_lower`).
