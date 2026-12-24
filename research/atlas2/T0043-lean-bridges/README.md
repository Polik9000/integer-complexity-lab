# T0043-self — Lean: Lemma 2 a cestová věta z T0041

Vlastní úkol výzkumníka (`…/loop/tasks/T0043-self.md`). Soubor `lean/IntegerComplexity/Atlas2/Bridge.lean`.

## Proč by úspěch byl kvalitativně nový

T0041 ukázal: optimální výraz pro číslo s dlouhým úsekem nul ($N=H\cdot3^{\alpha+W}+L$, $L<3^\alpha$) buď úsek nepřemostí,
a pak je to přesně certifikát afinní rekurence $F(H,L)$, nebo obsahuje *jediný* uzel-most. Most je součet s dlouhým blokem
dvojek, nebo součin s periodickým blokem. Teď tuto strukturu ověřil počítač (Lean 4, bez `sorry`), nezávisle na papírovém
důkazu a na oponentuře T0041. Zbývá tak jen otázka, jak drahé mosty jsou. Struktura sama je ověřená strojem.

## Verdikt

**Outcome A.** Lemma 1 (b), Lemma 2 a Věta 4 ve strukturním tvaru jsou `FORMALLY VERIFIED`. Důsledek 5 je formálně
ověřen relativně k mezím na ciferný součet, které vstupují jako předpoklady. S Větou W dávají práh tvaru papírové verze.

## Tvrzení se štítky (vše `FORMALLY VERIFIED`, axiomy nejvýš propext, Classical.choice, Quot.sound; R-0368)

Značení: `DefectLe N D` znamená $3^{C(N)}\le3^D N^3$, tj. $\delta(N)\le D$ (`Atlas2/Onset.lean`).

- `sum_bridge` (Lemma 1 (b)): $x+y=3^\beta H+L$, $L<x$ ⇒ $2\beta\le s(y)+2\,\mathrm{len}_3(x)$.
- `prod_inherit` (Lemma 2 (a)): $uy=HB+L$, $u\mid H$ ⇒ $u\mid L$ a $y=(H/u)B+L/u$.
- `prod_block` (Lemma 2 (b), přesný tvar): $uy=H3^{\alpha+W}+L$, $L<3^\alpha$, $3\nmid u$, $u\nmid H$ ⇒ pro číslice
  $Y=\lfloor(y\bmod3^{\alpha+W})/3^\alpha\rfloor$ existuje $0<e<u$ s $e+uY=3^W(H\bmod u)$.
- `prod_bridge` (Lemma 2 (b), ciferný tvar): navíc $u\le3^k$ ⇒ $2W\le s(u)\,s(Y)+2k$. A `s_block_le`: $s(Y)\le s(y)$.
- `path_or_bridge` (Věta 4, strukturní tvar bez prahů): pro $Z=3^{\alpha+W}H+L$, $H>0$, $L<3^\alpha$ platí jedno z:
  - existuje $z$ s `Path H L z` a $3(\alpha+W)+z\le C(Z)$;
  - existuje $Z'\le Z$ s $\delta(Z')\le D$ pro každé $D\ge\delta(Z)$ (tvar `DefectLe`), který je
    - `SumBridge W Z'`: těsný součet $Z'=x+y$, $0<x\le y$, $2W\le s(y)+2\,\mathrm{len}_3(x)$, nebo
    - `ProdBridge W Z'`: těsný součin $Z'=3^ru\cdot y$, $3\nmid u$, $1<3^ru\le y$, $2W\le s(u)\,s(y)+2\,\mathrm{len}_3(u)$.
- `F_of_no_bridge`: nemá-li žádné $Z'\le N$ s defektem $\le D$ most, platí $C(N)\ge3(\alpha+W)+F(H,L)$.
- `tight_sum_small`: v těsném součtu s defektem $\le D$ je $3\,\mathrm{len}_3(x)\le D+4$ (menší sčítanec).
- `F_of_digit_bounds` (Důsledek 5): předpokládejme dvě meze.
  - $s(n)\le S$ pro každé $n$ s $\delta(n)\le D$.
  - $s(x)s(y)\le S_2$ pro každou dvojici se společným defektem $\delta(x)+\delta(y)\le D$, ve tvaru
    $3^{C(x)+C(y)}\le3^D(xy)^3$.

  Pak
  $$W\ \ge\ S_2+S+D+\alpha+\mathrm{len}_3(H)+5\quad\Longrightarrow\quad C(N)\ge3(\alpha+W)+F(H,L).$$
- `F_of_digit_bound`: uniformní tvar s $S_2=S^2$, tedy jediná mez $s(n)\le S$ (`defect_left`: společný defekt omezuje
  každý zvlášť).

## Vztah k papírové verzi

- Lean pracuje se stromovou strukturou přes `root` (`Atlas/Defect.lean`): každé $C(n)$, $n>1$, je těsný součet nebo součin.
  Cesta se volí indukcí na $Z$, stejně jako v `capture_explicit`.
- Most se v Leanu nepotřebuje omezovat prahem. Ciferné meze `SumBridge` a `ProdBridge` platí bezpodmínečně. Prahy
  ($W>D/3+2$, $W\ge\alpha+\lambda$) jsou v papírové verzi jen proto, aby (S) a (P) dávaly kladné dolní meze.
- (S) v Leanu: $2W\le s(y)+2\,\mathrm{len}_3(x)$. Papír má silnější $s(y)\ge2W_c$ s $W_c=\beta_m-\mathrm{len}_3(c)$. Lean
  oslabuje $\beta_m$ na $W$ a $c$ na $x$.
- (P) v Leanu: $2W\le s(u)s(y)+2\,\mathrm{len}_3(u)$. Papír odvozuje $s(u)s(y)\ge W-\alpha-\lambda-2$ z $u\le\sqrt N$. To dělá
  i `F_of_digit_bound` přes `sq_len3`.
- Defekt: Lean nese jen $\delta(Z')\le\delta(N)$. Papírovou rovnost $\delta(N)\ge\delta(Z_m)+\sum\delta(x_i)$ ani nerovnost
  pro $\delta_{st}(H)$ neformalizuje.
- **Konstanta v Důsledku 5.** Věta W (R-0356, jen papír) dává $S=2^{D+\psi(D)}$. Pro dvojici se společným defektem dává
  $\log_2(s(x)s(y))\le\delta(x)+\delta(y)+2\psi(D)\le D+2\psi(D)$, tedy $S_2=2^{D+2\psi(D)}$ ($\psi$ je rostoucí). Lean tak dává
  práh $W\ge2^{D+2\psi(D)}+2^{D+\psi(D)}+D+\alpha+\lambda+5$. To je tvar papírového
  $\alpha+\lambda+3+2^{D+2\psi(D)}$ s menším členem navíc. Uniformní `F_of_digit_bound` dává jen $2^{2D+2\psi(D)}$.

## Jak reprodukovat

```bash
cd lean && lake build && lake env lean scripts/CheckAxioms.lean
```

`Build completed successfully (39 jobs)`, žádné `sorryAx`. Nové věty závisí nejvýš na propext, Classical.choice a Quot.sound
(`prod_inherit` jen na propext, `sum_bridge` na propext a Quot.sound). Lean 4.35.0, bez Mathlibu, bez `native_decide`.

## Co ověřeno a co ne

- Ověřil kernel Leanu. Znění jsem porovnal s T0041 (Lemma 1, Lemma 2, Věta 4, Důsledek 5).
- Věta W (R-0356) formalizovaná není, proto jsou meze $S$ a $S_2$ v `F_of_digit_bounds` předpoklady.
- Podmíněná Věta 6 a (RA)/(RP) z T0041 formalizované nejsou.

## Návrh dalšího kroku

1. Formalizovat Větu W (R-0356), tj. pokrytí ciferného součtu. Pak by Důsledek 5 byl formální celý. Je to větší projekt.
2. Formalizovat podmíněnou Větu 6 z T0041 (napojení na `l1star_count_sub`).
