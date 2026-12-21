# What the Lean proofs establish

This is a reading guide to [§9 of the paper](manuscript/main.pdf), with a comparison against the actual Lean statements. It refers to the revisions below. It assigns no repository-wide status.

* [F3 source modules](https://github.com/Polik9000/integer-complexity-lab/tree/3d8bf168b33fd57cdf6f79aa94b84076b9866d49/lean/IntegerComplexity/Atlas) at `3d8bf168b33fd57cdf6f79aa94b84076b9866d49`. Names in the tables are in `IntegerComplexity.Atlas` unless qualified. Module names identify files ending in `.lean`.
* [F5 audit](https://github.com/Polik9000/integer-complexity-lab/tree/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit) at `9d346cb7d8ec2bba4f0563eb237d692ef7e00340`. The audit develops its own statement, relates it to F3 and derives the statement using F3. The two formulations share the proof of realization.
* [The analytic baseline](https://github.com/Polik9000/integer-complexity-lab/blob/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis/PROOF.md) is numbered differently. Here §5 is insertion, §6 is planning, §7 is the construction and §8 contains the prime-factor corollary.

## Start with the statement

Read [Target.lean](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/audit/F5Audit/Target.lean) before consulting either proof. It uses only `Init`. An `Fm` is a tree over one. Both sum and product add the two sizes. `IsCx n c` requires a witness of size exactly `c` and a bound against **every** tree of value `n`. The independent target `F5Audit.TargetE` is a conjunction.

| Clause | Mathematical test |
|---|---|
| `TargetCx` | Existence and uniqueness at every positive integer, and no tree at zero. This prevents implications about costs from being vacuous. |
| `TargetSuff` | For any integer-valued sequence with nonnegative terms from index one and eventual zeros, choose positive $a,b,k_0$ with $3\nmid b$ once. Then quantify universally over $k\ge k_0$, $j\ge1$ and both attained minima. The equality uses signed subtraction. |
| `TargetNec` | On every positive input, any sequence of true costs gives nonnegative drops and an eventual zero tail. |
| `TargetInf` | Given any lower bound $N$, a witness $n>N$ exists with $3\nmid n$ and the entire prescribed pattern. |

The unused value `d 0` can be arbitrary. It never specifies $C(n)$. In [Meaning.lean](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/audit/F5Audit/Meaning.lean), `isCx_iff` connects the two definitions on positive inputs and `drop_eq` relates the cost differences. `F5Audit.audit_E : F5Audit.TargetE` establishes all four clauses. The F3 name `TheoremE` by itself denotes the family proposition. The converse and infinitude also have their own declarations.

## Correspondence with the paper

**Exact** means that the stated mathematical conclusion, including the relevant quantifiers, is formalized. **Equivalent** marks a reformulation or a specialization of a more general lemma. **Weaker bounds** marks a proved substitute with less quantitative information. **Analytic only** marks a mathematical step or claim for which no corresponding formal proof is asserted. **Outside** concerns material outside the development. A row can cover one part of a numbered assertion. The status of a conclusion never certifies every line of its printed proof.

| Paper | Status | Module and declarations | Scope |
|---|---|---|---|
| §1, definition of $C$ | Exact | `Spec`, `optimum`, `exactC`, `complexity_iff`, `expression_min` | Uses `IntegerComplexity.Expr` with repeated leaves. |
| (1), stabilization and (4) | Equivalent | `Stable`, `scale_lb`, `price`, `L`, `anti`, `hasMin`, `attains`, `first`, `tail`, `star_scale`, `star_mul` | Natural-number normalization is justified before interpreting differences. `star` is $C_*$. |
| Theorem 1.1, necessity | Exact | `Stable`, `drops`, `actual`, `necessary` and F5 `targetNec` | Includes nonnegativity in the signed formulation. |
| Theorem 1.1, (2) | Exact | `Spec`, `Family`, `specification`, `Construction`, `theoremE`, `fixed_family`, `Results`, `tree_family` and F5 `targetSuff` | One family, one positive threshold, all exponents and all steps. |
| Theorem 1.1, infinitely many inputs | Exact | `Single`, `witnesses`, `Construction`, `characterization` and F5 `targetInf` | Arbitrarily large inputs coprime to three, including the zero pattern. |
| (3) | Equivalent | `Stable`, `telescoping`, `saving`, `last_iff`, `Results`, `zero_iff` | Sum through any $j\ge K$, and $K\le r$ iff there are no drops beyond $r$. |
| Corollary 1.2 | Exact | `Single`, `pairs`, `unbounded`, `Results`, `zero_iff`, `pair_iff` | Excludes the mixed zero pairs even for one input. F5 `late_and_large` gives a signed witness for simultaneous growth. |
| §2, size, powers, exceptional input | Equivalent | `Stable`, `cube`, `star_one`, `Results`, `power_cost`, `one_case` | Cubed inequality in naturals. |
| §2, elementary digit rules and Lemma 2.1, $s\le C$ | Exact | `Digits`, `sa`, `sm`, `sp`, `blocks`, `sC` | Subadditivity, submultiplicativity, shift and disjoint blocks. |
| (5), explicit complement | Analytic only | `Digits`, related `full` and `borrow` | `borrow` gives the needed inequality. No claim of an exact complement theorem there. |
| Lemma 2.1, (6) | Weaker bounds | `Defect`, `Budget`, `defect`, `weight_star`, `sum_budget` | Integral weight and sum estimates. |
| Lemma 2.1, constant $e$, defect gap, exact small-summand estimate | Analytic only | — | The stated real estimates are not certified. |
| Lemma 2.2, (7) | Weaker bounds | `Defect`, `Reduced`, `uniform` | Uniform first attainment with a different bound. |
| §2, $D_n$, leader-cover deduction | Analytic only | — | The binary bound and historical comparison are separate derivations. |
| Lemma 3.1, qualitative separation | Equivalent | `Separation`, `aff_cost`, `sep_add`, `sep_weight`, `sep_mul` | Includes the conclusion under (8) after bounding the absolute cost. |
| Lemma 3.1, (9) and the carry argument | Analytic only | — | Lean separates products by a remainder. |
| Proposition 3.2, (10) | Equivalent | `Affine`, `Path`, `Path.upper`, `Path.lower`, `capture`, `F`, `best`, `affine` | Minimum over finite paths in place of its recursive expansion. |
| §3, all ties at a positive offset | Exact | `Roots`, `SumRoot`, `ProductRoot`, `SumLabel`, `ProductLabel`, `roots` | Both directions for each root, with the smaller operand first. |
| Corollary 3.3, first part of (11) | Exact | `Affine`, `column`, `trajectory` | One `Ev` outside the universal step quantifier. |
| Corollary 3.3, second part of (11) | Analytic only | Related `stable_bound` | The formal bounds on $C_*$ do not state the minimum up to the paper's $V$. |
| Lemma 4.1, (12), coefficient one | Equivalent | `Affine`, `Path.bound`, `pure`, `best`, `Factors`, `Path.unit` | Price bounds, an attaining path for the upper estimate, and the coefficient-one case. |
| Lemma 4.1, minimum restricted to pure multipliers | Analytic only | Related `pure`, `paths` | No separate predicate minimizing over only such paths is claimed. |
| Lemma 4.2, (13)–(14) | Equivalent | `Factors`, `Gap`, `transfer`, `seed`, `Path.unit`, `Affine`, `trajectory` | Gap in universal form. For general $c$ the eventual cost follows by combining the coefficient-one results. |
| Proposition 4.3 | Exact | `Single`, `single_seed`, `single_prices`, `single` | Direct one-drop argument independent of insertion. |
| Lemma 5.1, (15)–(17) | Equivalent | `Insert`, `Large`, `offer`, `force`, `full_charge`, `record`, `record_le`, `record_at`, `insertion` | Same two prices, split into $j<h$ and $j=h+i$. |
| §5, lower-bound mechanism (18)–(20) | Equivalent | `Factors`, `Full`, `Full.plus`, `Full.times`, `paths`, `Insert`, `full_charge` | Aggregated shifted remainder and cost inequality. The printed prefix identity and Horner recursion are analytic details. |
| Lemma 6.1 and (21)–(24) | Equivalent | `Plan`, `Valid`, `loss`, `Follows`, `inflate`, `endpoint`, `records`, `prepend`, `Follows.delta`, `encode` | Reduce the inflation parameter by one when taking records. |
| §7, Lemma 7.1, local block computation | Equivalent | `Blocks`, `Uadd`, `Uval`, `Uplus`, `block`, `adjust`, `correction`, `residue_info`, `carry`, `inside_s`, `digits` | Low residue, correction and weight calculus in a block with space above it. |
| Lemma 7.1, global positions and specific choices (25)–(29) | Analytic only | — | The explicit interval and old positions in this paper are not the formal invariant. |
| §7.3, maintaining the margin (30) and realizing the list | Equivalent | `Construction`, `Rich`, `rich_nil`, `targets`, `rich_step`, `construction` | Induction with movable upper digits. The resulting family is exactly (2). |
| Examples 4.4, 6.2, 7.2, moving square and $(1,17)$ | Analytic only | — | Illustrations and substitutions are independent of the export checks. |
| Corollary 8.1 | Exact | `Primes`, `Many`, `period`, `extend`, `many_family`, `many_primes` | Uses distinct prime divisors and an arbitrary lower bound on $n$. |
| Literature, attribution, review history, open questions, numerical data and the grammar $I$ in E | Outside | — | Neither checker acceptance nor the table establishes priority, density, prime inputs or a practical search algorithm. |

## Fifteen comparisons with the analytic baseline

The order follows the [F5 comparison](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/DIFFERENCES.md). The following translations are mathematical readings of the declarations. They are separate from what was executed in Lean.

1. **Normalization.** `C 0 = 0` is a convention for a total function. `Realizes` requires positive input. By `scale_lb` and `price`, $C(3^j n)=L_j(n)+3j$. Hence the natural-number difference defining $L$ loses no information. `Realizes` uses $C(3^i n)+3=C(3^{i+1}n)+d_{i+1}$. In F5 the passage through `Int.toNat` needs nonnegativity at the sampled indices. `TargetNec` proves the sign for actual drops.
2. **Statistics.** `saving` gives a sum through a specified index at or beyond first attainment. `last_iff` characterizes every upper bound on the last index. Together they give (3), including the empty support.
3. **Size.** `cube` uses the existing `PoC/Selfridge.lean` and proves $n^3\le3^{C(n)}$. Taking positive cube roots gives the estimate used here.
4. **Digit cost.** `sC` uses the size bound and small cases. `blocks` is exact on disjoint blocks. `borrow` uses an equality $x+y=3^k a+b$ with $b<x$ to infer $2k\le s(y)+s(x-b-1)$. This suffices at the two uses of a borrow without the exact identity (5).
5. **Exponential bound.** `Budget n c z` means $z(n^3)^{13}\le(3^c)^{13}$. At $c=C_*(n)$ this yields $s(n)\le3^{13\delta_*(n)}$. The paper's base per unit defect is smaller since $\log_3(2)/e<13$. `defect` also controls $i+1$ for reduced $n\ne3$ divisible by $3^i$.
6. **First attainment.** `uniform` assumes $3^k\le n$ and $C(n)\le3k+D$ for an integer $D\ge0$. It proves $K(n)\le(3^D)^{13}$. To pass from a real defect bound $D_0$, take $k=\lfloor\log_3 n\rfloor$ and $D=\lceil D_0\rceil+3$. For $a3^k+b$ use $D=C(a)+b$ directly. No claim follows about the exact $M,T,B,V$ in (7).
7. **Separation.** `sep_add` takes $k\ge(3^{C(a)+b})^{13}+4$. For products `sep_mul` uses $C_*(d)+C_*(f)\le3k+D$ and $k\ge2((3^D)^{13}+b)+a+b$. The hypothesis follows in either case of Lemma 3.1 with $D=C(a)+b+\lceil H\rceil$, by `aff_cost` and $C_*\le C$. In `sep_weight` let $M=(3^D)^{13}$ and $l=d(f\bmod 3^b)$. Size gives $l\le3^{k-M}$, and the other term $3^b d\lfloor f/3^b\rfloor$ has weight at most $M$. If $l>b$, `borrow` would give $2k\le M+2(k-M)<2k$. Hence $l\le b$, and reduction modulo $3^b$ gives $l=b$. It is the **value of the low product** that is at most $b$. An arbitrary remainder modulo $3^b$ can have weight $2b$. The formal proof does not trace the ancestors of individual carries.
8. **Affine formula.** `Path.stop` charges `star`. `Path.plus` charges the subtracted cost. `Path.times` charges `L u r` for $3^r u$. Grouping by first constructor gives (10). `capture` supplies the converse for optima. `trajectory` truncates the comparison using $(3^{C(a)+b})^{13}$. A universal quantifier over steps lies inside the eventual equality. `stable_bound` gives upper and lower inequalities. The exact finite minimum with $V$ remains a claim of the analytic proof.
9. **Factor excess.** `Gap a H` requires $C_*(a)+H<C_*(d)+C_*(f)$ for each proper split. Empty sets cause no exception. For real $H\ge0$ use $\lfloor H\rfloor$ since the differences are integers. `transfer` spends $s(b)$. `seed` includes the coprimality condition for the gap. Without that condition combine `Path.unit`, `pure` and `trajectory` for the price alone. E's special classifications of equality and prime-coefficient ties are omitted from this paper and F3.
10. **One drop.** `single_prices` gives $3k+C_*(a)+2$ plus $G$ exactly before $h$. The seed is supplied separately. This route to `unbounded` uses no appeal to the multistep rule and no false stability assumption on 1.
11. **Insertion.** Set Lean's `B` to $\beta=\lceil S/3\rceil$. Then $S\le3\beta$, $3^\beta<a$, $t<a$ and $3^{\beta+\lfloor s(a)S/2\rfloor}t\le a$ by (15). Thus `Large` follows. F3 admits other choices of `B`. In `Full` the exponent before the multiplier is the paper's $r-v$, and the formal remainder before dividing out powers is $3^r w$. The formal $q$ aggregates the earlier charges. The bound $C(3^r w)\le3(r-v)+q$ yields $q\ge C(t)+3u+3v$ once $w=t3^u$. This explains the cancellation in (16) and the use of `record` on ordinary cost.
12. **Planning.** For one application store $(q,f-3q)$ in chronological order. With one inflation remaining this has size $f$. After taking records it has size $f-3q$. The validity condition follows from $f>3q$. At stage $i$ the formal parameter $m=R-i$ counts outstanding insertions and `loss` adds $3mh$ to an event of wait $h$. This $m$ differs from the paper's free length parameter in §7.
13. **Digits.** `block q v` has low part $U_q+1$ and `adjust e` is $3^e-1$. The formal induction uses `Rich p m q`. For each requested slack $N$ it fixes $W,R$ with $q\le R$ and $3R+N\le W$ before allowing arbitrary $T,H,M$ with $R\le T$. Only then are the coefficients chosen for an eventual family. Here $R$ is a block parameter. This freedom replaces the global interval used in Lemma 7.1. Both orders leave a fixed final offset before the last exponent varies.
14. **Prime divisors.** The paper keeps selected valuations fixed by periods modulo prime powers. `extend` uses periodicity modulo $n^2$ to obtain a larger member $n(1+nm)$ with a new prime divisor. `Many` uses a duplicate-free list of length $r$. The conclusion is identical.
15. **Restricted grammar.** The synthesis also considers a cost $I$ in which one summand must be one. Neither this article nor F3 needs a theorem for that grammar.

## Reproduce from the two immutable inputs

Use a fresh directory, Bash, Git, GNU utilities, tar with zstd, Python 3.10 or later with pytest, and the complete [Lean 4.35.0 Linux x86-64 release](https://releases.lean-lang.org/lean4/v4.35.0/lean-4.35.0-linux.tar.zst). The archive SHA-256 is `7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d`. Extract it and put its `bin` first on `PATH`. Check that `lean --version` reports `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`. No Mathlib is needed. A minimal installation missing the export tools is insufficient.

~~~bash
set -e
git init -q atlas-check
cd atlas-check
git remote add origin https://github.com/Polik9000/integer-complexity-lab.git
f3=3d8bf168b33fd57cdf6f79aa94b84076b9866d49
f5=9d346cb7d8ec2bba4f0563eb237d692ef7e00340
git fetch --no-tags --depth=1 origin "$f3" "$f5"
git cat-file -e "$f3^{commit}"
git switch --detach "$f5"
test "$(git rev-parse HEAD)" = "$f5"
python3 -m pytest -q tests/test_f5_audit_tools.py
F3PROTOCOL=1 bash research/structure-atlas/F5-lean-audit/scripts/run-f5.sh
~~~

Both Git objects are required. The paper branch alone omits them. The script checks tree `e12120a409546b2a75ac19bb1dc109b144244c6f` of F3 and builds a temporary copy. Use the default temporary directory or pass an empty, disposable directory because the script replaces subdirectories. Expect exit zero and both `Atlas checks passed.` and `F5 checks passed.` Read the negative controls in context. The negative control with an intentionally incomplete axiom list is meant to fail.

If a server refuses direct object requests, replace the fetch line with the following lines before continuing. These pull refs are moving names. If a tip has changed, obtain history containing the original object and verify it before proceeding. Never substitute a later tip for a pin.

~~~bash
git fetch --no-tags origin refs/pull/29/head:refs/remotes/origin/atlas-f3 refs/pull/31/head:refs/remotes/origin/atlas-f5
git cat-file -e "$f3^{commit}"
git cat-file -e "$f5^{commit}"
~~~

The last step of the main protocol already checks F3. To isolate that step in a separate clean checkout after the fetch, run the following from `atlas-check` with the same shell variables.

~~~bash
git worktree add --detach ../atlas-f3 "$f3"
cd ../atlas-f3/lean
lake clean
FRESH=1 bash scripts/check-atlas.sh
~~~

See also [F3 reproduction](https://github.com/Polik9000/integer-complexity-lab/blob/3d8bf168b33fd57cdf6f79aa94b84076b9866d49/research/structure-atlas/F3-lean/REPRODUCE.md), [F5 reproduction](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/REPRODUCE.md) and [F5 trust analysis](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/TRUST.md).

## Results and trust boundary

G checked direct fetches of both commits and the pull-ref alternative. The combined protocol ran twice, including a clean run of the commands extracted from p. 15 of the PDF. The separate F3 worktree commands also passed. The environment was Linux x86-64 with Python 3.12.16 and the full release above. The F5 tools passed 17 unit tests. Clean builds completed with 25 jobs for the audit and its dependencies and 24 in the F3 protocol. The F3 axiom check reported 42/42. The selected exports used exactly `propext`, `Classical.choice` and `Quot.sound`. The audit checked `audit_E`, six further theorems and a structural fingerprint of `TargetE`. As an additional name check, G loaded `F5Audit` and ran `#check` on 133 distinct declarations referenced in the map.

| Artifact | Records in the export file, including term data | SHA-256 |
|---|---:|---|
| F3 export | 516090 | `8750cbb83577e33f965bdaba2cccdc03254f2b4e6051f9dd777fc537ecf59810` |
| F5 export | 450705 | `9ec24585585072bb764bb18a1c3939cbb1a3eb92e3eeb5b8bcd2bf8ffae55c60` |
| F5 structural fingerprint | Separate from the file digest | `992599118424ec853707edb684f39230eae0956267899bee332d1b6b7da6c70a` |

| Check | What G reproduced | Limits |
|---|---|---|
| `leanchecker` | Kernel replay, including `--fresh` on the closure and export replay in the audit tests. | Uses Lean's own kernel. In `--from-export` mode new axioms may be accepted unless a separate policy is imposed. |
| `nanoda_bin` 0.4.19 | Rust type checking with the axiom allowlist. 3918 constants for F3 and 3637 for F5. With printing configured F5 reported no errors. | Its default printing diagnostic is distinct from a type error. Removing `Classical.choice` from the allowlist triggered rejection. |
| `con-leche --verified` | A second design external to the Lean kernel accepted 3606 F3 declaration records and 3337 F5 records. | Uses its own handling of inductives and recursors. No independent proof of soundness of the executable or its advertised metatheorems is claimed. |
| `con-ron --verified` | Accepted 3337 F5 records. | Rust implementation sharing the design and pinned data of con-leche. It contributes no third independent design. |

These tools share the release and the checks on exported terms depend on the same exporter. The F5 counts agree after replacing 128 inductive records by 428 constants, giving $3337-128+428=3637$. The seven export trials comprised a byte-identical control and six alterations. Substituting another proof passes the fingerprint alone and fails type checking. Replacing the target by a true but vacuous statement can pass type checking and fails the fingerprint. The negative-source tests also exposed added axioms, including the generated axiom of `native_decide`. A fingerprint protects a previously read statement against change. Only reading the mathematical definitions can establish that the pinned target was the right one to check.
