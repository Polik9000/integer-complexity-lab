# Dossier for independent mathematical review

**Prescribing Drop Patterns in Integer Complexity Under Multiplication by Three**

Working manuscript, 21 December 2026. Authorship is undecided. No human review outcome has been recorded here.

The [two-page brief](BRIEF.pdf) gives a first orientation. The [16-page paper](../manuscript/main.pdf) is designed to be read on its own. For a first assessment one may read it before consulting the [proof comparison](../PROOF-CHANGES.md) or the [checklist](CHECKLIST.md). The [primary-source notes](../PRIORITY.md) and [AI disclosure](../AI-USE.md) describe scope and provenance. The source of every assertion needed for the proof is within the paper.

## The claim to test

The cost $C(n)$ counts leaves in a formula built from 1, addition and multiplication. Given a finitely supported sequence of nonnegative integers $(d_j)_{j\ge1}$, the manuscript claims the existence of positive integers $a,b,k_0$ with $3\nmid b$ such that

$$
\forall k\ge k_0\quad\forall j\ge1\qquad
C(3^{j-1}(a3^k+b))+3-C(3^j(a3^k+b))=d_j.
$$

The quantifier over $j$ includes indices arbitrarily far beyond the last specified positive drop, also when $j$ grows with $k$. The family is fixed once the pattern is fixed. The initial complexity is unspecified. The converse is elementary stabilization. The domain includes 1.

Please distinguish four judgments.

1. Does the complete analytic argument establish this assertion, including the zero sequence?
2. Independently of the many-drop construction, does Proposition 4.3 realize any one positive saving at any positive index with exactly zero drops elsewhere? This alone would imply every positive pair of stabilization index and total saving.
3. How much of the argument, or of its conclusion, follows from earlier work? In particular, is the announced affine paper accessible in a form that permits direct comparison?
4. Does the [formal target](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/audit/F5Audit/Target.lean) capture the mathematical claim? Which quantitative arguments still need direct review?

## Reading map

| Pages | Result | What the next step needs |
|---|---|---|
| 1–2 | Theorem 1.1, Corollary 1.2, context | The two statistics in (3). The corollary can be read after §7.3. |
| 3–4 | Lemmas 2.1–2.2 | A stable digit bound and a uniform first minimum depending only on defect. |
| 5–6 | Lemma 3.1, Proposition 3.2, Corollary 3.3 | Separation for tight products and bounded stable excess, all final operations for positive offset, and the simultaneous identity (11). |
| 6–8 | Lemmas 4.1–4.2, Proposition 4.3 | Path costs, large excess for initial coefficients and its propagation. The single-drop proof needs the initial coefficients only. |
| 8–10 | Lemma 5.1 | The exact lower bound matching the two constructions, with ordinary costs in the inner minimum. |
| 10–11 | Lemma 6.1 and conditional induction | Forced record times and adjusted sizes. This step assumes that (15) and (23) can be met. |
| 11–13 | Lemma 7.1 and §7.3 | Existence in the order of quantifiers used by the induction. This discharges the assumptions. |
| 13–14 | Example 7.2, Corollary 8.1 and open questions | Illustration and a separate elementary arithmetic consequence of the fixed family. |
| 15–16 | §9, provenance and references | Formal scope, reproducibility, attribution and sources. |

The argument for (2) uses no classification of small defects, no external polynomial theorem, no computed table and no hypothesis about primes. The published results in §1.1 and the comparison following Lemma 2.2 concern context. A mistake in these comparisons would require correction even if the internal proof survived.

## Places most sensitive to an error

For a focused review, start with §5, especially the forced quotient and the charge for all preceding subtractions. Next test the positional induction in §7.2, separation and the single threshold in §3, and the first-attainment bound in §2. For a first reading independent of prior verdicts, leave the [review response](../REVIEW-RESPONSE.md) until after these checks.

### 1. Controlling infinitely many steps

At first attainment with $K>0$, exposing a tight factor 3 is impossible for $3^K n>3$. Terminal factors may still have nonzero valuation. Both the count of such factors and their individual valuations must be bounded. In Corollary 3.3, try choosing $j$ after $k$. A fixed-$j$ proof alone would fail. Verify that comparing two columns at one suitable exponent yields equality between constants independent of that exponent. The moving square on p. 6 illustrates why no free variation of $b$ is allowed.

### 2. Exhausting optimal operations

In Lemma 3.1 test carries in the product and equal factors. The argument must control both the span of a shifted copy of the smaller factor and the travel of each unit through all carries. The low initial units must total exactly $b$. For the transfer of $\gamma$, one needs the stable-excess version even for products far from ordinary optimality. Check that the proof does not switch kinds of defect mid-inequality. Only a fixed finite set of quotient offsets enters the transfer.

### 3. Eliminating cheaper paths

Check that the path defined on p. 6 ends at offset zero and that its minimum agrees with (10). Recover the offset from every prefix preceding the first non-pure multiplier. The exponent in the state just before taking that multiplier is $r-v$. At (18) allow multiple subtractions, intervening divisions, repeated exponents, no pure divisions, and positive $v$. An empty collection of subtractions must be excluded before bounding its sum. Check the two expressions for $w$, the strict complement inequality for odd $WS$, and the use of $t<a$. In the branch $z>0$, derive $0<w<3^u$ before adding the weights of the two blocks $(t-1)3^u$ and $3^u-w$. Once $y=3^u$ is forced, the largest Horner exponent is at most $r-v$. Charging $3r$ instead would lose the cancellation and would leave the wrong cost in (16).

### 4. Making the backward plan realizable

A drop of size $3q$ at distance $q$ would produce a tie in ordinary cost. Check strictness for each pair immediately before inheritance. Track the list of the current stage, including its intervening zeros. In the digit induction check both extremes $h_i=1$ and $Q_i=1$, and the double carry for adjustment 8. Earlier copies and earlier unshifted units must be treated separately. In $[Q_0,P-J_i)$ the expected positions are exactly $z_\lambda-(J_i-J_{\lambda-1})$. Include the case of adjacent target drops. The stability thresholds for $t_i$ must be taken over the finitely many possible low parts before $m$ is fixed. The next size requirement may be imposed on the current exponent, but the next insertion threshold depends on data still to be constructed.

**Consequence of a local failure.** An error confined to the digit induction, transfer of the margin, record rule or insertion may leave Proposition 4.3 intact. A failure of the initial stable family, separation or simultaneous cost identity requires rechecking both routes. A flaw in Corollary 8.1 alone does not affect realization.

## Prior work to compare

The published question is Altman, *Integers* 18 (2018), A45, Question 2, p. 10. The preprint uses Question 2.5. The three parts concern density, upper bounds and unboundedness, respectively. Corollary 1.2 answers the third part even on one input for both large values. The direct bound in §2 is coarse. No density conclusion follows.

For the comparison with Altman and Arias de Reyna use Corollaries 5.4 and 5.5 of the cited v6. Test the deduction in §1.1 on $x>1$ with $\Delta(x)=0$ and with $\Delta(x)=1$. This application needs a witness. Whether an earlier theorem already produces the witness is a different question. The announced *The Complexity of* $q3^k+r$ could bear on much more than the example with $q=73,r=79$. A separate text was not available for comparison. No assertion of historical priority is requested on the strength of a negative search.

## A separate review of the machine-checked proof

The [map and reproduction instructions](../FORMALIZATION.md) compare the paper against the pinned declarations. The reference targets are the actual formula trees and attained minima. Check first that the four clauses prevent a vacuous formulation and that the family is chosen before both universal indices. Then inspect the correspondence of integer differences to the additive equation in naturals. The independent F5 target uses the F3 construction in its proof.

For a concrete stress test, compare the ordinary record in (16) with the aggregated bound in the Lean predicate `Full`. The formal remainder is the paper's $3^r w$. A formal proof of the common threshold leaves the specific bound in (7) and the finite minimum in (11) to the human reader. Likewise the §7.2 interval argument needs a direct reading even though the formal construction establishes the conclusion. Separate the kernel, exporter, external tools and statement fingerprint in any assessment of trust.

## Finite cross-checks during drafting

These checks test examples, signs and indices. They cannot establish an eventual price, a value of $\gamma$, a sufficient numerical threshold or the theorem. The following gives reproducible instructions.

* **Small costs.** Set $C(1)=1$. In order up to 321 take the minimum over every $C(x)+C(n-x)$ for $1\le x\le\lfloor n/2\rfloor$ and every $C(d)+C(n/d)$ for divisors $2\le d\le\lfloor\sqrt n\rfloor$. This gives 16 at 107 and 18 at 321. No pruning by defect was used.
* **One drop.** At $\ell=17$, the ternary digits give $s(116)=6$, $s(3^{17}+116)=7$ and $s((3^{17}+117)/9)=4$. This checks the constants 10 and 8 of Example 4.4 by formal substitution only. The example itself requires sufficiently large $\ell$ and then sufficiently large $k$.
* **Records.** For all 1,024 tuples in $\{0,1,2,3\}^5$, compute reversed pairs from positive indices. At each stage compute ordinary costs relative to the starting value from the old cumulative savings, then take running minima directly. All final differences matched, with zero padding to length five. A compact reproduction is below.
* **Actual digits.** Use the three targets $(0,1,0,0,4)$, $(1)$, $(2,1,3)$, each with $m=90,91,92$. Take $\ell=P+m+1$ and $k_i$ equal to the larger of $P+J+1$ and the ternary length of $b_i$. Compute $a_i,b_i$ directly as integers. Extract digits by repeated division by three. All nine cases satisfied (27), exact divisibility in (28), the vacant position at $z_i$, the specified low block, both weights, the carry count from the change in weight and (23) with the symbolic cost $3z_i+s(\rho_i)$. For the first target at $m=90$ the two rows $(S_i,W_i,\varepsilon_i,z_i)$ were $(102,206,2,27)$ and $(205,411,1,62)$. These test exponents were chosen for digit separation only.

~~~python
from itertools import accumulate, product

for target in product(range(4), repeat=5):
    pairs, last = [], 0
    for j, saving in enumerate(target, 1):
        if saving:
            pairs.append((j - last, saving))
            last = j
    cumulative = [0]
    for i, (h, G) in enumerate(reversed(pairs), 1):
        g = G + 3 * (len(pairs) - i) * h
        ordinary = [3 * v - x for v, x in enumerate(cumulative)]
        cumulative = [0] * h + [g - x for x in accumulate(ordinary, min)]
        expected = sum(f + 3 * (len(pairs) - i) * q for q, f in pairs[-i:])
        assert cumulative[-1] == expected
    drops = [y - x for x, y in zip(cumulative, cumulative[1:])]
    assert drops + [0] * (len(target) - len(drops)) == list(target)
~~~

## Integration checks on the revised arguments

For the positional invariant use all nonzero words of length five over 0–3 with $m=90,91,92$. With the same minimal digit-separation exponents as above, all 11,520 stages passed and every correction occurred. The complement identity was checked on 98,320 triples. This independent small test needs only Python 3. It tests digit positions, not the eventual optimality of the resulting formulas.

~~~python
from itertools import product

def U(q):
    return (3**q - 1) // 2

def weight(n):
    w = 0
    while n:
        n, r = divmod(n, 3)
        w += r
    return w

def length(n):
    q = n.bit_length() * 63093 // 100000 + 1
    while 3**q <= n:
        q += 1
    while 3**(q - 1) > n:
        q -= 1
    return q

stages, corrections = 0, set()
for d in product(range(4), repeat=5):
    events, last = [], 0
    for j, g in enumerate(d, 1):
        if g:
            events.append((j - last, g))
            last = j
    if not events:
        continue
    events.reverse()
    R, J = len(events), last
    Q0 = 1 + J + 3*R
    for m in (90, 91, 92):
        P = (2**R + 2)*m
        a = 3**(P+m+1) + 3**P*U(m) + U(Q0) + 1
        W, Q, D, shift, middle = m+Q0+2, Q0, 0, 0, []
        for i, (h, G) in enumerate(events, 1):
            g = G + 3*(R-i)*h
            Q -= h+3
            x = W-D-g-2*h
            e = (2*x) % 3
            z = (x-2*e)//3
            t = 3**z + U(h) + (3**e-1)*3**(h+Q)
            b, rem = divmod(a+t, 3**h)
            assert rem == 0 and b % 3 == 2 and a//3**z % 3 == 0
            k = max(P+J+1, length(b))
            a = a*3**k + b
            shift += h
            middle = [v-h for v in middle+[z]]
            assert middle == sorted(set(middle))
            assert Q0 < middle[0] and middle[-1] < P-shift
            assert (a % 3**(P-shift))//3**Q0 == sum(3**(v-Q0) for v in middle)
            assert a % 3**Q == U(Q)+1
            W += W+1-h
            D = sum(y+3*(R-i)*x for x,y in events[:i])
            stages += 1
            corrections.add(e)
assert (stages, corrections) == (11520, {0, 1, 2})
cases = 0
for u in range(1, 9):
    for w in range(1, 3**u):
        for t in range(1, 11):
            assert weight(t*3**u-w) == weight(t-1)+2*u-weight(w-1)
            cases += 1
assert cases == 98320
~~~

G also reran the [five E tests and million-input comparison](https://github.com/Polik9000/integer-complexity-lab/blob/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis/REPRODUCE.md) at the E pin. These include 16,384 record words and 681 construction stages. The regenerated evidence matched. At the [F1 pin](https://github.com/Polik9000/integer-complexity-lab/blob/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit/checks/README.md) both C implementations produced identical bytes through $3^{18}=387420489$ with SHA-256 `2d196bed70e8ef1edda1357f3be95097f91bf22bbb7dd55eca824991d4450e0c`. All nine result sections reproduced, including 939 construction cases. Finite discrepancies with eventual prices at small exponents are expected. The section comparing affine prices includes such cases.

## Requested form of an assessment

Identify the revision and the portions actually checked. For a mathematical objection, specify the first implication that fails, the parameter ranges and the downstream statements affected. Distinguish an incorrect statement, a missing justification, a question of exposition and a priority concern. For a possible antecedent, give the version, exact theorem and a derivation with its quantifiers. Unchecked items should remain open.
