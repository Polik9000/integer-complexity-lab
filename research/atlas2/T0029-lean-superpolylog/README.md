# T0029 · Superpolylogaritmicky mnoho nestabilních čísel v Leanu

Vlastní úkol `…/loop/tasks/T0029-self.md`. Rozšiřuje R-0331 (`many_unstable`: pro *každé pevné* $r$ je
$\#U(X)\gg_r(\log X)^{r+1}$) na mez s exponentem rostoucím s $X$.

## Věta (`PROVEN` + `FORMALLY VERIFIED`, `lean/IntegerComplexity/Atlas2/SuperCount.lean`)

```lean
def SuperUnstable : Prop :=
  ∃ X₀ : Nat, ∀ X, X₀ ≤ X →
    ∃ l : List Nat, l.Nodup ∧ (len3 X)^(len3 (len3 X) / 60 - 5) ≤ l.length^2 ∧
      ∀ n ∈ l, Unstable n ∧ n ≤ X

theorem super_unstable : SuperUnstable
```
`#print axioms super_unstable`: propext, Classical.choice, Quot.sound; `lake build` projde, bez `sorry` a `native_decide`.

**Co to znamená.** Pro $W=\mathrm{len3}\,X\approx\log_3X$ a $V=\mathrm{len3}\,W\approx\log_3\log_3X$ je počet nestabilních čísel $\le X$
aspoň $W^{(V/60-5)/2}$, tedy
$$\#U(X)\ \ge\ \exp\Bigl(\bigl(\tfrac{1}{120\ln3}-o(1)\bigr)(\ln\ln X)^2\Bigr),\qquad\tfrac1{120\ln3}\approx0{,}0076 .$$
To je stejný tvar jako R-0317 a R-0350 (konstanty 0,0773 a 0,1547), jen s menší konstantou. Lean používá hrubší prahy
$(3^{2r+8})^{13}$ z `family_unstable`, ale tvar $\exp(c(\ln\ln X)^2)$ je teď strojově ověřený, ne jen polylogaritmický řád pro
pevné $r$.

**Důkaz** (pro člověka). Konstrukce `many_unstable` s proměnným počtem exponentů:
- $r=V/60-5$ a délka bloku $T=3^{V/2+1}$;
- práh $A=(3^{2(r+2)+8})^{13}\le3^{V-40}$, protože $26r+156\le V-40$ pro $V>400$;
- $8(r+1)T\le3^{V-9}$ (pomocné lemma `lin_le_pow3`: $16u+176\le3^u$ pro $u\ge6$);
- proto $k+\ell+1\le W-1$ a všechna čísla jsou $\le X$;
- počet je $T^{r+1}$ a $W\le3^V\le T^2$, odkud $W^{r+1}\le(T^{r+1})^2$.

Rodina a její nestabilita jsou převzaté z `family_unstable` (R-0331). Pro $X_0=3^{3^{400}}$ je $V>400$.

**Na co si dát pozor při čtení znění.** `Unstable n := 0 < n ∧ star n < C n` (Target.lean). `len3` je počet trojkových cifer.
Mocnina na pravé straně je druhá mocnina délky seznamu, mez tedy platí pro $\sqrt{\cdot}$. Znění by měl zkontrolovat člověk.
