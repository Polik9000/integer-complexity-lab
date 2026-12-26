# T0047 — předregistrace testu T47 (zapsáno 2026-12-25 před napsáním a spuštěním skriptu)

**Co se testuje.** Relativní aditivita z T0041 ((RA) a (RP), definice v `../T0041-bridges/README.md`, oddíl „Relativní
aditivita“) na *nových* hlavách, totiž na hlavách skutečné blokové rodiny z `l1star_count_sub`:
$$H=\texttt{fama es l}=3^l+11+\sum_{e\in es}3^e,$$
kde `es` je rostoucí, $e\ge3$, mezery mezi po sobě jdoucími prvky `es ++ [l]` jsou $\ge2$, $l\ge4$, a $9H\le4\cdot10^9$.
Hlavy T0041 (číslice 1, $e_1=0$) končí číslicí 1. Tyto hlavy končí $102_3$, takže se s nimi nepřekrývají.

**Veličiny** (tabulka $C(n)$, $n\le4\cdot10^9$, EXP-0011; $\delta_{st}^{obs}(H)=\min_{j:3^jH\le4\cdot10^9}(C(3^jH)-3j)-3\log_3H$ je horní
odhad $\delta_{st}(H)$, takže každý test je přísnější než skutečné tvrzení):
- RA: pro $Y=H3^K-c$, $K\ge2$, $1\le c\le30$, $c<3^{K-1}$, $Y\le4\cdot10^9$: $W=K-\lceil\log_3(c+1)\rceil$ a
  $D=\delta(Y)-\delta_{st}^{obs}(H)-\log_2W$ (stejně jako T41b, kvůli srovnatelnosti; bez členu $\theta$).
- RP: náhodný vzorek (seed 4747) 20 000 trojic $(H,\beta,L)$ s $\alpha\in\{1,2,3\}$, $1\le L<3^\alpha$, $3\nmid L$,
  $W=\beta-\alpha\ge3$, $Z=H3^\beta+L\le4\cdot10^9$. Pro každý dělitel $u$ čísla $Z$ s $2\le u\le\min(\sqrt Z,3^W)$ a $H\bmod u\ne0$:
  $E=\delta(u)+\delta(Z/u)-\delta_{st}^{obs}(H)-\log_2W$.

**Předpovědi:**
- (F1) $\min D\ge-3$.
- (F2) Minima $m_j$ v pásmech $\delta_{st}^{obs}(H)\in[0,1),[1,2),[2,3),[3,4),[4,\infty)$ (jen pásma s $\ge50$ trojicemi) splňují
  $m_j\ge m_0-1$, kde $m_0$ je minimum prvního obsazeného pásma.
- (F2′) Totéž jen pro trojice v režimu definice (RA): $W\ge\mathrm{len}_3H+\mathrm{len}_3c+2$ (pásma s $\ge50$ trojicemi; pokud
  takové pásmo není, (F2′) se nevyhodnocuje a zapíše se to).
- (F3) $\min E\ge-3$.

**Význam (zapsáno předem, s opravou logické chyby z T0041):** protože $D_{obs}\le D$ a $E_{obs}\le E$, je *splnění* (F1)/(F3)
svědectvím pro (RA)/(RP) s $\kappa=3$ v tomto rozsahu. *Porušení* je jen „nepotvrzuje“, ne vyvrácení. Porušení (F2)/(F2′) je
známka sdílení (proti aditivitě). Alternativa „sdílení“, tj. $\delta(Y)\approx\max(\delta_{st}(H),\log_2W)$, předpovídá klesající
$m_j$.

**Co test nepokrývá:** Věta 6 potřebuje $W\ge W^*(t_0+\kappa)\ge2^{21}$. Tabulka sahá do $3^{20{,}1}$, takže všechna $W$ jsou
$\le18$. Test tedy o oblasti Věty 6 nevypovídá a slouží jen jako kontrola, zda se na nových hlavách při malém $W$ neobjeví
sdílení silnější než v T41b.

Náklad: pod 2 CPU-min, pouze čtení tabulky (memmap).
