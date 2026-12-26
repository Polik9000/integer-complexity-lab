# Atlas II · Formální důkaz R-0399

Pro každé reálné $D\ge9$ platí

$$
K_{\max}(D)\ \ge\ 3^{\lfloor D/3\rfloor-1}.
$$

Důkaz v Lean 4 začíná u výrazů z jedniček, sčítání a násobení. Zahrnuje existenci svědků nad libovolnou mezí, omezenost množiny v supremu i dosažení maxima. Počet semínek je proměnný. V hlavní větě nezůstává žádná hypotéza o cifrách, rozkladech, počtu semínek ani o literatuře.

**Výrok k přímé kontrole** v [AtlasReal/Lower.lean](../../lean-real/AtlasReal/Lower.lean) v prostoru jmen `IntegerComplexity.Atlas.Exponential` zní

```lean
theorem R0399 (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D
```

Soubor [Targets.lean](../../lean-real/scripts/Targets.lean) kontroluje také typ s rozepsanou množinou, logaritmem a supremem. [Kontrolní protokol](VERIFICATION.md) popisuje sestavení, audit axiomů a opakovanou kontrolu jádrem. [Samostatný důkaz horní meze](UPPER.md) dává $K_{\max}(D)\le4096(D+2)^2\,2^D$ pro každé reálné $D\ge0$.

## Vstupy a rozsah

- [PR #32](https://github.com/Polik9000/integer-complexity-lab/pull/32), pevná revize [ec0eee3](https://github.com/Polik9000/integer-complexity-lab/tree/ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4/research/atlas2/T0049-r-seeds). Výchozí definice a důkazy obsahují [README.md](../atlas2/T0049-r-seeds/README.md), [ZAROVNANI.md](../atlas2/T0049-r-seeds/ZAROVNANI.md) a [HLAVY.md](../atlas2/T0049-r-seeds/HLAVY.md).
- [PR #33](https://github.com/Polik9000/integer-complexity-lab/pull/33), pevná revize [63331d2](https://github.com/Polik9000/integer-complexity-lab/tree/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit). Pro důkaz jsou důležité [opravy](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/CORRECTIONS.md) konce řetězce a přechodu na reálné $D$.
- Tato dokumentace popisuje samostatnou větev `research/atlas2-exponential-lean`. Starší statusy v podkladech zachycují stav před obecnou formalizací. Změny jiné větve kvůli oponentuře se do důkazu nepřebírají jako předpoklady.

## Přesné definice

Pro $m>0$ je $C(m)$ nejmenší počet jedniček ve výrazu s hodnotou $m$. Kladnost argumentu je zásadní, protože formální funkce má technickou hodnotu i v nule. Používáme

$$
L_j(m)=C(3^jm)-3j,\qquad
C_*(m)=\min_{j\ge0} L_j(m),\qquad
K(m)=\min\{j\ge0:L_j(m)=C_*(m)\}.
$$

Mocniny v těchto definicích mají přirozené exponenty. Stabilní defekt a hledaná funkce jsou

$$
\delta_{\mathrm{st}}(m)=C_*(m)-3\log_3 m,\qquad
K_{\max}(D)=\sup\{K(m):m\in\mathbb N,\ m>0,\ \delta_{\mathrm{st}}(m)\le D\}.
$$

Parametrem je mez stabilního defektu. V jiných částech Atlasu stejný symbol někdy označuje maximum při omezené velikosti čísla. Rovněž je třeba rozlišit obyčejný defekt $\delta(m)=C(m)-3\log_3m$ od stabilního.

| Matematický význam | Místo v Leanu a ověřená vlastnost |
|---|---|
| Minimum počtu jedniček | [Spec.lean](../../lean/IntegerComplexity/Atlas/Spec.lean), `expression_min` poskytuje optimální výraz i dolní odhad pro každý výraz. |
| $L_j$ a minimum | [Stable.lean](../../lean/IntegerComplexity/Atlas/Stable.lean), `scale_lb` a `price` vylučují oříznutí při odčítání. `anti` dává nerůst, `attains` a `star_le` dosažené minimum `star`. |
| První stabilní index | `first` a `tail`. Navíc `stabilizes_iff` dokazuje $K(m)\le j\iff\forall t\ge0,\ C(3^t(3^jm))=C(3^jm)+3t$. |
| Reálný defekt | `stableDefect` používá `Real.logb 3`. `defect_iff` pro $m>0$, $E\in\mathbb N$ dokazuje $\delta_{\mathrm{st}}(m)\le E\iff 3^{C_*(m)}\le3^E m^3$. Všechny převody jsou přesné. |
| Supremum | `indices` obsahuje reálné obrazy hodnot `K`. `Kmax` je `sSup`. `indices_bounded` odvozuje horní závoru $(3^{\lceil D\rceil_++2})^{13}$ pomocí `pow_conv` a `uniform_star`, nezávisle na novém horním odhadu. |
| Neprázdnost a maximum pro $D\ge9$ | `real_witnesses` dává přípustné $m>1$ nad každou mezí. `attained_max` hledá největší realizovanou celočíselnou hodnotu v omezeném intervalu. Proto je supremum dosažené i při vynechání $m=1$. |

## Obecná rodina a pořadí kvantifikátorů

Označme $R(q;L)=\sum_{j=0}^{q-1}3^{jL}$, $Q_k=\prod_{i=1}^kq_i$, $h=nQ_r$, $U=(3^n-1)/2$. Pro $r\ge2$ a libovolná kladná celá $n,q_1,\ldots,q_r$ klademe

$$
c_1=2R(q_1;n),\qquad c_k=R(q_k;nQ_{k-1})\quad(k>1),\qquad
a_k=3^{\ell_k}+c_k.
$$

Symbol $s$ značí součet trojkových číslic. Píšeme $\sigma_k=s(c_k)$, $A_J=\prod_{k\in J}a_k$, $\sigma(J)=\sum_{k\in J}\sigma_k$ a $A=A_{[r]}$. Věta R zaručuje existenci úrovní a pevných $b>0,k_0\ge0$, pro něž $3^h b=AU+1$ a pro **všechna** $k\ge k_0$ platí

$$
N=3^k A+b,\qquad K(N)\ge h,\qquad
\delta_{\mathrm{st}}(N)\le 2q_1+\sum_{j=2}^r q_j+n+1.
$$

V [Family.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Family.lean) má `theorem_R` argumenty `n`, `m` pro $q_1$ a `qs : List Nat` pro $(q_2,\ldots,q_r)$. Neprázdnost `qs` odpovídá přesně $r\ge2$. Jedničky jsou povolené na všech pozicích. `Ev` znamená existenci jednoho prahu pro všechny větší indexy. `R_at` dokazuje závěr pro každou hlavu splňující potřebné odhady. `choose_levels` jejich současnou splnitelnost dokazuje. `real_R` dává týž rozpočet v reálném tvaru.

### Semínka a dělení indexů

Všechny další odkazy na aritmetickou část míří do [Atlas2/Exponential](../../lean/IntegerComplexity/Atlas2/Exponential).

- [Core.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Core.lean) řadí `Seed` podle klesající úrovně. `Part l p q` rozděluje **výskyty** v seznamu `l` na dvě podposloupnosti. V každém kroku lze vybrat libovolnou podmnožinu zbývajících indexů. Není zapotřebí předpokládat nesoudělnost různých semínek ani různost všech podsoučinů.
- [Constants.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Constants.lean) dokazuje `lemma_R` o ciferné váze násobků. Pro kladný násobek $x$ konstanty $c=aR(q;L)$, $a\in\{1,2\}$, se horní část nad $qL$ číslicemi opakovaně přičítá ke spodní. Výsledek klesá, dokud je aspoň $3^{qL}$, zachovává dělitelnost $c$ a nezvyšuje $s$. Zbude $R(q;L)\,ad$ s $0<ad<3^L$. Oddělené bloky dávají váhu $q\,s(ad)$, u dvojnásobku je $s(2d)\ge2$. Tím je pro každé užité semínko dokázána položka `Seed.minimum`, tedy $s(ct)\ge s(c)$ pro $t>0$.
- `constants_spec` dokazuje délku seznamu, $U\prod c_i+1=3^h$, $\sum_i\sigma_i=2q_1+\sum_{i>1}q_i$, kladnost $h$ a potřebné vlastnosti všech konstant včetně $3\nmid c_i$. `loss` je $d(\varnothing)=0$ a pro neprázdné $J$ je $d(J)=\sum_{i\in J,\ i\ne\min J}\sigma_i$. Při klesajícím uložení se vynechává poslední výskyt. `loss_append` tedy dává $d([r])=\sum_{i>1}q_i$.

## Ciferná nerovnost (N) a oprava koncového kroku

Nechť $R_1,\ldots,R_p$ jsou po sobě odebrané neprázdné skupiny a $R_{p+1}$ je zbytek, případně prázdný. Píšeme $P_t=\bigcup_{j\le t}R_j$, $S_t=[r]\setminus P_t$ a $P_0=\varnothing$. Rekurence má $D_0=-1$, $D_t>0$ pro $1\le t\le p+1$, $D_{p+1}=U$ a

$$
X_t=3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1},\qquad i_{t-1}\ge1,\quad T_t\ge0.
$$

Při rozestupu níže platí pro libovolné pořadí a $r\ge2$

$$
\boxed{\displaystyle
\sum_{t=1}^{p+1}s(T_t)\ \ge\ n+2+\sum_{t=1}^{p+1}d(R_t)}. \tag{N}
$$

**Obě sumy končí v $p+1$.** Je-li $R_{p+1}=\varnothing$, pak $A_{R_{p+1}}=1$ a $d(R_{p+1})=0$, avšak $X_{p+1}=U-D_p$ může být nenulové. V cestě se proto započte i $s(y_p)$. Toto je opravené čtení R-0390 a R-0398 podle oponentury. Varianta s vynecháním poslední ceny by byla chybná i při libovolně velkých rozestupech.

| Formální rozhraní | Význam |
|---|---|
| [Recurrence.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Recurrence.lean), `DChain l d U c f` | Úsek rekurence s počáteční hodnotou $D_{\rm prev}=d-1$, koncovou hodnotou $U$, celkovou cenou $c$ a součtem ztrát $f$. V Leanu je rovnice $3^iT+d=A_R D+1$, takže i začátek $d=0$ reprezentuje přesně $D_0=-1$. |
| `DChain.peel` a `DChain.last` | Každé odloupnutí odebere neprázdnou skupinu. `last` provede poslední krok i pro prázdný seznam. Zahrnut je také případ $p=0$. Není potřebná monotónnost exponentů $i_t$. |
| `N_recurrence` | Přímý výrok (N) s `DChain l 0 U c f` a závěrem `s U+2+f ≤ c`. Zde $s(U)=n$. |
| [Chain.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Chain.lean), `Flow l y c f` | Rozvinutý součet s hodnotou $y$. Každé `put` přičte $X+A_R y'$ v hodnotě, $s(X)$ v ceně a $d(R)$ ve ztrátě. `done` vyjadřuje konec za všemi kroky. `DChain.fold` dává $y+d=A_l U+1$ se zachováním obou součtů, protože $s(3^iT)=s(T)$. |
| [Paper.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Paper.lean), `theorem_N` | Obecnější tvar pro libovolný rozvinutý zbytek. Používá pouze $3\mid X_1$, $X_1+A_{R_1}y=AU+1$ a nezápornost dalších $X_t$. Odtud vznikne $D_1>0$, protože $y\ge A_{S_1}U$ by vynutilo $X_1=1$ nebo zápornou hodnotu. Další kladné rozdíly vznikají v indukci. |

V [Regression.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Regression.lean) věty `final_step_regression` a `final_step_chain` přímo realizují [příklad z oponentury](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COUNTEREXAMPLES.md). Pro $n=3$, $q=(1,1)$, $i\ge2$ a $j\ge i+2$ je $A=(3^j+1)(3^i+2)$, $U=13$. Odebereme obě semínka, $D_1=1$ a $D_2=13$. Platí $X_1=A+1$, $X_2=12$ a $X_1+AX_2=13A+1$. Oba členy jsou dělitelné třemi. Při vynechání posledního kroku by vyšlo $5<6$, úplný součet je $5+2=7$. Jde o větu pro proměnné úrovně, takže lze vybrat i úrovně splňující požadované rozestupy.

## Věta Z, přenosy a výpůjčky

Pro mez ceny $C\ge1$ definujeme stejné parametry jako v ZAROVNANI.md. Písmeno $C$ v tomto odstavci označuje rozpočet, funkce složitosti zde nevystupuje.

$$
\begin{aligned}
M&=2^rC,\qquad B=2M(h+1),\\
v&=\left\lceil(C+B)/2\right\rceil+2+M\big(h+2+\lceil\log_3 M\rceil\big),\\
w_*&=h+n+v+r(h+v)+n,\\
\Gamma_0(C)&=w_*+2h+3v+\lceil\log_3(r+1)\rceil+4.
\end{aligned}
$$

`paperPad` je $v=\delta_1$, `starWidth` je $w_*$, `gamma` je $\Gamma_0(C)$. Pro kladné celé $m$ vyjadřuje `len3 (m-1)` přesně $\lceil\log_3 m\rceil$ včetně $m=1$. Podmínka `Separated (gamma …) l` vyžaduje $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma_0(C)$ pro všechna $k$. `spacing_regression` kontroluje tři hodnoty prahu 1001, 5107 a 41128 přímo v jádře.

`Z_recurrence` platí při každém řezu za krokem $t$ od 1 až po $p+1$. Počáteční úsek s koncem $D_t$ a koncový úsek se začátkem $D_t$ jsou zadány jako dva úseky rekurence. Poslední řez má nulový další počet kroků a $D_t=U$. `Z_cut` vyjadřuje totéž pro rozvinuté úseky. `Windows v w_* S_t D_t` znamená

$$
D_t=\sum_{J\subseteq S_t}3^{b_J}u_J,\qquad
0\le u_J<3^{w_*},\qquad
b_\varnothing=0,\qquad b_J=\ell(J)-v\quad(J\ne\varnothing).
$$

Rekurzivní rozklad podle největšího zbývajícího indexu má pro každý index dvě větve. Horní větev v `Windows` posune první vybraný index o $-v$ a dále používá `Clean` bez dalšího odečítání. Dolní větev pokračuje v `Windows`. Větev bez vybraného indexu má bázi nula. Tím vznikne právě uvedená suma v původních souřadnicích.

### Postup důkazu v Leanu

1. **Rovnováha v řezu.** Položme $P=P_t$, $S=S_t$, $D=D_t$, $Z=A_PD+1$ a označme rozvinutý suffix $Y$. Potom $Y+D=A_SU$ a $Z+A_PY=AU+1=\Omega$. Ekvivalentní globální identita je $\sum_t A_{P_{t-1}}X_t=\Omega$. Důkaz používá nezáporná celá čísla a rovnosti se sčítáním.
2. **Cena jednoho sčítance a jeho doplňku.** `term_weight` rozvine součin semínek. Pro $F_0=2^r\,2\,\mathrm{len}_3(\prod_i c_i)$ dostaneme $s(A_P)\le F_0$ a pro $3\nmid A_P$ také $1+s(A_P-1)\le F_0$ (`prefix_sub`). `Flow.weight` omezuje váhu součinu prefixu a rozvinutého suffixu pomocí jeho ceny. `paper_layout` mimo jiné dokazuje $F_0C<2v$. Chceme-li izolovat z dalšího kroku samotné $X$, zapíšeme $\Omega=X+((A_P-1)X+Z+A_{P\cup R}Y')$. U obou sčítanců dohromady zůstává součet vah menší než $2v$.
3. **Vyloučení přenosu přes konkrétní řez.** V [Windows.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Windows.lean) dokazuje `no_carry`, že je-li $x+y=3^k(3^v i)+j$ s $j<3^k$ a $s(x)+s(y)<2v$, tak součet spodních zbytků je přesně $j$. Při přenosu by horní podíly měly součet $3^v i-1$ s alespoň $v$ koncovými dvojkami. [Digits.lean](../../lean/IntegerComplexity/Atlas/Digits.lean), `borrow`, převádí tuto výpůjčku na spor s rozpočtem. `addend` řeže rekurzivně. `Layout.aligned` dává okna pro $3^v X$ a $3^v Z$. Přenosy uvnitř oken zůstávají povolené.
4. **Zpětný krok bez předpokladu o výpůjčkách.** Označme $E=A_R D_{t+1}=X+D$. Po společném škálování $3^v$ se v `back_step` využije rovnost $A_P X+Z=A_P E+1$. `compare_windows` pro index prefixu porovná vyšší kopii, v níž se původní jednotka nevyskytuje. Pro zbývající indexy porovná obě části. V každém řezu se před použitím jednoznačnosti dělení dokazuje přísná mez na dolní část. Výsledkem je nezáporný rozklad rozdílu v požadovaných oknech, včetně okna prázdné množiny. `unshift` odstraní společné škálování.
5. **Teleskopický odhad.** `theorem_Z` současně dává $s(U)+\sigma(S)\le c+s(D)$ pro zbytek ceny $c$. V [Weight.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Weight.lean) dává `gain` pro kladný čistý argument rozdělením bloků přírůstek nejméně $\sigma(R)$. První krok obsahuje navíc jednotku. `gain_one` dává aspoň $s(D_1)+1$ a `gain_many` pro první skupinu velikosti aspoň dvě přidá i $\sigma(R_1)$. Při jednoprvkové první skupině má zbytek díky $r\ge2$ kladnou rezervu (`Flow.slack`). V opačném případě ji má první skupina (`loss_lt`).
6. **Uzavření rozpočtu.** Kdyby (N) selhala, byla by celková cena nejvýše $s(U)+1+d([r])$ díky `Part.losses` a `Flow.losses`. Tím je splněn předpoklad levného řetězce právě pro $C_0=n+1+\sum_{k\ge2}\sigma_k$. Krok 5 vede ke sporu. `theorem_N_at` a `theorem_N` proto nevyžadují žádný předpoklad levnosti.

Tento postup využívá přímo odhady součtu vah v řezu. Samostatnou atomovou konstrukci shluků z ručního důkazu lze vynechat. Rozestupy a závěrečná šířka zůstávají stejné.

## Od ciferné nerovnosti k délce stabilizace

### Lemma P

Definujme $\Lambda_S=\sum_{i\in S}C_*(a_i)$ a $H=n+2+\sigma([r])$. Z [Factors.lean](../../lean/IntegerComplexity/Atlas/Factors.lean), `seed`, plyne pro každou dost velkou novou úroveň $C(a_i)=C_*(a_i)=3\ell_i+\sigma_i$ a mezera pro rozklady jednoho semínka. Pro zvolené úrovně tedy `priceSum` vyjadřuje přesně $\Lambda_S=3\ell(S)+\sigma(S)$.

[Heads.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Heads.lean) balí dva závěry do struktury `Head H S`.

1. `lower` vyjadřuje $\Lambda_S\le C_*(A_S)+d(S)$.
2. `cheap` říká, že každý rozklad $A_S=uv$, $u,v>1$, s $C_*(u)+C_*(v)+d(S)\le\Lambda_S+H$ pochází z rozdělení indexů **uvnitř** $S$. To je kontrapozice požadované ostré mezery pro ostatní rozklady.

`Ready H l` vyžaduje obě části pro všechny podseznamy. Prázdný případ je dokázán zvlášť. V `Head.insert` pro rozklad s menším činitelem $u$ na nové úrovni $k$ a starým podproduktem $B$ dá `sep_mul` dělitelnost $u\mid 3^kB$. Protože $3\nmid u$, `cancel3` dá $B=ui$. Větší činitel je $(3^k+c)i$. `stable_bound` pro všechna $1\le i\le B$ vrací dolní mez $3k+C_*(i)$. Rozklad tak přejde na menší podprodukt, případ $i=1$ je zahrnut v `Head.factor`.

`finite_sublists` sjednotí konečně mnoho prahů. `lemma_P` proto dovoluje po volbě nižších úrovní vybrat každou další dost velkou úroveň jedním prahem pro všechny podprodukty. Pro separaci se používá bezpečný rozpočet `priceSum t + H`, který může být větší než rozpočet z ručního důkazu. Potřebná tvrzení jsou existenční. Volba podle `seed` a `choose_levels` nedává tvrzení o nejmenší možné úrovni. U konkrétní zvolené hlavy je dokázáno i $C(A)\le\Lambda_{[r]}$.

### Lemma F

[Paths.lean](../../lean/IntegerComplexity/Atlas2/Exponential/Paths.lean) používá existující minimum `F` přes cesty `Path`. `Route.peel` je přechod $x=T+3^v A_R y$ s $R\ne\varnothing$ a $y>0$. `Route.last` započte celý zbytek. `CC l x g` vyžaduje pro každou takovou cestu $c\ge g+f$, kde $c$ je součet ciferných cen a $f$ součet ztrát.

`path_or_route` postupuje indukcí podle skutečné cesty z hlavy $A_S$. Jestliže $x=T+3^w y$ a cesta z posunu $y$ stojí $z$, nastane jedna ze dvou možností

$$
\Lambda_S+H\le s(T)+z+\sigma(S)
\quad\text{nebo}\quad
\exists\,\mathrm{Route}(S,x,c,f),\ \Lambda_S+c\le s(T)+z+f.
$$

Konec použije dolní odhad P, součet subaditivitu a $s(t)\le C(t)$. U násobení činitelem 1 se mění jen exponent. Pro ostatní násobení buď vystačí samotná mezera, nebo `Head.factor` dovolí odloupnout příslušnou skupinu včetně možnosti vyčerpat celou hlavu. Na optimální cestě s $T=w=0$, při $H\ge g+\sigma([r])$ a `CC`, dávají obě větve `lemma_F`, tedy $F(A,x)\ge\Lambda_{[r]}+g$.

### Věta R a R-0399

`residue` a `wrap` konstruují společné $b$ z $U\prod c_i+1=3^h$ a $\ell_i\ge h$. Pro $j<h$ platí $3^{h-j}(3^j b)=AU+1$. `Route.flow` a `Flow.scale` převádějí příslušné cesty na rozvinuté řetězce se stejnou cifernou cenou. V `below_wrap` se použije `theorem_N` pro první člen dělitelný třemi. Tím je `CC` dokázáno pro $g=n+2$, včetně cest bez odloupnutí. Pro $j=h$ použijeme `wrap_upper` z [Quadratic.lean](../../lean/IntegerComplexity/Atlas2/Quadratic.lean). Výsledná přísná mezera je

$$
F(A,3^j b)\ge\Lambda_{[r]}+n+2\quad(j<h),\qquad
F(A,3^h b)\le\Lambda_{[r]}+n+1.
$$

Podle `trajectory` z [Affine.lean](../../lean/IntegerComplexity/Atlas/Affine.lean) platí za jedním prahem pro $k$ současně pro všechna $j$ rovnost $L_j(3^k A+b)=3k+F(A,3^j b)$. Žádný $j<h$ tedy nemůže být prvním minimem. Pro horní odhad $C_*(N)$ stačí hodnota v $h$. Nerovnost $A\ge3^{\ell([r])}$ pak dá v `columns` celočíselnou verzi odhadu defektu. Není zapotřebí předpokládat stabilitu v samotném kroku $h$.

`exponential_family` volí $n=3$, $q_1=1$ a seznam `List.replicate (r-1) 3`. Dostává pro každé $r\ge2$ a každé $X\in\mathbb N$ svědka $N\ge X$, $N>1$, s $K(N)\ge3^r$ a $\delta_{\mathrm{st}}(N)\le3r+3$. Pro reálné $D\ge9$ nyní

$$
r=\lfloor D/3\rfloor-1\ge2,\qquad
3r+3=3\lfloor D/3\rfloor\le D.
$$

Přirozená podlaha a přirozené odčítání v `R0399` jsou proto na celém oboru přesné. Včetně bodu $D=9$ dává `real_witnesses` libovolně velká přípustná čísla. Omezenost `indices` opravňuje použití `le_csSup`. `continuous_lower` navíc dokazuje korektní hladký odhad $2^{(D/3-2)\log_2 3}\le K_{\max}(D)$. Z podlahy se pro reálné $D$ nepřebírá dřívější desetinná aproximace.

## Co z výsledku neplyne

Pro R-0399 nezůstává otevřeno žádné pomocné tvrzení. Podmínka rozestupu v (N) je součástí doložené varianty N* a důkaz sám konstruuje úrovně, kde platí. Bez této podmínky se zde obecná (N) netvrdí. Samostatné silnější mezivýroky o počtech uzlů z jiných postupů v T0049 nejsou předpoklady důkazu. Výsledek neurčuje skutečnou exponenciální bázi, existenci její limity, přesnou hodnotu defektu svědků ani optimální velikost svědků.
