# T0041 — předregistrace testu aditivity (zapsáno před spuštěním testu)

Kandidát (BA*) na „opravenou aditivitu“ pro blok dvojek pod řídkou hlavou:

> (BA*) Pro $A\ge1$, $3\nmid A$, s malým ciferným součtem $s(A)$ a pro $Y=A\cdot3^K-c$ s $1\le c<3^{K-1}$ platí
> $$\delta(Y)\ \ge\ \delta_{st}(A)+\log_2W-\kappa,\qquad W:=K-\lceil\log_3(c+1)\rceil\ (\text{délka bloku dvojek}),$$
> s absolutní konstantou $\kappa$.

Motivace: v rozboru (B) má větší sčítanec mostu tvar $y=a3^k-c'$, kde $a$ je řídký člen rodiny. Lemma 3 z T0037 dává jen
$\delta(y)\ge\log_2W-O(\log\log W)$ bez členu za hlavu. (BA) z T0037 padla na hustém $A=R_m$. Rodina $a_m$ z T0040 vyvrací i tvar
s blokem dvojek, pokud je hlava hustá ($s(A_m)=2m$). Proto omezení na řídké $A$.

**Test T41 (tabulka C(1..4·10⁹), EXP-0011):** všechna $A$ s $3\nmid A$, $s(A)\le3$, $K\ge2$, $1\le c\le30$, $c<3^{K-1}$,
$Y=A3^K-c\le4\cdot10^9$. Za $\delta_{st}(A)$ se dosadí horní odhad $\delta_{st}^{obs}(A)=\min_{j:3^jA\le4\cdot10^9}L_j(A)-3\log_3A$, takže
test je přísnější než (BA*).

Předpověď:
- (P1) $\min D\ge-2{,}5$, kde $D:=\delta(Y)-\delta_{st}^{obs}(A)-\log_2W$.
- (P2) Minimum $D$ v pásmech $W\in\{1,2\},\{3,4\},\{5..8\},\{9..16\}$ s rostoucím $W$ neklesá o víc než 0,5.

Porušení (P1) vyvrací (BA*) s $\kappa=2{,}5$ v tomto rozsahu, ne nutně s jinou konstantou. Porušení (P2) je známka, že konstanta
nestačí (trend). Kontrolní (nepředregistrované) srovnání: stejná statistika pro husté hlavy ($s(A)\ge K/2$), kde $a_5$ z T0040
ukazuje, že $D$ může být malé.
