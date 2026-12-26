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

## Průběh

**2026-12-23, bod 1 plánu hotový (T0010a, část 1).** Soubor `lean/IntegerComplexity/Atlas2/Width.lean` (145 řádků, jen
core). Napsal ho subagent v kopii projektu, zkontrolováno a přestavěno ve větvi. Obsahuje `len3` s lemmaty (`lt_len3`,
`len3_le_iff`, `len3_lower`, `len3_mono`, `len3_add`, `len3_mul`) a separační lemmata s **logaritmickou šířkou a prahem
jen v defektu**:
- `sep_add_log`: $(3^D)^{13}+1\le k$, $3^q\le N$, $C(N)\le3q+D$, těsný součet $x+y=N$, $x\le y$ ⇒ $x\le b$. Na $a$ ani na
  $b$ práh nezávisí.
- `sep_mul_log`: $2((3^D)^{13}+\mathrm{len3}\,b)+\mathrm{len3}\,a\le k$, $C_*(d)+C_*(f)\le3q+D$, $df=N$, $d\le f$ ⇒
  $d\mid b$, $d\mid3^ka$.
`lake build` projde, `#print axioms` (v `lean/scripts/CheckAxioms.lean`) dává jen `propext`, `Classical.choice` a
`Quot.sound`. Do větve jsou zkopírované soubory F3 z PR #29 (commit `3d8bf16`) beze změny. Jediná změna oproti F3 je
import `Atlas2.Width` v `lean/IntegerComplexity.lean` a tři řádky v `CheckAxioms.lean`.
Další krok (část 2): explicitní `capture`/`upper`, tedy Věta A s prahem $f(D)+c\cdot\mathrm{len3}(a+b)$ přes indukci
podle $b$, s dědičností meze defektu na potomky.

**2026-12-24, část 2 hotová (T0010a: Věta A v Leanu).** Soubor `lean/IntegerComplexity/Atlas2/Onset.lean` (324 řádků).
Napsal ho subagent v kopii projektu, zkontrolováno a přestavěno ve větvi. Mez defektu je zakódovaná jako
`DefectLe N D := 3^(C N) ≤ 3^D * N^3`, tj. $\delta(N)\le D$. Hlavní věty:
- `capture_explicit`: pro $0<a$, $2(3^{D+2})^{13}+2\,\mathrm{len3}\,b+\mathrm{len3}\,a\le k$ a `DefectLe (3^k*a+b) D`
  existuje cesta $z$ s $C(3^ka+b)=3k+z$ (dolní mez);
- `affine_explicit`: pro $(3^{D+4})^{13}+2\,\mathrm{len3}\,b+\mathrm{len3}\,a\le k$ a `DefectLe` je $C(3^ka+b)=3k+F(a,b)$;
- `trajectory_explicit`: za stejných předpokladů je $L_j(3^ka+b)=3k+F(a,3^jb)$ pro všechna $j$ (Důsledek B).
Práh je exponenciální jen v $D$ a lineární v délkách $a$, $b$, stejně jako ve Větě A z T0003 (konstanty jsou horší, na nich
nezáleží). Mez defektu se předpokládá jen v jediném exponentu $k$. Axiomy: `propext`, `Classical.choice`, `Quot.sound`.
Další krok (T0010b): explicitní verze `Factors.seed` (stabilita a rezerva $\gamma$ čísla $3^\ell+c$, Lemma C(ii)), explicitní
`single_prices` (Lemma 1 z T0007), rodina, různost a počítání.

**2026-12-24, T0010b část 1 hotová.** Soubor `lean/IntegerComplexity/Atlas2/Family.lean` (279 řádků):
- `seed_explicit`: pro $3\nmid c$ a $k\ge2(3^{s(c)+H+4})^{13}+2\,\mathrm{len3}\,c+1$ platí `Gap (3^k+c) H` a $L_j(3^k+c)=3k+s(c)$
  pro všechna $j$ (Lemma C(ii) s prahem lineárním v délce $c$);
- `single_prices_explicit`: Lemma 1 z T0007 (jeden pokles) s explicitním prahem;
- `family_unstable`: pro rodinu z T0007 (`famN es l k`, exponenty `es` rostoucí a $\ge3$, $r=$ `es.length`$+1$) při
  $l\ge2(3^{2r+8})^{13}+2M+1$ a $k\ge(3^{2r+8})^{13}+3l+1$ je $N$ nestabilní, $K(N)=1$ a $\Delta(N)=r$.
Prahy jsou lineární v $M$ (horní mez exponentů) a v $l$; konstanty jsou exponenciální jen v $r$. Zbývá T0010b část 2:
různost (jednoznačnost trojkového zápisu) a počítání, cílové znění `#U(X) ≥ c(log X)^{r+1}` v samostatném souboru.

**2026-12-24, T0010 hotovo (cíl zadání).** `lean/IntegerComplexity/Atlas2/Target.lean` (22 řádků, jen definice) obsahuje
znění `ManyUnstable`: pro každé $r$ existují $c>0$ a $X_0$, že pro $X\ge X_0$ existuje seznam navzájem různých nestabilních
$n\le X$ (nestabilní: $0<n$ a $C_*(n)<C(n)$) délky aspoň $(\mathrm{len3}\,X)^{r+1}/c$. Důkaz `many_unstable` je
v `Atlas2/Count.lean` (194 řádků): bloky exponentů `blk`, jednoznačnost součtů mocnin 3 (`val_inj`), prostota
`famN_inj`, odhad velikosti a počet. Nové soubory Atlas2 mají celkem 964 řádků, napsali je subagenti v kopii projektu,
každou část jsem přestavěl a zkontroloval (zakázané konstrukce, axiomy, smysluplnost definic). `#print axioms
many_unstable`: `propext`, `Classical.choice`, `Quot.sound`. Odhad z bodu 1 (1 100–1 300 řádků, 3–5 sezení) se splnil
v jednom sezení a v menším rozsahu.

