# Proof dependencies and choices

The numbering below refers to [the unified proof](PROOF.md). See [INPUTS](INPUTS.md) for immutable sources. The labels A–E for theorems inside C differ from the letters for research stages. In particular theorem B is a quantitative number-theoretic result. Atlas B is a data audit.

## What survives if a later lemma fails?

| Conclusion | Sufficient earlier material | Independence |
|---|---|---|
| Necessity, stabilization, relation to $K,\Delta$ | §1 | Classical elementary argument |
| Uniform first attainment | §2, including the digit bound | No affine recurrence |
| A, including ties and the stable minimum | §§1–3 | No classifications or database |
| Stability and arbitrarily costly proper stable splits of $3^\ell+c$ when $3\nmid c$ | A at coefficient 1 and separation with each fixed excess | No induction over successive coefficients |
| One exact event at any time, all positive pairs, simultaneous unboundedness | §§1–3, (1), (3), §5 | No (2), (4), digit construction of §8 or prime counting |
| Quantitative B | Ordinary A, first-attainment bound, elementary digit moments and prime number theorem | No (2)–(8), no stable prime premise |
| Insertion (4) | A, uniformity, (1), hypotheses in §6 | No requirement that the coefficient itself be stable |
| All profiles | (1)–(4), ordinary records in §7, two inductions in §8 | §5 is optional |
| Arbitrarily many prime factors | Final fixed family and elementary periodicity | Infinitely many arbitrary witnesses alone would not suffice |
| Exact adjacent differences | A just at 1 and 2, or (1) and (3) | No insertion or prime counting |
| Divisor closure counts | Independent finite DP and enumeration | No arrow to A or E |

The separate D2 proof of simultaneous unboundedness has the same mathematical core as C, PATTERNS §2. It bypasses the multistep argument. Both share separation, the lower path prices and the uniform stable conclusion of A. Counting their verdicts as independent mathematical premises would double-count the same argument. Even the weaker assertion about arbitrarily late first savings needs only finitely many early ordinary prices and a saving construction. To certify **exactly one** drop forever requires the additional lower bound at every later shift.

## Comparing proofs of A

1. **C and D1.** With $M'$ unit monomials as an upper bound and $A_0=\lfloor\log_3 a\rfloor$, $L=\lfloor\log_3 b\rfloor$, one can impose $k-M'>2L$ and $2(k-M'-L)>k+A_0$. Initial product exponents avoid the open middle gap. Pair the highest position of each factor with the other's lowest. If both pairs were low, the maximum would be at most $2L$. If both were high the maximum would exceed $k+A_0$. One factor therefore lies wholly in positions $0,\ldots,L$. Its translates cannot cross the gap.
2. **D2, selected in §3.** A translate of the smaller factor has span at most half the log of the target. The one strict width comparison excludes a crossing, also when the factors coincide. Counting carries once suffices. This eliminates the four extremal positions, a case split and the need to identify the smaller operand afterwards.
3. **D3, using bounded-defect coverings.** A covering bounds ternary weight by the maximum sum of coefficient weights, also for the restricted cost since $C\le I$, and for stable costs by applying it at an attaining multiple. On an infinite sequence of exceptions fix the factor weights by passing to a subsequence. For each of finitely many unit positions pass again so it is fixed or tends to infinity. For each product position $z$ make $z-k$ constant or tending to $-\infty$ (it is bounded above). The terms at fixed $z$ sum to $b$ by reduction modulo every fixed power of 3. Those at fixed $z-k$ sum to $a3^k$ by division and a limit. Positivity excludes intermediate terms. Both factors have a fixed position as $b>0$. A diverging position in either must therefore be $k+O(1)$ by pairing with a fixed one. Two such factors are impossible. The fixed factor divides both parts. This works and explains why A is close to the older literature. It costs a covering theorem and provides no comparable direct cutoff.

The selected proof handles every near-minimal stable split with **fixed** slack, even if the corresponding ordinary product costs more than the ordinary optimum. Merely knowing one eventually optimal formula would leave the later $\gamma$ argument unsupported.

## Sufficient thresholds and bookkeeping

* At bounded defect $D$, §2 sharpens the $B+M+1$ per-factor allowance in C and D1 to $B+\lfloor M/2\rfloor$. The old bound is valid. The special first minimum $3^K n=3$ is covered separately. See [the question analysis](ALTMAN-QUESTION.md) for bounds depending on $n$ alone.
* For A the separation cutoff alone only restricts the top split. Take all child cutoffs in the recursion, restoring $r$ for the child of a product $3^r u$. To reach all outer shifts use the maximum over columns through $V$ after decreasing each column cutoff by its index. The extension to the infinite tail in §3 proves an identity of the eventual offsets themselves. An alternative for (4) is to compare finitely many columns through $\max(V,h+K(a))$ and use constancy on both sides.
* For (2) take separation with the prescribed excess and the stable cutoffs at the parent and each possible smaller divisor's quotient. For (3) the separation inequality alone excludes every split within the chosen excess once $3\nmid c$.
* For (4), D1's $B_1=\lceil 3^{S/3}\rceil$, $J=\lceil\log_3 B_1\rceil$ and $a>\max(B_1,t3^{J+\lceil WS/2\rceil})$ suffice. Indeed $J=\lceil S/3\rceil$ and $t\ge1$, so these imply both size inequalities of §6. The D2 version there uses the integral $u$ for the strict final contradiction, including odd $WS$. It permits equality at the second size bound. Neither threshold is necessary.
* D2's alternative for a concrete coefficient replaces just those two size inequalities. Retain $a>t$ and require $a^3>3^{S-1}$. On a competitive path $1\le w\le 3^{(S-1)/3}<a$, so compute the quotient $y$ and remainder $w$ of $(a+t)3^u$ by $a$. Rule out each $y\ne3^u$ by $w^3>3^{S-s(y)}$ while $s(y)<S$. At $s(y)\ge S$ no prior subtraction fits. Quotients append digits and their weights diverge since $a\nmid 3^u t$ for every $u$, so the fractional expansion cannot terminate. A survivor makes this sufficient check inconclusive.
* These are existence bounds. In computations, real rounding in upward bounds can be replaced by safe rational or integer overestimates as in [ALTMAN-QUESTION](ALTMAN-QUESTION.md). Neither a smallest onset nor a practical construction for large patterns is claimed.

## Comparing the digit inductions

In C the initial low digits are all ones and later the last digit is 2. At each step complement the low $h$ digits to $3^h$ and add $0,2,5$ at position $h+Q_i$. The complement gives $h$ carries in both cases. The ternary $12$ for 5 gives two carries against the ones, though its weight is only three. Thus the original recursion must retain $S_i=W_{i-1}+1+s(r_i)-2(h_i+\epsilon_i)$, as C does. It works with $W_0=m+Q_0+1$.

The proof here starts with the same block $U_q+1$ at every stage and uses $0,2,8$. The complement is always $U_h$. The adjustment for two carries is $22$ in base three, of weight four. This gives $W_0=m+Q_0+2$ and $S_i=W_{i-1}+1-h_i$ regardless of the residue choice. It removes the initial exception and a dependence in the weight recursion. The new argument in §8 proves these changes directly. D2 tested the historical version. [E's tests](REPRODUCE.md) exercise the changed version.

The dependency order is the list, waits and planned savings, then block lengths and formal weights as functions of $m$, then one $m$ and all $t_i$, then $\ell$, then one $k_i$ at a time. At each stage the next required **size** is already a fixed number. The next **onset** is sought only once its coefficient is fixed. No future realized complexity is an input to (7). No maximum over a moving infinite family is taken. There is no need to change earlier exponents retrospectively.

For a short paper keep only ordinary complexity throughout, use the smaller-factor proof, state (4) with one sufficient threshold, and keep the streamlined digits. The one-event proof can serve as motivation or a short independent corollary. The stability bound, path lower bound, ordinary-price charge and two separate inductions cannot be replaced by finite examples. [Boundary cases](BOUNDARIES.md) explain why.
