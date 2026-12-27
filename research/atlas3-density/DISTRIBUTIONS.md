# What the marginal distributions force

Hand proof for the aggregate statements. Numerical applications are finite
[EXP-0022](../../experiments/EXP-0022-atlas3-density/) results. There are no
probabilistic independence assumptions.

## 1. Sharp bounds simultaneously at every level

On any finite population of positive integers, let $A=C(n)$ and
$B=C(3^h n)-3h$ for a common $h\ge1$. We can also use $B=C_*(n)$.
The relevant constraint is $B\le A$. Take marginal counts
$f_k=\#\{A=k\}$, $g_k=\#\{B=k\}$. Define

$$ D_k=\sum_{i\ge k}(f_i-g_i)=\#\{B<k\le A\}. $$

This uses inclusion of the upper level sets and works without pairing the
data. For the first step,
$D_{v+1}=\#\{C(3n)\le v+3\}-\#\{C(n)\le v\}$. The $v+2$ test at
[T0058](../atlas2/T0058-U-upper/README.md) is sufficient but can lose
the entire level $C(3n)=v+3$.

Let $p_k$ count strict decreases from source $k$. Then

$$ (f_k-g_k)_+\le p_k\le\min(f_k,D_k). \tag{13} $$

Both endpoint vectors are attainable by integer matchings with these
marginals and the sole constraint $B\le A$. This means sharpness at this
information level, without claiming that all matchings arise from arithmetic.

**Proof.** Process levels downwards. At level $k$ there are $D_{k+1}$ waiting
sources strictly above $k$ and $f_k$ new ones. Since $D_k\ge0$, there are
enough to fill the $g_k$ targets. Giving the new ones priority yields
$\min(f_k,g_k)$ equalities. Giving priority to waiting ones yields
$(g_k-D_{k+1})_+$ equalities. The waiting count after either choice is $D_k$.
At the bottom it vanishes. Subtraction from $f_k$ proves both extrema and
their simultaneous attainment. The construction also proves feasibility for
equal total masses with all $D_k\ge0$. $\square$

The minimum total is $\tfrac12\sum|f_k-g_k|$, the sample size times total
variation. It can exceed any single threshold bound. The sum $\sum_k D_k$
counts total saved ones, with a decrease by $d$ counted $d$ times.
The exact correction to inferring the hazard from this last statistic is

$$ D_k-p_k=\#\{A>k>B\},\qquad
 \sum_k(D_k-p_k)=\sum_n (A-B-1)_+. \tag{14} $$

Thus the upward bias of the crossing approximation has a measured total,
even when it is very uneven between levels. For a refined partition into
disjoint strata, apply (13) separately and sum. This can only tighten the
interval since fewer matchings are allowed.

## 2. Why relative defect predicts first drops

Set $\delta(n)=C(n)-3\log_3 n$. For integer $Q\ge1$ put
$k_0=\lfloor Q\delta(n)\rfloor$, $k_h=\lfloor Q\delta(3^h n)\rfloor$.
Then $k_h=k_0-Q(A-B)$. So (13) and (14) hold **within each class modulo $Q$**,
moving down in steps of $Q$. In (13) the lower hazard at a nonempty source
level is $(1-g_k/f_k)_+$. The upper hazard is the smaller of 1 and the net excess
of mass in the source upper tail over the shifted upper tail, in that class,
divided by $f_k$. In particular, in a thin high-defect tail with
$g_k\ll f_k$ a high hazard is forced. A very different pairing cannot erase it.
Near the centre $g_k$ can exceed $f_k$, so a lower bound can disappear.
The width of (13) divided by $f_k$ is at most
$\sum_{i>k,\,i\equiv k\bmod Q} f_i/f_k$, by (14) or the formula for $D_k$.

Translation of both histograms by the same number of bins simply translates
all these bounds. This makes centring natural when the two shapes approximately
translate together between scales. For example, exactly translated normalized
shapes with no mass skipping levels give identical translated hazard
curves by (14). No law of translation has been assumed or proved for integer
complexity. For real data the upper and lower bounds can test which parts of
the curve must rise regardless of such a model.

[EXP-0022](../../experiments/EXP-0022-atlas3-density/README.md) uses $Q=20$.
Write $z=(k_0-c_b)/20$ where $c_b$ is the nearest integer to the mean of
$k_0$ in the given population (half up). This differs from exact relative
defect by less than $0.075$ and uses an exact integer grid.
For $3\nmid n$ in block $b=29$, $h=1$, the percent bounds and actual values are

| $z$ | Minimum | Observed | Maximum |
|---|---:|---:|---:|
| $[-0.50,-0.25)$ | 0.00 | 0.99 | 1.31 |
| $[0,0.25)$ | 0.00 | 3.07 | 3.57 |
| $[0.50,0.75)$ | 2.99 | 8.24 | 8.92 |
| $[0.75,1)$ | 9.87 | 13.69 | 14.40 |
| $[1,1.25)$ | 18.29 | 20.90 | 21.60 |
| $[1.25,1.50)$ | 26.17 | 28.03 | 28.69 |
| $[1.50,1.75)$ | 38.61 | 39.69 | 40.28 |
| $[1.75,2)$ | 51.95 | 52.53 | 53.03 |
| $[2,2.25)$ | 64.43 | 64.73 | 65.15 |

In **every** full block $20\le b\le29$, for the six quarter-width bins
from 0.75 to 2.25, the lower bound of the next bin exceeds the upper bound
of the previous one. The smallest gap over the 50 comparisons exceeds
2.15 percentage points. The ranges were selected after inspection.
This is a finite explanation of the rise. It does not justify a Markov
model for survivors of earlier steps. The $h>1$ columns bound cumulative
drops. The first-at-$h$ columns use actual pairs and histories.

## 3. A conditional density criterion requiring only marginal counts

Use the full population $1\le n\le X$ and normalized histograms of $C(n)$
and $C(3^hn)-3h$. Let $V_X$ be the supremum of their total variation
over integer $h\ge1$, and $Q_X(m)$ the largest fraction of source values
in any $m$ consecutive integer levels. Then for every positive integer $m$,

$$ V_X\le U(X)/\lfloor X\rfloor\le 1-Q_X(m)+mV_X. \tag{15} $$

**Proof.** At every finite $h$, total variation bounds the proportion of
actual differences from below. For an upper bound each source level
contributes at most its crossing proportion, which is at most total
variation. Take the $m$ maximizing levels and count everything else as
unstable. At fixed $X$ the finite population stabilizes at a common finite
horizon. Thus the same upper bound controls all of $U(X)$. $\square$

One can replace $V_X$ throughout by the supremum of the single crossing
proportion over $h,k$ (a smaller lower bound and a sharper upper bound).
For a lower bound the horizon may be any one choice, even $h=h(X)$.
For the upper bound the supremum or a separate tail argument is essential.

If the source histograms are uniformly tight up to translation, meaning
$\lim_{m\to\infty}\liminf_{X\to\infty} Q_X(m)=1$, then (15) implies

* $d(U)=0$ iff $V_X\to0$.
* $\underline d(U)>0$ iff $\liminf_X V_X>0$.

A strict upper bound $\overline d(U)<1$ follows already if some fixed $m$
has $\liminf_X(Q_X(m)-mV_X)>0$, with no tightness assumption.
For the second equivalence use (15) on any subsequence where $V_X\to0$,
then let $m$ tend to infinity. Uniformly bounded variance of the source
histograms would suffice for the tightness hypothesis by Chebyshev.
A bounded observed spread on a finite range does not establish this.
The converse without concentration fails for abstract ordered pairs:
take $A$ uniform on $1,\ldots,n$ and $B=A-1$. Total variation is $1/n$
despite a strict decrease everywhere.

These implications isolate two distributional inputs. They do not prove
either input for unbounded integer complexity. In particular even perfect
knowledge of finitely many fixed-horizon frequencies does not discharge
the upper-bound requirement in (15).

## 4. All intermediate histograms on a fixed population

Let $f_{i,k}$ be the count at level $k$ at time $0\le i\le h$, measured on the
**same individuals** at all times. Assume equal totals and downward feasibility
for every successive pair of histograms, separately within each invariant
residue class. Write $D_{i,j,k}$ for the upper tail at time $i$ minus the upper
tail at time $j$ in that class. Let $p_{h,k}$ count individuals starting at
$k$ who have moved strictly down by time $h$. The sharp interval given the
entire series of histograms is

$$ f_{0,k}-\min_{0\le i\le h} f_{i,k}
 \ \le\ p_{h,k}\ \le\ \min(f_{0,k},D_{0,h,k}). \tag{19} $$

Both extremes can be attained simultaneously over all starting levels and
horizons, one coupling for each extreme. In particular intermediate times
improve only the lower endpoint in this model.

**Proof.** Among the $f_{0,k}$ original individuals let $S$ still be at $k$
just before the next step. There is no return after leaving. To maximize
survivors, at the new level $k$ first retain these $S$, up to the new capacity
$f_{i,k}$. Then complete the descending matching of §1. The survivor count is
$\min(S,f_{i,k})$. Iteration gives the left side.

To minimize survivors, give incoming sources from higher levels priority as
in §1. Exactly $\min(f_{i-1,k},D_{i-1,i,k})$ individuals then leave level $k$.
Choose the original survivors first among those leaving. The new survivor
count is $(S-D_{i-1,i,k})_+$, because $S\le f_{i-1,k}$. The excesses are
nonnegative and telescope. These tie choices can be made at every level at
once, as the waiting count does not depend on identities. This proves the
right side and the attainment claims. $\square$

The following are exact counts from [histories.csv](../../experiments/EXP-0022-atlas3-density/histories.csv).
Raw levels are $C(3^i n)-3i$. Fine levels use the defect grid of §2. Columns
marked "all" use all the time marginals. The last column needs the pairs.

| Block, population, $h$ | Size | Raw min, ends | Raw min, all | Fine min, ends | Fine min, all | Fine max | Observed by $h$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 29, $3\nmid n$, 1 | 357913941 | 10328143 | 10328143 | 13580389 | 13580389 | 23765881 | 22198864 |
| 29, all, 1 | 536870912 | 11245709 | 11245709 | 14754152 | 14754152 | 25959708 | 24312640 |
| 27, $3\mid n$, 2 | 44739243 | 281387 | 285746 | 440284 | 440919 | 698041 | 675637 |
| 26, $3\nmid n$, 3 | 44739243 | 1584838 | 1584838 | 2197722 | 2203029 | 3741994 | 3519542 |

For example, knowing both intermediate fine histograms in the last row
forces 5,307 more decreases than knowing only the two endpoints. The raw
histograms in that row give no such improvement. For a truncated block one
cannot use the separate scans for each $h$ in (19) without first restricting
all scans to a common population. The comparisons here use complete blocks.
