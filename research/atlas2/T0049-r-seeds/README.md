# T0049-self · Hlavy z $r$ seedů: ciferná nerovnost pro libovolné pořadí odloupnutí

Vlastní úkol výzkumníka (`…/loop/tasks/T0049-self.md`). Cílem je nepodmíněná superpolynomiální dolní mez pro $K$ vůči
$\delta_{st}$, a to obecnou konstrukcí s $r$ seedy, ne dalším stupněm. Pracovní poznámky z dřívějška jsou v `NOTES.md`; tento
README je shrnují a doplňují.

**Značení.**
- $s$ je trojkový ciferný součet, $R(q;L)=\sum_{j<q}3^{jL}$.
- Seedy jsou $a_k=3^{\ell_k}+c_k$ pro $k=1..r$, kde $c_1=2R(q_1;n)$, $c_k=R(q_k;nQ_{k-1})$, $Q_k=q_1\cdots q_k$ a $\sigma_k=s(c_k)$
  (tedy $\sigma_1=2q_1$, $\sigma_k=q_k$).
- $h=nQ_r$, $U=(3^n-1)/2$, $Uc_1\cdots c_r+1=3^h$.
- $\ell_k$ jsou superrostoucí: $\ell_k\ge2\sum_{j<k}\ell_j+2h+2n+g$, $g\ge0$. Pro $J\subseteq[r]$ je $\ell(J)=\sum_{k\in J}\ell_k$,
  $c_J=\prod_{k\in J}c_k$ a $A_J=\prod_{k\in J}a_k$.

**D-rekurence** (`NOTES.md`, `drec.py`). Cesta z hlavy $a=A_{[r]}$, která odloupne skupiny $R_1,\dots,R_p$ a skončí u zbytku
$R_{p+1}$ (může být prázdný), odpovídá celým číslům $D_0=-1$, $D_1,\dots,D_p\ge1$ a $D_{p+1}=U$ s
$$3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}\qquad(t=1,\dots,p+1),\qquad T_t\ge0,\quad1\le i_0\le i_1\le\dots .$$
Potřebná ciferná nerovnost (zobecnění šesti případů T0046) je
$$\textstyle\sum_ts(T_t)\ \ge\ n+2+\sum_t\mathrm{def}(R_t),\qquad\mathrm{def}(R)=\sum_{k\in R,\ k\ne\min R}\sigma_k .\tag{N}$$
Pořadí je **shora dolů**, když je každé $P_t=R_1\cup\dots\cup R_t$ horní úsek $[r]$. Jinak má **vnitřní běh**: skupina se odloupne
dřív, než jsou pryč všechny větší seedy.

## Verdikt

**Outcome B (průběžný).** (N) jsme dokázali pro dvě velké třídy řetězců, ale ne obecně.
1. **Věta T** (pořadí shora dolů, libovolné $r$, bez podmínek na $q_k$; `PROVEN`, `NOTES.md`).
2. **Věta C** (nová): libovolné pořadí, pokud jsou všechna $D_t$ „úrovňově čistá“; bez podmínek na $q_k$, `PROVEN`.
3. **Lemma O** (nové, elementární): ciferné odčítání po oknech. Díky němu cifry $D_t$ mimo okna nic nestojí, pokud jsou to
   dvojky, a vynášejí, pokud jsou to jedničky.

Otevřený zůstává jediný typ řetězců: $D_t$ s bloky dvojek mezi úrovněmi (výpůjčky) u vnitřních běhů. Po vynásobení $A_{R_t}$
se takový blok může s čistými částmi „srazit“ přenosem. Přesný popis je v oddíle „Co zbývá“.

Data (`OBSERVATION`): vzorkovač `drec.py` ani adversariální lokální hledání `adv.py` nenašly porušení (N). Platí to i pro $q$, která
porušují podmínky T0046 ($q_2\ge2q_1+1$, $2q_1n\ge q_2+1$), například $q=(1,1)$ nebo $(1,1,1)$. Podmínky T0046 tedy možná jsou
artefaktem hrubého odhadu.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: $K(n)$ říká, kolikrát je potřeba číslo vynásobit trojkou, než se jeho „cena“ (počet jedniček) ustálí.
$\delta_{st}$ měří, o kolik je ustálená cena horší než ideál. Víme, že $K$ může růst aspoň jako třetí mocnina $\delta_{st}$ (T0046)
a nejvýš exponenciálně. Konstrukce s $r$ „semínky“ by mohla dát růst rychlejší než každá mocnina.

K tomu je potřeba ukázat, že každý pokus „utéct z pasti“ brzy je drahý. Pokusy se liší pořadím, v jakém se semínka oddělují.
Pro pořadí „od největšího“ to umíme. Nově to umíme i pro libovolné pořadí, pokud mezilehlá čísla nemají cifry mezi úrovněmi.
Zbývá případ s výpůjčkami.

V repozitáři je nové: Lemma O, Věta C a redukce (N) na případ výpůjček. V přečtených zdrojích jsme takovou ciferní techniku
nenašli; novost netvrdíme.

## Lemma R a Věta T (shrnutí z `NOTES.md`)

**Lemma R** (`PROVEN`). Každý kladný násobek $x$ čísla $R(q;L)$ má $s(x)\ge q$, každý kladný násobek $2R(q;L)$ má $s(x)\ge2q$.
Speciálně $s(c_kD)\ge\sigma_k$ pro každé $D\ge1$.

**Věta T** (`PROVEN`, ruční důkaz v `NOTES.md`). Pro pořadí shora dolů platí $\sum_ts(T_t)\ge n+2+\sum_t\mathrm{def}(R_t)$ (pro $r\ge2$)
a obecněji pro start $D_0\ge1$ platí $\sum_ts(T_t)\ge n-s(D_0)+\sum_t\sigma(R_t)$. Důkaz stojí na tom, že u pořadí shora dolů je
$D_t$ krátké vůči $\ell_{\min R_t}$, takže bloky v $A_{R_t}D_t$ se nepřekrývají.

## Lemma O: odčítání po oknech

**Lemma O.** Nechť $y,z\ge0$, $x=y+z$ a $W$ je množina pozic (trojkových řádů), která obsahuje všechny nenulové cifry $x$. Pak
$$s(y)\ \ge\ s_W(x)-s_W(z)+\#\{g\notin W:\ z_g=1\},$$
kde $s_W$ je součet cifer na pozicích z $W$ a $z_g$ je cifra $z$ na pozici $g$.

*Důkaz.* Nechť $c_g\in\{0,1\}$ je přenos do pozice $g$ při sčítání $y+z$, tedy $y_g+z_g+c_g=x_g+3c_{g+1}$ a $c_0=0$.
- *Interval $P=[\alpha,\beta)$ z $W$.* Sečtením rovnic přes $P$ dostaneme
  $s_P(y)+s_P(z)=s_P(x)+2\sum_{\alpha<g<\beta}c_g+3c_\beta-c_\alpha\ge s_P(x)+3c_\beta-c_\alpha$.
- *Mezera $G=[\beta,\alpha')$ mimo $W$.* Tam je $x_g=0$, tedy $y_g+z_g+c_g\in\{0,3\}$.
  - Je-li $c_\beta=1$, nese se přenos celou mezerou, $y_g=2-z_g$ a $c_{\alpha'}=1$.
  - Je-li $c_\beta=0$, jsou $y_g=z_g=0$ až do první pozice $g_0$ se $z_{g_0}\ne0$. Tam je $y_{g_0}=3-z_{g_0}\ge1$ a odtud dál
    $y_g=2-z_g$ a $c_{\alpha'}=1$. Když $g_0$ neexistuje, je $c_{\alpha'}=0$.

  V obou případech $s_G(y)=(c_{\alpha'}-c_\beta)+\sum_{g\in G\text{ v běhu}}(2-z_g)$ a mimo běh je $z_g=0$. Proto
  $s_G(y)\ge c_{\alpha'}-c_\beta+\#\{g\in G:z_g=1\}$.
- *Součet.* Sečteme přes intervaly $W$ a mezery. Mezera mezi intervaly $P$ a $P'$ přispěje $3c_{\beta(P)}-c_{\beta(P)}+c_{\alpha(P')}-c_{\alpha(P')}=2c_{\beta(P)}\ge0$.
  Spodní mezera vyruší $-c_{\alpha}$ prvního intervalu. Nad posledním intervalem je $x$ nulové donekonečna, takže tam přenos být
  nemůže. ∎

Kontrola: `lemmaO.py`, 200 000 náhodných strukturovaných vstupů, 0 porušení, 49 416 těsných případů (`lemmaO.txt`).

**Použití v D-rekurenci.** Pro $t\ge2$ je $3^{i_{t-1}}T_t+D_{t-1}=E_t:=A_{R_t}D_t$, tedy pro každé $W\supseteq\mathrm{supp}(E_t)$:
$$s(T_t)\ \ge\ s(E_t)-s_W(D_{t-1})+\#\{g\notin W:\ (D_{t-1})_g=1\}.$$
Odečítají se tedy jen cifry $D_{t-1}$ na nosiči $E_t$. Cifry mimo něj jsou zadarmo, pokud jsou to dvojky (výpůjčky), a vynášejí,
pokud jsou to jedničky.

## Věta C: čisté řetězce, libovolné pořadí

Předpokládejme $\ell_1\ge2h+2n+g$ a položme $\lambda=h+2n+g-1$. Číslo $D$ je **úrovňově čisté**, když $D=\sum_{K}3^{\ell(K)}D^{(K)}$ s $0\le D^{(K)}<3^\lambda$, kde $K$ probíhá
podmnožiny $[r]$. Úroveň $K$ je **uzel** $D$, když $D^{(K)}\ne0$; počet uzlů je $N(D)$.

**Věta C** (`PROVEN`). Jsou-li $D_1,\dots,D_p$ úrovňově čistá, pak pro libovolné pořadí platí
$$\sum_ts(T_t)\ \ge\ 1+n\prod_{k\in R_{p+1}}(1+\sigma_k)+\sum_{t=2}^p\sigma(R_t)N(D_t)+\sigma(R_1)\bigl(N(D_1)-1\bigr)+[\,|R_1|\ge2\,]\,\sigma(R_1).$$
Speciálně platí silná forma $\sum_ts(T_t)\ge n+1+\sum_{t=1}^{p+1}\sigma(R_t)-[\,|R_1|=1\,]\sigma(R_1)$ a pro $r\ge2$ i (N).

*Důkaz.*
- *Nepřekrývání.* Pro čisté $D$ a $R$ je $A_RD=\sum_{J\subseteq R}\sum_K3^{\ell(J)+\ell(K)}c_{R\setminus J}D^{(K)}$.
  - Součty $\ell$ přes multimnožiny s násobností $\le2$ se díky superrůstu liší aspoň o $2h+2n+g$. (Vezmeme největší index, kde se
    násobnosti liší: rozdíl je $\ge\ell_k-2\sum_{j<k}\ell_j$.)
  - Každý kus má $c_{R\setminus J}D^{(K)}<3^{\lambda+h}=3^{2h+2n+g-1}$, protože $c_{[r]}<3^h$.
  - Kusy se tedy nepřekrývají a $s(A_RD)=\sum_{J,K}s(c_{R\setminus J}D^{(K)})$.
  - Členy $J=R$ dávají $s(D)$. Jednoprvkové $R\setminus J=\{k\}$ dávají podle Lemmatu R aspoň $\sigma_k$ za každý uzel.

  Tedy $s(A_RD)\ge s(D)+\sigma(R)N(D)$.
- *Kroky $t\ge2$.* Subaditivita dává $s(T_t)\ge s(E_t)-s(D_{t-1})$. Sečtením pro $t=2..p+1$:
  $\sum_{t\ge2}s(T_t)\ge s(A_{R_{p+1}}U)-s(D_1)+\sum_{t=2}^p\sigma(R_t)N(D_t)$. Přitom $s(A_{R_{p+1}}U)=n\prod_{k\in R_{p+1}}(1+\sigma_k)$,
  protože $s(c_JU)=n\,s(c_J)=n\prod_{k\in J}\sigma_k$ (cifry $c_J$ leží na násobcích $n$).
- *Krok $t=1$.* $3^{i_0}T_1=A_{R_1}D_1+1$.
  - Nejnižší kus je $B=c_{R_1}D_1^{(\emptyset)}+1$, ostatní leží nad $3^{\ell_1}>3^{i_0}$. Proto $3^{i_0}\mid B$, takže $D_1^{(\emptyset)}\ne0$
    (jinak $B=1$) a $s(B)\ge1$. Přitom $B<3^{\lambda+h}+1\le3^{\ell_1}$, takže $+1$ nepřenese do vyšších kusů.
  - Ostatní kusy dávají $s(D_1)$ (členy $J=R_1$), dále $\sigma(R_1)$ za každý uzel $K\ne\emptyset$ a pro $|R_1|\ge2$ ještě $\sigma(R_1)$
    za uzel $\emptyset$ (jednoprvkové vlastní podmnožiny $R_1$).
- Sečtením vyjde vzorec. Silná forma plyne z $N(D_t)\ge1$ a $n\prod(1+\sigma_k)\ge n+\sigma(R_{p+1})$.
- (N) plyne ze silné formy, protože $\sigma(R)=\mathrm{def}(R)+\sigma_{\min R}$ a pro $r\ge2$ je skupin aspoň dvě (nebo $|R_1|\ge2$). ∎

Věta C neklade žádnou podmínku na $q_k$ ani na pořadí.

**Poznámka (kombinace s Větou T).** Oba důkazy mají stejný krok: $s(A_{R_t}D_t)\ge s(D_t)+\sigma(R_t)$. Ten platí, je-li $D_t$
*buď* úrovňově čisté (Věta C), *nebo* krátké vůči $R_t$, tj. $c_{R_t}D_t<3^{\ell_{\min R_t}}$ (pak se bloky
$3^{\ell(I)}c_{R_t\setminus I}D_t$ nepřekrývají, Věta T). Obdobně pro $t=1$. (N) tedy platí pro každý řetězec, ve kterém je každé
$D_t$ čisté nebo krátké vůči $R_t$. U pořadí shora dolů jsou všechna $D_t$ krátká; čistá být nemusí.

## Co zbývá: výpůjčky u vnitřních běhů

U vnitřního běhu je $D_t\le A_{S_t}U$ ($S_t$ = dosud neodloupnuté seedy) a $D_t$ může mít cifry v mezerách mezi úrovněmi.
Lemma O ukazuje:
- **Náhodné cifry v mezerách se zaplatí samy:** každá jednička mimo nosič $E_{t+1}$ přidá 1 do $s(T_{t+1})$.
- **Zadarmo jsou jen bloky dvojek** (výpůjčky), například $D_t=E_{t+1}-3^{i}$ s blokem dvojek pod nejnižší nenulovou cifrou.
  Jeden takový krok stojí v $T_{t+1}$ jen $O(1)$.

Pro (N) by stačilo ukázat pro výpůjčková $D_t$:
$$s(A_{R_t}D_t)\ \ge\ s_{\mathrm{supp}(E_{t+1})}(D_t)+\sigma(R_t)\qquad(2\le t\le p)\tag{P}$$
a obdobu pro $t=1$.
- Blok dvojek délky $L$ dává po vynásobení $s(A(3^L-1))=2L$ (pro $A<3^L$), takže sám o sobě (P) jen pomáhá.
- Překážka je interakce: posunuté kopie bloku $3^{\ell(J)}c_{R\setminus J}\cdot(\text{blok})$ mohou zasáhnout okna s čistými kusy.
  Jediná nenulová cifra uvnitř bloku dvojek ho přenosem „srazí“ (např. $22222+100=100022$).
- Je potřeba ukázat, že taková srážka stojí aspoň tolik, kolik ušetří. To je zobecnění argumentu `blockA5` z T0046 (případ
  (δ2b), kde výpůjčka dává $s(T)\ge2(e-P)$).

## Data

- `drec.txt` (dřívější vzorkovač, čisté řetězce): 0 porušení (N) pro $r\le4$.
- `adv.txt` (`adv.py`): vychází z čistých řetězců a lokálně mění $T_t$ o $\pm3^g$ a o bloky. Zaměřuje se na hrany oken a mezery,
  aby vznikaly výpůjčky. 30 restartů × 3000 kroků pro každé pořadí, 9 nastavení $(n,q)$ s $r=2,3$, celkem 1 min. Výsledek: 0 porušení.
  - Minimální rezerva je 0 pro $n=2$, $q=(1,1)$, pořadí `1|2` (těsné).
  - Těsné nebo skoro těsné případy jsou i pro $q=(2,1),(1,2),(1,1,1)$, tedy mimo podmínky T0046.
- Silná forma (`drec_strong`, scratch; 4 nastavení × 150 pokusů): 0 porušení.
- **Síla testu je omezená:** lokální hledání nachází hlavně čisté nebo skoro čisté řetězce. Adversariální výpůjčky s interakcí
  hledá jen náhodně. `OBSERVATION`.

## Co by z (N) plynulo (rozbor, neověřeno)

Platí-li (N) obecně, zbývá zobecnit dvě části T0046 z $r=2$ na obecné $r$: relativní okraj hlavy (`prod_head`) a dolní mez přes
cesty (`F_two_lower`). Pak by konstrukce dávala $K\ge h=n\prod_kq_k$ při $\delta_{st}\le\sum_k\sigma_k+n+1$. Pokud by (N) platila
bez podmínek na $q_k$ (jak naznačují data), stačilo by $q_k=2$: $K\ge n2^r$ při $\delta_{st}\le2r+n+3$, tedy exponenciální
$K_{\max}(D)\ge2^{D/3-O(\log D)}$. S podmínkami typu T0046 ($q_{k+1}\gtrsim3\sum_{j\le k}q_j$) by vyšla kvazipolynomiální mez. Ani
jedno netvrdíme.

## Jak reprodukovat

Adresář `research/atlas2/T0049-r-seeds/`, Python 3, bez tabulky:
```
python3 lemmaO.py 200000 49 > lemmaO.txt                                               # 10 s
CASES='[(2,(1,3)),(2,(1,1)),(2,(2,1)),(2,(1,2)),(2,(1,3,7)),(3,(1,2,5)),(2,(2,2,2)),(1,(1,1,1)),(1,(1,2,2))]' \
  python3 adv.py . 30 3000 11                                                           # 1 min, výstup adv.txt
python3 drec.py 200 4949 > drec.txt                                                     # dřívější vzorkovač
```

## Co ověřeno a co ne

- Lemma R, Věta T, Lemma O a Věta C: ruční důkazy v tomto README a v `NOTES.md`. Kontrola zatím jen náhodnými testy
  (`lemmaO.py`, `drec.py`, `adv.py`) a oponenturou (viz níže). V Leanu nic.
- (N) obecně: **neověřeno**; otevřený je případ výpůjček u vnitřních běhů.
- Důsledek pro $K$: vyžaduje navíc zobecnění `prod_head` a `F_two_lower` na $r$ seedů; nezačato.

## Návrh dalšího kroku

1. **Výpůjčky:** dokázat (P) pro $D_t$ = čisté číslo s bloky dvojek. Nejdřív pro $r=3$ a pořadí `1|2/3`, `2|1/3`. Klíčové je
   přesně spočítat, kolik stojí srážka posunutého bloku s oknem (zobecnění `blockA5`).
2. **Silnější hledání protipříkladů:** cílené výpůjčky, kdy $D_t=E_{t+1}-3^{i}\cdot(\text{malé})$ s blokem končícím těsně pod oknem,
   a jejich šíření dalšími kroky.
3. Zobecnit `prod_head` a `F_two_lower` na $r$ seedů (Lean má obojí pro $r=2$).

## Oponentura

(Doplní se.)
