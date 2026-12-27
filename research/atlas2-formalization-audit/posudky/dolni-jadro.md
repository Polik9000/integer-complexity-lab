# Posudek: aritmetické jádro dolní meze R-0399 v PR #34

- **Oponent:** agent `review-lower-core`, součást nezávislé oponentury Atlas II D. Datum 2026-12-26 (UTC).
- **Předmět:** PR #34, větev `research/atlas2-exponential-lean`, hlava `afaa260b3f3eb2186c1112396678a887c81560f2`, báze `ec0eee3`.
- **Srovnávací podklady:** PR #32 `55a658676d225ed96fc865cfdc28e9222249f496` (`research/atlas2/T0049-r-seeds/README.md`, `ZAROVNANI.md`, `HLAVY.md`); PR #33 `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` (`research/atlas2-independent-audit/CORRECTIONS.md`, `COUNTEREXAMPLES.md`); dokumentace PR #34 `research/atlas2-exponential-lean/REPORT.md`.
- **Rozsah:** moduly `lean/IntegerComplexity/Atlas2/Exponential/{Core,Constants,Recurrence,Chain,Paper,Windows,Weight,Regression,Heads,Paths,Family}.lean`. Reálná vrstva (`lean-real`), horní mez (`UPPER.md`, `Accounting.lean`, `Packing.lean`) a definice C, K, δ_st nejsou předmětem tohoto posudku.

## Shrnutí

Nenašel jsem žádnou kritickou ani závažnou vadu. Výroky vnitřních vět odpovídají popisu v REPORT.md a textu T0049 v opraveném čtení podle PR #33. Formální cesta pokrývá všech osm kontrolovaných citlivých míst. Libovolný počet semínek, opravený koncový člen, přenosy a výpůjčky, parametry Γ₀, Lemma P, Lemma F a Věta R jsou zachyceny správně. Všechny vnitřní předpoklady silnější než text jsou uvnitř formalizace odvozeny. Formální výroky (N\*) a Z jsou na několika místech obecnější než text.

Zbývají poznámky k dokumentaci a k článku (oddíl 10). Nejdůležitější z nich jsou dvě:

- Rozhraní v „řeči článku“ (`DChain`, `N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows`) **neleží** v závislostním uzávěru hlavní věty. Hlavní věta jde cestou CC → `Route` → `Flow` → `theorem_N` → `theorem_Z`.
- Formální důkaz Věty Z a (N\*) nesleduje kroky 3, 5, 6 ručního důkazu (atomy, shluky, Lemma B, C) ani Větu C′. Jádro tedy ověřilo výroky se stejnými konstantami, ne mezikroky ručního důkazu.

Míra jistoty: výroky jsem četl ve zdroji i v elaborované podobě z `.olean` souborů. Důkazy jsem četl, ale ručně jsem je znovu neodvozoval. Spoléhám na kontrolu jádrem z čisté kopie (oddíl 11).

## Metoda a provedené kontroly

Všechny příkazy běžely v čisté, již sestavené kopii PR #34 (`git archive afaa260`) v `$PR34`. Tuto kopii jsem neměnil. Soubory všech 13 modulů `Exponential` jsem porovnal s `git show afaa260:…` (`cmp`, shoda). Prostředí bylo Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), `LEAN_NUM_THREADS=2` a Python 3.13.18.

| # | Kontrola | Soubor (příloha) | Výsledek |
|---|---|---|---|
| K1 | Elaborované signatury všech 202 pojmenovaných deklarací v 11 modulech. Hledal jsem automaticky vázané implicitní proměnné (projekt nenastavuje `autoImplicit := false`), axiomy, `opaque` a `unsafe`. | `Sigs.lean` | exit 0, asi 1,5 s; 0 axiomů, 0 `opaque`, 0 `unsafe`. Devět univerzálně polymorfních deklarací jsou jen generované eliminátory (`Seed/Layout/Head.recOn`, `casesOn`, `noConfusion`). Všechna jména binderů jsou očekávaná. Jediné neobvyklé jméno `F_1` pochází z generovaných `brecOn` (`F1.lean`). |
| K2 | Závislostní uzávěr celočíselné formy R-0399 (`integer_budget`) | `Reach.lean` (příloha C) | 3 704 konstant, výpis v oddíle 9 |
| K3 | Vlastní věty o koncovém členu, konstantách a neprázdnosti předpokladů, kontrolované jádrem | `FinalTerm.lean` (příloha A) | exit 0, asi 1 s, axiomy `[propext, Classical.choice, Quot.sound]`, bez `sorryAx` |
| K4 | Pozměněné negativní kontroly | `Tamper.lean` (příloha B) | exit 1, obě nepravdivé rovnosti odmítnuty |
| K5 | Nezávislý přepočet podle vzorců ze ZAROVNANI.md a COUNTEREXAMPLES.md | `recompute.py` (příloha D) | exit 0, 0,09 s, 0 neshod |

Moje Lean soubory leží mimo `lean/`. Podle CLAUDE.md proto nenesou status `FORMALLY VERIFIED`. Jde o kontroly jádrem s doloženým výstupem. Výsledky K5 jsou `COMPUTATIONALLY VERIFIED` (konečná tvrzení, jedna implementace).

## 1. Libovolný počet semínek

- `Seed` (Core.lean:7–12) má pole `k`, `c`, `hk : 0 < k`, `unit : ¬3 ∣ c` a `minimum : ∀ t, 0 < t → s c ≤ s (c*t)`. Žádná další podmínka neexistuje: nepožaduje se nesoudělnost semínek, různost konstant ani $c<3^k$. Pole `minimum` je přesně Lemma R (README PR #32, ř. 98–99) pro jedno semínko.
- `Seeds := List Seed` (Core.lean:32). `A`, `lev`, `sig`, `loss` (33–47) jsou definovány rekurzí přes seznam libovolné délky.
- `Part l p q` (Core.lean:90–93) posílá každý **výskyt** doleva nebo doprava a zachovává pořadí. Dělí tedy pozice, ne hodnoty. Stejné konstanty se rozlišují pozicí, například několik $c_k=1$ při $q_k=1$.
- `DChain.peel` (Recurrence.lean:13–15), `Flow.put` (Chain.lean:13–14) a `Route.peel` (Paths.lean:12–14) přijímají libovolné `Part l p q`, u `DChain` a `Route` s `p ≠ []`. V každém kroku lze tedy odebrat libovolnou neprázdnou podmnožinu zbývajících indexů.
- `Head.cheap` (Heads.lean:12–14) požaduje jen existenci rozdělení `∃ p q, Part l p q ∧ A p = u ∧ A q = i`. Různost podsoučinů $A_J$ potřeba není a situace $A_J\mid A_S$ pro $J\not\subseteq S$ (HLAVY.md, ř. 49–50) je pokryta.
- `theorem_R` (Family.lean:149–155) přijímá libovolný neprázdný seznam `qs` kladných čísel. `choose_levels` (Family.lean:11–33) postupuje indukcí přes seznam konstant bez omezení délky. `exponential_family` (Family.lean:186) platí pro každé $r\ge2$.
- `loss` (Core.lean:45–47) vynechává poslední výskyt. V K3 §1 jsem ověřil `loss [] = 0` (rfl), `loss [b] = 0` a `loss [b,a] = s b.c`. `Separated` vynucuje ostře klesající úrovně (Paper.lean:23–25). Poslední výskyt skupiny je proto semínko s nejmenším indexem a `loss` je $d(R)=\sigma(R)-\sigma_{\min R}$ pro $R\ne\varnothing$ a $d(\varnothing)=0$. To odpovídá README PR #32 (ř. 27–28) i CORRECTIONS (ř. 8–10).

**Verdikt: OK.**

## 2. Opravený koncový člen

- `DChain.last` (Recurrence.lean:10–12) má tvar `0 < i → 0 < U → 3^i*T+d = A l*U+1 → DChain l d U (s T) (loss l)`. Platí pro **libovolný** seznam `l` včetně `[]`. Pak `A [] = 1`, tedy $3^iT=U-D_p$, cena $s(T)$ se započte a ztráta je `loss [] = 0`.
- `DChain.peel` (Recurrence.lean:13–15) požaduje `p ≠ []`, `0 < i`, `0 < D` a `3^i*T+d = A p*D+1`, kde $d=D_{t-1}+1$. Začátek $d=0$ tedy přesně kóduje $D_0=-1$.
- Řetěz má $p$ kroků `peel` a jeden krok `last`, celkem $p+1$ kroků. Cena `c` i ztráta `f` se sčítají přes všech $p+1$ kroků. Případ $p=0$ je samotné `last`.
- `N_recurrence` (Recurrence.lean:58–61) má závěr `s U + 2 + f ≤ c`. Pro $U=(3^n-1)/2$ je $s(U)=n$ (`qOnes_s`), takže jde přesně o (N) z README PR #32 (ř. 26–30) s oběma součty do $p+1$. To je oprava č. 2 z CORRECTIONS (ř. 8–10).
- Hlavní cesta k R-0399 `DChain` nepoužívá (oddíl 9). Koncový člen tam nese `Route.last` (Paths.lean:11), který započte $s(y_p)$ i pro prázdný zbytek, a `Flow` (Chain.lean:11–14). V `below_wrap` (Paths.lean:26–46) se každá `Route` převede na `Flow` se stejnou cenou včetně posledního členu a pak se použije `theorem_N`.
- Oproti textu je výrok obecnější: Lean nevyžaduje monotónnost exponentů $1\le i_0\le i_1\le\dots$ (README PR #32, ř. 21).
- **Vlastní negativní kontrola (K3 §3).** Zvolil jsem úrovně $(\ell_1,\ell_2)=(1496,4488)$ s $\Gamma_0(5)=1496$ (`gamma 2 3 3 5 = 1496`, Python i `decide +kernel`). Pro řetěz z PR #33 jsou pak splněny **všechny** předpoklady `N_recurrence`, tedy i `Separated`. Platí $c=7$, $f=1$ a (N) dává $6\le7$, kdežto zkrácený součet je $s(T_1)=5<6$. Věta `truncated_false_all_levels` navíc dokazuje negaci zkrácené nerovnosti pro všechna $i\ge2$, $j\ge i+2$. Tvrzení REPORT.md (ř. 95), že vynechání poslední ceny selže „i při libovolně velkých rozestupech“, je tím strojově doloženo pro konkrétní separované úrovně. PR #34 sám tuto instanci nesestavuje.

**Verdikt: OK.**

## 3. Regrese z PR #33

- `final_step_regression` (Regression.lean:10–38) obsahuje pro $a=(3^j+1)(3^i+2)$, $X_1=a+1$, $X_2=12$ tato tvrzení: $X_1+aX_2=13a+1$, $3\mid X_1$, $3\mid X_2$, $s(X_1)=5$, $s(X_1)<3+2+1$, $s(X_1)+s(X_2)=7$ a `Flow [] 12 2 0`.
- `final_step_chain` (Regression.lean:41–60) sestaví seznam s konstantami `constants 3 1 [1]`, což je `[1, 2]` (ověřeno v K3 přes `decide`), s úrovněmi `[j, i]` a dokáže `DChain l 0 13 7 1` a $s(A+1)<s(13)+2+d=6\le7$. Koncový krok je `DChain.last` s $i=1$, $T_2=4$, $3\cdot4+2=14=13+1$ a $s(4)=2$.
- Srovnání s COUNTEREXAMPLES.md (ř. 11): $r=2$, $n=3$, $q=(1,1)$, $U=13$, $c_1=2$ na úrovni $\ell_1=i$, $c_2=1$ na úrovni $\ell_2=j$, odloupnutí obou semínek naráz, $D=(-1,1,13)$, $i_0=i_1=1$, $s(X_1)=5$, $s(X_2)=2$, cíl $6$. **Shoda ve všech číslech.**
- Přepočet v Pythonu (K5 a) potvrdil všechny rovnosti pro $2\le i<40$, $i+2\le j<i+60$ i pro separované úrovně $(1496,4488)$. Mimo předpoklady Leanu, například pro $(i,j)=(1,3)$ nebo $(2,3)$, vychází také $s(A+1)=5$. Omezení $i\ge2$, $j\ge i+2$ je tedy jen technické.

**Verdikt: OK.**

## 4. Přenosy a výpůjčky

Žádná věta jádra nepředpokládá absenci přenosů ani výpůjček. Předpoklady jsem četl ve zdroji i v elaborované podobě (K1):

| Věta | Předpoklady | Ciferná podmínka? |
|---|---|---|
| `theorem_Z` (Chain.lean:160–163) | `Layout`, `Flow q y c f`, `Part l p q`, `p ≠ []`, `0 < D`, `y+D = A q*U`, `cheap : s (A p*D+1) + factor l*c < 2*v` | ne, jen rozpočet ceny |
| `Z_cut` (Paper.lean:124–130) | $0<U<3^n$, $0<h$, $0<C_0$, `coeff l < 3^h`, `Separated (gamma …)`, `Part`, `p ≠ []`, $0<D$, `Flow` prefixu a suffixu, rovnováha, `c₁+c ≤ C₀` | ne. `c₁+c ≤ C₀` je předpoklad Věty Z „cena ≤ C“ (ZAROVNANI, ř. 51–52) |
| `Z_recurrence` (Recurrence.lean:40–47) | totéž s `DChain` | ne |
| `theorem_N` (Paper.lean:144–149), `theorem_N_at` (Chain.lean:226–230), `N_recurrence` | bez předpokladu levnosti, bez cifer | ne. Levnost se odvodí sporem (Chain.lean:250–258) |

- `no_carry` (Windows.lean:86–104) **dokazuje**, že přes řez s $v$ nulami nevznikne přenos, je-li $s(x)+s(y)<2v$. Používá `borrow` (Digits.lean:108–117), jehož předpoklady jsou čistě aritmetické ($x+y=3^ka+b$, $b<x$).
- `compare_windows` (Windows.lean:139–200) má závěr `∃ t, y = x+t ∧ Clean w q t`. Nezápornost rozdílu po oknech se tedy dokazuje, nepředpokládá. Odpovídá to Kroku 8 v ZAROVNANI (ř. 116–138, $e_{t,K}\ge x_{t,K}$). Vyšší kopie v okně prefixu ruší původní jednotku (větev `left`).
- `addend` (Windows.lean:106–123) a `Layout.aligned` (Chain.lean:129–133) dávají okna pro libovolný sčítanec s levným doplňkem. Přenosy uvnitř oken zůstávají povolené.

**Verdikt: OK.**

## 5. Parametry M, B, v, w_*, Γ₀ a podmínka Separated

| ZAROVNANI.md (PR #32, ř. 13, 21–25) | Paper.lean |
|---|---|
| $N_a=2^rC$ | `M := 2^r*C₀` (ř. 13) |
| $B=2N_a(h+1)$ | `B := 2*M*(h+1)` (ř. 14) |
| $\delta_0=\lceil(C+B)/2\rceil+2$ | `(C₀+B+1)/2+2` (ř. 15) |
| $\Lambda=N_a(h+2+\lceil\log_3N_a\rceil)$ | `M*(h+2+len3 (M-1))` (ř. 15) |
| $\delta_1=\delta_0+\Lambda$ | `paperPad r h C₀` (ř. 12–15) |
| $w_*=w_1+r(h+\delta_1)+n$, $w_1=h+n+\delta_1$ | `starWidth r h n v = h+n+v+r*(h+v)+n` (ř. 17) |
| $\Gamma_0=w_*+2h+3\delta_1+\lceil\log_3(r+1)\rceil+4$ | `gamma = starWidth … + 2*h + 3*v + len3 r + 4` (ř. 19–21) |
| $(S_\Gamma)$: $\ell_1\ge\Gamma$, $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma$ | `Separated g (b::l) := 2*lev l + g ≤ b.k ∧ Separated g l` (ř. 23–25), seznam v klesajícím pořadí |
| $C_0=n+1+\sum_{k\ge2}\sigma_k$ (ř. 155) | `s U + 1 + loss l` (`theorem_N`, `N_recurrence`) a `n+1+qs.sum` (`theorem_R`) |

- Převody: v $\mathbb N$ platí $\lfloor(x+1)/2\rfloor=\lceil x/2\rceil$. `len3 (m-1)` $=\lceil\log_3m\rceil$ pro $m\ge1$ včetně $m=1$ (`len3 0 = 0`, Width.lean:13). `len3 r` $=\lceil\log_3(r+1)\rceil$. Pro poslední prvek seznamu je `lev [] = 0`, takže `Separated` dává i $\ell_1\ge\Gamma$.
- K5 (d): doslovný přepis definic z Leanu do Pythonu jsem porovnal se vzorci ze ZAROVNANI na mřížce $r\le8$, $h\le30$, $n\le10$, $C\le40$. Výsledek: 96 000 bodů, 0 neshod. Rovnost `len3(m-1)` $=\lceil\log_3m\rceil$ platí pro $1\le m<10^5$.
- Tři prahy `spacing_regression` (Regression.lean:63–65) jsem přepočítal ze vzorců článku. $\Gamma_0=1001$ pro $n=1$, $q=(1,2)$ ($r=2$, $h=2$, $C_0=4$), $5107$ pro $q=(1,2,2)$ ($r=3$, $h=4$, $C_0=6$) a $41128$ pro $q=(2,2,2,2)$ ($r=4$, $h=16$, $C_0=8$). Pořadí argumentů `gamma r h n C₀` v `spacing_regression` sedí. Mezivýsledky $\delta_1=164,725,5126$ a $w_*=500,2918,25712$ jsem ověřil také v Leanu (K3 §2, `decide +kernel`).
- Pozměněné kontroly `gamma 2 3 3 5 = 1497` a `gamma 2 2 1 4 = 1000` jádro odmítlo (K4). Hláška `decide` zní „failed to reduce … got stuck“. Správnou hodnotu 1496 dokazuje `gamma_cx`.
- Drobnost: `Windows` (Paper.lean:101–103) používá `3^(b.k-v)` s ořezaným odčítáním. Při `Separated (gamma …)` je $b.k\ge\Gamma_0>v$, takže ořez nenastane. `Windows` navíc není na hlavní cestě.

**Verdikt: OK.**

## 6. Lemma P a Lemma F

**Lemma P.**

- Pole `Head.lower` (Heads.lean:11) zní `priceSum l ≤ star (A l) + loss l`, tedy $\Lambda_S-d(S)\le C_*(A_S)$ bez ořezu odčítání (HLAVY P(i), ř. 52–53).
- Pole `Head.cheap` (Heads.lean:12–14) je kontrapozice P(ii), tedy RelGap$(S,H^*-d(S))$ (HLAVY, ř. 46–54). Z $C_*(u)+C_*(i)+d(S)\le\Lambda_S+H$ plyne $(u,i)=(A_p,A_q)$ pro nějaký `Part`. Protože $u,i>1$, jsou $p,q$ neprázdné, takže jde o „semínkový“ rozklad. Neuspořádanost dvojice $\{u,v\}$ pokrývá kvantifikátor `∀ u i`.
- `priceSum` $=3\ell(S)+\sigma(S)$ se rovná $\Lambda_S$ jen za (L1). Lean používá `priceSum` důsledně. (L1) vstupuje přes `Head.single` (Heads.lean:25–33, `star b.a = 3*b.k+s b.c`, `Gap b.a H`) a přes `lemma_P`, který z `seed` (Factors.lean:77) dává `C b.a = 3*b.k+s b.c`.
- `Ready H l` (Heads.lean:16) požaduje `Head` pro všechny podseznamy, tedy pro všechny podmnožiny pozic. Prázdný případ řeší `Head.empty`. Hodnota $H$ je v `R_at` a `theorem_R` rovna `n+2+sig l` $=H^*=G+\sigma([r])$ z HLAVY (ř. 31–32).
- `lemma_P` (Heads.lean:110–139) zní `∃ m, ∀ b, b.c = c → m ≤ b.k → Ready H (b::l) ∧ C b.a = 3*b.k+s b.c`. Pořadí kvantifikátorů odpovídá (L2): práh závisí na dříve zvolených úrovních a na $c,H$ a je stejný pro všechny vyšší úrovně.
- **Rozpočet `priceSum t + H` je bezpečný.** `Head.insert` (Heads.lean:53–56) volá `sep_mul` (Separation.lean:78–80) s $D$ = `priceSum l + H`. Ruční důkaz (HLAVY, ř. 56–57) má $D=\Lambda_{S'}+H^*-d(S')\le$ `priceSum l + H`. Větší $D$ rozšíří množinu rozkladů, na které se `sep_mul` vztahuje, a zvýší práh pro úroveň. Úroveň se ale volí existenčně až po prahu (`lemma_P`, `choose_levels`), proto je to bezpečné. Předpoklad `hc` v `Head.insert` se na $\le3k+D$ převede bez ztráty (Heads.lean:70–73).
- Předpoklad `hb` v `Head.insert` ($3k+C_*(i)\le C_*(a\,i)$ pro $i\le A_l$) je užší než v HLAVY ($v\le cB$), ale stačí. Odvozuje ho `subbounds` (Heads.lean:44–51) ze `stable_bound`.

**Lemma F.**

- `Route` (Paths.lean:10–14) odpovídá řetězům z podmínky CC v HLAVY (ř. 79–82): $x=T+3^vA_Ry$, $y>0$, $v\ge0$, $R\ne\varnothing$ a `Route.last` pro zbytek včetně $\varnothing$ s cenou $s(y_p)$ a ztrátou $d(\text{zbytek})$.
- `CC l x g` (Paths.lean:24) zní `∀ c f, Route l x c f → g + f ≤ c`, tedy přesně $\sum_{t\le p+1}s(T_t)\ge g+\sum_{t\le p+1}d(R_t)$.
- `lemma_F` (Paths.lean:104–110) zní `Ready H l → g + sig l ≤ H → CC l x g → priceSum l + g ≤ F (A l) x`. To odpovídá HLAVY (ř. 84–85, $H^*\ge g+\sigma([r])$).
- `path_or_route` (Paths.lean:48–102) dává tutéž disjunkci jako REPORT (ř. 162–168). Rozlišuje případy $u=1$ (jen posun), levný rozklad přes `Head.factor` (včetně $i=1$, tedy odloupnutí celé hlavy) a ostatní rozklady (`Path.lower` a mezera).

**Verdikt: OK.** Důkazy jsem četl, ručně je neodvozoval.

## 7. Věta R

- `R_at` (Family.lean:97–103) má předpoklady $0<n$, $0<h$, $2\le|l|$, `qOnes n * coeff l + 1 = 3^h`, `Ready (n+2+sig l) l`, `C (A l) ≤ priceSum l` a `Separated (gamma |l| h n (n+1+loss l)) l`. Závěr zní: existuje $b>0$ s $3^hb=AU+1$ a `Ev` platí $h\le K(3^kA+b)$ a $3^{C_*(N)}\le3^{\sigma([r])+n+1}N^3$.
- `columns` (Family.lean:62–84) pracuje se $z=$ `priceSum + n + 1`.
  - Pro $j<h$ dává `low` podmínku $z+1\le F(A,3^jb)$, tedy **ostrou** mezeru $F\ge\Lambda+n+2$. Ta plyne z `lemma_F` s $g=s(U)+2=n+2$ přes `below_wrap` s exponentem $h-j>0$ (Family.lean:115–121).
  - Pro $j=h$ dává `high` horní mez $F(A,3^hb)\le\Lambda+n+1$ z `wrap_upper` (Quadratic.lean:286–288) a $C(A)\le$ `priceSum` (Family.lean:122–125).
- **Práh je jednotný v $j$.** `trajectory` (Affine.lean:152–153) zní `Ev (fun k => ∀ j, L (3^k*a+b) j = 3*k + F a (3^j*b))`, kvantifikátor přes $j$ je uvnitř. Kdyby $K(N)<h$, bylo by $L_{K(N)}=C_*(N)\le L_h$, což je spor s ostrou mezerou. Stabilita v kroku $h$ se nepředpokládá.
- `wrap` (Family.lean:53–60) a `residue` (41–51) konstruují společné $b$ z $U\prod c_i+1=3^h$ a ze vztahu $\ell_i\ge\Gamma_0\ge h$.
- `theorem_R` (Family.lean:149–155) fixuje $l$ a $b$ existenčně **před** `Ev`, tedy před $\exists k_0\,\forall k\ge k_0$. To odpovídá HLAVY (ř. 119–121) a REPORT (ř. 63–70).
- `exponential_family` (Family.lean:186–198) volí $n=3$, $m=1$ a `qs = replicate (r-1) 3`, takže $h=3^r$ a $E=3r+3$. `integer_budget` (Family.lean:200–203) bere $r=\lfloor D/3\rfloor-1\ge2$.

**Verdikt: OK.**

## 8. Vnitřní předpoklady silnější než text a kde se odvozují

| Předpoklad v Leanu | Text | Kde se odvozuje |
|---|---|---|
| `Seed.minimum` (Core.lean:12) | Lemma R (README PR #32, ř. 98–106) | `lemma_R` (Constants.lean:38–70) → `constants_spec` (102–118) → `Valid` → `choose_levels` |
| `Seed.unit`, `Seed.hk` | $c_1\equiv2$, $c_k\equiv1\pmod3$; $\ell_k>0$ | `lemma_R` (`rep_mod`); `choose_levels` volí $k=m+2\,\mathrm{span}+W+1$ |
| `Separated (gamma r h n C₀)` | $(S_\Gamma)$, $\Gamma=\Gamma_0(C_0)$ (L3) | `choose_levels` dává `Spread W` → `Spread.separated` (Family.lean:86–92) |
| `Spread W l` v `Layout` (silnější: $2\,\mathrm{span}+W\le\ell$) | — (interní) | `paper_layout` ze `Separated` přes `Separated.spread` (Paper.lean:35–41, 70–91) |
| `Ready H l` | Lemma P (L1, L2) | `lemma_P` v `choose_levels` |
| práh `hk` v `Head.insert` s $D$ = `priceSum l + H` | menší $D$ | `lemma_P` (existenční volba úrovně), viz oddíl 6 |
| `C (A l) ≤ priceSum l` | $C(A)\le\sum C(a_k)$ za (L1) | `choose_levels` (`cm`, `C b.a = 3k+s c`) |
| `qOnes n * coeff l + 1 = 3^h`, `coeff l < 3^h` | $Uc_{[r]}+1=3^h$ | `constants_spec` |
| `2 ≤ l.length` | $r\ge2$ | `qs ≠ []` v `theorem_R` |
| `0 < i` v každém kroku `DChain` | $i_{t-1}\ge1$ | součást definice. Monotónnost exponentů se **nepožaduje** (obecnější) |
| `0 < D` v `DChain.peel` | $D_t\ge1$ | součást definice. V `theorem_N_at` a `theorem_Z` se kladnost odvozuje (Chain.lean:235–245, 176–181) |
| `cheap` v `theorem_Z` | „cena ≤ C“ ve Větě Z | v `Z_cut` z `c₁+c ≤ C₀`; v `theorem_N_at` sporem |

Lean na druhé straně **nepotřebuje** několik předpokladů textu. Výrok (N\*) (`theorem_N`) platí pro libovolná semínka s vlastností `Valid`, libovolné $0<U<3^n$ a libovolné $h$ s $c_{[r]}<3^h$, bez identity $Uc_{[r]}+1=3^h$. Dělitelnost třemi se požaduje jen u prvního členu a monotónnost exponentů vůbec ne. Identita $s(c_JU)=n\prod\sigma_k$ se nepoužívá. Identita $Uc_{[r]}+1=3^h$ vstupuje až ve Větě R (`wrap`).

**Verdikt: OK, s poznámkou.** Všechny silnější předpoklady jsou odvozeny uvnitř formalizace. V hlavní větě nezůstává žádný.

## 9. Struktura důkazu: co leží na hlavní cestě

K2 (`Reach.lean`, uzávěr `integer_budget` o 3 704 konstantách) ukazuje dvě skupiny deklarací.

- **V uzávěru:** `theorem_R`, `R_at`, `columns`, `below_wrap`, `lemma_F`, `path_or_route`, `CC`, `Route`, `lemma_P`, `Head`, `Ready`, `choose_levels`, `theorem_N`, `theorem_N_at`, `theorem_Z`, `back_step`, `compare_windows`, `no_carry`, `addend`, `gain`, `gain_one`, `gain_many`, `Flow`, `Part`, `loss`, `Separated`, `gamma`, `paperPad`, `starWidth`, `paper_layout`, `constants_spec`, `lemma_R` a ze starších modulů `borrow`, `trajectory`, `wrap_upper`, `seed`, `sep_mul`, `stable_bound`. Z axiomů jsou to `propext`, `Classical.choice` a `Quot.sound`. `sorryAx`, `Lean.ofReduceBool` ani `Lean.trustCompiler` v uzávěru nejsou.
- **Mimo uzávěr:** `DChain`, `N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows`, `unshift`, `final_step_chain`, `final_step_regression`, `spacing_regression`.

Hlavní věta tedy jde cestou CC → `Route` → `Flow` → `theorem_N` → `theorem_Z`, kde se počítá v posunutých souřadnicích (`Clean`). Rozhraní v řeči článku jsou jádrem ověřené důsledky, ale R-0399 na nich nezávisí. Vadou to není. Tabulka v REPORT.md (ř. 97–103) však vedle sebe uvádí `N_recurrence` jako „přímý výrok (N)“ a `theorem_N` jako „obecnější tvar“. Měla by výslovně říct, že hlavní věta používá `theorem_N` a že `N_recurrence` je odvozená kontrolní forma.

**Odlišná důkazová cesta.** Formální důkaz Věty Z a (N\*) není přepisem ručního důkazu ze ZAROVNANI. Kroky si odpovídají takto:

- Krok 1 (identita) odpovídá `balance` a `Flow`.
- Krok 2 (tvar $\Omega$) odpovídá `Layout.omega_clean`.
- Krok 4 (Lemma A) odpovídá `no_carry` s `borrow`.
- Kroky 3, 5 a 6 (atomy, shluky, Lemma B, Lemma C) **nahrazuje** `Layout.aligned` a `addend`: libovolný sčítanec s levným doplňkem leží v rozšířených oknech.
- Krok 7 odpovídá `hz` v `theorem_Z`.
- Krok 8 odpovídá `back_step` a `compare_windows`.
- Lemma M odpovídá `lift_prod` a Lemma U odpovídá `blocks_inj`.
- Větu C′ s počty uzlů a $s(c_JU)=n\prod\sigma_k$ nahrazují hrubší odhady `gain`, `gain_one` a `gain_many`, které stojí jen na Lemmatu R.

REPORT.md to otevřeně uvádí (ř. 141). Konstanty $v=\delta_1$, $w_*$ a $\Gamma_0$ jsou převzaty beze změny.

## 10. Nálezy a doporučení

| # | Závažnost | Nález | Doporučení |
|---|---|---|---|
| N1 | minor (dokumentace) | Rozhraní `N_recurrence`, `Z_recurrence`, `Z_cut`, `Windows` a regrese nejsou v uzávěru R-0399 (K2). REPORT je uvádí bez tohoto upozornění. | Do REPORT.md a do článku doplnit větu, že hlavní věta používá `theorem_N` a `theorem_Z` přes `Route` a `Flow` a že `N_recurrence` a `Z_recurrence` jsou ověřené kontrolní formy. |
| N2 | minor (článek) | Formální důkaz Věty Z a (N\*) nahrazuje kroky 3, 5, 6 ze ZAROVNANI a Větu C′ jinou úvahou. Ruční mezikroky (Lemma A, B, C, Věta C′ s uzly a $s(c_JU)=n\prod\sigma_k$) proto nejsou formálně ověřené. | V článku buď vyložit formální cestu (řez s rozpočtem $<2v$, `addend`, `compare_windows`, `gain*`), nebo ruční důkaz ponechat a mezikroky označit jako ověřené jen ručně a oponenturou. |
| N3 | info | `theorem_N` je ostře obecnější než (N\*) v textu (oddíl 8). | V článku formulovat (N\*) v obecnosti, kterou Lean skutečně dokazuje. Jde o zesílení. |
| N4 | info | REPORT (ř. 95) tvrdí, že zkrácená varianta selže i při libovolně velkých rozestupech. PR to dokazuje pro $i\ge2$, $j\ge i+2$, ne přímo s `Separated`. | Potvrzeno mou instancí K3 §3 s úrovněmi $(1496,4488)$ při splnění všech předpokladů `N_recurrence`. Lze ji převzít do `Regression.lean`. |
| N5 | nit | `Windows` používá `b.k - v` s ořezaným odčítáním. Neškodí to, protože `Separated` dává $b.k>v$. | Doplnit komentář do definice. |
| N6 | nit | Prefix v `Z_recurrence` smí končit prázdnou skupinou (`DChain.last` na `[]`). Je to neškodné zobecnění, potřebné pro řez $t=p+1$. | Zmínit v komentáři. |
| N7 | nit | Značení $K_{\max}$: CORRECTIONS PR #33 (nízká závažnost, bod 4) navrhuje $K_{\max}^{st}(D)$, které PR #32 v hlavě `55a6586` přijal. REPORT používá $K_{\max}$ s vysvětlením (ř. 43). | V článku sjednotit na $K_{\max}^{st}$. |
| N8 | info (kompatibilita) | PR #34 vychází z `ec0eee3`. Změny T0049 mezi `ec0eee3` a `55a6586` (`git diff`) jsou opravený koncový člen, $d(\varnothing)=0$, regresní příklad, značení $K_{\max}^{st}$ a reálné $D$ v Důsledku E. Konstanty v ZAROVNANI se nezměnily (přibyla jen odrážka o uvolněném řetězci). | Neslučitelnost jsem nenašel. Formalizace už používá opravené čtení. |

Kritický ani závažný nález nemám.

**Doporučení pro odborný článek (z hlediska jádra dolní meze).**

1. Hlavní větu formulovat s celou obecností `theorem_R`: libovolné $r\ge2$, $n,q_k\ge1$, jedničky povolené, kvantifikátory $\exists(l,b)\,\exists k_0\,\forall k\ge k_0$.
2. Nerovnost (N) psát se součty do $p+1$ a s $d(\varnothing)=0$. Uvést protipříklad $n=3$, $q=(1,1)$ jako důvod opravy.
3. Uvést, že konstanty $\Gamma_0$ jsou explicitní, ale prahy úrovní z Lemmatu P a práh $k_0$ jsou neexplicitní (z `Ev`).
4. Oddělit, co je strojově ověřeno (výroky Z a (N\*) se stejnými konstantami, Lemma P, Lemma F, Věta R) a co jen ručně (mezikroky ZAROVNANI, Věta C′, Věta T, Lemma O).

## 11. Co jsem nekontroloval

- Úplné sestavení `lean` a `lean-real`, audit axiomů celého projektu a přehrání v prázdném jádře jsem **neopakoval**. Podle zadání proběhly na čisté kopii (`check.sh`: 63 + 2115 úloh, 20/20 kontrol axiomů, 18 233 deklarací). Mé kontroly K1–K4 importují její `.olean` soubory.
- Důkazy starších modulů (`Spec`, `Stable`, `Affine`, `Factors`, `Separation`, `Quadratic`, `Cubic`, `Digits`) jsem nečetl. Použil jsem jen výroky `C`, `L`, `star`, `K`, `F`, `Path`, `trajectory`, `seed`, `sep_mul`, `wrap_upper`, `borrow` a `stable_bound`.
- Reálnou vrstvu (`R0399`, `Kmax`, `defect_iff`), horní mez a definice C, K, δ_st prověřují jiní členové oponentury.
- Ruční důkaz v ZAROVNANI (kroky 3–6, Věta C′) jsem matematicky znovu neověřoval. Jen jsem určil, které části formální cesta nahrazuje.

## Reprodukce

Kontroly spustíte takto. Soubory z příloh uložte do libovolného adresáře `$S` mimo čistou kopii.

```
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=2
cd <čistá sestavená kopie afaa260>/lean      # git archive afaa260 lean | tar -x; lake build
lake env lean $S/Sigs.lean   > sigs.txt      # exit 0, ~1,5 s; 87 664 B, SHA-256 f89bfbd8…c5e
lake env lean $S/F1.lean                     # exit 0; vypíše 4× *.brecOn
lake env lean $S/Reach.lean  > reach.txt     # exit 0; 1 024 B, SHA-256 78759157…fe8
lake env lean $S/FinalTerm.lean              # exit 0, ~1 s; axiomy viz níže
lake env lean $S/Tamper.lean                 # exit 1, 2 chyby (očekáváno)
python3 -I $S/recompute.py                   # exit 0, 0,09 s; výstup v příloze D
```

Výstup K3:

```
'ReviewLowerCore.truncated_variant_fails_under_separation' depends on axioms: [propext, Classical.choice, Quot.sound]
'ReviewLowerCore.gamma_cx' depends on axioms: [propext, Quot.sound]
'ReviewLowerCore.truncated_false_all_levels' depends on axioms: [propext, Quot.sound]
```

K3 navíc vypíše jedno varování: `exponent 4488 exceeds the threshold 256` v `simp`. Výpočet se neprovede a důkaz projde.

SHA-256 kontrolních souborů v pracovním adresáři oponenta (`$SCRATCH/review-lower-core/`):

```
64568f4e073db6876139299c250240336535be2675aec833cf0e06b4a7ec96ac  FinalTerm.lean
69ec83d8cd6729825b9843fa543aea076570aaa9161a5f9ccea7940111447dbd  Tamper.lean
9130d31a6aa619dc8c96d8e7a39ac6eaf13f3eef0fcf590fc7978f4f1b682e11  Reach.lean
2889e9b8a59c9f017d5301ac5c8a2360d881f80cec54e932f0e4f33766afaab4  Sigs.lean
d92960f624b72d9e1613755aac969bf336b8ecb24867d3efa83a2cf0cb01add2  F1.lean
19d9523c8540518e34b59587e521eaeda580f8ec6ac673935b3955ba3fd7c422  recompute.py
060ae420c5b461002aa7958bfd3b88dd7c092c1347ce2577fe48881683eb76c5  recompute.out
```

`Sigs.lean` a `F1.lean` jsou krátké metaprogramy: výpis typů deklarací modulů a hledání binderu `F_1`. Do příloh je nevkládám. Jejich výstup shrnuje tabulka v oddíle „Metoda“.

## Příloha A: `FinalTerm.lean` (K3)

```lean
import IntegerComplexity.Atlas2.Exponential.Regression
/-! Review of the lower-bound core of PR #34 (agent review-lower-core).
Independent statement-level checks, compiled against the pristine build of
afaa260. Nothing here is imported by PR #34. -/
open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

namespace ReviewLowerCore

/-! ### 1. d(∅) = 0 and the positional reading of `loss` -/
example : Exponential.loss [] = 0 := rfl
example (b : Seed) : Exponential.loss [b] = 0 := by simp [Exponential.loss]
example (b a : Seed) : Exponential.loss [b, a] = s b.c := by simp [Exponential.loss]
-- With decreasing levels the last occurrence is the seed of smallest index,
-- so loss = σ(R) - σ_{min R} on nonempty groups:
example (l : Seeds) (h : l ≠ []) : Exponential.loss l < sig l := loss_lt h

/-! ### 2. Constants of the counterexample and of the paper's spacing table -/
example : constants 3 1 [1] = [1, 2] := by decide
example : qOnes 3 = 13 := by decide
-- paper parameters δ₁ = paperPad, w_* = starWidth (values recomputed in Python
-- from ZAROVNANI.md: δ₁ = 164, 725, 5126 and w_* = 500, 2918, 25712)
example : paperPad 2 2 4 = 164 ∧ starWidth 2 2 1 164 = 500 := by decide +kernel
example : paperPad 3 4 6 = 725 ∧ starWidth 3 4 1 725 = 2918 := by decide +kernel
example : paperPad 4 16 8 = 5126 ∧ starWidth 4 16 1 5126 = 25712 := by decide +kernel
-- new instance (not in PR #34): r = 2, h = 3, n = 3, C₀ = n+1+σ₂ = 5
theorem gamma_cx : gamma 2 3 3 5 = 1496 := by decide +kernel

/-! ### 3. The corrected final term is necessary even under the separation
hypothesis of N_recurrence. All hypotheses of `N_recurrence` hold for the
PR #33 chain at levels (ℓ₁, ℓ₂) = (Γ₀, 3Γ₀); the corrected (N) holds with
reserve 1; the truncated sum s(X₁) = s(T₁) = 5 lies below n+2+d(R₁) = 6. -/
theorem truncated_variant_fails_under_separation :
    ∃ l : Seeds, ∃ c f : Nat,
      l.map Seed.c = [1, 2] ∧ l.length = 2 ∧
      -- hypotheses of N_recurrence with U = 13 = qOnes 3, n = 3, h = 3
      coeff l < 3^3 ∧
      Separated (gamma l.length 3 3 (s 13 + 1 + Exponential.loss l)) l ∧
      DChain l 0 13 c f ∧
      -- its conclusion (corrected (N): both sums over all p+1 = 2 steps)
      s 13 + 2 + f ≤ c ∧ c = 7 ∧ f = 1 ∧
      -- truncated variant (final s(T₂) omitted, loss of R₂ = ∅ is 0 anyway)
      3 ∣ A l + 1 ∧ s ((A l + 1) / 3) < s 13 + 2 + Exponential.loss l := by
  obtain ⟨l, hc, hk, chain, hlt, _⟩ := final_step_chain 1496 4488 (by omega) (by omega)
  have hc' : l.map Seed.c = [1, 2] := by rw [hc]; decide
  rcases l with _ | ⟨b, _ | ⟨a, _ | ⟨x, l⟩⟩⟩
  · simp at hc'
  · simp at hc'
  rotate_left
  · simp at hc'
  simp only [List.map_cons, List.map_nil, List.cons.injEq, and_true] at hc' hk
  obtain ⟨hb, ha⟩ := hc'
  obtain ⟨hbk, hak⟩ := hk
  have hloss : Exponential.loss [b, a] = 1 := by simp [Exponential.loss, hb]
  have hcoeff : coeff [b, a] = 2 := by simp [coeff, hb, ha]
  have h13 : s 13 = 3 := by
    have := qOnes_s 3; rwa [show qOnes 3 = 13 by decide] at this
  have hsep : Separated (gamma [b, a].length 3 3 (s 13 + 1 + Exponential.loss [b, a])) [b, a] := by
    rw [hloss, h13, List.length_cons, List.length_cons, List.length_nil]
    show Separated (gamma 2 3 3 5) [b, a]
    rw [gamma_cx]
    refine ⟨?_, ?_, trivial⟩
    · simp only [lev]; omega
    · simp only [lev]; omega
  have hN := N_recurrence (n := 3) (h := 3) (by decide) (by decide) (by decide)
    (by rw [hcoeff]; decide) (by simp) hsep chain
  -- 3 ∣ A+1: the first step of the chain has X₁ = A+1 = 3^1·T₁
  have hdiv : 3 ∣ A [b, a] + 1 := by
    have hA : A [b, a] = (3^4488+1)*(3^1496+2) := by simp [A, Seed.a, hb, ha, hbk, hak]
    rw [hA]; exact (final_step_regression 1496 4488 (by omega) (by omega)).2.1
  obtain ⟨T, hT⟩ := hdiv
  have hsT : s ((A [b, a] + 1) / 3) = s (A [b, a] + 1) := by
    rw [hT, Nat.mul_div_cancel_left _ (by decide), triple]
  refine ⟨[b, a], 7, 1, by simp [hb, ha], rfl, by rw [hcoeff]; decide, hsep, chain,
    hN, rfl, rfl, ⟨T, hT⟩, by rw [hsT]; exact hlt⟩

/-- 3b. The truncated reading of (N) is false for every admissible pair of
levels of the PR #33 example (stated as a negation, proved, not merely a
failed proof attempt). -/
theorem truncated_false_all_levels (i j : Nat) (hi : 2 ≤ i) (hj : i + 2 ≤ j) :
    ¬ (s 13 + 2 + 1 ≤ s ((3^j+1)*(3^i+2)+1)) := by
  have h := final_step_regression i j hi hj
  dsimp only at h
  obtain ⟨-, -, -, h5, -⟩ := h
  have h13 : s 13 = 3 := by
    have := qOnes_s 3; rwa [show qOnes 3 = 13 by decide] at this
  omega

/-! ### 4. Non-vacuity of the general (N): the hypotheses of theorem_N are
jointly satisfiable (witness above), and theorem_R has no hypothesis besides
positivity and qs ≠ []. -/
example : ∃ (l : Seeds) (b : Nat),
    l.map Seed.c = constants 3 1 [3] ∧ 0 < b ∧ 3^(3*1*[3].prod)*b = A l*qOnes 3+1 :=
  match theorem_R (n := 3) (m := 1) (by decide) (by decide) [3] (by simp) (by simp) with
  | ⟨l, b, he, _, hb, hb', _⟩ => ⟨l, b, he, hb, hb'⟩

end ReviewLowerCore

#print axioms ReviewLowerCore.truncated_variant_fails_under_separation
#print axioms ReviewLowerCore.gamma_cx
#print axioms ReviewLowerCore.truncated_false_all_levels
```

## Příloha B: `Tamper.lean` (K4, musí selhat)

```lean
import IntegerComplexity.Atlas2.Exponential.Regression
open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential
-- tampered controls: each must be REJECTED
example : gamma 2 3 3 5 = 1497 := by decide +kernel
example : gamma 2 2 1 4 = 1000 := by decide +kernel
```

## Příloha C: `Reach.lean` (K2)

```lean
import Lean
import IntegerComplexity.Atlas2.Exponential.Regression
/-! Which core declarations lie in the dependency closure of the integer
form of R-0399 (integer_budget / exponential_family / theorem_R)? -/
open Lean Elab Command

partial def reach (env : Environment) (roots : List Name) : NameSet := Id.run do
  let mut todo := roots
  let mut seen : NameSet := {}
  while !todo.isEmpty do
    match todo with
    | [] => break
    | n :: rest =>
      todo := rest
      if seen.contains n then continue
      seen := seen.insert n
      match env.find? n with
      | none => pure ()
      | some ci =>
        todo := ci.type.getUsedConstants.toList ++ todo
        match ci with
        | .defnInfo v => todo := v.value.getUsedConstants.toList ++ todo
        | .thmInfo v => todo := v.value.getUsedConstants.toList ++ todo
        | .opaqueInfo v => todo := v.value.getUsedConstants.toList ++ todo
        | .inductInfo v => todo := v.ctors ++ todo
        | .ctorInfo v => todo := v.induct :: todo
        | _ => pure ()
  return seen

elab "#reach" : command => do
  let env ← getEnv
  let E := `IntegerComplexity.Atlas.Exponential
  let S := reach env [E ++ `integer_budget]
  let probes := [`theorem_R, `R_at, `columns, `below_wrap, `lemma_F, `path_or_route, `CC, `Route,
    `lemma_P, `Head, `Ready, `choose_levels, `theorem_N, `theorem_N_at, `theorem_Z, `back_step,
    `compare_windows, `no_carry, `addend, `gain, `gain_one, `gain_many, `Flow, `Part, `loss,
    `Separated, `gamma, `paperPad, `starWidth, `paper_layout, `constants_spec, `lemma_R,
    `DChain, `N_recurrence, `Z_recurrence, `Z_cut, `Windows, `unshift, `final_step_chain,
    `final_step_regression, `spacing_regression]
  for p in probes do
    IO.println s!"{p}: {S.contains (E ++ p)}"
  for q in [`IntegerComplexity.Atlas.borrow, `IntegerComplexity.Atlas.trajectory,
            `IntegerComplexity.Atlas.wrap_upper, `IntegerComplexity.Atlas.seed,
            `IntegerComplexity.Atlas.sep_mul, `IntegerComplexity.Atlas.stable_bound,
            `sorryAx, `Classical.choice, `propext, `Quot.sound, `Lean.ofReduceBool, `Lean.trustCompiler] do
    IO.println s!"{q}: {S.contains q}"
  IO.println s!"closure size {S.size}"
#reach
```

## Příloha D: `recompute.py` (K5)

```python
#!/usr/bin/env python3
"""Independent recomputation for the review of the PR #34 lower-bound core.

(a) PR #33 counterexample n=3, q=(1,1): A=(3^j+1)(3^i+2), U=13.
(b) Gamma_0(C) from ZAROVNANI.md (paper formulas, written from the text,
    not from the Lean definitions) for the three spacing examples, and for
    the instance used in the Lean negative check (r=2, h=3, n=3, C0=5).
(c) Exhaustive check that (N) with the final term holds and the truncated
    variant fails, for the single chain of the counterexample.
"""
import math, sys

def s3(x):
    t = 0
    while x:
        t += x % 3
        x //= 3
    return t

def ceil_log3(m):
    # least k with 3^k >= m, for m >= 1
    k = 0
    while 3**k < m:
        k += 1
    return k

def gamma_paper(r, h, n, C):
    w0 = h + n
    Na = 2**r * C
    B = 2 * Na * (h + 1)
    d0 = math.ceil((C + B) / 2) + 2
    la = h + 2 + ceil_log3(Na)
    Lam = Na * la
    d1 = d0 + Lam
    w1 = w0 + d1
    wstar = w1 + r * (h + d1) + n
    G = wstar + 2 * h + 3 * d1 + ceil_log3(r + 1) + 4
    return dict(Na=Na, B=B, delta0=d0, Lambda=Lam, delta1=d1, wstar=wstar, Gamma0=G)

def R(q, L):
    return sum(3**(j * L) for j in range(q))

print("(b) Gamma_0 from ZAROVNANI.md formulas")
for (n, qs) in [(1, (1, 2)), (1, (1, 2, 2)), (1, (2, 2, 2, 2)), (3, (1, 1))]:
    r = len(qs)
    h = n * math.prod(qs)
    sig = [2 * qs[0]] + list(qs[1:])
    C0 = n + 1 + sum(sig[1:])
    # constants and the identity U*c_[r]+1 = 3^h
    cs = [2 * R(qs[0], n)]
    Q = qs[0]
    for q in qs[1:]:
        cs.append(R(q, n * Q))
        Q *= q
    U = (3**n - 1) // 2
    assert U * math.prod(cs) + 1 == 3**h
    assert [s3(c) for c in cs] == sig
    g = gamma_paper(r, h, n, C0)
    print(f"  n={n} q={qs}: r={r} h={h} C0={C0} -> {g}")

print("(a) counterexample n=3, q=(1,1), U=13")
ok = True
for i in range(2, 40):
    for j in range(i + 2, i + 60):
        A = (3**j + 1) * (3**i + 2)
        X1, X2 = A + 1, 12
        c1 = (A + 1) // 3
        conds = (X1 + A * X2 == 13 * A + 1, X1 % 3 == 0, X2 % 3 == 0,
                 s3(X1) == 5, s3(X1) < 3 + 2 + 1, s3(X1) + s3(X2) == 7,
                 s3(c1) == 5, s3(4) == 2, 3 * 4 + 2 == 13 + 1, s3(13) == 3)
        if not all(conds):
            ok = False
            print("  FAIL", i, j, conds)
print("  all (i,j) with 2<=i<40, i+2<=j<i+60:", "OK" if ok else "FAIL")
# boundary cases outside the Lean hypotheses (j = i+1, i = 1)
for (i, j) in [(1, 3), (2, 3), (3, 4), (1, 2)]:
    A = (3**j + 1) * (3**i + 2)
    print(f"  outside hypotheses i={i} j={j}: s(A+1)={s3(A+1)}")

# (c) with separated levels i >= Gamma, j >= 2i+Gamma (Gamma for r=2,h=3,n=3,C0=5)
G = gamma_paper(2, 3, 3, 5)["Gamma0"]
i, j = G, 3 * G
A = (3**j + 1) * (3**i + 2)
T1 = (A + 1) // 3
T2 = 4
print(f"(c) separated instance i={i} j={j}: s(T1)={s3(T1)}, s(T2)={s3(T2)}, "
      f"truncated {s3(T1)} vs target {3+2+1}, full {s3(T1)+s3(T2)}")

# (d) Lean definitions transcribed literally from Paper.lean / Width.lean,
#     compared with the paper formulas on a grid.
def len3(x):
    return 0 if x == 0 else len3(x // 3) + 1

def paperPad(r, h, C):
    M = 2**r * C
    B = 2 * M * (h + 1)
    return (C + B + 1) // 2 + 2 + M * (h + 2 + len3(M - 1))

def starWidth(r, h, n, v):
    return h + n + v + r * (h + v) + n

def gamma_lean(r, h, n, C):
    v = paperPad(r, h, C)
    return starWidth(r, h, n, v) + 2 * h + 3 * v + len3(r) + 4

bad = 0; cnt = 0
for r in range(1, 9):
    for h in range(1, 31):
        for n in range(1, 11):
            for C in range(1, 41):
                g = gamma_paper(r, h, n, C)
                cnt += 1
                if (paperPad(r, h, C), starWidth(r, h, n, paperPad(r, h, C)), gamma_lean(r, h, n, C)) != (g["delta1"], g["wstar"], g["Gamma0"]):
                    bad += 1
for m in range(1, 100000):
    assert len3(m - 1) == ceil_log3(m)
print(f"(d) Lean paperPad/starWidth/gamma vs ZAROVNANI formulas: {cnt} grid points, {bad} mismatches; len3(m-1)=ceil(log3 m) for 1<=m<1e5")
```

Výstup `recompute.py`:

```
(b) Gamma_0 from ZAROVNANI.md formulas
  n=1 q=(1, 2): r=2 h=2 C0=4 -> {'Na': 16, 'B': 96, 'delta0': 52, 'Lambda': 112, 'delta1': 164, 'wstar': 500, 'Gamma0': 1001}
  n=1 q=(1, 2, 2): r=3 h=4 C0=6 -> {'Na': 48, 'B': 480, 'delta0': 245, 'Lambda': 480, 'delta1': 725, 'wstar': 2918, 'Gamma0': 5107}
  n=1 q=(2, 2, 2, 2): r=4 h=16 C0=8 -> {'Na': 128, 'B': 4352, 'delta0': 2182, 'Lambda': 2944, 'delta1': 5126, 'wstar': 25712, 'Gamma0': 41128}
  n=3 q=(1, 1): r=2 h=3 C0=5 -> {'Na': 20, 'B': 160, 'delta0': 85, 'Lambda': 160, 'delta1': 245, 'wstar': 750, 'Gamma0': 1496}
(a) counterexample n=3, q=(1,1), U=13
  all (i,j) with 2<=i<40, i+2<=j<i+60: OK
  outside hypotheses i=1 j=3: s(A+1)=5
  outside hypotheses i=2 j=3: s(A+1)=5
  outside hypotheses i=3 j=4: s(A+1)=5
  outside hypotheses i=1 j=2: s(A+1)=5
(c) separated instance i=1496 j=4488: s(T1)=5, s(T2)=2, truncated 5 vs target 6, full 7
(d) Lean paperPad/starWidth/gamma vs ZAROVNANI formulas: 96000 grid points, 0 mismatches; len3(m-1)=ceil(log3 m) for 1<=m<1e5
```
