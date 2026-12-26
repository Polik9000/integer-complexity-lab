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

---

# T41b — druhá předregistrace (zapsáno 2026-12-24 po T41, před spuštěním T41b)

**Proč druhý test.** T41 proběhl: (P1) platí, min $D=-1{,}70$; (P2) neplatí, minimum kleslo o 0,58 mezi pásmy $W\in\{1,2\}$ a
$\{3,4\}$. Teprve po spuštění jsme si všimli slabiny: pro $s(A)\le3$ je $\delta_{st}(A)\le2$, takže T41 testuje skoro jen
konstantu ve Větě W pro bloky dvojek, ne aditivitu. Pro problém (B) je podstatné, aby hlava měla velký stabilní defekt.

**Relativní aditivita, tvar potřebný v T0041:**
- (RA) Pro hlavu $H$ a $Y=H3^K-c$ s malým $c$ platí $\delta(Y)\ge\delta_{st}(H)+\log_2W-\kappa$.
- (RP) Pro $Z=H3^\beta+L$ ($L<3^\alpha$, $3\nmid Z$, $W=\beta-\alpha$) a každý rozklad $Z=u\cdot y$ s $2\le u\le\min(\sqrt Z,3^W)$
  a $u\nmid H$ platí $\delta(u)+\delta(y)\ge\delta_{st}(H)+\log_2W-\kappa$.

**Hlavy.** $H=\sum_{i=1}^r3^{e_i}$ s číslicemi 1, $e_1=0$, mezerami $e_{i+1}-e_i\ge2$, $r\ge1$, tedy řídké a bez dvojek. Za
$\delta_{st}(H)$ se dosadí horní odhad $\delta_{st}^{obs}$ jako v T41, takže test je přísnější.

**T41b-RA:** všechny takové $H$, $K\ge2$, $1\le c\le30$, $c<3^{K-1}$, $Y=H3^K-c\le4\cdot10^9$, $W=K-\lceil\log_3(c+1)\rceil$,
$D=\delta(Y)-\delta_{st}^{obs}(H)-\log_2W$.
- (Q1) $\min D\ge-3$.
- (Q2) Minima $m_j$ v pásmech $\delta_{st}^{obs}(H)\in[0,1),[1,2),[2,3),[3,4),[4,\infty)$ (jen pásma s aspoň 50 trojicemi)
  splňují $m_j\ge m_0-1$. Alternativa „sdílení“, $\delta(Y)\approx\max(\delta_{st}(H),\log_2W)$, předpovídá klesající $m_j$.
- (Q2′) Totéž jen pro $3\le W\le8$, protože velká $\delta_{st}$ mají dlouhé hlavy a tedy malé $K$.

**T41b-RP:** náhodný vzorek (seed 4141) 20 000 trojic $(H,\beta,L)$ s $\alpha\in\{1,2,3\}$, $1\le L<3^\alpha$, $3\nmid L$, $W\ge3$,
$Z\le4\cdot10^9$. Pro každý dělitel $u$ čísla $Z$ s $2\le u\le\min(\sqrt Z,3^W)$ a $H\bmod u\ne0$ se spočte
$E=\delta(u)+\delta(Z/u)-\delta_{st}^{obs}(H)-\log_2W$.
- (Q3) $\min E\ge-3$.

Porušení (Q1) nebo (Q3) vyvrací (RA) nebo (RP) s $\kappa=3$ v tomto rozsahu. Porušení (Q2)/(Q2′) je známka sdílení,
proti aditivitě.
