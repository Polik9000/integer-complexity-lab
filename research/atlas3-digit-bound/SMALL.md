# Completing the staircase down to zero

**Status** · `PROVEN` conditional on the `COMPUTATIONALLY VERIFIED` finite comparison in [EXP-0023](../../experiments/EXP-0023-atlas3-digit-bound/). This supplement has no role in the [universal inequality](PROOF.md). Symbols follow that proof.

For $0\le D<15e$, choose the largest $k\in\{0,1,3,7,9,11\}$ with $ke\le D$. Then

$$
\max_{\delta(n)\le D} W(n)=s(2^k)2^{-ke}.
$$

For $k>0$ the maximizers are precisely $2^k3^j$, $j\ge0$. For $k=0$ they are $3^j$ with $j\ge1$. The prices are $2k+3j$ in these ranges. For $D\ge15e$ use the main theorem. All intervals are closed at the left endpoint and open at the right.

## Reduction

Start at any candidate of weight at least the indicated record (in particular at least one), take optimal products, and apply (2) or (3) from [the proof](PROOF.md) as long as possible. Each such move strictly raises weight and lowers defect. It never has to select the empty product, which has weight one. Drop all explicit factors of 3, retaining the convention that a remaining empty product represents a positive power of three. The actual number 1 has weight $1/2$ and is never a maximizer.

Replace each small terminal sum $5\le u\le55$ by the **same value** at the possibly smaller cost
$$
l(u)=1+\lceil 3\log_3(u-1)\rceil .
$$
This relaxation follows from (1). It can only help weight and defect, and does so strictly if cost changes. Keep $(2,2)$. Every relaxed atom has positive defect. The relaxed costs need not be achieved by expressions.

There is room for at most one $F_t$ with $t\ge4$, since its defect is at least $1-3\log_3(82/81)>.96$ by $82^{75}<3\cdot81^{75}$, whereas $15e<1.62$. If one occurs then $D>.96>7e$ and the remaining product has defect less than $15e-.96<7e$. By the finite comparison below, its weight is at most $4\cdot2^{-3e}$. Including the shift gives at most
$$
(82/81)^2\cdot4\cdot 2^{-3e}<6\cdot 2^{-7e},
$$
where $(4\cdot82^2)^{1000}2^{432}<(6\cdot81^2)^{1000}$. This is strictly below the available record at $7e$. This step uses the comparison for **shift-free relaxed products** only.

## Finite comparison

In the absence of a shift enumerate unordered products of the 52 labelled atoms above, with repetitions, retaining the empty product. At value $x$ and total price $l$ retain a node exactly when
$$
3^l2^{45}<3^{30}x^3.
$$
This is the strict condition $d(x,l)<15e$. Once it fails it continues to fail in every descendant. For a retained node find the largest listed $k$ with $3^l2^{3k}\ge3^{2k}x^3$. Except for $(2^k,2k)$, verify
$$
(s(x)2^{2k})^{1000}x^b
<
(s(2^k)2^l)^{1000}(2^k)^b,\quad
b=\begin{cases}1893&x\ge 2^k,\\1892&x<2^k.\end{cases}
$$
This bounds the ratio of weights in the unfavorable direction. The same test proves that the six proposed records and the next one at $15e$ are strictly increasing. All comparisons resolved without ties outside the claimed pairs.

| Range of $d/e$ | Relaxed multisets | Winning value before shifting | Digit sum |
|---|---:|---:|---:|
| $[0,1)$ | 1 | 1 | 1 |
| $[1,3)$ | 2 | 2 | 2 |
| $[3,7)$ | 8 | 8 | 4 |
| $[7,9)$ | 10 | 128 | 6 |
| $[9,11)$ | 30 | 512 | 8 |
| $[11,15)$ | 155 | 2048 | 10 |

The [206 rows](../../experiments/EXP-0023-atlas3-digit-bound/short.csv) count multisets, including different factorizations with the same value. [The second implementation](../../experiments/EXP-0023-atlas3-digit-bound/cross.py) generates multisets with at most four non-two factors (each costs more than $.39$ defect by (1), or by direct cubing) and at most fourteen twos. It compares all rows including multiplicity and uses a separate dyadic test for the weight. The [first implementation](../../experiments/EXP-0023-atlas3-digit-bound/check_bounds.py) recurses without those count bounds.

The record function is nondecreasing. All strict reductions exclude equality for the original candidate. For each listed winner, the expression with $2k+3j$ ones has the displayed weight at that cost. A lower price would contradict the upper bound at the same cap. This proves attainment and the claimed equality cases, including all positive shifts of the empty product.
