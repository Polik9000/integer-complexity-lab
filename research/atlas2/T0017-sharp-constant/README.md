# T0017 · Ostrá konstanta v nástupu a polylogaritmická mez K

Zadání `…/loop/tasks/T0017.md`. Hypotéza [H-0010](../../../hypotheses/H-0010-weight-exponent-one.md).

## Bod 1: konstanta 1/e v šířce separace

Šířka separace $2M(\Lambda)=2\cdot2^{\Lambda/e}$ i mez $K\le V(\delta_{st})$ pocházejí z ciferné meze $s(n)\le2^{\delta(n)/e}$
(Lemma 2.1 rukopisu). Dolní mez z T0014/T0016 je $2^{\Lambda-2}$, resp. $2^{s(b)/\sigma(a)-3}$.

**Tvrzení 1 (PROVEN, elementární; čistá mocninná mez).** Mez tvaru $s(n)\le2^{\kappa\delta(n)}$ bez konstanty platí
pro všechna $n$ jen při $\kappa\ge1/e$, protože $s(2)=2$ a $\delta(2)=e$. Mez s konstantou, $s(n)\le A\cdot2^{\kappa\delta(n)}$
s $A>1$, se neuzavře pouhým vynásobením odhadů činitelů těsného součinu. Z $s(xy)\le s(x)s(y)$ by vyšlo $A^2$. Exponent $1/e$ je tedy pro metodu
z rukopisu optimální. Silnější indukční předpoklad tím vyloučen není.

**Data a hypotéza.** Do $4\cdot10^9$ je $\max(\log_2s(n)-\delta(n))\approx2{,}392$ ($n=1934950400$, $s=32$); rodina $3^{2^r}-1$
se blíží 2 zdola. **H-0010:** $s(n)\le2^{\delta(n)+3}$ pro všechna $n$. Předregistrovaný falsifikační test T1 (commit
`40d5bc0` před během) na 2 279 679 strukturovaných číslech mimo tabulku ($2^\alpha\cdot\prod(3^{2^i}+1)\cdot\prod(3^e+1)\cdot\mu$,
s horní mezí $\|n\|$ ze součtu cen činitelů, tedy s dolní mezí pro $\log_2s-\delta$) **nenašel porušení**. Maximum dolních odhadů bylo přibližně 2,392. Skutečné maximum na těchto vstupech z testu neznáme
(`h0010_test.py`, 27 s).

**Důsledek H-0010 (náčrt, `CONJECTURE`).** Důkazy Věty A a Lemmatu 2.2 používají ciferný součet jen přes $M(D)$. S
$M'(D)=2^{D+3}$ by vyšlo $V'(D)\approx(D/e)2^{D+2}$ a práh nástupu $2^{\Lambda+O(\log\Lambda)}$. To by spolu s dolní mezí
$2^{\Lambda-2}$ (R-0329, v Leanu) znamenalo, že správný základ exponentu je 2.

## Bod 2: polynomiální mez pro $\nu_3$ terminálních činitelů

V tomto sezení bez nového výsledku. Stav: H-0008 ($K\le2\delta_{st}-2$, ekvivalentně $\nu_3(w)\le2\delta(w)-2$ pro
terminální $w$, T0013) prošla testem na 65 milionech čísel. Současný důkaz omezuje $\nu_3(w)$ přes 2-blok délky $\nu_3$
v sčítanci $y=w-x$ a ciferný součet, tedy exponenciálně. Čísla $3^{2^r}-1$ ukazují, že samotný 2-blok s malým defektem
nestačí; rozhodnout musí terminálnost $w$. H-0010 by tento krok zlepšila jen na $2^{\delta+O(1)}$, ne na polynom.

## Verdikt

**Outcome C** (přesná překážka): exponent $1/e$ je optimální pro induktivní metodu přes ciferné součty (Tvrzení 1). Ostrá
konstanta by plynula z H-0010, která prošla předregistrovaným testem. Bod 2 zůstává otevřený.
