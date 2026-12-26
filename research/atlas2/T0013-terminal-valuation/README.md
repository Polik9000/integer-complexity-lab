# T0013 · Je délka stabilizace lineární v defektu?

> **Stav po PR #33.** R-0320 je ekvivalence na omezené doméně, R-0321 je konečný test.
> H-0008 později vyvrátily R-0365 a R-0373. Odhad podle velikosti vstupu zpřesnil R-0358.

Atlas II, stopa C, vlastní úkol (`…/loop/tasks/T0013-self.md`). Hypotéza [H-0008](../../../hypotheses/H-0008-stabilization-linear-in-defect.md).
Data: tabulky $C(1..4\cdot10^8)$ a $C(1..4\cdot10^9)$ z EXP-0011.

## Pozadí

Lemma 2.2 rukopisu (a Lemma 2.2′ z T0003) dává $K(n)\le V(\delta_{st}(n))$, exponenciálně v defektu, a odtud jen
$K(n)\le n^{3{,}27+o(1)}$ (T0006). V důkazu se $K$ odhaduje součtem valuací $\nu_3(w)$ **terminálních činitelů**
vůdce $m=3^Kn$ (činitelů bez těsného součinu; $w\ne3$, protože $m$ je první dosažení), a $\nu_3(w)$ se odhaduje přes
ciferný součet, tedy exponenciálně.

## Tvrzení 1 (PROVEN, elementární)

Nechť $w=3^vw'$, $v\ge1$, $3\nmid w'$, je terminální (nemá těsný součin), $w>3$. Pak $w'$ má pokles **přesně v kroku
$v$**: $d_v(w')>0$. Proto $K(w')\ge v$ a $\delta_{st}(w')\le\delta(w)$.

*Důkaz.* Kdyby $C(w)=C(3^{v-1}w')+3$, byl by $w=3\cdot(3^{v-1}w')$ těsný součin; tedy $C(w)<C(3^{v-1}w')+3$, tj.
$L_v(w')<L_{v-1}(w')$. Dále $\delta_{st}(w')\le\delta(3^vw')=\delta(w)$. ∎

**Důsledek 2 (PROVEN).** Následující dvě univerzální tvrzení jsou ekvivalentní:
(a) $K(n)\le2\delta_{st}(n)-2$ pro všechna **nestabilní** $n\ne1$ (pro stabilní $n$ s $\delta_{st}<1$, např. $n=2$, by tvrzení neplatilo); (b) $\nu_3(w)\le2\delta(w)-2$ pro každý terminální $w$ s $3\mid w$, $w\ne3$.

*Důkaz.* (a)⇒(b): $w'$ je nestabilní ($K(w')\ge v\ge1$), takže Tvrzení 1 a (a) pro $w'$ dávají $v\le K(w')\le2\delta_{st}(w')-2\le2\delta(w)-2$ ($w'\ne1$, protože
$w$ není mocnina 3: mocniny $\ge9$ mají těsný součin). (b)⇒(a): pro nestabilní $n$, tj. $K(n)\ge1$, rozlož $m=3^{K}n$ na terminální činitele (aspoň jeden z nich je dělitelný 3: jejich součin je $m$, $3\mid m$ díky $K\ge1$ a 3 je prvočíslo; doplněno po recenzi T0013);
žádný není 3 (první dosažení) a $\delta(m)=\sum\delta(w_i)=\delta_{st}(n)$. Pak
$K\le\nu_3(m)=\sum_{\nu_3(w_i)\ge1}\nu_3(w_i)\le\sum(2\delta(w_i)-2)\le2\delta_{st}(n)-2$. ∎

Indukcí se ani jedna forma dokázat nedá: když je vůdce $m=3^Kn$ sám terminální, vede (b) pro $m$ zpět na (a) pro $n$.

## Data a předregistrované testy

**Trénink (do $4\cdot10^8$, viděno před registrací):** maximální $\nu_3$ terminálních $w$ v pásmech defektu
$[2;2{,}5),[2{,}5;3),[3;3{,}5),[3{,}5;4),[4;4{,}5)$ je 1, 2, 3, 5, 6 (321, 32 769, 111 105, $885\,249=3^5\cdot3643$,
$27\,883\,521=3^6\cdot38249$); nad $\delta=4{,}5$ maxima klesají (velká valuace vyžaduje velké $w$). `termval-4e8.txt`.

**Testy (registrovány v H-0008, commit 23d3ccd, před během):**

| test | rozsah | výsledek |
|---|---|---|
| T1: $K_{obs}(n)\le2(L_J(n)-3\log_3n)-2$ pro pozorovaně nestabilní $n\ne1$ | 65 182 821 čísel $n\le4\cdot10^9/3$ | **0 porušení**, nejmenší rezerva 0,213 ($n=3643$) |
| T2: $\nu_3(w)\le2\delta(w)-2$ pro terminální $3\mid w$ | 27 178 088 čísel $w\le4\cdot10^9$ | **0 porušení**, nejmenší rezerva 0,213 ($w=885\,249$); max $\nu_3=8$ u $3^8\cdot217697$ (rezerva 0,87) |

Testy používají binární přesnost s rezervou $10^{-6}$; žádný případ se k hranici nepřiblížil víc než na 0,21, takže
přesné přepočítání nebylo potřeba. Vztah k (a): $K\ge K_{obs}$ a $\delta_{st}\le L_J-3\log_3n$, takže T1 je nutná
podmínka; přesná $K$ známe jen pro čísla rozhodnutá Thm 9(2) nebo Altmanovým programem (T0009): 1787 ($K=3$,
$\delta_{st}=3{,}55$), 3643 ($K=5$, $\delta_{st}=3{,}61$, rezerva 0,21: konstanta 2 je skoro ostrá).

## Verdikt

**Outcome B.** Hypotéza H-0008 (`CONJECTURE`) prošla předregistrovaným testem na 65 milionech čísel; její dvě formy
jsou ekvivalentní (Důsledek 2, `PROVEN`). Platila by-li, je $K(n)=O(\log n)$ a $K_{\le N}=O(\log N)$,
proti dokázanému $N^{3{,}27}$. Důkaz chybí: překážkou je terminální vůdce $3^Kn$, jehož valuaci je třeba omezit přímo
z těsného součtu $x+y$ s $y\equiv-x\pmod{3^K}$; čísla jako $3^{2^r}-1$ ukazují, že samotná kongruence a malý defekt $y$
nestačí (to by dalo jen exponenciální mez), rozhodovat musí terminálnost $w$.
