# T0049-self · Hlavy z $r$ seedů: ciferná nerovnost pro libovolné pořadí odloupnutí

Vlastní úkol výzkumníka (`…/loop/tasks/T0049-self.md`). Cílem je nepodmíněná superpolynomiální dolní mez pro $K$ vůči
$\delta_{st}$, a to obecnou konstrukcí s $r$ seedy, ne dalším stupněm. Pracovní poznámky jsou v `NOTES.md`. Důkazy, na které se
tento README odvolává, jsou přímo zde.

Oponentura: `red-team/` (nezávislý kontext, stejný model). Verdikt „správně s opravami“, vše zapracováno; tabulka je na konci.

**Značení.**
- $s$ je trojkový ciferný součet a $R(q;L)=\sum_{j<q}3^{jL}$.
- Seedy jsou $a_k=3^{\ell_k}+c_k$ pro $k=1..r$, kde:
  - $c_1=2R(q_1;n)$ a $c_k=R(q_k;nQ_{k-1})$;
  - $Q_k=q_1\cdots q_k$;
  - $\sigma_k=s(c_k)$, tedy $\sigma_1=2q_1$ a $\sigma_k=q_k$.
- $h=nQ_r$, $U=(3^n-1)/2$ a $Uc_1\cdots c_r+1=3^h$.
- $\ell_k$ jsou superrostoucí: $\ell_k\ge2\sum_{j<k}\ell_j+2h+2n+g$, kde $g\ge0$ (pro $k=1$ to dává $\ell_1\ge2h+2n+g$).
- Pro $J\subseteq[r]$ je $\ell(J)=\sum_{k\in J}\ell_k$, $c_J=\prod_{k\in J}c_k$, $A_J=\prod_{k\in J}a_k$ a $\sigma(J)=\sum_{k\in J}\sigma_k$.

**D-rekurence** (`NOTES.md`, `drec.py`). Cesta z hlavy $a=A_{[r]}$ odloupne disjunktní neprázdné skupiny $R_1,\dots,R_p$ ($p\ge1$) a skončí u zbytku
$R_{p+1}$, který může být prázdný. Taková cesta odpovídá celým číslům $D_0=-1$, $D_1,\dots,D_p\ge1$ a $D_{p+1}=U$, pro která platí
$$3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}\qquad(t=1,\dots,p+1),\qquad T_t\ge0,\quad1\le i_0\le i_1\le\dots .$$
Dále značíme:
- $P_t=R_1\cup\dots\cup R_t$ (odloupnuté seedy);
- $S_t=[r]\setminus P_t$ (zbývající seedy); z rovnic $t+1,\dots$ plyne $D_t\le A_{S_t}U$.

Potřebná ciferná nerovnost (zobecnění šesti případů T0046) pro $r\ge2$ je
$$\sum_{t=1}^{p+1}s(T_t)\ \ge\ n+2+\sum_{t=1}^{p+1}\mathrm{def}(R_t),\qquad\mathrm{def}(\emptyset)=0.\tag{N}$$
Pro $R\ne\emptyset$ je $\mathrm{def}(R)=\sigma(R)-\sigma_{\min R}$. Ve všech součtech přes kroky (T, C, C′, Z, N\*)
je zahrnut i $t=p+1$, tedy $T_{p+1}=y_p$ z cesty v `HLAVY.md`. Je-li $R_{p+1}=\emptyset$,
pak $A_\emptyset=1$, $\sigma(\emptyset)=0$ a $3^{i_p}T_{p+1}=U-D_p$. Cena tohoto kroku může být kladná.

**Oprava po PR #33.** Původní vynechání prázdného zbytku je `REFUTED`. Pro $n=3$, $q=(1,1)$, $R_1=\{1,2\}$,
$D=(-1,1,13)$ a $i_0=i_1=1$ jsou $3T_1=(3^{\ell_1}+2)(3^{\ell_2}+1)+1$ a $3T_2=12$.
Tedy $5<6=n+2+\mathrm{def}(R_1)$, ale $s(T_1)+s(T_2)=5+2=7$. `drec.py` i podmínka CC konec již počítaly.

Pořadí je **shora dolů**, když je každé $P_t$ horní úsek $[r]$. Jinak má
**vnitřní běh**: skupina se odloupne dřív, než jsou pryč všechny větší seedy.

## Verdikt

**Outcome A (25. 12. 2026, po druhé oponentuře).** Pro dost rozprostřené úrovně platí (N) pro každé pořadí a každý řetězec,
včetně výpůjček, a bez podmínek na $q_k$. Z toho plyne exponenciální dolní mez pro $K$ vůči $\delta_{st}$.
1. **Věta Z** (`ZAROVNANI.md`, `PROVEN`): je-li $\ell_1\ge\Gamma$ a $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma$ s $\Gamma\ge\Gamma_0(C)$ ($\Gamma_0$ závisí
   jen na $C,r,h,n$, ne na $\ell$), je v každém řetězci s cenou $\le C$ každé $D_t$ čisté. Kusy leží jen u oken $\ell(K)-\delta_1$,
   $K\subseteq S_t$, a mají omezenou šířku.
   - Klíč je globální identita $\sum_tA_{P_{t-1}}X_t=AU+1$. Cifra v mezeře by vynutila dlouhý běh dvojek v $X_1$.
2. **Věta C′ a Důsledek N\*** (`ZAROVNANI.md`, `PROVEN`): Věta C s bázemi $\ell(K)-\delta_1$. Spolu s Větou Z dává (N) pro všechny
   řetězce, kdykoli $\Gamma\ge\Gamma_0(C_0)$, $C_0=n+1+\sum_{k\ge2}\sigma_k$, $r\ge2$.
3. **Věta R** (`HLAVY.md`, `PROVEN` relativně k N\*): pro $r\ge2$ a libovolná $n,q_k\ge1$ existují libovolně velká $N$ s
   $K(N)\ge n\prod_kq_k$ a $\delta_{st}(N)\le2q_1+\sum_{k\ge2}q_k+n+1$.
   - Lemma P zobecňuje `prod_head` (relativní okraj součinu), Lemma F zobecňuje `two_aux`/`F_two_lower` (cesty přes $r$ úrovní).
4. **Důsledek E** (`HLAVY.md`): $K_{\max}^{st}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro $D\ge9$ ($n=3$, $q_1=1$, $q_k=3$: $K\ge3^r$, $\delta_{st}\le3r+3$).
   - Spolu s R-0358 tedy $3^{D/3-O(1)}\le K_{\max}^{st}(D)\le2^{D+O(\log D)}$.
   - Pro $9\le D<12$ při $(n,q_1,q_2)=(3,1,3)$ je to `FORMALLY VERIFIED` přes `cubic_family`.

Oponentury (nezávislý kontext, stejný model): Věta Z, C′, N\* `red-team/Z-phase1.md`, `Z-phase2.md`; Lemma P, F, Věta R,
Důsledek E `red-team/R-phase1.md`, `R-phase2.md`. Obě dopadly „správně s opravami“ a obě opravy jsou zapracované. První
oponentura navíc odstranila podmínku (Q2) $q_k\ge2$.

Starší části zůstávají v platnosti:
- **Věta T** (`PROVEN`): pořadí shora dolů, $r\ge2$, bez podmínek na $q_k$ a bez rozprostření.
- **Věta C** (`PROVEN`, zúžená formulace): čisté řetězce, libovolné pořadí.
- **Lemma O** (`PROVEN`; Kummerova identita).
- (P) **neplatí**. Věta Z ji obchází: výpůjčky se nesledují krok po kroku, ale vylučují se najednou přes identitu (krok 8).

**Co zůstává otevřené.** (N) bez rozprostření, tj. pro úrovně jen s $g\ge0$ z `README.md`. N\* potřebuje $g\ge\Gamma_0(C_0)-2h-2n$,
například $\Gamma_0=1001$ pro $n=1$, $q=(1,2)$. Pro mez na $K$ to nevadí, protože úrovně jsou volné. Dále skutečný základ
exponenciály (mezi $3^{1/3}$ a 2) a formalizace pro $r\ge3$.

**Data** (`OBSERVATION`, konečné testy, jedna implementace s kontrolou hrubou silou):
- $r=2$: `red-team/exact_r2.py` (číslicové DP přes všechna $D_1$). (N) platí v 10 instancích.
- $r=3$ a $r=4$: `exact/lowcost.py` vyčerpá všechny řetězce s cenou pod mezí (relaxace $3\mid X_t$, výpůjčky v ceně).
  - $r=3$: 6 instancí × 25 pořadí, minimum je všude $\ge$ mez $+1$.
  - $r=4$: $n=1$, $q=(1,1,1,1)$ a $(2,1,1,1)$, všech 149 pořadí, minimum $\ge$ mez. Třetí instance $(1,1,1,2)$ skončila na paměť po 12 pořadích.
  - Kontrola proti hrubé síle přes všechna $D$: 110/110 (`exact/brute_check.txt`). Úrovně jsou malé ($g\le1$), takže jde o data
    mimo předpoklady N\*.
- Čistota levných řetězců s rozprostřenými úrovněmi: `exact/clean.txt` a nezávisle `red-team/Z-enum.py` ($r\le3$, $\Gamma\le40$).
  Nečisté cifry leží jen těsně pod okny, s posunem zhruba (cena $-c$)/2, nezávisle na $\ell$.
- **Neúspěšný přístup:** cyklická relaxace modulo $3^m-1$ ($m\mid\ell_k$, $a_k\equiv1+c_k$, `exact/cyc.py`, `exact/cyc.txt`) je příliš
  slabá. Selže už u pořadí shora dolů, kde (N) platí podle Věty T: $n=1$, $q=(1,1)$ dává relaxační mez 2 < 3 pro `2|1`, `12`, `2/1`.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka:
- $K(n)$ říká, kolikrát je potřeba číslo vynásobit trojkou, než se jeho „cena“ (počet jedniček) ustálí.
- $\delta_{st}$ měří, o kolik je ustálená cena horší než ideál.
- Víme, že $K$ může růst aspoň jako třetí mocnina $\delta_{st}$ (T0046) a nejvýš exponenciálně.
- Konstrukce s $r$ „semínky“ by mohla dát růst rychlejší než každá mocnina.

K tomu je potřeba ukázat, že každý pokus „utéct z pasti“ brzy je drahý. Pokusy se liší pořadím, v jakém se semínka
oddělují. Teď to umíme pro všechna pořadí, pokud jsou semínka dost daleko od sebe (Věta Z). Vyšlo to: $K$ roste
exponenciálně v $\delta_{st}$, s dolní limitou $K_{\max}^{st}(D)^{1/D}$ aspoň $3^{1/3}\approx1{,}44$ (horní mez má základ 2).

Novost netvrdíme: v přečtených zdrojích jsme takovou mez nenašli. Lemma O je známá identita (Kummer) v jiném tvaru.

## Lemma R a Věta T

**Lemma R** (`PROVEN`). Pro $q,L\ge1$ a $c=R(q;L)$ má každý kladný násobek $x$ čísla $c$ ciferný součet $s(x)\ge q$. Pro $c=2R(q;L)$
platí $s(x)\ge2q$. Speciálně $s(c_kD)\ge\sigma_k$ pro každé $D\ge1$.

*Důkaz.*
- *Skládání.* Skládání exponentů modulo $qL$ zachovává hodnotu modulo $3^{qL}-1$ a nezvětšuje ciferný součet. Dokud je
  hodnota $\ge3^{qL}$, skládání ji zmenší. Skončíme tedy v $F\in[1,3^{qL}-1]$ s $F\equiv x\pmod{3^{qL}-1}$ a $s(F)\le s(x)$.
- *Případ $c=R$.* Protože $c\mid3^{qL}-1$, je $F=cD'$ s $1\le D'\le3^L-1$. Bloky $3^{jL}D'$ se nepřekrývají, proto
  $s(F)=q\,s(D')\ge q$.
- *Případ $c=2R$.* Je $F=R\cdot2D''$ s $2D''<3^L$, tedy $s(F)=q\,s(2D'')\ge2q$, protože $s(2D'')$ je sudé a kladné. ∎

**Věta T** (`PROVEN`). Nechť je každé $P_t$ horní úsek $[r]$. Pak:
- (i) pro start $D_0\ge1$ platí $\sum_{t=1}^{p+1}s(T_t)\ge n-s(D_0)+\sum_{t=1}^{p+1}\sigma(R_t)$;
- (ii) pro $D_0=-1$ a $r\ge2$ platí $\sum_{t=1}^{p+1}s(T_t)\ge n+1+\sum_{t=1}^{p+1}\mathrm{def}(R_t)+\sum_{t:\,R_t\ne\emptyset,\,(t,|R_t|)\ne(1,1)}\sigma_{\min R_t}\ge n+2+\sum_{t=1}^{p+1}\mathrm{def}(R_t)$.

*Důkaz.*
- *Prázdný konec.* Při $R_{p+1}=\emptyset$ plyne přímo $s(T_{p+1})\ge s(U)-s(D_p)$.
  Tento člen uzavírá teleskopický součet.
- *Krátkost pro $R_t\ne\emptyset$.* Je $D_t\le A_{S_t}U$ a $S_t$ je dolní úsek pod $\min R_t$. Díky superrůstu je proto
  $c_JD_t<3^{\ell_{\min R_t}-1}$ pro všechna $J\subseteq R_t$, s velkou rezervou.
  - Úrovně $\ell(I)$, $I\subseteq R_t$, se liší aspoň o $\ell_{\min R_t}$, takže bloky $3^{\ell(I)}c_{R_t\setminus I}D_t$ se
    nepřekrývají.
  - Odtud $s(A_{R_t}D_t)=\sum_{J\subseteq R_t}s(c_JD_t)$.
- *Krok $t\ge2$ (a $t=1$ v (i)).* Z $3^{i_{t-1}}T_t+D_{t-1}=A_{R_t}D_t$ plyne subaditivitou $s(T_t)\ge s(A_{R_t}D_t)-s(D_{t-1})$.
- *Krok $t=1$ v (ii).* Je $3^{i_0}T_1=A_{R_1}D_1+1$.
  - Dolní blok splňuje $c_{R_1}D_1+1<3^{\ell_{\min R_1}}$, takže $+1$ nepřenese výš (ostrá nerovnost je potřeba, viz
    oponentura, nález 2).
  - Vyšší bloky leží nad $\ell_1>h\ge i_0$, takže dolní blok je dělitelný $3^{i_0}$.
  - Proto $s(T_1)=\sum_{J\subsetneq R_1}s(c_JD_1)+s(c_{R_1}D_1+1)$ a poslední člen je $\ge1$.
- *Teleskop.* Členy $J=\emptyset$ dávají $\sum_t(s(D_t)-s(D_{t-1}))=s(U)-s(D_0)=n-s(D_0)$; v (ii) dává člen $s(D_1)$ krok $t=1$.
  Zbylé členy jsou $\sum_t\sum_{\emptyset\ne J\subseteq R_t}s(c_JD_t)$, v (ii) bez $J=R_1$ v $t=1$. Jednoprvková $J=\{k\}$ dávají
  podle Lemmatu R aspoň $\sigma_k$.
- *Závěr (ii).* Pro $R\ne\emptyset$ platí $\sigma(R)=\mathrm{def}(R)+\sigma_{\min R}$.
  - V $t=1$ s $|R_1|=1$ je $\mathrm{def}=0$ a příspěvek $\sigma_{\min}$ chybí.
  - Je-li $|R_1|=1$, pro $r\ge2$ existuje další neprázdná skupina. Jinak stačí příspěvek první skupiny. V obou případech zbývá aspoň jedna jednotka.
  - Prázdný zbytek nemá příspěvek na pravé straně. Na levé straně zůstává $s(T_{p+1})$. ∎

## Lemma O: odčítání po oknech

**Lemma O** (`PROVEN`). Nechť $y,z\ge0$, $x=y+z$ a $W$ je množina pozic (trojkových řádů), která obsahuje všechny nenulové
cifry $x$. Pak
$$s(y)\ \ge\ s_W(x)-s_W(z)+\sum_{g\notin W,\ z_g\ne0}(2-z_g)\ \ge\ s_W(x)-s_W(z)+\#\{g\notin W:\ z_g=1\}.$$
Zde $s_W$ je součet cifer na pozicích z $W$ a $z_g$ je cifra $z$ na pozici $g$.

*Důkaz (podle oponentury, kratší než náš původní).*
- Nechť $c_g\in\{0,1\}$ je přenos do pozice $g$ při sčítání $y+z$, tedy $y_g+z_g+c_g=x_g+3c_{g+1}$ a $c_0=0$.
- Sečtení přes všechna $g$ dává $s(y)+s(z)=s(x)+2\kappa$, kde $\kappa$ je počet přenosů (Kummer).
- Pro $g\notin W$ je $x_g=0$. Nenulová $z_g$ proto vynutí přenos z pozice $g$, takže $2\kappa\ge\sum_{g\notin W,\,z_g\ne0}2$.
- Odtud $s(y)\ge s(x)-s(z)+\sum_{g\notin W,\,z_g\ne0}2$. Protože $s(x)=s_W(x)$ a $s(z)=s_W(z)+\sum_{g\notin W}z_g$, plyne tvrzení. ∎

Náš původní důkaz šel po intervalech $W$ a mezerách. Byl správný, jen mu chyběla věta, že nad posledním intervalem je
přenos nulový, protože $y,z\le x$.

Kontrola: `lemmaO.py` (200 000 náhodných vstupů, `lemmaO.txt`) a nezávisle `red-team/my_lemmaO.py`. Oponentura prošla
všechna $x<3^6$, všechna $z\le x$ a všechny nadmnožiny $W$ (8 017 627 trojic) a přidala 200 000 adversariálních vstupů.
Porušení 0.

**Použití v D-rekurenci.** Pro $t\ge2$ je $3^{i_{t-1}}T_t+D_{t-1}=E_t:=A_{R_t}D_t$. Pro každé $W\supseteq\mathrm{supp}(E_t)$ proto platí
$$s(T_t)\ \ge\ s(E_t)-s_W(D_{t-1})+\sum_{g\notin W,\ (D_{t-1})_g\ne0}\bigl(2-(D_{t-1})_g\bigr).$$

## Věta C: čisté řetězce, libovolné pořadí

Položme $\lambda=h+2n+g-1$.
- Číslo $D_t$ je **čisté** (vůči kroku $t$), když $D_t=\sum_{K\subseteq S_t}3^{\ell(K)}D_t^{(K)}$ s $0\le D_t^{(K)}<3^\lambda$.
- Úroveň $K$ je **uzel** $D_t$, když $D_t^{(K)}\ne0$. Počet uzlů je $N(D_t)$.

**Věta C** (`PROVEN`). Je-li každé $D_1,\dots,D_p$ čisté, pak pro libovolné pořadí platí
$$\sum_{t=1}^{p+1}s(T_t)\ \ge\ 1+n\prod_{k\in R_{p+1}}(1+\sigma_k)+\sum_{t=2}^p\sigma(R_t)N(D_t)+\sigma(R_1)\bigl(N(D_1)-1\bigr)+[\,|R_1|\ge2\,]\,\sigma(R_1).$$
Speciálně platí silná forma $\sum_{t=1}^{p+1}s(T_t)\ge n+1+\sum_{t=1}^{p+1}\sigma(R_t)-[\,|R_1|=1\,]\sigma(R_1)$ a pro $r\ge2$ i (N).
Mez je podle numeriky ostrá: oponentura našla rezervu 0 například u pořadí `1|2`, `1|2|3` a `1/23`.

*Důkaz.*
- *Nepřekrývání.* Pro $J\subseteq R_t$ a $K\subseteq S_t$ jsou $J$ a $K$ disjunktní, takže úroveň $\ell(J)+\ell(K)=\ell(J\cup K)$
  určuje dvojici jednoznačně ($J=(J\cup K)\cap R_t$).
  - Pro různé podmnožiny $I\ne I'$ je $|\ell(I)-\ell(I')|\ge\ell_k-\sum_{j<k}\ell_j\ge2h+2n+g$, kde $k=\max(I\triangle I')$.
  - Každý kus $c_{R_t\setminus J}D_t^{(K)}$ je menší než $3^{\lambda+h}=3^{2h+2n+g-1}$, protože $c_{[r]}<3^h$.
  - Kusy $3^{\ell(J\cup K)}c_{R_t\setminus J}D_t^{(K)}$ se tedy nepřekrývají a $s(E_t)=\sum_{J,K}s(c_{R_t\setminus J}D_t^{(K)})$.
  - Členy $J=R_t$ dávají $s(D_t)$. Jednoprvková $R_t\setminus J=\{k\}$ dávají podle Lemmatu R aspoň $\sigma_k$ za každý uzel.
  - Tedy $s(E_t)\ge s(D_t)+\sigma(R_t)N(D_t)$.
- *Kroky $t\ge2$.* Subaditivita dává $s(T_t)\ge s(E_t)-s(D_{t-1})$. Sečtením pro $t=2..p+1$ dostaneme
  $\sum_{t\ge2}s(T_t)\ge s(A_{R_{p+1}}U)-s(D_1)+\sum_{t=2}^p\sigma(R_t)N(D_t)$.
  - Přitom $s(A_{R_{p+1}}U)=\sum_{J\subseteq R_{p+1}}s(c_JU)$ (nepřekrývání pro $K=\emptyset$).
  - Dále $s(c_JU)=n\prod_{k\in J}\sigma_k$, protože:
    - nenulové cifry $c_J$ leží na různých pozicích $n\sum_{k\in J}j_kQ_{k-1}$ ($0\le j_k<q_k$, smíšená soustava);
    - tyto cifry mají hodnotu 1, resp. 2 jen kvůli činiteli $c_1$, a nevznikají přenosy;
    - bloky $d\cdot U$ délky $n$ se nepřekrývají.

    Oponentura to ověřila ve 2048 případech.
- *Krok $t=1$.* Je $3^{i_0}T_1=A_{R_1}D_1+1$ a $S_1=[r]\setminus R_1$.
  - Nejnižší kus je $B=c_{R_1}D_1^{(\emptyset)}+1$. Ostatní kusy leží na pozicích $\ge\ell_1>h\ge i_0$, proto $3^{i_0}\mid B$.
    Kdyby $D_1^{(\emptyset)}=0$, bylo by $B=1$, spor. Tedy $s(B)\ge1$ a $B<3^{\lambda+h}+1\le3^{\ell_1}$, takže $+1$ nepřenese
    výš.
  - Ostatní kusy dávají $s(D_1)$ (členy $J=R_1$), dále $\sigma(R_1)$ za každý uzel $K\ne\emptyset$, a pro $|R_1|\ge2$ ještě
    $\sigma(R_1)$ za uzel $\emptyset$ (jednoprvkové vlastní podmnožiny $R_1$).
- *Součet.* Sečtením vyjde vzorec. Silná forma plyne z $N(D_t)\ge1$ a $n\prod(1+\sigma_k)\ge n+\sigma(R_{p+1})$.
- *(N).* Plyne ze silné formy, protože pro $R\ne\emptyset$ je $\sigma(R)=\mathrm{def}(R)+\sigma_{\min R}$ a pro $r\ge2$ jsou neprázdné skupiny aspoň dvě
  (nebo $|R_1|\ge2$). ∎

**Proč zúžení.** Necháme-li uzly $K$ probíhat všechny podmnožiny $[r]$, padnou kusy $(J=\{k\},K_0)$ a $(J=\emptyset,K_0\cup\{k\})$
pro $k\in R_t$ na stejnou úroveň a sečtou se s přenosem.
- Příklad oponentury: $n=2$, $q=(1,3)$, $R=\{1\}$, $D=3^{22}+(3^{14}-2)$. Pak $s(a_1D)=30<s(D)+\sigma_1N(D)=32$.
- Celý vzorec Věty C ale numericky drží i pro takové řetězce, s rezervou $\ge36$: uzel mimo $S_t$ vynutí výpůjčku přes
  dlouhou mezeru.
- Širší verze je tedy pravděpodobně pravdivá, ale není dokázaná.

**Spojení s Větou T.** Pro $R_t\ne\emptyset$ krok $s(E_t)\ge s(D_t)+\sigma(R_t)$ platí, je-li $D_t$ buď čisté, nebo krátké vůči $R_t$, tj.
$c_{R_t}D_t<3^{\ell_{\min R_t}}$. V $t=1$ je navíc potřeba ostrá nerovnost $c_{R_1}D_1+1<3^{\ell_{\min R_1}}$.
- Bez ní selže krok: pro $n=1$, $q=(1,1,1)$, $R_1=\{2\}$ a $D_1=3^{30}-1$ vychází $s(T_1)=1$ (oponentura, nález 2).
- Se smíšenými předpoklady proto (N) platí pro každý řetězec, ve kterém je pro každé $R_t\ne\emptyset$ příslušné $D_t$ čisté nebo krátké.
- U pořadí shora dolů jsou všechna $D_t$ pro $R_t\ne\emptyset$ krátká.

## Co zbývá

*Stav 25. 12. odpoledne.* Pro rozprostřené úrovně je tato část vyřešená Větou Z (`ZAROVNANI.md`). Text níže popisuje situaci
před ní a proč krokový přístup selhal. Pro úrovně s malým $g$ zůstává (N) otevřená: nepokrytá jsou všechna $D_t$, která
nejsou čistá ani krátká, tedy cifry v mezerách, kusy delší než $\lambda$, uzly mimo $S_t$ a bloky dvojek.

**Kroková podmínka (P) neplatí.** Lemma O dává $s(T_{t+1})\ge s(E_{t+1})-s_{W_{t+1}}(D_t)$ s $W_{t+1}=\mathrm{supp}(E_{t+1})$. Pro (N)
by proto stačilo dokázat dvě nerovnosti:
$$s(A_{R_t}D_t)\ \ge\ s_{W_{t+1}}(D_t)+\sigma(R_t)\quad(2\le t\le p),\qquad s(T_1)\ \ge\ s_{W_2}(D_1)+1+[\,|R_1|\ge2\,]\sigma(R_1).\tag{P}$$
Obě ale obecně neplatí.
- Leží-li blok dvojek délky $L>\ell(R_t)$ uvnitř $W_{t+1}$, je $s(A_{R_t}\cdot3^g(3^L-1))=2L$ a přírůstek $\sigma(R_t)$ chybí.
- Takové bloky vznikají přirozeně: výpůjčka v $D_{t+1}$ dá blok dvojek v $E_{t+1}$ a $D_t$ ho levně zkopíruje.
- Explicitní platné řetězce (`red-team/p_counterexample.py`):
  - $r=4$, $n=1$, $q=(1,1,1,1)$, pořadí `3|2|1/4`: (P) v $t=2$ selže o $-32$, přitom $\sum s(T_t)=430\ge3$;
  - $r=3$, $n=1$, $q=(1,1,1)$, pořadí `2|1/3`: obdoba v $t=1$ selže o $-33$, přitom $\sum s(T_t)=132\ge3$.

Nestačí ani silnější tvar (P′), který přičte bonus z Lemmatu O za jedničky v mezerách. Krokový přístup je pro výpůjčkové
bloky principiálně ztrátový, protože bloky dvojek se zaplatí jinde (v příkladech v $T_1$). Věta Z tuto amortizaci dělá
globálně: všechny kroky sečte do identity $\sum_tA_{P_{t-1}}X_t=AU+1$ a výpůjčku vyloučí porovnáním kusů v jednom okně.

## Data

- `drec.txt` (dřívější vzorkovač čistých řetězců): 0 porušení (N) pro $r\le3$. Běh pro $r=4$ nedoběhl, zastavil ho časový
  limit 10 min (`drec.time`).
- `adv.txt` (`adv.py`): lokálně mění $T_t$ o $\pm3^g$ a o bloky; 30 restartů × 3000 kroků, 9 nastavení $(n,q)$ s $r=2,3$, 1 min.
  0 porušení, minimální rezerva 0 ($n=2$, $q=(1,1)$, `1|2`).
  - **Síla pro otevřený případ je prakticky nulová.** Oponentura výpočet instrumentovala (`red-team/adv_instr.py`).
  - Ze 2321 přijatých $D_t$ bylo 2262 čistých ve zúženém smyslu, tedy už pokrytých Větou C.
  - Zbylých 59 mělo nejvýš 2 cifry mimo okna a žádný běh dvojek. Výpůjčkový blok nevznikl ani jednou.
- `red-team/exact_r2.py` (oponentura): pro $r=2$ prochází všechna $D_1$ číslicovým DP, kontrolovaným hrubou silou na malých
  vstupech. Výsledek je v Verdiktu.
- `red-team/my_vetaC.py`: vzorec Věty C se zúženou definicí pro $r=2,3$ a všechna pořadí, 0 porušení, rezerva 0.
- Dřívější tvrzení o silné formě z neuloženého skriptu jsme vypustili, protože skript není v repozitáři. Silnou formu pro
  čisté řetězce nezávisle ověřuje `red-team/my_vetaC.py`.

## Co z (N) plyne

Viz `HLAVY.md` (Věta R, Důsledek E). Dřívější rozbor („kdyby (N) platila bez podmínek, stačí $q_k=2$, $K_{\max}^{st}(D)\ge2^{D/2-2}$“) je
teď dokázaný, a to v lepší podobě: $q_k=3$, $n=3$ dává základ $3^{1/3}\approx1{,}442>2^{1/2}$.

## Jak reprodukovat

Adresář `research/atlas2/T0049-r-seeds/`, Python 3.13, bez tabulky:
```
python3 lemmaO.py 200000 49 > lemmaO.txt                                               # 3 s
CASES='[(2,(1,3)),(2,(1,1)),(2,(2,1)),(2,(1,2)),(2,(1,3,7)),(3,(1,2,5)),(2,(2,2,2)),(1,(1,1,1)),(1,(1,2,2))]' \
  python3 adv.py . 30 3000 11                                                           # 1 min, výstup adv.txt
python3 drec.py 200 4949 > drec.txt                                                     # r = 4 trvá přes 10 min
cd red-team && python3 exact_r2.py > exact_r2.txt                                       # 10 s, numpy
```
Ostatní skripty oponentury s časy jsou v `red-team/phase2.md`.

Přesné testy pro $r=3,4$ (adresář `exact/`, Python 3.13, 1 jádro):
```
cd exact
./run_r3.sh > r3.txt                                  # 6 instancí × 25 pořadí, asi 1 min (n=2 instance 50 s)
./run_r4.sh > r4.txt                                  # 2 instance × 149 pořadí, 28 s a 128 s; třetí skončí na paměť
python3 brute_check.py > brute_check.txt              # 3 min 29 s, 110/110 shod
python3 clean_check.py 1 1,2 12 5 3 7                 # čistota levných řetězců, výstup v clean.txt (3 instance r=2)
python3 cyc.py 1 1,1 1,2,3,6 > cyc.txt                # neúspěšná cyklická relaxace, < 1 s
python3 minchain.py 1 1,1,1 0 5 '1|2|3'               # minimální řetězec (n q g mez pořadí)
```
Oponentura Věty Z a Věty R: příkazy jsou v `red-team/Z-phase1.md`, `Z-phase2.md`, `R-phase2.md` (dohromady asi 14 CPU-min).

## Co ověřeno a co ne

- Lemma R, Věta T, Lemma O a Věta C (zúžená): ruční důkazy v tomto README, prošla je první oponentura. Lemma O a Věta C mají
  nezávislé numerické testy.
- Věta Z, Věta C′, Důsledek N\* (`ZAROVNANI.md`) a Lemma P, Lemma F, Věta R, Důsledek E (`HLAVY.md`): ruční důkazy. Každou část
  prošla jedna nezávislá oponentura (stejný model) s numerickou kontrolou dílčích lemmat na malých instancích. Konstanty
  $\Gamma_0$ jsou velké, takže numerika testuje jen jev, ne konstanty.
- **Lean:** pro omezené parametry $r=2$ formálně ověřené `prod_head`, `two_aux`, `cubic_family` (T0046), a tím Důsledek E pro $9\le D<12$ (volba $(3,1,3)$). Platí $2q_1+1\le q_2\le2q_1n-1$. Pro $r\ge3$
  nic, Věta Z ani Lemma F/P formalizované nejsou.
- Prahy pro $\ell_k$ z Lemmatu P a $k$ jsou neexplicitní (z `Ev`), stejně jako v T0046. $\Gamma_0$ je explicitní.

## Návrh dalšího kroku

1. **Lean pro redukci:** Lemma P (relativní okraj) a Lemma F pro obecné $r$ s ciferní podmínkou CC jako hypotézou. Pak by Věta R
   byla `FORMALLY VERIFIED` relativně k (N) a na papíře by zůstala jen Věta Z s Větou C′.
2. **Lean pro Větu Z:** okna, Lemma U/M, Lemma A (výpůjčky v mezeře) a indukce shora. Je to větší práce, ale vše je
   elementární aritmetika v základu 3.
3. **Základ exponenciály:** zlepšit dolní mez nad $3^{1/3}$ (jiné ocasy $c_k$, levnější hlava) nebo horní mez pod 2.
4. (N) bez rozprostření ($g$ malé): nepotřebné pro $K$, ale přirozená otázka; data `exact/` naznačují, že platí.

## Oponentura

Nezávislý kontext, stejný model. Poznámky jsou v `red-team/phase1.md` a `red-team/phase2.md`, skripty v `red-team/`. Verdikt:
**správně s opravami.** Žádný nález nevyvrací tvrzení, které po opravách zůstává `PROVEN`.

| # | Nález | Závažnost | Oprava |
|---|---|---|---|
| 1 | Věta C: kusy $(\{k\},K_0)$ a $(\emptyset,K_0\cup\{k\})$ kolidují, $s(a_1D)=30<32$ | MAJOR | čistota vůči kroku, uzly jen v $S_t$; širší verze označena jako nedokázaná |
| 2 | Spojení s Větou T v $t=1$: $+1$ může přenést ($D_1=3^{30}-1$) | MINOR | ostrá nerovnost $c_{R_1}D_1+1<3^{\ell_{\min}}$, i ve Větě T |
| 3 | (P) neplatí (řetězce s $-32$ a $-33$) | MAJOR | „Co zbývá“ přepsáno, (P) uvedena jako nepravdivá, další krok je amortizace |
| 4 | „Otevřené jsou jen výpůjčky“ a „redukce (N) na výpůjčky“ je overclaim | MAJOR | výčet nepokrytých tvarů ve Verdiktu, redukce vypuštěna |
| 5 | Lemma O je důsledek Kummerovy identity, ne „nové“ | MINOR | dvouřádkový důkaz, „nové“ vypuštěno |
| 6 | `drec.txt` pro $r=4$ nedoběhl; silná forma ze scratch | MINOR | opraveno na $r\le3$, tvrzení ze scratch vypuštěno |
| 7 | `adv.py` otevřený případ nenavštěvuje; závěr o T0046 stál na něm | MINOR | síla popsána; závěr opřen o `exact_r2.py` (`OBSERVATION`) |
| 8 | Věta T `PROVEN`, ale důkaz jen v `NOTES.md` | MINOR | důkaz přenesen sem, opraveny $\sigma_{\min\emptyset}$, $p\ge1$ a ostrá nerovnost |
| 9 | Zdůvodnění $s(c_JU)=n\prod\sigma_k$ neúplné | NIT | doplněno |
| 10 | Exponent v rozboru: $2^{D/2-2}$, ne $2^{D/3-O(\log D)}$ | NIT | opraveno, srovnání s R-0358 |
| 11 | $\ell_1\ge2h+2n+g$ plyne ze superrůstu | NIT | uvedeno ve značení |
| 12 | Upřesnit $N(D_t)$ a ostrost | NIT | doplněno |

### Druhá oponentura: Věta Z, Věta C′, Důsledek N\* (25. 12.)

Nezávislý kontext, stejný model. Fáze 1 (naslepo, vlastní výčet `red-team/Z-enum.py` ověřený hrubou silou 90/90) a fáze 2
(řádek po řádku) jsou v `red-team/Z-phase1.md` a `Z-phase2.md`. Verdikt: **správně s opravami**, matematickou chybu
oponentura nenašla a všechny konstanty sedí.

| # | Nález | Závažnost | Oprava |
|---|---|---|---|
| 1 | (Q2) je zbytečná: porovnání kusů v okně $P_{t-1}$ dává $e_{t,\emptyset}\ge x_{t,\emptyset}$ přímo | zesílení | krok 8 přepsán, (Q2) vypuštěna z Věty Z, N\* i Věty R |
| 2 | README v rozporu s novým tvrzením, chybí odkazovaný oddíl | nutná (dokumentace) | Verdikt a oddíly přepsány |
| 3 | odkaz na `lowcost.py` bez cesty a příkazu | kosmetika | `exact/`, příkazy v „Jak reprodukovat“ |
| 4 | krok 5: chybí zdůvodnění polohy cifry shluku | kosmetika | doplněno |
| 5 | rovnost z kongruence potřebuje odhad rozdílu | kosmetika | odpadlo s nálezem 1 |
| 6 | „levné pohlcení“ $3^{2\ell_k}$ je jev jednoho kroku | kosmetika | poznámka přepsána |
| 7 | $\max(\cdot,w_1)$ zbytečné; věta o součtu tří kusů v Lemmatu U | kosmetika | upraveno |

### Třetí oponentura: Lemma P, Lemma F, Věta R, Důsledek E (25. 12.)

Nezávislý kontext, stejný model. Důsledek N\* byl pro ni černá skříňka. Fáze 1 (vlastní plán zobecnění z T0046 a Leanu,
před čtením `HLAVY.md`) se s textem shoduje až na značení. Fáze 2 a numerické kontroly jsou v `red-team/R-phase1.md`,
`R-phase2.md`, `R-checks.py`, `R-example.py`. Verdikt: **správně s opravami**.

| # | Nález | Závažnost | Oprava |
|---|---|---|---|
| 1 | chybí evidenční štítky | nutná | doplněno v `HLAVY.md` (Stav) |
| 2 | README v rozporu s `HLAVY.md` | nutná | přepsáno |
| 3 | odvození D-rekurence a $D_t\ge1$ jen citováno | kosmetika | doplněno do Věty R |
| 4 | $A_J\mid A_S$ s $J\not\subseteq S$ nastává (seed dělí seed) | kosmetika | věta u RelGap |
| 5 | kolize značení ($g$, $v$, $c$), odčítání v $\mathbb Z$ | kosmetika | poznámka na začátku `HLAVY.md` |
| 6 | „nejlepší základ“ jen vůči dokázané mezi $\delta_{st}$ | kosmetika | upřesněno |
| 7 | $r=2$ už formálně ověřeno přes `cubic_family` | kosmetika | doplněno |
| 8 | důsledky pro R-0385, R-0373, R-0377 a T0052 (cíl 1) | nutná při zápisu | v `RESULTS.md` (R-0395) |
