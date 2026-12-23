# T0010 · Lean: plán (bod 1 zadání; samotná formalizace až po kladném verdiktu T0012)

Výchozí kód: F3, PR #29, commit `3d8bf16`, `lean/IntegerComplexity/Atlas/` (Lean 4.35.0, jen core, 2 185 řádků).
Čteno 2026-12-23; nic se nestavělo (Lean v kontejneru není, toolchain by šel přes elan).

## Co lze převzít přímo

| F3 | obsah | použití |
|---|---|---|
| `Spec.lean` | `C`, `Realizes`, `FiniteSupport`, `Family` | beze změny |
| `Stable.lean` | `L`, `star` (= $C_*$), `K`, `drops`, `price`, `anti`, `tail` | beze změny |
| `Defect.lean` | `Budget n c z` ($z\le3^{13\delta}$ v celých číslech), `defect`, `weight_star`, **`uniform`**: $3^k\le n$, $C(n)\le3k+D\Rightarrow K(n)\le(3^D)^{13}$ | celočíselná mez defektu $D$ je přesně parametr $\Lambda$ Věty A; `uniform` je Lemma 2.2′ v hrubší podobě |
| `Separation.lean` | `sep_add` (práh $(3^{C(a)+b})^{13}+4$), `sep_weight` (práh $2(M+b)+a+b$), `sep_mul` (práh $2((3^D)^{13}+b)+a+b$), `cancel3`, `strip`, `Ev` | **upravit**: prahy jsou lineární v $a+b$ (místo $\log_3(a+b)$) a `sep_add` závisí na $C(a)$ |
| `Affine.lean` | `Path`, `F`, `pure`, `Path.lower`, `capture` (dolní mez), `Path.upper`, `affine`, `column`, `trajectory` — vše přes `Ev` | **přepsat** na explicitní práh |
| `Factors.lean` | `Gap a H` ($\gamma(a)>H$), `transfer`, `seed` (přes `Ev`) | explicitní verze `seed` |
| `Single.lean` | `single_prices`: pro $1<a$, $3\nmid a$, $3^hb=a+1$, $s(b)=G+2$, `Gap a (G+2)`, $C(a)=C_*(a)$ je eventuálně $L_j(3^ka+b)=3k+C_*(a)+2+[j<h]G$ | **Lemma 1 z T0007 kvalitativně**; stačí nahradit `Ev` explicitním prahem |

## Lemmata k doplnění

1. `len3` (počet trojkových číslic) s $x<3^{\mathrm{len3}\,x}$; nahradit „$a+b$“ v prazích separace výrazem $c\cdot\mathrm{len3}(a+b)$.
   Defekt vyjádřit jako v `uniform`: $3^q\le N$, $C(N)\le3q+D$ s $q=k+\mathrm{len3}(a)-1$. Odhad 150 řádků.
2. Explicitní `capture` a `upper` (Věta A): indukce přes $b$ s pevným $D$, práh $\kappa=f(D)+c\cdot\mathrm{len3}(a+b)$,
   $f(D)=2((3^D)^{13}+\dots)$ (na optimalitě nezáleží). Odhad 300 řádků.
3. Explicitní `trajectory` (Důsledek B) a `seed` (Lemma C(ii)). Odhad 200 řádků.
4. Explicitní `single_prices` (Lemma 1): mění se jen práh. Odhad 80 řádků.
5. Rodina $a=\sum3^{\ell_i}+11$, $b=(a+1)/3$; různost **odlupováním valuací** ($\nu_3(N-4)=\ell_1-1$, pak další $\ell_i$, nakonec
   $\nu_3(N-b)=k$), bez trojkového rozvoje. Odhad 200 řádků.
6. Počítání bez Mathlib: cílové tvrzení jako existence prosté funkce z boxu $\prod[0,T_i)$ do nestabilních čísel $\le X$
   s $\prod T_i\ge c\,\mathrm{len3}(X)^{r+1}$; box volit s nezávislými rozsahy ($\ell_i\in[iT,(i+1)T)$), aby šlo o součin. Odhad 200 řádků.
7. Znění cíle v samostatném souboru `Atlas2/Target.lean`, bez `sorry`, `#print axioms`.

**Celkem asi 1 100–1 300 řádků, 3–5 soustředěných sezení.** Navrhuji dělení: **T0010a** (body 1–3: explicitní Věta A v Leanu,
samo o sobě Outcome B) a **T0010b** (body 4–7: Lemma 1, rodina, počítání). Rizika: hrubé konstanty F3 ($13$. mocniny)
nevadí; náročný je jen přechod z `Ev` na explicitní práh v `capture` (rekurze přes potomky s posunem exponentu).
