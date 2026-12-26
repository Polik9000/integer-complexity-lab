# Atlas II: instability, stabilization and least witnesses for integer complexity (internal summary)

*Internal working document of the Integer Complexity Lab. "Internal" means: not to be submitted, posted or sent
anywhere outside the project. It is not secret: it lives on a branch of a public repository.*

**26 December 2026.** This edition covers all 107 rows R-0300–R-0406 on `research/loop`.
See the [response to PR #33](../../REVIEW-RESPONSE.md), the [current register](../../RESULTS.md)
and [proposals awaiting independent review](../../research/atlas2/REVIEW-EXTENSIONS.md).
Earlier compilation notes follow.

*Compiled 2026-12-24 from the repository state of branch `research/loop` at commit `f161581` plus consistency fixes `e47cc99` (RESULTS.md, eleventh
update, rows R-0300–R-0361), the task notes `research/atlas2/T0001`–`T0018`, hypotheses H-0005–H-0010, the Lean files in
`lean/IntegerComplexity/Atlas2/`, and the project manuscript on drop patterns at commit `3276432`.*
*Updated 2026-12-24 (loop task T0038): rows R-0349–R-0362 integrated, a table of all formally verified statements with their
axioms (Section 2.4), and the open problems restructured around the route to $X^c$ (Section 8.1).*
*Updated 2026-12-25 (loop tasks T0053, T0049-self, T0055, T0054, T0057): R-0387–R-0393 (dichotomy: the route to $X^c$ needs only (Q) for prime heads, counting part in Lean, also for general head sets; r-seed digit inequality for clean chains; T0052 barrier in Lean; (Q_lin) not decided, route paused; lower bounds for $\delta_{st}$ in the quadratic and cubic families in Lean; Sections 8.1, 8.2, Appendix A).*
*Updated 2026-12-25 (loop task T0058): R-0401–R-0403 (upper side of the density of $U$: reduction, obstacle for the named methods, EXP-0021 data, H-0016; Sections 7.1, 8).*
*Updated 2026-12-25 (loop task T0060): R-0400 (Horner certificates of T0054 in Lean; Section 2.4, Appendix A).*
*Updated 2026-12-25 (loop task T0049-self, continuation): R-0398, R-0399 (digit inequality (N) for every peel order with spread levels; exponential lower bound $K_{\max}^{st}(D)\ge3^{\lfloor D/3\rfloor-1}$; Sections 8, 8.2, Appendix A).*
*Updated 2026-12-25 (loop task T0052): R-0385, R-0386 (barrier for a polynomial $K_{\max}^{st}$ bound; Section 8.1, Appendix A).*
*Updated 2026-12-25 (loop task T0051): rows R-0363–R-0384 (R-0383, R-0384 from task T0050) integrated (Sections 8.1, 8.2, Appendix A), the
Lean table extended to all Atlas II files with freshly printed axioms (Section 2.4), the three open targets stated exactly
(Section 8.0), and a list of what needs a human (Section 8, item 9). A Czech overview with a half-page summary for
non-specialists is in `PREHLED.md`.*

---

## 0. How to read this document

**Evidence labels.** Appendix A summarizes the scoped claims in RESULTS.md, which gives their dependencies
and separates historical tests from current status. We use the labels of section 4 of CLAUDE.md, including `PROVEN`, `FORMALLY VERIFIED`,
`COMPUTATIONALLY VERIFIED`, `LITERATURE`, `CONJECTURE`, `OBSERVATION`, `UNVERIFIED`, `REFUTED`. Where RESULTS.md qualifies a
label, consult that row for the full conditions.
A few statements come from the task notes and have no row in RESULTS.md; they are marked *(note only, no RESULTS row)*
with the label the note uses.

**Finite statements.** Every computational result below is a finite statement about the numbers actually examined. None
of them implies anything about densities, limits or all $n$.

**Conditional statements.** Many proofs rest on lemmas of the project manuscript (Section 1.3), on theorems from the
literature that we have not re-checked, or on unproven hypotheses. Each such dependency is named where the statement
appears.

**Review status.** Independent-context checks by the loop reviewers and the task-specific `red-team/`
notes are historical checks with the same model. The subsequent [independent review](https://github.com/Polik9000/integer-complexity-lab/pull/33)
assessed `ec0eee3`. Its verdicts concern that revision. The present changes and the reviewer's extensions
still need separate scrutiny. Human review of statements, dependencies and checkers remains outstanding.

**Novelty.** We claim no novelty. For the results below we can only say that **we did not find them in the sources we
read**; those sources are listed in Appendix B, and several were read only partially. The manuscript records that
Altman and Arias de Reyna have announced a work "The Complexity of $q3^k+r$" that we could not inspect; it may overlap with
the affine recurrence and hence with Theorem A (Section 3).

**Language.** The task notes are in Czech (Věta = theorem, Tvrzení = proposition, Důsledek = corollary, Lemma = lemma).

---

## 1. Introduction and notation

### 1.1 The problem

For $n\ge1$ let $\|n\|=C(n)$ be the least number of ones in an expression for $n$ built from $1$, $+$, $\times$ and
parentheses (OEIS A005245). Selfridge's bound gives $\|n\|\ge3\log_3n$. Multiplying an expression by $(1+1+1)$ shows
$\|3n\|\le\|n\|+3$, and the inequality can be strict: $\|107\|=16$ but $\|321\|=18<16+3$ (example quoted in the
manuscript from Altman–Zelinsky). Atlas II studies how often and how strongly such savings occur, how long they continue
along $n,3n,9n,\dots$, and how small the least numbers with a prescribed behaviour are.

### 1.2 Notation

| Symbol | Meaning |
|---|---|
| $L_j(n)=\|3^jn\|-3j$ | normalized cost after $j$ triplings; nonincreasing in $j$, bounded below by $3\log_3n$, eventually constant |
| $d_j(n)=L_{j-1}(n)-L_j(n)\ge0$ | the **drop** at step $j\ge1$; the sequence $(d_j(n))_{j\ge1}$ is the **drop pattern** of $n$ |
| $\|n\|_{st}=C_*(n)=\min_jL_j(n)$ | **stable complexity** |
| $K(n)$ | least $j$ with $L_j(n)=C_*(n)$ (**stabilization length**); equals the index of the last positive drop |
| $\Delta(n)=\|n\|-\|n\|_{st}=\sum_jd_j(n)$ | **total drop** (total saving) |
| $\delta(n)=\|n\|-3\log_3n$, $\delta_{st}(n)=C_*(n)-3\log_3n$ | **defect** and stable defect |
| $e=2-3\log_32=\log_3(9/8)\approx0.107210$ | $=\delta(2)$; the smallest defect of a non-power of 3 |
| $U=\{n\ge1:K(n)>0\}$, $\#U(X)=\#(U\cap[1,X])$ | **unstable numbers**; $1\in U$ because $\|3\|=3<\|1\|+3$ |
| $s(n)$, $L(b)$, $\nu_3$ | ternary digit sum, number of ternary digits of $b$, 3-adic valuation |
| $w(d)$ | least $n$ whose drop pattern is exactly $d$ (**least witness**) |
| tight sum / product | $n=x+y$ (or $xy$) with $\|x\|+\|y\|=\|n\|$; a **terminal factor** has no tight product |
| $M(D)=\lceil2^{D/e}\rceil$, $T(D)=\lceil2\cdot3^{D/3}\rceil$, $B(D)=\lceil\log_3T(D)\rceil$, $V(D)=\lfloor D/e\rfloor\,(B(D)+\lfloor M(D)/2\rfloor)$ | the cutoffs of eq. (7) of the manuscript; $\Phi(D)=(D/e)2^{D/e}$ bounds $M$ and $V$ for $D\ge1/2$ |
| $F(a,b)$ | eventual price of $a3^k+b$ minus $3k$, defined by recursion (10) of the manuscript: $F(a,0)=C_*(a)$; for $b>0$ the minimum of $C(x)+F(a,b-x)$ ($1\le x\le b$) and $C(d)-3r+F(a/u,b/d)$ ($d=3^ru\ge2$, $d\mid b$, $u\mid a$, $3\nmid u$) |
| $\gamma(a)=\min_{d\mid a,\,1<d<a}\bigl(C_*(d)+C_*(a/d)-C_*(a)\bigr)$ | least factor excess (eq. (13) of the manuscript), $+\infty$ for primes |

### 1.3 Background: Theorem E (unpublished manuscript of the project)

The starting point is an unpublished manuscript of the project, *Prescribing Drop Patterns in Integer Complexity Under
Multiplication by Three* (draft of 21 December 2026, internal PR #30, commit `3276432`; "the manuscript" below). Its main
result, called Theorem E in the project and in the Lean development, is the **Realization Theorem**:

> A sequence $(d_j)_{j\ge1}$ occurs as the drop pattern of some $n$ if and only if it consists of nonnegative integers and
> has finite support. Moreover, for each such sequence there are positive integers $a,b,k_0$ with $3\nmid b$ such that
> $d_j(a3^k+b)=d_j$ for every $k\ge k_0$ and every $j\ge1$.

As a corollary the set of values of $(K,\Delta)$ is $\{(0,0)\}\cup\mathbb Z_{>0}^2$, every pair occurs infinitely often,
and both can be large on the same input. The manuscript states that this answers the unboundedness part of Altman's
Question 2 (Integers 18 (2018) A45, §2.4); the density part of that question remains open.

*Status.* Theorem E has no row in RESULTS.md R-0300–R-0361, so no label is assigned to it here. The manuscript states
that it is formalized in Lean (development "F3", PR #29, revision `3d8bf16`, audited in "F5"), and it states that
independent human review is pending. Atlas II uses the following tools of the manuscript as inputs; the Atlas II results
that use them are only as reliable as these lemmas:

- **Lemma 2.1 (digit bounds):** $s(n)\le C(n)$, $s(n)\le2^{\delta_{st}(n)/e}\le2^{\delta(n)/e}$; $\delta(n)\ge e$ unless $n$ is
  a power of 3; at a tight sum $n=x+y$, $x\le y$: $x\le2\cdot3^{\delta(n)/3}$, and $\delta(y)\le\delta(n)-e$ for $n\ge4$.
- **Lemma 2.2 (first attainment):** $\delta(n)\le D\Rightarrow K(n)\le V(D)$.
- **Lemma 3.1 (separation):** for $N=a3^k+b$ and large $k$, the smaller operand of every tight sum is $\le b$, and every
  tight (or nearly tight in $C_*$) factorization $N=df$ has $d\mid b$ and $d\mid a3^k$. The width condition is
  $k>2(M(D+H)+\lfloor\log_3b\rfloor)+\log_3(a+b)$ with $D=C(a)+C(b)$.
- **Proposition 3.2 (affine recurrence):** for fixed $a\ge1$, $b\ge0$, eventually $\|a3^k+b\|=3k+F(a,b)$; Corollary 3.3
  extends this to all $3^jN$ at once.
- Lemmas 4.1–4.2 and Proposition 4.3 (single drop for coefficients of special shape) and the multi-stage construction of
  §§5–7.

### 1.4 Elementary structure of $U$ (R-0300–R-0302)

- **R-0300.** For $3\nmid m$: $K(3^im)=\max(K(m)-i,0)$. Hence $U=\bigsqcup_{i\ge0}3^iV_i$ with
  $V_i=\{3\nmid m:K(m)>i\}$; if every $V_i$ has a natural density $v_i$, then $d(U)=\sum_i3^{-i}v_i$; and $U$ has density 1
  iff for every $i$ almost all $3\nmid m$ have $K(m)>i$. — `PROVEN` (elementary).
  *(So "almost all numbers are unstable" would require $K\to\infty$ in density on numbers prime to 3; it is far stronger
  than positive density.)*
- **R-0301.** If $\|xy\|=\|x\|+\|y\|$, then $L_j(xy)\le L_j(x)+\|y\|$ for all $j$, $\Delta(xy)\ge\Delta(x)$, and
  $x\in U\Rightarrow xy\in U$. — `PROVEN` (elementary).
- **R-0302.** $U$ is not closed under multiplication by integers prime to 3: $299\in U$ ($\|299\|=19$, $\|897\|=21$) but
  $598=2\cdot299\notin U$ ($\|598\|=20$, $\delta(598)<\delta(107)$); also $107\in U$, $856\notin U$. —
  `COMPUTATIONALLY VERIFIED` (exact tables; C and pure-Python DP agree for n ≤ 3000) + `LITERATURE` (stability of 598,
  856 from Altman, Integers 18 (2018) A45, Thm 9(2)).

### 1.5 The exact table (R-0303)

- **R-0303.** The table $C(1..4\cdot10^9)$ with SHA-256 `3e0f0db5…7284` is exact: it passes a full independent recurrence
  check. — `COMPUTATIONALLY VERIFIED` (builder `complexity_table.c` + checker `verify_table.c` adapted from Atlas A
  `compact.c`; negative controls rejected).

All finite data below come from this table (experiment EXP-0011) unless stated otherwise. For a number $n$ the table shows
$L_j(n)$ only for $3^jn\le4\cdot10^9$; drops beyond this horizon are invisible (*censoring*). Observed values
$K_{obs}$, $\Delta_{obs}$ are therefore lower bounds.

---

## 2. The main counting theorem

### 2.1 Statement (R-0317)

> **Theorem 2.1 (R-0317).** $\#U(X)\ge c_r(\log X)^{r+1}$ for every $r\ge1$ (with $c_r>0$ and $X\ge X_0(r)$), and
> $$\#U(X)\ \ge\ \exp\Bigl(\bigl(\tfrac{e}{2\ln2}-\varepsilon\bigr)(\ln\ln X)^2\Bigr)\qquad\text{for every }\varepsilon>0\text{ and }X\ge X_0(\varepsilon),$$
> with $e/(2\ln2)\approx0.0773$. The witnesses are
> $N=\bigl(\sum_{i\le r}3^{\ell_i}+11\bigr)3^k+\sum_{i\le r}3^{\ell_i-1}+4$ with $3\le\ell_1<\dots<\ell_r$,
> $\ell_r\ge A_r+5\ell_{r-1}$, $k\ge A'_r+5\ell_r$, each with a single drop $r$ at step 1.

**Status (RESULTS.md, verbatim):** `PROVEN` (first part also `FORMALLY VERIFIED` in qualitative form, R-0331; conditional
on R-0308; self-checked; independent AI review and loop reviewer: accepted; T0012 independent-context AI check (same model):
re-derivation: holds, minor fixes applied; no human review).

**Conditional on:** R-0308 (Theorem A, Corollary B, Lemma C(ii) and Lemma 0 of T0003), which in turn uses Lemmas 2.1, 2.2,
3.1, 4.1, 4.2 of the manuscript (Section 1.3). The "independent AI review" and the T0012 check were AI referees in fresh
contexts with the same model.

**Construction (T0007).**

1. *Lemma 1 (single drop for any stable coefficient).* If $a\ge2$ is stable, $3\nmid a$, $b=(a+1)/3^h$ is an integer with
   $3\nmid b$, $s(b)\ge3$ and $\gamma(a)>s(b)$, then for every $k\ge\kappa_B(a,b)$ (Corollary B, Section 3.1) the number
   $N=a3^k+b$ has exactly one positive drop, $d_h(N)=s(b)-2$. The proof is the path calculus of the manuscript's
   Proposition 4.3 without its assumption on the shape of $a$: by Corollary B, $L_j(N)-3k=F(a,3^jb)$, and one compares
   the possible first multipliers in a path for $F$; at $j=h$ the identity $3^hN=a(3^{k+h}+1)+1$ gives the cheaper route.
2. *Family.* $a=\sum_{i\le r}3^{\ell_i}+11$, $b=(a+1)/3$, so $s(b)=r+2$ and $h=1$. With $c_r=a-3^{\ell_r}$, Lemma C(ii)
   gives stability of $a=3^{\ell_r}+c_r$ and $\gamma(a)>r+2$ once $\ell_r\ge A_r+5\ell_{r-1}$, $A_r=7\Phi(2r+4)+10$; Lemma 1
   then applies for $k\ge A'_r+5\ell_r$, $A'_r=7\Phi(2r+5)+10$.
3. *Distinctness.* Different admissible $(\ell_1,\dots,\ell_r,k)$ give different $N$ (the lowest ternary digit 2 of $N$ is
   at position $k$, which fixes $k$ and then all $\ell_i$).
4. *Counting.* With $L=\lfloor\log_3X\rfloor-1$: choosing $\ell_1<\dots<\ell_{r-1}$ in $[3,L/40]$, $\ell_r\le L/7$ and
   $k\le L-\ell_r$ gives $\gg_rL^{r+1}$ witnesses. Letting $r=\lfloor\theta(e/2)\log_2L\rfloor$ with $\theta<1$ keeps all
   thresholds $o(L)$ and gives $\ln\#U(X)\ge(\theta\,e/(2\ln2)-o(1))(\ln L)^2$.

**Scope.** This count leaves natural density open. R-0307 and R-0319 bound the original
separation method with its width condition. R-0350 uses a one-sided argument. Its separate
method-specific cap in T0028 also has coefficient $\beta$ from Section 4.3.
The earlier T0007 sketch on counting small defects remains `UNVERIFIED`.

**Before Atlas II**, the only rigorous lower bound we had found was $\#U(X)\gg\log X$ (one affine family, or
$107(3^k+1)$ via Altman–Arias de Reyna v6, Cor. 5.4/5.5, cited after the manuscript §1.1;
not checked by us in v6). We did not find a better one in the sources we read (Appendix B).

**Data (note only, no RESULTS row; `OBSERVATION` in the T0007 note).** In the table, small family members show the
predicted single drop in the observed horizon for 81 of 135 ($r=1$), 41 of 661 ($r=2$), 34 of 2,227 ($r=3$) cases. This is
not a contradiction: the proven thresholds $A_r$ are astronomically large and these members do not satisfy them.

**Improvement (R-0350).** For every $\varepsilon>0$ and all sufficiently large $X$,
$\#U(X)\ge\exp\bigl((e/\ln2-\varepsilon)(\ln\ln X)^2\bigr)$, where $e=\delta(2)=2-3\log_32$ and
$e/\ln2=0.15467240\ldots$. Instability needs only $C(N)\ge3k+C(a)+3$ (since $3N=a(3^{k+1}+1)+1$), and this follows from
Theorem A applied by contradiction with $\Lambda=\delta(a)+2\approx r+4$ instead of $\Lambda_0\approx2r+4$, together with
$\gamma(a)\ge3$ instead of $\gamma(a)>r+2$. — `PROVEN` under the same conditions as R-0317; checked by an independent-context
AI referee (same model). The barrier R-0319 is stated for witnesses certified by Corollary B and does not apply directly, but the
same cap ($\approx1.524$) holds for the one-sided method itself (T0028, Tvrzení 6, from T0008 Theorem 1).

### 2.2 The Lean formalization (R-0331)

- **R-0331.** Machine-checked: for every $r$ there are $c>0$ and $X_0$ such that for all $X\ge X_0$ at least
  $(\mathrm{len3}\,X)^{r+1}/c$ distinct unstable numbers $n\le X$ exist (qualitative form of the first part of R-0317).
  Statement `ManyUnstable` in `lean/IntegerComplexity/Atlas2/Target.lean`, proof `many_unstable` in `Atlas2/Count.lean`,
  on top of explicit Lean versions of Theorem A / Corollary B (`trajectory_explicit`), Lemma C(ii) (`seed_explicit`) and
  Lemma 1 of T0007. — `FORMALLY VERIFIED` (Lean 4.35.0, core only, `lake build` passes, no `sorry`;
  `#print axioms many_unstable`: propext, Classical.choice, Quot.sound).

**Exact statement** (file `Target.lean`, definitions only; the proof is in `Count.lean`):

```lean
namespace IntegerComplexity.Atlas

/-- `n` is unstable: `‖3^j n‖ < ‖n‖ + 3j` for some `j`, i.e. `‖n‖_st < ‖n‖`. -/
def Unstable (n : Nat) : Prop := 0 < n ∧ star n < C n

/-- For every r: for all large X there are at least (len3 X)^(r+1)/c distinct unstable numbers n ≤ X. -/
def ManyUnstable : Prop :=
  ∀ r : Nat, ∃ c X₀ : Nat, 0 < c ∧ ∀ X, X₀ ≤ X →
    ∃ l : List Nat, l.Nodup ∧ (len3 X)^(r+1) ≤ c * l.length ∧ ∀ n ∈ l, Unstable n ∧ n ≤ X

end IntegerComplexity.Atlas
```

Here `C n` is integer complexity for $n>0$ (`Atlas/Spec.lean`, defined through an optimum over expressions, with
`expression_min` giving attainment and minimality), `L n j = C (3^j*n) - 3*j`, `star n = min_j L n j` is the stable
complexity (`Atlas/Stable.lean`), and `len3 n` is the number of ternary digits of `n` (so
$3^{\mathrm{len3}\,n-1}\le n<3^{\mathrm{len3}\,n}$ for $n>0$; `Atlas2/Width.lean`). Since
$\mathrm{len3}\,X=\lfloor\log_3X\rfloor+1$, the statement is the first part of R-0317 up to the value of the constant.
The theorem is `theorem many_unstable : ManyUnstable`.

**Architecture.** `Width.lean` (separation with logarithmic width, threshold depending only on a defect bound $D$),
`Onset.lean` (Theorem A / Corollary B with threshold $(3^{D+4})^{13}+2\,\mathrm{len3}\,b+\mathrm{len3}\,a$, the defect
bound encoded as $3^{C(N)}\le3^DN^3$), `Family.lean` (`seed_explicit`, `single_prices_explicit`, `family_unstable`),
`Count.lean` (injectivity and counting). The Lean family fixes $\ell$ and $k$ and lets $r+1$ exponents range over
disjoint blocks of length $T\approx\mathrm{len3}(X)/(8(r+1))$, giving $T^{r+1}$ distinct unstable numbers. The F3 library
(PR #29, `3d8bf16`) was copied unchanged; the Atlas2 files behind R-0331 have 964 lines. Constants are crude (13th
powers), which does not matter for the statement.

**Scope and caveats.**
- The Lean proof re-proves its own explicit versions of Theorem A, Corollary B, Lemma C(ii) and Lemma 1, so the
  qualitative first part of R-0317 does not depend on the hand proof of R-0308 — but only on the Lean kernel and on the
  faithfulness of the definitions of `C`, `L`, `star`, `len3`.
- Whether `ManyUnstable` says what we intend requires human reading of `Target.lean` and of the F3 definitions it
  imports; no human has done this. (The manuscript reports that the F5 audit proved F3's cost definition equivalent to an
  independently written one on positive inputs.)
- The constants in R-0317 and R-0350 remain outside Lean. R-0351 certifies a weaker discrete estimate.
- The post-review build and kernel replay are documented in [REVIEW-RESPONSE.md](../../REVIEW-RESPONSE.md).

---

**Superpolylog in Lean (R-0351).** `super_unstable` (`Atlas2/SuperCount.lean`) proves, for all large $X$,
$(\mathrm{len3}\,X)^{\mathrm{len3}(\mathrm{len3}\,X)/60-5}\le|l|^2$ for a list $l$ of distinct unstable numbers $\le X$, i.e.
$\#U(X)\ge\exp((1/(120\ln3)-o(1))(\ln\ln X)^2)$, constant $\approx0.0076$. — `PROVEN` + `FORMALLY VERIFIED` (axioms propext,
Classical.choice, Quot.sound). The form $\exp(c(\ln\ln X)^2)$ is thus machine-checked; the better constants of R-0317 and
R-0350 are not.

### 2.3 Long runs in $U$ and in $S$; Banach densities (R-0352, R-0353)

**Theorem (T0030).** For every $L$ there are infinitely many $N$ with $N,\dots,N+L-1\in U$, and for every $L$ and every
$k\ge\max_{b\le L}\kappa_B(1,b)$ the numbers $3^k,\dots,3^k+L$ are all stable. Hence the upper Banach densities of $U$ and of
$S=\mathbb N\setminus U$ are both $1$, the lower ones are both $0$, and neither set is syndetic. The longest run of unstable
(stable) numbers in $[1,X]$ is at least $(\log_3X)^{e/6-o(1)}$ (resp. $(\log_3X)^{e/(2\log_32)-o(1)}$).

*Proof idea.* Unstable runs: $a=\sum_{j\le r}3^{\ell_j}+11$, $b=(a+1)/3$, $N_i=a3^k+b+i$. Then
$3N_i=a(3^{k+1}+1)+(3i+1)$ is cheap, while $C(N_i)\ge3k+C(a)+2+C(3i+1)$ follows from Theorem A applied by contradiction
(as in R-0350), because the digit sums $s(b+i)=r+s(4+i)$ and the gap $\gamma(a)$ are large. Stable runs: $F(1,x)=s(x)$ and
Corollary B (qualitatively already a consequence of Lemma 4.2 of the manuscript; only the explicit threshold is new). — `PROVEN` (quantitative form under the conditions of R-0317) and `FORMALLY VERIFIED` in qualitative form
(`lean/IntegerComplexity/Atlas2/Runs.lean`: `unstable_runs`, `stable_runs`); checked by an independent-context AI referee (same model).

Contrast: $U$ contains no infinite arithmetic progression (R-0323). Data: the longest run of certified-unstable numbers
below $4\cdot10^9/3$ has length 22 (from 169 866 667; R-0353), far longer than the theorem guarantees at that size.
— R-0353: `COMPUTATIONALLY VERIFIED` (R-0303 table; full scan `runs.c`, the run itself re-checked by `check_run.py`,
maximality re-checked by the referee's own scan and own table up to $5.2\cdot10^8$).

- **R-0355 (runs in progressions, T0033).** For every arithmetic progression $\rho+q\mathbb N$ and every $L$ there are
  arbitrarily large $M\equiv\rho\pmod q$ with $M,M+q,\dots,M+(L-1)q$ all unstable, and likewise all stable. So $U\cap P$ and
  $S\cap P$ have relative upper Banach density 1 in every infinite progression $P$, although $U$ contains no infinite
  progression (R-0323). The proof is immediate from R-0352: a run of $qL$ consecutive integers contains $L$ consecutive terms
  of every residue class. Data: the longest run of consecutive certified-unstable terms below $4\cdot10^9/3$ is 22 for even
  numbers, 16 for odd numbers, and 9/14/16 for the classes mod 3. — `PROVEN` + `FORMALLY VERIFIED`
  (`unstable_runs_progression`, `stable_runs_progression`); data `COMPUTATIONALLY VERIFIED` (`runsq.c`, one implementation).

### 2.4 What is formally verified (table)

Selected theorems below belong to `IntegerComplexity.Atlas` under `lean/IntegerComplexity/Atlas2/`.
We rebuilt with Lean 4.35.0 core, ran `lake env lean scripts/CheckAxioms.lean` and replayed the kernel.
Here **pCQ** means `propext, Classical.choice, Quot.sound`, **pQ** means `propext, Quot.sound` and **p** means `propext`.
The full PR #33 `axioms.py` inventory of public theorems in the corrected modules gives 243 entries
(140 pCQ, 90 pQ, 6 p, 7 without axioms). This count excludes script-only regression declarations.

| Lean theorem | File | What it says (informally) | Row | Axioms |
|---|---|---|---|---|
| `many_unstable` (target `ManyUnstable`, `Target.lean`) | `Count.lean` | for every $r$: $\#U(X)\ge(\mathrm{len3}\,X)^{r+1}/c$ for large $X$ | R-0331 | pCQ |
| `super_unstable` | `SuperCount.lean` | $(\mathrm{len3}\,X)^{\mathrm{len3}(\mathrm{len3}\,X)/60-5}\le\#$list$^2$, i.e. $\#U(X)\ge\exp(c(\ln\ln X)^2)$, $c\approx0.0076$ | R-0351 | pCQ |
| `sep_add_log`, `sep_mul_log` / `sep_weight_log` | `Width.lean` | separation with logarithmic width (input of the counting theorems) | R-0331 | pCQ / pQ |
| `capture_explicit`, `affine_explicit`, `trajectory_explicit` | `Onset.lean` | explicit Theorem A / Corollary B (own Lean proof, crude constants) | R-0331 (cf. R-0308) | pCQ |
| `seed_explicit`, `single_prices_explicit`, `family_unstable` | `Family.lean` | Lemma C(ii), Lemma 1 of T0007, instability of the T0007 family | R-0331 | pCQ |
| `dip`, `dip_corollary` | `Dips.lean` | cost inequalities behind the exponential onset for $a=1$ | R-0329 | pCQ |
| `F_lower`, `dipA` | `DipsA.lean` | lower bound for $F$; dips for every $a>0$ | R-0333 | pCQ |
| `F_prime`, `dipG` | `DipsPrime.lean` | $F(a,b)=C_*(a)+s(b)$ for $a$ without proper divisors, $b<a$; dips from $DR+1=3^M$ | R-0338 (used in R-0339) | pCQ |
| `Path.gap_lower`, `unstable_runs`, `stable_runs` | `Runs.lean` | arbitrarily long runs of consecutive unstable / stable numbers | R-0352 | pCQ |
| `unstable_runs_progression`, `stable_runs_progression` | `Runs.lean` | the same inside every arithmetic progression | R-0355 | pCQ |
| `triple_cost` | `Reduction.lean` | $C(3N)\le3k+C(a)+5$ for family members (T0025 Lemma 1) | R-0359 | pCQ |
| `l1star_count`, `l1star_power` | `Reduction.lean` | (L1\*) at a polynomial point $\Rightarrow$ $2^n$ unstable numbers $\le X$ when $A((5G+2)(n+1))^d<\mathrm{len3}\,X$; at a linear point $\Rightarrow\#U(X)\ge(X/B)^{1/A}$ | R-0359 | pCQ |
| `s_terms_bound` | `Weight.lean` | $s(\sum c_i3^{e_i})\le\#\text{terms}\cdot2B$ if all $c_i<3^B$ (last step of Věta W) | R-0360 | pQ |
| `l1star_count_sub` / `goodBlk_all` | `SubCount.lean` | (L1\*) for the members selected by any Boolean test gives that many distinct unstable numbers $\le X$ / without selection $2^n$ members | R-0364 | pCQ / pQ |
| `Path.one_lower`, `Path.mu_lower`, `F_mu_lower`, `gap_prime` / `muGe_two`, `muGe_prime` | `MuBound.lean` | $F(a,b)\ge C_*(a)+\min(s(b),M+H+2)$ under `Gap a H` and `MuGe a b M`; both hold for prime $a$ | R-0367 | pCQ / pQ |
| `prod_block`, `prod_bridge`, `path_or_bridge`, `F_of_no_bridge`, `F_of_digit_bounds` / `sum_bridge` / `prod_inherit` | `Bridge.lean` | bridges over a zero block (T0041 Lemma 1 (b), Lemma 2, structural Věta 4, Důsledek 5 with digit bounds as hypotheses) | R-0368 | pCQ / pQ / p |
| `F_gen_lower`, `wrap_cond`, `no_pow`, `quad_lower`, `wrap_upper`, `K_of_columns`, `quad_family`, `not_linear`, `not_H0008` | `Quadratic.lean` | quadratic family $K\ge qn$, $\delta_{st}\le2q+n+2$; no bound $K\le c\,\delta_{st}$; H-0008 (a) false | R-0372, R-0373 | pCQ |
| `shift_family`, `a482_C`, `a482_star`, `a482_family`, `not_H0008'` / `a482_prime`, `chk_spec`, `prime_of_chk` / `a482_chk` | `ShiftPrime.lean` | shifted construction; $482\cdot3^{14}-1$ prime (kernel trial division, `decide +kernel`); H-0008 (a) false via this prime | R-0375 | pCQ / pQ / none |
| `cubic_family`, `cubic_t`, `cubic_t2`, `not_quadratic`, `not_quadratic_large` | `Cubic.lean` | product-of-seed heads: $K\ge q_1q_2n$, $\delta_{st}\le2q_1+q_2+n+1$; no bound $K\le c\,\delta_{st}^2$ | R-0376, R-0377 | pCQ |
| `star_lower_of_F`, `K_of_columns_two`, `quad_family_two`, `cubic_head_lower`, `cubic_family_two`, `cubic_t2_two` / `cube_two` | `StableLower.lean` | matching lower bounds: $\delta_{st}\ge2q+1-\log_32$ (quadratic), $\delta_{st}\ge2q_1+q_2-\log_32$ (cubic); $C_*(a_1a_2)\ge C_*(a_1)+C_*(a_2)$ for the T0046 head | R-0393 | pCQ / pQ |
| `prod_block_neg`, `prod_bridge_neg` / `sum_neg`, `pow_inherit_neg` / `prod_inherit_neg` | `TwoBlock.lean` | algebraic steps of the path theorem for a block of twos and Lemma 2⁻ | R-0378 | pCQ / pQ / p |
| `min_split`, `leader_no_three` | `Leader.lean` | terminal factors of a leader are minimizers for their 3-free parts; a leader with $K\ge1$ has no tight factor 3 (T0048 Lemma 1 (a), (c)) | R-0381 | pCQ |
| `horner_bound`, `horner_cert`, `horner_minus`, `horner_minus_delta`, `altG_bound`, `alt_cert`, `alt_plus`, `alt_plus_delta` / `horner_eq`, `alt_eq` | `Horner.lean` | Horner certificates of T0054: at most $(\Delta(a)+C(c)+1)/C(d)$ periods on the minus side, $(\Delta(a)+2)/C(3^p-1)$ in the alternating class on the plus side | R-0400 | pCQ / pQ |
| `Path.plus_cost`, `Path.plus_three`, `plus_three_r1`, `plus_three_r2` | `PlusCost.lean` | Addition cost, criterion and the one- and two-position applications | R-0394 | pCQ |
| `lin_pow_mono` / `s_two_terms` | `DefectMono.lean` | Two local inequalities used in the region argument | R-0404 | pCQ / pQ |

The old `L1StarAt` admitted $\ell=0$ and the empty list, making its premise contradictory for any point.
`Audit.impossible` in the regression script retains that negative control. The corrected `L1StarAt`,
`L1StarOn` and block dichotomy require $\ell\ge3$ before testing the list or filter. The script also
checks their exact domains. A subfamily reduction additionally needs its counting hypothesis.

**What the table does not say.** `l1star_count`, `l1star_power` and `l1star_count_sub` are *conditional*: their hypothesis
`L1StarAt G P` / `L1StarOn G P good` (the one-point margin (L1\*)) is open. `Bridge.lean` and `TwoBlock.lean` formalize the
algebraic steps only; the path theorems that use them (R-0369, R-0378) and Věta 6′ (R-0379) are paper proofs. No human has read the Lean target statements (`ManyUnstable`, `L1StarAt`, `Unstable`,
`Stable`, and the F3 definitions of `C`, `L`, `star`, `len3` they rest on). Věta W itself (R-0356) is *not* formalized; only its
last combinatorial step is. The quantitative constants of R-0317, R-0350 and R-0352 are not formalized.

## 3. Explicit onset of the affine recurrence and its sharpness

### 3.1 Theorem A (R-0308)

The manuscript proves $\|a3^k+b\|=3k+F(a,b)$ only "eventually", with a width condition in terms of $D=C(a)+C(b)$; read
literally, each stage of the construction of Theorem E needs a coefficient polynomial in the previous one (T0003:
$k_i\approx a^{17.7}$), so the witnesses grow like a tower of height about $R+2$ for $R$ drops. T0003 shows that all thresholds can be controlled by a **bound on the defect**
and by logarithms of $a,b$.

- **R-0308.** *(Explicit onset of the affine recurrence.)* With
  $\kappa(\Lambda,a,b)=2M(\Lambda)+V(\Lambda+1)+3\log_3(b+1)+\log_3(a+b)+3$: if $k\ge\kappa(\Lambda,a,b)$ and
  $\delta(a3^k+b)\le\Lambda$, then $\|a3^k+b\|=3k+F(a,b)$. With $\Lambda_0=\delta_{st}(a)+s(b)$ and
  $k\ge\kappa(\Lambda_0,a,b)+4V(\Lambda_0)+L(b)$, the formula holds for all $3^j(a3^k+b)$ at once. —
  `PROVEN` (self-checked; independent AI review: accept with minor corrections, applied; loop reviewer: accepted; T0012
  independent-context AI check (same model): re-derivation from the manuscript: holds, constants loose; no human review).

The ingredients (T0003 §§0–2):
- *Lemma 2.2′:* if $n\ne1$ and $\delta_{st}(n)\le D$ then $K(n)\le V(D)$ (the exception $n=1$ is necessary).
- *Lemma S:* the separation lemma holds with $\Lambda\ge\delta(N)$ in place of $D=C(a)+C(b)$ and width
  $k>2(M(\Lambda+H)+\lfloor\log_3b\rfloor)+\log_3(a+b)$.
- *Theorem A* by induction on $b$, with the defect bound inherited by children of tight sums and products.
- *Corollary B:* for $k\ge\kappa_B(a,b):=\kappa(\Lambda_0,a,b)+4V(\Lambda_0)+L(b)$: $L_j(N)-3k=F(a,3^jb)$ for all $j$,
  $K(N)\le V(\Lambda_0)$, and $C_*(N)-3k=\min_{0\le i\le V(\Lambda_0)}F(a,3^ib)$.
- *Lemma C:* (i) transfer of the factor excess $\gamma$ from $a$ to $a3^k+b$; (ii) for $3\nmid c$, $3^\ell+c$ is stable
  with cost $3\ell+s(c)$ for $\ell\ge\kappa_B(1,c)$, and $\gamma(3^\ell+c)>H$ for
  $\ell>2(M(s(c)+H)+\lfloor\log_3c\rfloor)+\log_3(1+c)$, $\ell>L(c)$.

The T0012 referee (A) found Corollary B loose: $3V(\Lambda_0)$ suffices instead of $4V(\Lambda_0)$ and the term $L(b)$
is redundant; the stated constants remain valid.

### 3.2 The $\log_3b$ term is necessary (R-0322)

- **R-0322.** The threshold of the explicit affine onset (R-0308) needs a coefficient $\ge2$ on $\log_3b$: for
  $b=2\cdot3^x+1$, $k=2x$ one has $C(3^k+b)\le6x+2<3k+F(1,b)$ with $\delta<2$ (here $3^k+b=(3^x+1)^2$). The formula fails
  at $k=14$ for $(a,b)=(1,17)$: $C(3^{14}+17)=46<3\cdot14+s(17)$, so a threshold depending only on $a,b$ must exceed 14
  there (e.g. $2\log_3(ab)+8$ fails); Λ-free thresholds such as the manuscript's in terms of $C(a)+C(b)$ remain valid
  (wording corrected in RESULTS.md after red team H). The $\log_3a$ term of $\kappa$ is supported only by data (`OBSERVATION`, T0003). — `PROVEN` (first part, with Lemma C(ii)) +
  `COMPUTATIONALLY VERIFIED` (second part).

### 3.3 Exponential onset is necessary for $a=1$ (R-0329)

- **R-0329.** The onset of the affine formula is necessarily exponential in the defect: for $m=2^p$, $0\le j<m$,
  $b=3^m-1-3^j$, $0\le q\le2m-p-3$ and $k=j+m2^q$,
  $$\|3^k+b\|\le3k+p+q+1<3k+s(b)=3k+F(1,b),$$
  via $3^k+b=(3^m-1)(3^jR+1)$, $R=\sum_{i<2^q}3^{mi}$. Hence for $a=1$ the onset exceeds $2^{s(b)-2}$, no threshold
  $c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$ works for all $a\ge1$ (the $a=1$ version of hypothesis (L1) of R-0326 is
  `REFUTED`; for $a\ge2$ see R-0333), and the exponential in Theorem A (R-0308) is necessary up to the constant in the
  exponent ($f(\Lambda)\ge2^{\Lambda-1}-O(\Lambda)$). — `PROVEN`; the cost inequality and its corollary `FORMALLY VERIFIED`
  (Lean `dip`, `dip_corollary` in `lean/IntegerComplexity/Atlas2/Dips.lean`; axioms propext, Classical.choice, Quot.sound),
  the threshold consequences (onset $>2^{s(b)-2}$, refutation of (L1) for $a=1$, $f(\Lambda)\ge2^{\Lambda-1}-O(\Lambda)$) by
  hand, not formalized; table check of 32 cases `COMPUTATIONALLY VERIFIED`.

The cost bounds behind it: $3^m-1=2\prod_{i<p}(3^{2^i}+1)$ gives $\|3^m-1\|\le3m+p-1$, and the doubling
$R_{2n}=R_n(3^{mn}+1)$ gives $\|R\|\le3m(2^q-1)+q+1$. The Lean statements are:

```lean
theorem dip (p j q : Nat) (hp : 1 ≤ p) (hj : j < 2^p) (hq : q + p + 3 ≤ 2*2^p) :
    C (3^(j+2^p*2^q) + (3^(2^p) - 1 - 3^j)) < 3*(j+2^p*2^q) + F 1 (3^(2^p) - 1 - 3^j)

theorem dip_corollary (p : Nat) (hp : 1 ≤ p) :
    ∃ k, 2^(2*2^p - 3) ≤ k ∧ C (3^k + (3^(2^p) - 2)) ≠ 3*k + F 1 (3^(2^p) - 2)
```

Example from the table check: for $b=79$ ($\Lambda_0=7$) the formula fails at $k=4,8,16$ and, by the identity, at $k=32$.
The dips go through **products** ($d=3^m-1\nmid b$), so they do not contradict the subtraction inequality H-0009, which
concerns the sum part of separation (Section 7.2).

### 3.4 Exponential onset for every fixed $a\ge2$ (R-0333)

- **R-0333.** $F(a,b)\ge C_*(a)+s(b)/\sigma(a)$ with $\sigma(a)=\max_{U\mid a}s(U)$. Consequently, for every fixed
  $a\ge2$ ($3\nmid a$), $j\ge\max(1,K(a))$, $m=2^p$ with $a3^j<3^m$, $b=3^m-1-a3^j$ and $\sigma(a)(p+q+2)\le2m-s(a)$,
  $k=j+m2^q$: $\|a3^k+b\|\le3k+C_*(a)+p+q+1<3k+F(a,b)$. The onset is exponential in $\Lambda_0$ for every fixed $a$;
  hypothesis (L1) of T0011 is `REFUTED` in its universal form also for $a\ge2$ (only the T0007-family version,
  $b=(a+1)/3$, remains open). — `PROVEN`; the lower bound for $F$ and the dip inequality are also `FORMALLY VERIFIED`
  (Lean `F_lower`, `dipA` in `lean/IntegerComplexity/Atlas2/DipsA.lean`, valid for every $a>0$; axioms propext,
  Classical.choice, Quot.sound), the refutation of (L1) as a statement about all constants is not formalized;
  independent-context AI check (same model): holds; table check of 18 cases `COMPUTATIONALLY VERIFIED`.

The onset for these $b$ exceeds $j+m2^{\lfloor(2m-s(a))/\sigma(a)\rfloor-p-2}\ge2^{s(b)/\sigma(a)-3}$ (T0016). The Lean
statements:

```lean
theorem F_lower {a b S : Nat} (ha : 0 < a) (hS : ∀ U, U ∣ a → s U ≤ S) :
    s b + S * star a ≤ S * F a b

theorem dipA (a j p q m b S : Nat) (ha : 0 < a) (hj : K a ≤ j) (hp : 1 ≤ p)
    (hm : m = 2^p) (hlt : a*3^j < 3^m) (hb : b = 3^m - 1 - a*3^j)
    (hS : ∀ U, U ∣ a → s U ≤ S) (hq : S*(p+q+2) ≤ 2*m - s a) :
    C (3^(j+m*2^q)*a + b) < 3*(j+m*2^q) + F a b
```

(The condition $j\ge1$ is absent in Lean because it is needed only for $3\nmid b$ in (L1).)

### 3.5 What remains open

- **(L1) for the T0007 family.** Hypothesis (L1) (stated in Section 4.4) asks for Corollary B with a threshold
  *linear* in $\Lambda_0$ and $\log_3(a+b)$. In its universal form it is refuted (R-0329, R-0333). Theorem 7 of T0011
  (R-0326) needs it only for $a=3^{\ell}+c_r$, $b=(a+1)/3$.
  - **R-0338.** If $a$ has no divisors other than 1 and $a$, and $b<a$, then $F(a,b)=C_*(a)+s(b)$; and any factorization
    $D\cdot R+1=3^M$ (odd $D$ included) gives dips $C(a3^k+b)<3k+F(a,b)$ at $k=j+M2^q$ under an explicit cost inequality.
    — `PROVEN` + `FORMALLY VERIFIED` (Lean `F_prime`, `dipG`).
  - **R-0339.** (L1) restricted to the family fails for all constants with $84.11c_1+99.56c_0\le3.4\cdot10^{15}$: the member
    with $a=999(81^{24}-1)/80+11$ (a 47-digit prime, $\ell=98$, $r=72$) has dips at $k=1+98\cdot2^q$, $q\le45$. —
    `COMPUTATIONALLY VERIFIED` (the hypotheses of the formally verified `dipG`: Pocklington certificate, strict-parser
    expressions, Selfridge's bound). This also refutes H-0011. The member has $\ell_{r-1}=\ell-1$, so it is not among the
    gapped members Theorem 7 uses ($\ell\ge c_1(2r+5)+c_0(\ell_{r-1}+2)$); **that version stays open**.
  - **R-0340.** Partial obstruction for gapped members (only when $B<3^y$, a case never observed; all 104 identities found
    have $B\ge3^y$). — first part `PROVEN`; search `OBSERVATION`. A dip scan of 797 members with $r\le4$, $k\le40$
    (EXP-0014) found the onset to be about $2\ell+O(r)$ in that range *(`OBSERVATION`)*.  - **R-0346.** Theorem 7 needs much less: $\#U(X)\ge X^{c}$ follows from the one-point margin (L1\*)
    $C(a3^k+b)\ge3k+C(a)+3$ at one $k\ge c_1(r+1)+c_0(\ell+1)$ per gapped member, since $3N=a(3^{k+1}+1)+1$ bounds $L_1(N)$;
    (L2$_G$) is not needed. — `PROVEN` (conditional theorem).
  - **R-0347.** The threshold $\ell+6$ for (L1\*) (H-0012, pre-registered) is false (certificate); all violations found have
    $k<\ell+\ell_{r-1}$ in that window. The subsequent H-0013 used the second threshold but also fails
    on small members (R-0397). The later restriction $\ell\ge7$ is H-0015, still open.
  - **R-0354, R-0359, R-0361, R-0362** (polynomial thresholds, the Lean reduction, shift transfer, conditions (A)/(B)): see
    Section 8.1.

- **The base of the exponential.** Lower bound $2^{\Lambda-1}-O(\Lambda)$ (R-0329); the threshold $\kappa$ of R-0308 is
  of order $2^{\Lambda/e+O(\log\Lambda)}$ (terms $2M(\Lambda)$ and $V(\Lambda+1)$), with $1/e\approx9.33$. If H-0010 (Section 4.5) holds, a sketch in T0017 gives
  $2^{\Lambda+O(\log\Lambda)}$, i.e. base 2 *(note only; `CONJECTURE` in the note)*.

---

## 4. Barriers

### 4.1 Certificates of bounded level (R-0306)

A certificate of instability of $n$ consists of an expression proving $\|3^jn\|\le u$, a lower bound $\|n\|\ge L$ and
$u-3j<L$; its **level** is $L-3\log_3n$, the defect that the lower bound guarantees. Certificates of stability are defined
analogously.

- **R-0306.** For fixed $s$, $\#\{n\le X:\delta_{st}(n)<s\}=O_s((\log X)^{\lfloor s\rfloor+1})$. Any certificate of
  instability (resp. stability) of $n$ whose lower bounds guarantee defect at most $\lambda$ forces $\delta_{st}(n)<\lambda$
  (resp. $\le\lambda$). Hence certificates of bounded level decide the status of a set of density 0 only. — `PROVEN`
  (elementary + the finite covering theorem by low-defect polynomials of degree $\le s$, `LITERATURE` via Altman–Arias de
  Reyna v6 §1.2, and the proof of Lemma 2.2 of the PR #30 manuscript, valid for $n\ne1$).

All methods we know of that give exact values of $\|n\|$ on infinite sets have bounded level: the low-defect classification
(Altman–Zelinsky, Altman), the affine recurrence of Theorem E, Altman's Thm 9(2). Computations (the table, Altman's
Algorithm 8) have unbounded level but decide only finitely many numbers.

### 4.2 Separation-certified numbers have small defect (R-0307)

- **R-0307.** Every certificate whose lower bound for $\|n\|$ is the exact value of the affine recurrence obtained
  **through the separation lemma with its width condition $k>2M(\Lambda)$, $\Lambda\ge\delta(n)$** (as in Prop. 3.2 of
  the PR #30 manuscript and Theorem A of T0003), for some family $a3^k+b\ni n$, any $a,b$, satisfies
  $\delta(n)<e(\log_2\log_3n-1)$; such $n$ form a set of density 0. — `PROVEN` relative to `LITERATURE`
  (Konyagin–Oganesyan 2026, Thm 2: $\delta(n)>0.06\log_3n$ for almost all $n$; statement read in the source, proof not
  checked).

The proof is one line: $\log_3N\ge k>2M(\delta(N))\ge2^{\delta(N)/e+1}$. *Scope:* the formula
$\|N\|=3k+F(a,b)$ often holds much earlier and may be certified otherwise (e.g. from the table); R-0307 does not cover
such certificates. It applies to every family and to countable unions of families.

### 4.3 The counting barrier (R-0319, R-0315)

- **R-0319.** $\#\{n\le X:\delta(n)\le s\}\le(s/e+1)(8\cdot3^{s/3})^{s/e}(\log_3X+1)^{s/e+1}$ for all $s\ge0$, $X\ge1$
  (uniform in $s$). Hence the numbers $\le X$ whose complexity is certified through the affine recurrence via the
  separation lemma with its width condition (as in R-0307) number at most $\exp((1.524+o(1))(\ln\ln X)^2)$; with R-0317
  the order $\exp(\Theta((\ln\ln X)^2))$ is exact for this method. — `PROVEN` (elementary; uses Lemma 2.1 of the PR #30
  manuscript and R-0307; loop reviewer and T0012 independent-context AI check (same model): re-derivation: holds).

The proof encodes each $n$ by a *skeleton*: split along tight products into terminal factors, each terminal factor along a
tight sum $x+y$ with small $x\le2\cdot3^{s/3}$, recursively; there are at most $s/e$ sum nodes. The constant is
$\beta=(\ln2+e\ln3/3)/(\ln2)^2\approx1.524$. For fixed $s$ the bound is weaker than the known
$\asymp_s(\log X)^{\lfloor s\rfloor+1}$; its point is the uniformity in $s$. The T0008 note says explicitly that it did not
search the literature systematically for such a uniform bound.

- **R-0315.** Barrier: a lower bound $\Delta(n)\ge G$ certified through the affine recurrence via the separation lemma
  with its width condition (as in R-0307) forces $G<e(\log_2\log_3n-1)$; so constructions of Theorem E type cannot give
  $D_{\max}(N)\ge(e+\varepsilon)\log_2\log_3N$. — `PROVEN` (from R-0307).

The construction behind R-0314 (Section 6) reaches $(e/2)\log_2\log_3N$, half of this barrier.

### 4.4 Map of the barrier (R-0323–R-0326)

- **R-0323.** No-go: the trivial bound $\|n\|\ge\lceil3\log_3n\rceil$ never certifies instability; every arithmetic
  progression contains infinitely many stable numbers, so $U$ contains no infinite arithmetic progression. A lower-bound
  method of level $s$ (proving $\|n\|\ge m$ only for $m\le3\log_3n+s$) certifies at most
  $1+(V(s-1)+1)\cdot F(s-1,3^{V(s-1)}X)$ unstable $n\le X$, so $\ge\exp((\ln\ln X)^A)$ ($A>2$) needs
  $s\gtrsim(\ln\ln X)^{A/2}/8$ and $\ge X^c$ needs $s\gtrsim(c\ln X/63.7)^{1/2}$. — `PROVEN` (uses Lemma C(ii) of T0003
  and R-0319).
  *(Here $F(s,Y)$ denotes the bound of R-0319, not the affine price.)*
- **R-0324.** Sharpness of the two exponential steps: $s(3^{2^r}-1)=2^{r+1}>2^{\delta+1.96}$ ($r\ge2$), so no digit-weight
  bound polynomial in $\delta$ exists and weight arguments cannot give separation width below $2^{D-O(1)}$;
  $\gamma(3^{2^r}+1)\le r-1$, so the $\gamma$-margin threshold of Lemma C is exponential for $c=1$. — `PROVEN` (explicit
  expressions).
- **R-0325.** The sum part of the separation lemma follows from the subtraction inequality
  $C(a3^k-c)-3k-C_*(a)>R^*(c):=\max_b(s(b)-C(b+c))$ (for $k\ge K(a)+L(b)$).
  The pre-registered test used $k\ge\lceil2\delta_{st}^{obs}(a)\rceil+4$ on $a\in[1001,10^5]$,
  $c\le\min(250,3^{k/2})$ (10,696 eligible heads, 20,447 pairs $(a,k)$, 0 violations).
  The observed minimum is an upper bound and can postpone the start of the test. The reduction is
  `PROVEN` and the test `COMPUTATIONALLY VERIFIED`
  (finite); H-0009 `CONJECTURE`. (Details in Section 7.2.)
- **R-0326.** Conditional: if Corollary B and the stability/$\gamma$-margin of Lemma C(ii) held with thresholds linear in
  the defect (hypotheses (L1), (L2$_G$), the latter only for the T0007 family), then
  $\#U(X)\ge X^{H(\theta)/(8c_0^2G\ln3)-o(1)}$, a power of $X$. — `PROVEN` (conditional on (L1), (L2$_G$)); note: (L1) in
  its universal form is `REFUTED` (R-0329 for $a=1$, R-0333 for every fixed $a\ge2$); only a T0007-family-specific
  version ($b=(a+1)/3$) could still hold; (L2$_G$) for $r=1$ needs large constants.

The hypotheses of R-0326 (T0011 §3; constants $c_0\ge2$, $c_1\ge1$, $G\ge1$):
- **(L1):** for $a\ge2$, $3\nmid a$, $b\ge1$, $3\nmid b$, $\Lambda_0=\delta_{st}(a)+s(b)$ and every
  $k\ge c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$: $L_j(a3^k+b)-3k=F(a,3^jb)$ for all $j\ge0$.
- **(L2$_G$):** for $3\le\ell_1<\dots<\ell_{r-1}$ with gaps $\ge G$, $c=\sum_{i<r}3^{\ell_i}+11$ and every
  $\ell\ge c_1(2r+5)+c_0(\ell_{r-1}+2)$: $a=3^\ell+c$ is stable, $\|a\|=3\ell+r+2$ and $\gamma(a)>r+2$.

In R-0326, $0<\theta\le\min(1/2,1/(2c_1))$ and $H(\theta)=-\theta\ln\theta-(1-\theta)\ln(1-\theta)$.

**Why the hypothesis is now known to be false in universal form.** (L1) as written quantifies over all $a\ge2$ and
$b\ge1$. R-0333 shows that for every fixed $a\ge2$ there are $b=3^m-1-a3^j$ with dips at $k$ exponentially large in
$\Lambda_0$ while $\log_3(a+b)<m$; R-0329 does the same for $a=1$. So (L1) fails for every choice of $c_0,c_1$. R-0326 remains
true as an implication, and its proof uses (L1) only for $a=3^{\ell_r}+c_r$, $b=(a+1)/3$; that restricted version is open.
For (L2$_G$), T0011 shows $\gamma(3^{16}+11)\le3$ (using the divisor 4), which refutes it with $(c_0,c_1)=(2,1)$, and the
table data for $\ell\le20$ force $7c_1+4c_0>20$ *(note only; the RESULTS row says only "needs large constants")*. A route
to $\#U(X)\ge X^c$ therefore needs the family-specific (L1) and (L2$_G$), another construction with provably linear
thresholds, or a lower-bound method that is not based on separation.

The map is completed by R-0330 (Section 7.3; the literal product part of separation fails in the data, `OBSERVATION`)
and by the $\gamma$-margin being genuinely exponential for $c=1$ (R-0324) and, per T0011 (Tvrzení 5), for $c=11$, i.e.
for the T0007 family with $r=1$.

### 4.5 The weight exponent (R-0334, H-0010)

The separation width $2M(\Lambda)$ and the bound $K\le V(\delta_{st})$ both come from the digit bound
$s(n)\le2^{\delta(n)/e}$.

- **R-0334.** A pure digit-sum bound $s(n)\le2^{\kappa\delta(n)}$ holds for all $n$ only with $\kappa\ge1/e$ ($n=2$), so the
  manuscript's exponent is optimal for its inductive method. The pre-registered test on 2,279,679 structured
  inputs beyond the table used expression costs $U\ge C(n)$. Its statistic $\log_2s(n)-U+3\log_3n$
  is a **lower** bound on $\log_2s(n)-\delta(n)$. Its maximum was about 2.392. No violation was detected.
  The exact table through $4\cdot10^9$ has maximum about 2.392 at $1934950400$ ($s=32$).
  The exponent claim is `PROVEN` and these finite calculations are `COMPUTATIONALLY VERIFIED`.

**H-0010** (`CONJECTURE`) asks for $s(n)\le2^{\delta(n)+3}$ for all $n\ge1$.
Multiplying two bounds of the form $B2^\delta$ pays $B^2$ in the naive product step.
A different induction could use additional structure. The family $3^{2^r}-1$ gives
$\log_2s-\delta\to2$ from below.
*Would refute it:* any $n$ with $s(n)>2^{\delta(n)+3}$.

- **R-0341.** For every $n$ with $\delta(n)<43\delta(2)\approx4.61$: $s(n)\le2^{\delta(n)+2.39267}$; the supremum of $\log_2s-\delta$
  over this range lies in $[2.391885,2.39267]$ (lower end $n=2^{15}(3^{10}+1)=1934950400$). Every such $n$ is $3^j$ times a
  leader efficiently represented by a pair of the covering $S_{43}$; digit sums are bounded per region of large and small
  variables, the defect by monotonicity. — `PROVEN` conditional on the covering $S_{43}$ being correct (as R-0332) and TCS
  Prop. 2.14; the finite maximum computed by two implementations over coverings from both implementations. So H-0010 holds
  on an infinite set; the asymptotic statement is open.
- **R-0342.** If H-0010 holds, Theorem A holds with threshold $\min(\kappa,\kappa_H)$, $\kappa_H=2^{\Lambda+O(\log\Lambda)}$, so with
  R-0329 the base of the exponential is exactly 2; unconditionally, for $\Lambda<3.61$ the threshold is of order $2^{\Lambda+O(1)}$
  (about $3.5\cdot10^3$ instead of $1.7\cdot10^{14}$ at $\Lambda=3.6$). — `PROVEN` conditional on H-0010, resp. under the
  conditions of R-0341.
- **R-0343.** H-0010 holds for all $n<3^{97}$ and, with Konyagin–Oganesyan Thm 2, for all $n$ outside a set of density zero;
  a counterexample needs $n\ge3^{97}$ and $4.61\le\delta(n)<\log_2s(n)-3$. — `PROVEN` under the conditions of R-0341;
  density part relative to `LITERATURE`.
- **R-0348.** A general proof of H-0010 would give $\|2^k\|\ge3k\log_32+\log_2s(2^k)-3$; in the separated regime only constant
  nodes contribute. The naive product estimate adds two allowances $\beta$. The extremal constant node is $2^{15}$. — (a), (b) `PROVEN`,
  (c) `COMPUTATIONALLY VERIFIED`.
- **R-0349.** For every finite set of primes $P$, the $P\cup\{3\}$-units of defect $<D$ are $3^j$ times finitely many numbers;
  hence $\|2^a3^b\|-3\log_3(2^a3^b)\to\infty$ as $a\to\infty$ (ineffective). — `PROVEN` relative to `LITERATURE` (Altman
  2015 Thm 4.10, read in the source; Evertse–Schlickewei–Schmidt 2002, statement taken from the abstract only); checked by an
  independent-context AI referee (same model). An effective version is R-0357.

---


**Update 2026-12-24 (T0031, T0035): H-0010 up to a polynomial factor.**

- **R-0356 (Věta W).** For every $n\ge1$:
  $s(n)\le2^{\delta(n)+1}(\delta(n)+2)^2(14.5+2.53\log_2(\delta(n)+2))$. So H-0010 holds up to a factor polynomial in $\delta$, and
  $\log_2\max\{s(n):\delta(n)<D\}=D+O(\log D)$ (sharp by $n=3^{2^r}-1$, R-0324). *Proof idea:* Altman's building-up covering
  (2015, Thm 4.10) has degree $\le k-1$ for leaders of defect $<k\alpha$ and explicit bounded constants ($B_\alpha$, $T_\alpha$, a
  solid $b$), so its coefficients are $\le3^{c_\alpha k^2}$ and it has $\le2^{k-1}$ monomials; take $\alpha=1-1/(\delta+2)$. — `PROVEN`
  relative to `LITERATURE` (Altman 2015 Thm 4.10 with proof, read; Altman–Zelinsky 2012 Thm 4.4 (= Altman 2015 Thm 2.9) and
  Thm 1.6, read); checked by an independent-context AI referee (same model).
- **R-0357 (effective growth).** $\|2^a3^b\|-3\log_3(2^a3^b)\ge\log_2N_3(2^a)-(2+o(1))\log_2\log_2N_3(2^a)$, where $N_3$ is the number
  of nonzero ternary digits, hence $\ge(1-o(1))\log_2\log a$ by Stewart's theorem. More generally, for a finite set $P$ of primes
  ($3\notin P$), a $P$-unit $m$ and $j\ge0$: $\delta(3^jm)\ge(1-\varepsilon)\log_2\log\log m$ for $m\ge m_0(P,\varepsilon)$, with $m_0$
  effectively computable (effective version of R-0349). Also $\delta((3^m-1)/2)=\Theta(\log m)$. — `PROVEN` relative to
  `LITERATURE` (R-0356; Bugeaud–Kaneko, arXiv:1704.00432, Cor. 1.5, effective, statement read in the source; Stewart 1980
  cited via Altman–Zelinsky 2012 p. 5).
- **R-0358 (base 2).** Theorem A holds unconditionally with threshold $2^{\Lambda+O(\log(\Lambda+2))}+O(\log(a+b))$; with R-0329
  the base of the exponential onset is exactly 2 (previously conditional on H-0010, R-0342). Also
  $K(n)\le2^{\delta_{st}(n)+O(\log(\delta_{st}(n)+2))}$, hence $K_{\le N}\le N^{0.3503+o(1)}$ (was $N^{3.268}$, R-0314). — `PROVEN`
  relative to `LITERATURE` (R-0356 and the list of the three uses of the weight bound in Theorem A from T0022 Věta 2); checked
  by an independent-context AI referee (same model).
- **R-0360 (checks of the input).** Lemma W1 (the list of leaders with $\delta<1$ used in R-0356) agrees with the table: every
  leader $2\le n\le4\cdot10^9$ with $\delta(n)<1$ is one of $3$, $2^a$ ($a\le9$), $5\cdot2^a$ ($a\le3$), $7\cdot2^a$ ($a\le2$), $13$, $19$,
  $3^j+1$ (36 numbers), as Altman–Zelinsky 2012 Thm 1.6 predicts; the last combinatorial step is machine-checked
  (`s_terms_bound`). — `COMPUTATIONALLY VERIFIED` (R-0303 table, `w1scan.c`) + `FORMALLY VERIFIED` (axioms propext, Quot.sound).

**Corrections of earlier notes.** T0022 (§3) and T0026 had concluded that this route to H-0010 was blocked; it is not, because
the building-up covering has degree $\le k-1$ with explicit constants. Their task notes now carry correction sections
("Doplnění po T0031", "Oprava po T0031"), and RESULTS rows R-0314, R-0342 and R-0348 carry pointer notes. The obstruction of
R-0348 concerns only the exact constant 3 in H-0010. Exact H-0010 remains `CONJECTURE`.

#### Sharp bounded-defect constants (T0059)

For $k\ge2$ write $N_k=2^{15}\prod_{i=0}^{k-3}(3^{10\cdot2^i}+1)$, with empty product 1.

- **R-0404.** For $k=2,3,4$ the maximum of $\log_2s(n)-\delta(n)$ over $\delta(n)<0.99k$ is
  $c_k=k+2-C(N_k)+3\log_3N_k$. Here $(N_2,N_3,N_4)=(32768,1934950400,6746754873363660800)$
  and the costs are $30,61,122$. This uses the covering theorem, leader reduction and the finite
  region bounds (628, 31,561 and 1,346,459 pairs). The two Lean lemmas in `DefectMono.lean` and `s_sum_terms` in `Weight.lean`
  supply local steps. Coverage and the enumeration remain separate obligations.
- **R-0405.** The expression for $N_4$ costs $30+31+61=122$. A cost at most 121 would give
  $\delta(N_4)<2.61<2.97$ and $\log_2s(N_4)-\delta(N_4)>3.39>c_3$, contradicting R-0404
  already at $k=3$. This proves equality under those assumptions. Under B-6 the upper certificate
  is verified and the standalone exact value awaits a checker-accepted lower certificate.
- **R-0406.** For all $k\ge2$, $s(N_k)=2^{k+2}$ and the displayed products cost
  $30\cdot2^{k-2}+k-2$. These upper costs give increasing lower bounds on $\log_2s(N_k)-\delta(N_k)$
  with limit $c_\infty=c_2-3\log_3(1-3^{-10})=2.391885156\ldots$. No smaller universal constant
  can work. The digit bound $s(n)\le2^{\delta(n)/e}$ gives $\delta(N_k)\ge e(k+2)\to\infty$.
  This direction does not require optimality of the products for larger $k$.

## 5. Least witnesses

### 5.1 Theoretical bounds (R-0309–R-0311)

- **R-0309.** A single prescribed drop $d_h=G$ has a witness $n$ with
  $\log_2\log_3n\le\Xi/e+\log_2(\Xi/e)+\log_250$, $\Xi=2G+2h+3$. — `PROVEN` (as R-0308).
- **R-0310.** Every nonzero finitely supported drop pattern with $R$ drops, last drop $K$, largest gap $h$ and sum
  $\Delta$ has a witness $w$ with
  $\log_2\log_2\log_3w\le R+5.23+\max\{(h+5)/e+\log_2((h+5)/e)+4.40,\ \log_2(\Delta+RK+K+R+1)+5.91\}$ (fixed height
  three, instead of a tower of height $\approx R+2$ from the manuscript's thresholds read literally). — `PROVEN`
  (self-checked; T0012 independent-context AI check (same model): step-by-step check against §5–§7 of the manuscript:
  holds after allowing $+2$ for the ceiling step in T0003, constants unchanged).
- **R-0311.** $w(d)\ge2^{(\Delta-1)/(3-3\log_32)}$. A witness with $K(n)\ge K$ has $\log_2n\ge0.0968\cdot\log_2K-O(\log\log K)$.
  — `PROVEN` (from §2 of the manuscript).

R-0309 is double exponential, R-0310 triple exponential of fixed height; the lower bound is single exponential in
$\Delta$ and polynomial in $K$ with the logarithmic loss above. For $h=G=1$, R-0309 gives $\log_2\log_3w\le77.0$. The actual
minima (below) are incomparably smaller. T0003 §7 explains why this method cannot give a single-exponential bound: digit
separation needs $k>2M(\Lambda)$, and R-0324 shows that weight arguments are necessarily exponential.

### 5.2 Exact minima for the first drop, from the table (R-0312, R-0304)

The step-$h$ value of $n$ is visible in the table for all $n\le4\cdot10^9/3^h$, so the following minima are exact (no
censoring). They concern the **first** drop only, not the whole pattern.

- **R-0312.** Least $n$ with $d_1=\dots=d_{h-1}=0<d_h$: 1, 3019, 1787, 10929, 3643, 38249, 249779, 217697 for
  $h=1..8$ (for $h\ge9$ none **with** $3^h n\le4\cdot10^9$). Least $n$ with $d_1(n)\ge G$: 1, 683, 166571, 4721323, 536522243 for
  $G=1..5$ (none $\le4\cdot10^9/3$ for $G=6$); $\|536522243\|=64$, $\|3\cdot536522243\|=62$. —
  `COMPUTATIONALLY VERIFIED` (table R-0303; the $d_1=5$ values also by `algorithms/exact_single.py` over the $4\cdot10^8$
  table; certificate `certificates/atlas2/ATLAS2-T0003-3x536522243.json`).

| $h$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| least $n$ with first drop at step $h$ | 1 | 3 019 | 1 787 | 10 929 | 3 643 | 38 249 | 249 779 | 217 697 |
| $\log_3n$ | 0 | 7.29 | 6.82 | 8.46 | 7.46 | 9.60 | 11.31 | 11.19 |

| $G$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| least $n$ with $d_1(n)\ge G$ | 1 | 683 | 166 571 | 4 721 323 | 536 522 243 |
| $\log_3n$ | 0 | 5.94 | 10.94 | 13.99 | 18.30 |

- **R-0304.** $K(217697)\ge8$: $\|217697\|=40$, $\|3^7\cdot217697\|=61$, $\|3^8\cdot217697\|\le63$. Least $n$ with first
  drop at step 6, 7, 8: 38249, 249779, 217697. — `COMPUTATIONALLY VERIFIED` (R-0303 table; upper bound also by
  `certificates/atlas2/ATLAS2-T0001-3P8x217697.json`).

**H-0006.** The universal finite bound of 150 million is `REFUTED`. An extension through
$27\cdot150\,000\,000$ excludes even the prefix `004` up to that input limit. T0004 found
4, 10, 11 and 9 prefix minima out of 4, 10, 20 and 35 for lengths 1 to 4, respectively
(sum at most 4, positive final digit). Of the 34 found, 30 have certified tails.
The earlier 27/31 count below concerns a selected subset. The asymptotic proposal
$\log_3w(d)=O(K+\Delta)$ remains open (`OBSERVATION`).

### 5.3 The certificate method and its conditions

To know the **whole** pattern of $n$ one needs $C_*(n)$ exactly, i.e. a lower bound $C_*(n)\ge v$ matching an observed
$L_j(n)=v$. Three methods were used.

1. **Altman's stability criterion** (A45, Thm 9(2), `LITERATURE`): a number with $\delta<\delta(107)\approx3.2398$, other
   than 1, is stable. If some observed $3^rn$ has $\delta(3^rn)<\delta(107)$, the pattern of $n$ is decided. Only 557,107 of
   the $1.33\cdot10^9$ numbers $\le4\cdot10^9/3$ are decided this way (T0004). Lower bounds for $w(d)$ come from *prefix
   minima*: a witness has prefix $(d_1,\dots,d_K,0^m)$, which is visible for all $n\le4\cdot10^9/3^{K+m}$.
2. **Altman's Algorithm 8** (his program `stabinfo`, run once per number, outside the repository; T0009). Under the B-6
   rule this gave only `CONJECTURE` (one third-party program, no checkable certificate).
3. **Own certificates (T0015, T0018, EXP-0013).** The claim certified is $C_*(n)\ge v$. Principle: if $S$ is a covering of
   the set $B_r$ of leaders of defect $<r$ by low-defect pairs $(f,C)$, and $(v-1)-3\log_3n<r$, then a hypothetical
   $C_*(n)\le v-1$ would make $3^{K(n)}n$ a leader of defect $<r$, represented as $3^if(3^{n_1},\dots)$ by some
   $(f,C)\in S$ with cost $C+3\sum n_t+3i$; Algorithm 7 (A45 §6.1) shows that every such representation of every $3^kn$
   costs at least $v+3k$. Components:
   - coverings $S_k$ of $B_{k\delta(2)}$ built by our own code from the constructive proof of Altman 2015 (Michigan Math. J.,
     arXiv:1310.2894) Thm 4.10, with pruning rules R1–R5, D1, D2 that preserve the covering invariant;
   - Algorithm 7 in two implementations (a literal one following A45 Lemma 6.1 and a structural search), which must agree;
   - a checker that parses a JSON certificate with a **pinned statement**, **always rebuilds** $S_K$ and compares its
     SHA-256 (so a supplied covering file cannot be trusted silently), performs the exact integer test
     $3^{v-1}2^{3K}<n^33^{2K}$, i.e. $(v-1)-3\log_3n<K\delta(2)$, and runs Algorithm 7 over all pairs;
   - **negative controls:** in T0015, four tampered certificates (value raised by one; one pair removed from the covering;
     a pair's cost lowered; altered statement) are rejected, all for $n=1787$ at level 34; in T0018, 40 false claims
     $v=v_{obs}+1$ at levels 23–30 are rejected; at levels 40–43 four further false claims were run afterwards (EXP-0013
     run 3, prompted by red team H): all four rejected, value 36 found. Before that run there were no negative controls
     at levels 40–43, which R-0332 (249779), R-0335 (seven patterns) and R-0336 use. The second implementation (T0020)
     also rejected false claims at levels 41–43.
   - **batch mode (T0018, EXP-0013):** R-0335 and R-0336 used `batch_cert.py`, which builds $S_2,\dots,S_{k_{\max}}$ in
     process and compares canonical SHA-256 only for $S_{34}$ and $S_{40}$ with T0015; the hashes of $S_{41..43}$ are
     recorded in EXP-0013 but have no independent reference.
   - **validations:** $S_{12}$ covers exactly the 136 leaders $<4\cdot10^9$ with $\delta<12\delta(2)$ (matching
     Altman–Zelinsky 2012 Thm 5.1); $S_k$ covers all leaders $<4\cdot10^9$ of defect $<k\delta(2)$ for $k\le34$ and
     $k=40$; $S_{34}$ agrees with Altman's own `lowdefect 34` output on these leaders; Algorithm 7 over $S_{34}$ reproduces
     $C_*(n)$ from the table for all 5,130 covered $n\le6000$.

**The B-6 rule** (CLAUDE.md §4, adopted 2026-12-14): an exact value from a pruned search is `COMPUTATIONALLY VERIFIED` only
with (a) an upper-bound expression accepted by `certificates/verify.py` and (b) a lower-bound certificate accepted by a
checker with the statement pinned, plus a rejected tampered copy; agreeing solvers without (b) give `CONJECTURE`. Here the
rule is applied to $C_*(n)$: the upper side $C_*(n)\le v$ comes from the complete, independently checked table (R-0303),
the lower side from the certificate.

**Conditions** under which the certified values hold (as recorded for R-0332, and by reference for R-0327, R-0335,
R-0336):
- (A1) theorems from the literature, not re-checked by us (`LITERATURE`): Altman–Zelinsky 2012 Thm 4.4, Altman 2015
  Thm 4.10, Altman TCS 2016 Thm 4.8 and Prop. 2.14, A45 Lemma 6.1 (and the correctness of Algorithm 7);
- (A2) soundness of the pruning rules R1–R5, D1, D2 of `build.py` (proof sketches in the code; checked rule by rule
  against the papers and the code by an independent-context AI referee with the same model, verdict "sound"; no human);
- the table R-0303;
- the covering construction exists in **two independent implementations** (T0020: written in a fresh context, same
  model, from the papers without reading the first). Their $S_{34}$ cover exactly the same leaders, and every certificate
  and batch item gives the same verdict. For 1787, 3643, 10929 there is in addition agreement with Altman's independent
  program. Both constructions are validated only below $4\cdot10^9$.

### 5.4 Results

- **R-0313.** Least witnesses of whole drop patterns: $w((2))=683$ and $w((3))=166571$ (also the least $n$ with
  $\Delta(n)=2$ is 683); $3019\le w((0,1))\le3641$ and $3019\le\min\{n:K(n)=2\}\le3641$; for the other patterns with
  $K\le4$, $\Delta\le4$ only lower bounds (prefix minima, table in T0004). (Partly superseded: $w((0,1))=3019$ by R-0332;
  further patterns exact in R-0335, R-0336.) — `COMPUTATIONALLY VERIFIED` (complete table,
  R-0303) + `LITERATURE` (stability by Altman A45 Thm 9(2), the $\Delta$ bound by Thm 9(3)).
- **R-0327.** $w((0,0,1))=1787$, $w((0,0,0,1))=10929$, $w((0,0,0,0,1))=3643$, and these are the least $n$ with
  $K(n)=3,4,5$. Lower bounds from the $4\cdot10^9$ table; upper side from one run of Altman's Algorithm 8 (`stabinfo -s -a`:
  all drops (3,1), (4,1), (5,1)). — `COMPUTATIONALLY VERIFIED` (upgraded in T0015: B-6 certificates accepted by our own
  pinned checker, tampered copies rejected, agreement with Altman's independent program; conditional on the `LITERATURE`
  theorems and pruning lemmas listed in R-0332); lower bounds `COMPUTATIONALLY VERIFIED`.
- **R-0332.** Certified stable complexities: $C_*(3019)=26$ ($K=2$), $C_*(14513)=30$ ($K=4$), $C_*(38249)=33$ ($K=6$),
  $C_*(249779)=39$ ($K=7$), and again $C_*(1787)=24$, $C_*(3643)=26$, $C_*(10929)=29$. Hence $w((0,1))=3019$,
  $w((0,0,0,0,0,1))=38249$, $w((0,0,0,0,0,0,1))=249779$, and the least $n$ with $K(n)=k$ for $k=2..7$ are 3019, 1787,
  10929, 3643, 38249, 249779. $C_*(217697)\in\{38,39\}$ (settled by R-0337). — `COMPUTATIONALLY VERIFIED` (B-6: certificate $C_*(n)\ge v$
  accepted by our pinned checker, which rebuilds a covering of $B_{K\delta(2)}$ by Altman 2015 Thm 4.10 and runs A45
  Algorithm 7 in two forms; tampered copies rejected), conditional on AZ2012 Thm 4.4, Altman 2015 Thm 4.10, TCS 2016
  Thm 4.8/Prop 2.14, A45 Lemma 6.1 (`LITERATURE`) and on the pruning lemmas R1–R5, D1, D2 of `build.py` (checked rule by
  rule against the papers and the code by an independent-context AI referee, same model: sound); two independent
  implementations agree (T0020).
- **R-0335.** Exact least witnesses $w(d)$ for 23 drop patterns with $K\le4$, $\Delta\le4$ (full table below); the least
  $n$ with $\Delta(n)=3$ lies in $\{98999,103319,166571\}$ (was $[1439,166571]$) and the least $n$ with $\Delta(n)=4$ lies
  in $[590399,4721323]$ (was $\ge11807$). — `COMPUTATIONALLY VERIFIED` (B-6 certificates, batch mode; same conditions as
  R-0332; two implementations). *(The $\Delta=3$ part is sharpened by R-0336. As for R-0336, negative controls at levels
  ≥ 40 came only with EXP-0013 run 3.)*
- **R-0336.** The least $n$ with $\Delta(n)=\|n\|-\|n\|_{st}=3$ is 166571 (T0018 certificates for all smaller $n$ plus
  $C_*(98999)=37$ and $C_*(103319)\ge37$ at levels 43, 42). Also $w((2,0,2))=54208439$, $w((0,0,1,2))=36727331$,
  $w((0,0,1,1))=2671367$, $w((0,1,0,1))=1902899$ (27 of the 31 patterns of T0004 now exact). —
  `COMPUTATIONALLY VERIFIED` (B-6 certificates; same conditions as R-0332; tampered copies and negative controls were run
  at covering levels ≤ 40 in T0015/T0018, not separately at levels 41–43).
- **R-0337.** $C_*(217697)=39$, so $K(217697)=8$ with drop pattern $(0,0,0,0,0,0,0,1)$, and 217697 is the least $n$
  with $K(n)=8$. — `COMPUTATIONALLY VERIFIED` (B-6 certificate at level 42, accepted by both implementations; same
  literature conditions as R-0332).
- **R-0345.** $\Delta(n)\le3$ for every $n<1081079$; the least $n$ with $\Delta=4$ lies in $[1081079,4721323]$. A full decision
  needs covering level 53; per the tightened strategy (no level increases for single numbers) it is not attempted. —
  `COMPUTATIONALLY VERIFIED` (B-6, level 44; two implementations for the level-43/44 items).

All of these are finite statements about specific numbers.

**Table 5.1. Least $n$ with $K(n)=k$.**

| $k$ | least $n$ | $C_*(n)$ | source |
|---:|---:|---:|---|
| 1 | 1 (107 among $n\ge2$) | 0 (15) | *note only (T0004/T0015)*: 107 is the least unstable $n\ne1$ by A45 Thm 9(1), `LITERATURE` |
| 2 | 3 019 | 26 | R-0332 |
| 3 | 1 787 | 24 | R-0327, R-0332 |
| 4 | 10 929 ($=3\cdot3643$) | 29 | R-0327, R-0332; among $3\nmid n$: 14 513 has $K=4$, $C_*=30$ (R-0332), and is the least such by the T0004 lower bound |
| 5 | 3 643 | 26 | R-0327, R-0332 |
| 6 | 38 249 | 33 | R-0332 |
| 7 | 249 779 | 39 | R-0332 |
| 8 | 217 697 | 39 | R-0337 (every smaller $n$ has no drop at step 8 in the table, R-0312) |

**Table 5.2. Least $n$ with $\Delta(n)=d$.**

| $d$ | least $n$ | source |
|---:|---|---|
| 1 | 1; 107 among $n\ge2$ | *note only (T0004)*, A45 Thm 9(1) `LITERATURE` |
| 2 | 683 ($\|683\|=22$, $C_*=20$) | R-0313 |
| 3 | 166 571 ($\|n\|=39$, $C_*=36$) | R-0336 |
| 4 | in $[590\,399,\ 4\,721\,323]$ | R-0335 (590 399 needs level $K=44$) |

**Table 5.3. Least witnesses of drop patterns** (pattern $d_1d_2\dots d_K$; "level" is the covering level $K$ used for the
certificate; for undecided patterns the lower bound is the prefix minimum from the table, part of R-0313).

| pattern | $w(d)$ | $C_*$ | level | row | | pattern | $w(d)$ | $C_*$ | level | row |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| 2 | 683 | 20 | Thm 9(2) | R-0313 | | 011 | 670 739 | 41 | 34 | R-0335 |
| 3 | 166 571 | 36 | Thm 9(2) | R-0313 | | 012 | 11 553 779 | 49 | 34 | R-0335 |
| 4 | 4 721 323 | 46 | 34 | R-0335 | | 021 | 30 450 419 | 52 | 40 | R-0335 |
| 01 | 3 019 | 26 | 34 | R-0332 | | 101 | 127 507 | 36 | 34 | R-0335 |
| 02 | 55 997 | 34 | 34 | R-0335 | | 102 | 2 272 463 | 45 | 40 | R-0335 |
| 03 | 2 657 849 | 44 | 34 | R-0335 | | 111 | $\ge$ 21 336 179 | | (46) | R-0313 |
| 04 | 40 324 589 | 52 | 34 | R-0335 | | 201 | 1 150 763 | 43 | 40 | R-0335 |
| 11 | 22 643 | 32 | 34 | R-0335 | | 202 | 54 208 439 | 54 | 41 | R-0336 |
| 12 | $\ge$ 1 081 079 | | (48) | R-0313 | | 0001 | 10 929 | 29 | 34 | R-0327/0332 |
| 13 | 93 019 847 | 55 | 40 | R-0335 | | 0002 | 229 553 | 38 | 34 | R-0335 |
| 21 | 203 999 | 38 | 34 | R-0335 | | 0003 | 44 812 401 | 53 | 40 | R-0335 |
| 22 | $\ge$ 95 661 719 | | (45) | R-0313 | | 0011 | 2 671 367 | 46 | 43 | R-0336 |
| 31 | $\ge$ 142 990 559 | | (54) | R-0313 | | 0012 | 36 727 331 | 53 | 42 | R-0336 |
| 001 | 1 787 | 24 | 34 | R-0327/0332 | | 0101 | 1 902 899 | 45 | 43 | R-0336 |
| 002 | 85 523 | 35 | 34 | R-0335 | | 1001 | 153 071 | 37 | 34 | R-0335 |
| 003 | 6 586 523 | 48 | 40 | R-0335 | | 1002 | 9 224 819 | 49 | 40 | R-0335 |
| | | | | | | 2001 | 1 377 359 | 43 | 34 | R-0335 |

In addition $w((0,0,0,0,1))=3643$, $w((0,0,0,0,0,1))=38249$, $w((0,0,0,0,0,0,1))=249779$ (R-0327, R-0332). The prefix
minima agree with the examples in Altman's A45 Table 1 (4721323, 1081079, 203999, 153071 are the least among his entries).
Undecided: patterns 12, 22, 31, 111 (levels 45–54 would be needed), the least $n$ with $\Delta=4$ (590399 needs level 44,
a full decision at least level 48 because of 1081079) and $K(217697)$.

*Remark on the "least such n" in R-0316 (Section 6.3):* that row reports observed (censored) values from the table; e.g.
$(1,1)$ with $w=22643$ and $(2,0,1)$ with $w=1150763$ are now certified exactly (R-0335), but the claim that no smaller
$n$ has $\min(K,\Delta)\ge2$ (resp. 3) is a statement about observed values only.

---

## 6. Stabilization length and total drop

Let $K_{\le N}=\max_{n\le N}K(n)$, $D_{\max}(N)=\max_{n\le N}\Delta(n)$, $\lambda=\log_2\log_3N$.

### 6.1 Bounds (R-0314–R-0316)

- **R-0314.** For all $n$: $\Delta(n)\le\delta(n)\le c_1\log_3n+O((\log n)^{2/3}(\log\log n)^{4/3})$,
  $c_1=C_{avg}\ln3-3\approx0.55517$, and $K(n)\le n^{3.2672+o(1)}$; hence $D_{\max}(N)\le(0.5552+o(1))\log_3N$ and
  $K_{\le N}\le N^{3.268+o(1)}$ (previously $1.7549\log_3N$ and $N^{10.33}$). Lower bounds:
  $K_{\le N},D_{\max}(N)\ge\lfloor(e/2)(\lambda-\log_2\lambda-5.65)-5/2\rfloor$ and
  $\min(K,\Delta)\ge\lfloor(e/4)(\lambda-\log_2\lambda-5.65)-3/4\rfloor$ on one $n\le N$. — `PROVEN` relative to
  `LITERATURE` (Konyagin–Oganesyan 2026, Thm 1, statement read in the source; numerical value $C_{avg}\approx3.236$ as
  read, its closed form was garbled in extraction and not re-checked) and R-0309.
  *Update:* the bound for $K$ is superseded by $K_{\le N}\le N^{0.3503+o(1)}$ (R-0358, Section 4.5).

The upper bounds insert Konyagin–Oganesyan's Thm 1 ($\|n\|\le C_{avg}\ln n+C(\ln n)^{2/3}(\ln\ln n)^{4/3}$,
$C_{avg}\approx3.23606$) into Lemma 2.2 and $V(D)\le\Phi(D)$; this is a substitution of a stronger literature bound, not a new
method. The lower bounds come from R-0309 with $G=1$ or $h=1$; they become positive only for $\lambda\gtrsim77$, i.e. for
astronomically large $N$. The gap in order remains: $\log\log N$ against $\log N$ for $\Delta$, $\log\log N$ against a
power of $N$ for $K$.

- **R-0315** (barrier, Section 4.3): no separation-based construction gives $D_{\max}(N)\ge(e+\varepsilon)\lambda$.
  — `PROVEN` (from R-0307).
- **R-0316.** $K_{\le N}\ge i$ from $N=3019,1787,10929,3643,38249,249779,217697$ for $i=2..8$; $D_{\max}(N)\ge i$ from
  $N=683,166571,4721323,536522243$ for $i=2..5$; $\min(K,\Delta)\ge2$ at 22643, $\ge3$ at 1150763 (least such $n$ visible within the table horizon; certified least
  $n$ with $K=k$ in R-0332). —
  `COMPUTATIONALLY VERIFIED` (table R-0303).
  *(These are thresholds from which the inequality is known to hold; for $\Delta\ge4$ the true least $n$ may be smaller
  than 4721323, since the least $n$ with $\Delta=4$ is only known to lie in $[590399,4721323]$ (R-0335). See also the remark
  at the end of Section 5.4.)*

**H-0007** (`OBSERVATION`, working hypothesis, not a `CONJECTURE`): $D_{\max}(N)\asymp\log N$. Data: the least $n$ with
$d_1\ge G$, $G\le5$, has $\log_3n\approx4.1G-2$, so $D_{\max}(N)\gtrsim0.24\log_3N$ for $N\le4\cdot10^9$. *Would count
against it:* the least $n$ with $d_1\ge6$ above $3^{28}$ once a larger table exists.

### 6.2 H-0008: is $K$ linear in the defect? (R-0320, R-0321)

**H-0008** (registered before its test as `CONJECTURE`; **`REFUTED`** by T0040, R-0365, see Section 8.2). (a) For every **unstable** $n\ne1$: $K(n)\le2\delta_{st}(n)-2$.
(b) Every terminal factor $w>3$ of a leader with $3\mid w$ and no tight product satisfies
$\nu_3(w)\le2\delta(w)-2$. Consequence of (a): $K(n)=O(\log n)$ and $K_{\le N}=O(\log N)$, against the proven
$N^{3.27}$ (now $N^{0.3503+o(1)}$, R-0358). (As first registered, (a) read "for every $n\ne1$"; that version is `REFUTED` by every stable $n$ with
$\delta_{st}<1$, e.g. $n=2$, and was restated.)

- **R-0320.** If $w=3^vw'>3$ ($v\ge1$, $3\nmid w'$) has no tight product, then $d_v(w')>0$, so $K(w')\ge v$ and
  $\delta_{st}(w')\le\delta(w)$. Hence "$K(n)\le2\delta_{st}(n)-2$ for all unstable $n\ne1$" and
  "$\nu_3(w)\le2\delta(w)-2$ for all terminal $w>3$ divisible by 3" are equivalent. — `PROVEN` (elementary).
- **R-0321.** No violation of $K_{obs}(n)\le2(L_J(n)-3\log_3n)-2$ among the 65,182,821 observed-unstable
  $1<n\le4\cdot10^9/3$, or of $\nu_3(w)\le2\delta(w)-2$ among the 27,178,088 terminal $3<w\le4\cdot10^9$
  with $3\mid w$. This finite test is `COMPUTATIONALLY VERIFIED`. H-0008 is `REFUTED` (Section 8.2).

The smallest slack was 0.213, at $n=3643$ ($K=5$, $\delta_{st}\approx3.61$) and at $w=885249=3^5\cdot3643$: the constant 2
is nearly sharp in the data. Neither form can be proved by induction from the other: when the leader $3^Kn$ is itself
terminal, (b) for it leads back to (a) for $n$. The obstacle (T0013, T0017) is to bound $\nu_3$ of a terminal factor
$w=x+y$ directly; numbers such as $3^{2^r}-1$ show that the congruence $y\equiv-x\pmod{3^{\nu_3(w)}}$ together with small
defect only gives an exponential bound, so terminality itself must be used.

---

- **R-0344.** H-0008 holds for all $n$ with $\delta_{st}(n)<43\delta(2)\approx4.61$: every unstable $n\ne1$ there has
  $K(n)\le2\delta_{st}(n)-2$, so $K(n)\le7$. Same region method over the coverings; non-efficient points discarded only with
  explicit cheaper expressions. — `PROVEN` conditional on the covering $S_{43}$ (finite step in two implementations;
  independent-context AI referee re-checked all regions exactly).


## 7. Density data, the subtraction inequality, and the product part

### 7.1 Data on the share of unstable numbers (R-0303–R-0305, H-0005)

- **R-0305.** Fixed-horizon shares of numbers with an observed drop, by dyadic block, for $n\le4\cdot10^9/3^H$ (tables in
  T0001 README §3); e.g. for $3\nmid n$ and $H=1$ the share rises from 3.81 % ($b=14$) to 6.20 % ($b=29$). —
  `COMPUTATIONALLY VERIFIED` (finite counts); the trend is `OBSERVATION` (H-0005, six pre-registered predictions passed);
  **no statement about density**.

Share (in %) of $3\nmid n$ in $[2^b,2^{b+1})$ with a drop at some step $\le H$ (T0001 §3; finite counts):

| $H$ \ $b$ | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 27 | 28 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.15 | 3.81 | 4.07 | 4.51 | 4.93 | 5.27 | 5.57 | 5.84 | 5.97 | 6.09 | 6.20 |
| 2 | 3.55 | 4.31 | 4.64 | 5.28 | 5.89 | 6.40 | 6.85 | 7.26 | 7.45 | – | – |
| 3 | 3.77 | 4.54 | 4.91 | 5.63 | 6.31 | 6.88 | 7.39 | 7.87 | – | – | – |

These are **lower bounds** for the share of unstable numbers in each block: a number counts only if its drop is visible.
The share of numbers *certified stable* by Altman's Thm 9(2) ($H=1$) falls from 42.8 % ($b=12$) to 0.003 % ($b=29$);
above $b=20$ more than 93 % of the numbers are undecided. So the data give essentially no upper bound. Increments of the
$H=1$ row shrink from $b=19$ on (0.177 → 0.115 percentage points per doubling); the data do not distinguish a finite limit
from slow unbounded growth. Altman's empirical "around 3 %" (A45, p. 10; mixed horizons, $n\le3^{15}$) is reproduced as
3.75 % of $n\le3^{14}$ *(note only, T0001 §5)*.

**H-0005** (`OBSERVATION`; finite trend, not a `CONJECTURE` about density): for $H=1$ the block share is strictly increasing
for $12\le b\le29$, for $H=2$ for $12\le b\le27$, with registered increment bands from $b=19$. All six predictions P1–P6,
registered before the $4\cdot10^9$ run, passed. (The first version of H-0005, with bands from $b=14$, was `REFUTED` by its
own training data and replaced.) *Would refute it:* a non-increasing step or a value outside the bands in a larger table.

*(Notes only, `OBSERVATION`:)* about half of the first drops at step 1 are inherited through a tight product (40.7 % at
$b=12$, 52.6 % at $b=29$), and the chance of a drop depends mainly on the defect standardized within the block. The
heuristic "positive density below 1" that T0002 derives from this needs a limit shape of the defect distribution, which
is not known.

*Update 25 Dec (T0058, R-0401–R-0403).* An upper bound $\#U(X)=o(X)$ is not decided.
- **Reduction** (`PROVEN`). $n\in U$ iff $3^kn\in F_1=\{m: C(3m)\le C(m)+2\}$ for some $k$, and $xT_x\subseteq U$ for unstable $x$, where
  $T_x=\{y: C(xy)=C(x)+C(y)\}$. So $o(X)$ would force $d(F_1)=0$ and $d(T_x)=0$ for every unstable $x$.
- **Counting barrier** (`PROVEN` relative to KO 2026 Thm 2). For fixed $K_0$, $\{n:\exists k\le K_0,\ \delta(3^kn)\le0.06\log_3n\}$ has
  density 0, so the counting lower bound cannot certify instability in boundedly many steps. With R-0306 and R-0307, the known
  methods decide only a density-0 set. An aggregate comparison of level counts of $C$ on $[X,2X]$ and $[3X,6X]$ to within $o(X)$
  is not excluded.
- **Data** (EXP-0021, `OBSERVATION`). Tightness $t_x$ falls slowly for $x\in\{2,\dots,11,107\}$. At fixed $\lfloor\delta\rfloor$ the
  first-step hazard falls with size. In the relative defect $z=\delta-\overline\delta(b)$ it is approximately size-independent on
  $z\in[0.4,2.2]$: a pre-registered interpolation test on the odd blocks passed 10/10 cells. For $z\le0$ it rises with size.
- **H-0016** (`CONJECTURE`) asks for $\liminf_{X\to\infty}\#U(X)/X>0$, strictly stronger than failure of $o(X)$.
  The 7.87 % lower bound applies to $3\nmid n$ in block $b=26$ with $H=3$. The Q1 interpolation
  protocol on $0.4\le z\le2.2$ tests a finite model. A density argument would also need control of
  the mass in that band. Predictions for $b=30..33$ remain prospective.

The basic structure facts R-0300–R-0302 and the table R-0303 are in Sections 1.4–1.5; R-0304 is in Section 5.2.

### 7.2 The subtraction inequality H-0009 (R-0325, R-0328)

With $\sigma(a,c,k)=C(a3^k-c)-3k-C_*(a)$ and $R^*(c)=\max_{b\ge0}(s(b)-C(b+c))$ (finite; computed exactly for
$c\le1300$; for $c\le250$ the values lie in $[-9,-1]$, $R^*(1)=-1$, $R^*(2)=-2$):

**H-0009** (`CONJECTURE`, registered before its test). For every $a\ge1$ with $3\nmid a$, every
$k\ge\lceil2\delta_{st}(a)\rceil+4$ and every $1\le c\le3^{k/2}$: $\sigma(a,c,k)>R^*(c)$.

*Why it matters (T0011, Lemma 6):* if $N=a3^k+b$ has a tight sum $N=x+y$ with $b<x\le y$, then
$\sigma(a,x-b,k)\le s(b)-C(x)\le R^*(x-b)$ for $k\ge K(a)+L(b)$. So H-0009 gives the **sum part** of the separation lemma
at a width linear in the defect, instead of $2M(\Lambda)$ (for $\Lambda=3$: $2M(3)\approx5.3\cdot10^8$).

- **R-0325** (stated in Section 4.4): reduction `PROVEN`; test `COMPUTATIONALLY VERIFIED` (finite); H-0009 `CONJECTURE`.
  For fixed tested $(a,k,c)$ replacing $C_*$ by the observed upper bound can only lower $\sigma$.
  The threshold also uses the observed defect, so earlier untested pairs can be missed.
- **R-0328.** The subtraction inequality $C(a3^k-c)-3k-C_*(a)>R^*(c)$ holds for all $a$ with
  $\delta_{st}(a)+R^*(c)+\varepsilon_k<12\delta(2)$, $k\ge4$, $1\le c\le3^{k/2}$ ($\varepsilon_k=-3\log_3(1-3^{-k/2})$);
  since $R^*(c)\le-1$, H-0009 holds for every $a$ with $\delta_{st}(a)<1+12\delta(2)-\varepsilon_k$ ($\approx2.25$ for
  $k\ge8$), an infinite class. Always $\sigma\ge-C(c)$. For $c\le3$ a violation requires and is implied by
  **both** $L_k(a)=C_*(a)$ and the tightness of the sum below. At $a=123707$, $k=4$, $c=1$
  we have $C(10020267)=50=C(10020266)+1$ but $L_5=37<L_4=38$. The sum in the criterion is
  $a3^k=(a3^k-c)+c$. — `PROVEN` conditional on Altman–Zelinsky 2012 Thm 5.1 (`LITERATURE`, not re-checked); finite part
  (20 candidates) `COMPUTATIONALLY VERIFIED` by two independent implementations; independent-context AI check (same
  model): holds.

The infinite class contains, for instance, all $3^i+1$, $2(3^i+1)$, $3^i+2$ and $(3^i+1)(3^j+1)$. Since H-0009 itself
only considers $k\ge\lceil2\delta_{st}(a)\rceil+4\ge8$ whenever $\delta_{st}(a)>1.5$, it holds in its full range for all
$a$ with $\delta_{st}(a)<2.25$, under the stated condition.

**Limits.** H-0009 gives only the sum part of separation. R-0329 and R-0333 show that dips below the affine formula occur
through products, so H-0009 cannot by itself give linear onset thresholds.

### 7.3 Sum part versus product part of separation (R-0330)

- **R-0330.** The literal product part of the separation lemma (every tight product $N=df$ has $d\mid b$ and $d\mid a3^k$)
  fails in the data for 1,118 of the 9,600 pairs $a,b\le120$ even at the largest $k\le20$ of the table (e.g.
  $3^k+17=2\cdot(3^k+17)/2$ is tight for $k=8..20$). — `OBSERVATION`.

For $b=17$ the formula $\|3^k+17\|=3k+5$ holds at $k=12,15,16,18,19,20$ and fails at $k=8,9,10,11,13,14,17$; the formula
can hold although the literal separation fails. Together: the sum part has a plausible linear-width replacement (H-0009,
proven for $\delta_{st}(a)<2.25$ conditionally on AZ2012), whereas the product part, by the T0014 note (inference, no RESULTS row), needs
exponential width in general (suggested by R-0329, R-0333) and fails literally even for small parameters (R-0330). A cost-based product part is open.

### 7.4 Side track: iterated complexity (R-0318)

- **R-0318.** Iterated complexity: $s(m)=\min\{n:C(n)=m\}$ is strictly increasing and the least $n$ needing $k$ iterations
  to reach $\{1,\dots,5\}$ is $t_k=s(t_{k-1})$ ($k\ge2$; $t=1,6,7,10,22,683,\dots$; formula already in OEIS A117618);
  $2^{683/3}\le t_6=s(683)\le2\cdot3^{227}$; $\max_{m\le n}T(m)=\log^*n+O(1)$; $s(m)$ for $m\le72$ from the $4\cdot10^9$
  table ($s(72)=3743197919$). — `PROVEN` (elementary) + `LITERATURE` (A117618, Iraids 2012 Thm 1) +
  `COMPUTATIONALLY VERIFIED` ($s(m)$, $m\le72$).

Here $s$ denotes the least number of complexity $m$ (not the digit sum). The recursion is already stated in OEIS A117618
without proof; the note recommends closing this track. Nothing was submitted to OEIS.

---

## 8. Open questions

1. **Density of $U$** (Altman's Question 2, first part; RQ-10). Does $U$ have a natural density, and is it positive?
   For every $\varepsilon>0$ and all sufficiently large $X$ we have $\#U(X)\ge\exp((e/\ln2-\varepsilon)(\ln\ln X)^2)$ (R-0350).
   The sets $U$ and $S$ both have upper
   Banach density 1 and lower Banach density 0, also inside every progression (R-0352, R-0355); every certificate of bounded level, and every
   separation-based certificate, covers a density-0 set (R-0306, R-0307); data give only lower bounds of about 6–8 % per
   block (R-0305). By R-0306 a density statement needs certificates of unbounded level, i.e. lower bounds for $\|n\|$ at
   unbounded defect (typically with error below 1, T0002). Upper side (T0058, R-0401–R-0403): $\#U(X)=o(X)$ would force
   $d(F_1)=0$; the counting bound of KO cannot certify instability in boundedly many steps; data and a heuristic suggest
   positive lower density (H-0016), which is open.
2. **A power of $X$.** Is $\#U(X)\ge X^c$ for some $c>0$, or at least $\exp(c(\log X)^{1/d})$? This is the main open target;
   what is known and what remains is in Section 8.1.
3. **The count coefficient.** R-0350 gives $e/\ln2=0.15467240\ldots$ in the leading term.
   R-0319 limits the original width method. The one-sided argument has its own cap in T0028.
   The discrete Lean estimate gives $1/(120\ln3)$ after conversion (R-0351).
4. **K versus $\delta_{st}$.** For unstable $n>1$ the linear inequality of H-0008 holds when
   $\delta_{st}<43e$ (R-0344) but fails in general (R-0365,
   R-0366); unconditionally $K\ge(\delta_{st}-2)^2/8$ on an infinite family, machine-checked (R-0372, R-0373), and with
   product-of-seed heads even $K\ge\tfrac{1}{54}(\delta_{st}-2)^3$ (R-0376, R-0377). With $r$ seed factors and spread levels,
   $K_{\max}^{st}(D):=\max_{\delta_{st}(n)\le D}K(n)\ge3^{\lfloor D/3\rfloor-1}$ for real $D\ge9$ (R-0398, R-0399).
   The hand proof uses $r=\lfloor D/3\rfloor-1$. A constrained Lean family at $(3,1,3)$ covers $9\le D<12$.
   Existence of a limiting base and a polylogarithmic upper bound for $K_{\le N}$ in terms of **input size**
   are separate open questions (Section 8.2).
5. **H-0010 with the exact constant** ($s(n)\le2^{\delta(n)+3}$). Proven up to a factor polynomial in $\delta$ (R-0356), which
   already gives the base 2 of the onset (R-0358). R-0404 settles smaller defect ranges.
   R-0406 gives a necessary lower bound for any universal constant.
6. **H-0009 in general**, and a cost-based replacement for the product part of separation (R-0325, R-0328, R-0330).
7. **Growth of $D_{\max}(N)$ and $K_{\le N}$.** $\log\log N$ (proven lower) vs $\log N$ (upper, and H-0007 data) for
   $\Delta$; $\log\log N$ vs $N^{0.3503+o(1)}$ for $K$ (R-0358).
8. **Least witnesses.** Single-exponential growth $\log_3w(d)=O(K+\Delta)$ (H-0006)? Finite items: patterns 12, 22, 31,
   111 (coverings of level 45–54), the least $n$ with $\Delta=4$ (590399 needs level 44, a full decision at least
   level 48), and the least $n$
   with $d_1\ge6$ (none $\le4\cdot10^9/3$, R-0312).
9. **What needs a human** (T0051). (i) Reading the Lean definitions and target statements: `C`, `L`, `star`, `len3`, `s`,
   `Unstable`, `Stable`, `ManyUnstable` (`Target.lean`), `L1StarAt`/`L1StarOn`, `goodBlk`, `Gap`, `MuGe`, `Path`, and the
   statements of `not_H0008`, `not_linear`, `not_quadratic`, `a482_prime` (Section 2.4); the loop reviewer (AI) read some of
   them. (ii) Checking cited sources that we did not read in full: Stewart 1980 (not read; full text not accessible; known
   only through Altman–Zelinsky 2012 and Mittal–Sharma 2024), Evertse–Schlickewei–Schmidt 2002 (abstract only; used in
   R-0349), Konyagin–Oganesyan 2026 (Thm 2 used in R-0307 and R-0314; proofs not checked), Guy 1986, Mahler–Popken 1953,
   Iraids et al. 2014 (not read), Bugeaud–Kaneko 2017 (Thm 1.2 and Cor. 1.5 read), the announced work "The Complexity of
   $q3^k+r$" (not available). (iii) Originality: we claim none; a human literature search would be needed before anything is
   submitted. (iv) The hand proofs read only by AI referees: R-0308, R-0317/R-0350, R-0356, R-0365, R-0369, R-0378/R-0379,
   R-0381/R-0382, and the pruning lemmas behind R-0332. (v) Decisions for the project lead: merging PR #32, contacts (none
   made), a human referee.

---

### 8.0 The three open targets, stated exactly

Notation as in Section 1.2; $\mathrm{tf}(x)$ is the 3-free part of $x$, $\mathrm{len}_3c$ the number of ternary digits.

**(Q) — the remaining condition on the route to $X^c$** (T0047 Věta 6′ and Tvrzení 3, R-0379; T0050). For a prime head $a$
and a threshold $T$:
- (Q⁻) for all $K$ and $1\le c<3^K$ with $W_c=K-\mathrm{len}_3c\ge T$ (and in the side regime $W_c\ge\mathrm{len}_3a+\mathrm{len}_3c+2$):
  every factorization $a3^K-c=xy$, $2\le x\le y$, with $\mathrm{tf}(x),\mathrm{tf}(y)\notin\{1,a\}$ has $C(x)+C(y)\ge3K+C(a)+2$;
- (Q⁺) for all $\beta$ and $L$ with $W=\beta-\mathrm{len}_3L\ge T$ (and $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$): every
  factorization $a3^\beta+L=xy$, $2\le x\le y$, with $\mathrm{tf}(x)\notin\{1,a\}$ has $C(x)+C(y)\ge3\beta+C(a)+3$.

For composite $a$ the condition is required for every divisor $H>1$ of $a$, with margin $\delta(x)+\delta(y)>\delta_{st}(H)+\Delta(a)+2$.
Together with $F(a,b)\ge C_*(a)+\Delta(a)+3$ and a polynomial share of good block-family members, a threshold $T$ linear in
$\delta(a)$ (or in $\ell$) gives $\#U(X)\ge X^c$, a polynomial one of degree $e$ gives $\exp(c(\log X)^{1/e})$, and the exponential
threshold that is known (T0050 Tvrzení 1, R-0383) gives nothing new (Section 8.1). Data: violations at small $W$ are common, also in the
side regime of (Q⁻) (R-0384). The longest violating blocks fit $4\delta(a)+O(1)$ and equally $2^{\delta(a)}+O(1)$ ($\delta\le6.7$), so
the data cannot decide between a linear and an exponential threshold, and the pre-registered test of the linear model had
almost no power. *Would refute a linear threshold:* a family of prime heads with violations at $W$ above every linear
function of $\delta(a)$.

**H-0015** (`CONJECTURE`). For $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ with $3\le\ell_1<\dots<\ell_{r-1}<\ell$
($\ell_0=2$ if $r=1$), $b=(a+1)/3$ and **$\ell\ge7$**, does
$C(a3^k+b)\ge3k+C(a)+3$ hold for every $k\ge\ell+\ell_{r-1}$?
The original H-0013 from $\ell=3$ is `REFUTED`. The cutoff was chosen after observing its failures.
A counting argument may discard the small levels. Direct use of `l1star_power` would need its full premise.

**H-0010 up to a polynomial** (`CONJECTURE` with a proven weakening). H-0010: $s(n)\le2^{\delta(n)+3}$ for all $n$. Proven:
$s(n)\le2^{\delta(n)+1}(\delta(n)+2)^2(14.5+2.53\log_2(\delta(n)+2))$ for all $n$ (Věta W, R-0356, relative to `LITERATURE`), and
$s(n)\le2^{\delta(n)+2.39267}$ for $\delta(n)<4.61$ (R-0341). Open: $\log_2s(n)-\delta(n)=O(1)$, i.e. removing the polynomial factor.

### 8.1 The route to $X^c$: what is proved and what is open

*Reduction to one inequality.* Theorem 7 of T0011 needs only the one-point margin
$$\text{(L1*)}\qquad C(a3^k+b)\ \ge\ 3k+C(a)+3$$
at one point $k=P(\ell,r)$ for every member $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$, $b=(a+1)/3$,
with $\ell\ge3$, earlier positions starting at 3 and gaps $\ge G\ge1$ (R-0346).
The auxiliary Horner estimate for $\Delta$ in T0025 needs $k-\operatorname{len}_3 b\ge K(a)$.
Counting by the one-point margin does not require that estimate.
- **R-0359.** In Lean: `L1StarAt G P` (the statement of (L1\*)) implies $\#U(X)\ge(X/B)^{1/A}$ for a linear point
  $P=c_1(r+1)+c_0(\ell+1)$ (`l1star_power`) and $2^n$ distinct unstable numbers $\le X$ whenever $A((5G+2)(n+1))^d<\mathrm{len3}\,X$
  for a polynomial point with $\ell+1\le P$ and $P+\ell+1\le A(\ell+r)^d$ (`l1star_count`).
  The linear point assumes $c_0\ge1$. These implications are `FORMALLY VERIFIED` under the corrected domain.
  The hypothesis (L1\*) itself is open.
- **R-0354.** By hand, with explicit constants: a polynomial threshold of degree $d$ gives $\#U(X)\ge\exp(c(\log X)^{1/d})$;
  exponential thresholds (all that is known) give only $\exp(\Theta((\ln\ln X)^2))$. Barrier: a set of unstable numbers with
  *absolute* lower-bound certificates and $\ge\exp((\ln X)^c)$ elements up to $X$ must contain numbers of defect
  $\ge(0.125-o(1))(\ln X)^{c/2}$; (L1\*) is a *relative* inequality and is not restricted by this. (L1\*) holds for $r=1$ from
  $k\ge4\ell+2M(5)+V(6)+8$. — `PROVEN` ((a) conditional on (L1\*)$_P$; (b) from R-0319 and Lemma 2.2′; (c) under the conditions
  of R-0317); checked by an independent-context AI referee (same model).
- **R-0394.** For $3\nmid a$ an $F$-path costs at least $C_*(a)$ plus its additions.
  For the members above, addition cost at most two cannot produce $b$. Hence $F(a,b)\ge C_*(a)+3$.
  The lemma and one- and two-position specializations are checked in Lean. The general family argument here is by hand.
- **R-0395 and R-0396.** For $r=2$, assuming INV₃₄ and correctness of the symbolic enumeration over $S_{34}$,
  the head is stable and has cost $3\ell+3$ for $\ell-\ell_1=2$ or $(\ell,\ell_1)=(4,3),(7,3)$,
  and $3\ell+4$ otherwise. Using T0041 Corollary 5 and W also gives the margin for
  $k\ge3\ell+c_0$, $c_0=4+2^{6+2\psi(6)}<5.12\cdot10^8$. This leaves the shorter threshold open for $\ell\ge7$.
- **R-0397.** H-0013 is `REFUTED`. For $a=38$, $b=13$, $k=5$ the price is $28<15+11+3$.
  The pairs $(38,5),(254,7),(335,9),(767,9),(767,11)$ fail among 66 pairs through $4\cdot10^8$.
  The same five fail among 123 through $4\cdot10^9$. EXP-0017 began at $\ell+6$.
  EXP-0018 examined 448 members at $\ell=17,18,19$. Both missed the small failures.
  The later H-0015 test EXP-0020 found no violation among 150 and 185 pairs in its two windows.
  The first window overlaps earlier table data. Four below-threshold controls were detected.

*Where a violation must come from.*
- **R-0361 (shift transfer).** If an efficient low-defect representation of $N=a3^k+b$ has a variable carrying exactly $a3^k$,
  then $C(N)\ge3k+F(a,b)$ with no threshold on $k$. The separate exponent bound $e^*\le k$ in
  T0036 Theorem 2 requires the repaired window $k\ge\ell+2\sigma$. At $(\ell,k,\sigma)=(8,10,5)$
  the efficient $(3x+1)y+1$ with $(x,y)=(3^7,3^{10})$ has $e^*=17$. The corollary already uses
  $k\ge3\ell+4\sigma+3+\delta(a)/3$ with $\sigma=O(r^2\log r)$. Under this condition,
  violation of (L1\*) forces
  **(A)** $F(a,b)\le C(a)+2$, or
  **(B)** a *bridge*: monomials of the representation whose exponents cover the zero block of $N$ in $[\ell,k)$ with at least
  $(k-3\ell-2-\delta(a)/3)/(2\sigma)-3$ distinct exponents.
  — `PROVEN` relative to `LITERATURE` (Altman 2015 Prop. 4.2, 4.5, Thm 4.10; Theorem A; Lemma W2 of T0031); checked by an
  independent-context AI referee (same model).
- **R-0362 (T0037).** For members with $r\ge19$ (any gaps), $\Delta(a)=C(a)-C_*(a)\le r-1$ (the weight bound forces
  $\delta_{st}(a)\ge2$, hence by integrality $C_*(a)\ge3\ell+3$), so paths without divisor multipliers cannot produce (A).
  For prime $a$ (A) is excluded. For composite $a$,
  (A) is excluded if the relative inequality
  $P+\min(s(b''),\gamma(a/d))\ge3+\Delta(d)+\Delta(a/d)$ holds for every divisor path (a sufficient condition) ($P\ge\max(1,s(t))$ the cost of the prefix). Carry
  lemma: in a tight sum $Z=x+y$ with $x<3^\alpha$, a zero block of $Z$ on $[\alpha,\beta)$ is inherited by $y$ or becomes a block of
  2's, which costs $\delta(Z)>\log_2(2W)-(2+o(1))\log_2\log_2(2W)$, $W=\beta-\alpha$. Data at $\ell\le19$: most members have a
  factorization with $C_*(d)+C_*(a/d)\le C(a)+1$ (a small-size effect). The natural block-additivity candidate for (B),
  $\delta(A3^K+B)\ge\delta_{st}(A)+\delta(B)-O(1)$, is false ($A=B=(3^m-1)/2$). — `PROVEN` ($r\ge19$ conditional on the covering
  as R-0341; $r\ge2501$ relative to `LITERATURE` via R-0356); data `COMPUTATIONALLY VERIFIED` (upper bounds); checked by an
  independent-context AI referee (same model).

*What is open, precisely* (analysis, no claims):
- **(A) for composite $a$**: the relative inequality above, in particular for $d=2$ when $r$ is odd. It needs lower bounds for
  $\Delta$ and $\gamma$ of the dense cofactor $a/d$ that are tied to the structure of $a$; absolute bounds are too weak, since
  Věta W gives only $\delta\gtrsim\log_2s(a/d)\approx\log_2\ell$ and no explicit numbers of defect $(\log n)^\varepsilon$ are known.
  *Update 24 Dec (T0039, R-0363, R-0364; Lean R-0367).* For $a\equiv2\pmod3$ and $b=(a+1)/3$,
  $F(a,b)\ge C_*(a)+\min(s(b),1+\mu(a)+\gamma(a))$, where $\mu(a)=\min\{s(t):1\le t<b,\ \gcd(3t-1,a)>1\}$ is purely arithmetic
  ($\mu=\infty$ for prime $a$). So (A) is excluded whenever $\Delta(a)\le\min(r-1,\mu(a)+\gamma(a)-2)$. A sieve by roughness
  alone does not give this (one would need $\mu\ge r+1$). `l1star_count_sub` (Lean) turns (L1\*) on any selected sub-family
  with a polynomial share into the same counts as `l1star_count`. — `PROVEN` (the $F$ bound under the path-calculus
  conditions of T0030 Lemma 4); Lean parts `FORMALLY VERIFIED` (pCQ).
- **(B)**: a form of additivity of the defect over separated digit blocks that survives the repunit counterexample, or a family
  whose upper part cannot share structure with a carry block. *Update 24 Dec (T0041, R-0369–R-0371; Lean R-0368).* Tight
  products are now analysed: a factor $u$ either divides the head (the block is inherited) or the cofactor carries a periodic
  block with $s(u)s(y)\ge2W-2\lceil\log_3u\rceil$. An optimal expression follows the affine grammar `Path` along the block
  down to the bottom or meets a single conversion node, which reduces (B) to relative additivity (RA)/(RP) at that node
  (RQ-17). Under (RA)/(RP) the threshold is linear and $\#U(X)\ge X^c$ would follow, conditionally. (RA)/(RP) hold for bounded
  $\delta_{st}$ and fail for the dense heads $a_m$; pre-registered tests at small $W$ did not confirm the pre-registered form.
  *Update 25 Dec (T0047, R-0378–R-0380).* A block of twos $H3^K-c$ is absorbing under tight sums, and products by divisors of
  the head inherit it (when the block is long compared with the defect; Lean `TwoBlock.lean` checks the algebraic steps), so the sum conversion of T0041 leads only to product bridges; over a block of
  twos the cofactor's block is again periodic ($e+uY=3^W(H\bmod u)$). Hence, in a narrower regime and with a slightly larger
  constant, (RA) follows from its product version, and the linear threshold needs only (Q) (besides the condition on $F(a,b)$
  and the share of good family members): every product bridge with head $H\mid a$ at block length $\ge T$ ($T\ge2^{21}$) costs
  more than $\delta_{st}(H)+\Delta(a)+2$. For prime $a$ and block lengths $\ge T$ (with the side conditions of (Q)) this says that
  no factorization $xy$, $x\le y$, of $a3^\beta+L$ whose smaller factor has 3-free part outside $\{1,a\}$ has
  $C(x)+C(y)<3\beta+C(a)+3$, and no factorization of $a3^K-c$ with both 3-free parts outside $\{1,a\}$ has $C(x)+C(y)<3K+C(a)+2$.
  At small block lengths both statements fail often. The bridge is the number
  $(H3^K\pm E)/u$, whose digit sum is dominated by the periodic block of $h_0/u$; digit-sum bounds therefore cannot see the
  head, and we found no other method. This is the third time the same obstacle appears; we consider the route closed until a
  lower bound for numbers with a periodic block, relative to their head, is available.
  *Update 25 Dec (T0050, R-0383, R-0384).* The small-$W$ counterexamples are not what decides the route: only the growth of
  the threshold $T$ in (Q) does. An exponential threshold holds for free (for (Q⁻) at every $W_c>2^{\tau+2\psi(\tau)-1}$,
  $\tau=\delta(a)+2$, every $c$ and every factorization, since $s(a3^K-c)\ge2W_c$ and $s(xy)\le s(x)s(y)$) and gives nothing:
  `l1star_count_sub` needs a polynomial point, and by hand the block family gives at most $(\log X)^{1+o(1)}$. A threshold
  linear in $\delta(a)$ or $\ell$ would give $\#U(X)\ge X^c$, a polynomial one $\exp(c(\log X)^{1/e})$ (Section 8.0). Lemma 3
  ($C(x)+C(y)\ge3K+C_*(H)-C(c)$ for every factorization of $H3^K-c$) is a relative lower bound for the minus side up to
  $C(c)$, but without growth in $W$; the plus side has no analogue. Data: the (Q⁻) side regime is not enough (101
  violations in the table). For the 312 and 247 uncensored heads the linear envelopes are
  $W_-^*\le4\delta+0.17$ and $W_+^*\le4\delta+5.58$. At $a=19$ the former allowance 0.16 fails.
  The longest violating blocks also fit $2^\delta+O(1)$ and plus-side
  violations are longer. — `PROVEN` (R-0383, relative to Věta W, Věta 6′ and `l1star_count_sub`); data
  `COMPUTATIONALLY VERIFIED` / `OBSERVATION` (R-0384); red team: correct with fixes (all major findings about the data
  interpretation). We keep the T0047 conclusion in the sharpened form: the route is on hold until a relative lower bound
  that grows with $W$ is available; restricting $\mathrm{len}_3c$ in (Q⁻) to $O(\delta)$ is recommended.
  *Update 25 Dec (T0053, R-0387, R-0388).* The condition on $F(a,b)$ and the share of members with bounded $\Delta$ drop out by
  a dichotomy: a head with $\Delta(a)\ge1$ is itself unstable (this is the Lean definition of `Unstable`), and a stable head has
  $t_0=2$, hence the constant threshold $T_0=2^{3+2\psi(2)}$ in Věta 6′. So for any finite set of heads $a\equiv2\pmod3$ the
  unstable heads and the numbers $a3^{k_a}+b$ of the stable heads satisfying $s(b)\ge3$, $\mu+\gamma\ge2$ and (Q) give at least
  half as many distinct unstable numbers. With *all* primes $a\equiv2\pmod3$ as heads (not primes with sparse digits),
  $F(a,b)=C_*(a)+s(b)$ (R-0338), and the count comes from the explicit prime number theorem for progressions (BMOR2018). If a
  polynomial share of each level is unstable or satisfies (Q) with threshold $A_1\ell+B_1$, then $\#U(X)\ge X^c$ for every
  $c<1/(22/3+A_1)$. — `PROVEN` relative to Věta 6′, T0039 Věta 1 / R-0338 and `LITERATURE` (R-0387); red team: correct with
  fixes, Outcome A only as a borderline case. The hole is bypassed, not closed. The route now rests on (Q) alone, but for
  *dense* heads ($s(a)\approx\ell$), where sharing was seen (R-0371), so this is not evidence that (Q) is within reach. A
  pre-registered test on new family members found certified $\Delta(a)\ge3$ (R-0388). The counting part for the block family is
  formalized (`dichotomy_count_sub`, R-0389), and so is Věta 1 in counting form for any finite head list, with Lemma E and
  the distinctness of the $N_a$ (`dichotomy_count`, R-0391); deriving (L1*) from (Q) is not.
  *Update 25 Dec (T0054, R-0392).* (Q_lin) for prime heads is open. A family of bad heads missing
  at least an inverse-polynomial fraction at all sufficiently large levels cannot suffice by itself.
  Other constructions are not excluded. Negation of (Q_lin)
  needs the share of unstable primes of a level to fall below every $1/\mathrm{poly}(\ell)$ infinitely often, while 16–20 % of
  the primes $a\equiv2\pmod3$ at $\ell=8..15$ are certified unstable; the disjunct only allows assuming $\Delta(a)=0$ in a proof of
  (Q). Periodic (Horner) certificates add a bounded number of periods ($t\,C(d)\le\Delta(a)+C(c)+1$), so a fixed period does not
  give $W\to\infty$ and long periods give only sparse families; actual violations do not use such certificates. A minus violation
  with $x=3^p+1$ shifts to a plus violation with $W^+=W^-+p$. A pre-registered reverse search ($\ell\le15$) finds side-regime (Q⁻)
  violations at every level (all 176 parser-checked) but only 0–20 relevant heads per level, no plus side-regime violation, and
  predictions without power (coverage-limited). Low-defect polynomials (Altman–Arias de Reyna, `LITERATURE`) give a computable
  threshold per head for $+1$, not a uniform one. — `PROVEN` (elementary) / `COMPUTATIONALLY VERIFIED` / `OBSERVATION`;
  red team: correct with fixes. Third hit of the same obstacle: the route via (Q) is paused.
- **Alternatives**: restrict to prime $a$ (needs counts of primes with prescribed sparse ternary digits, beyond current methods),
  or replace "prime" by "no small divisors" and exclude divisor paths with large $d$ by the weight bound.

### 8.2 H-0008 in general: refuted (T0040)

*Update 24 Dec (T0040, R-0365, R-0366).* H-0008 is `REFUTED` relative to the affine recurrence and T0030 Lemma 4. If
$a\equiv-1\pmod{3^h}$, $A=(a+1)/3^h$ and $\Delta(a)+2<\min(s(A),\gamma(a))$, then $N=a3^k+A$ ($k$ large) has $K(N)\ge h$ and
$\delta_{st}(N)<\delta(a)+2$, because $3^hN=a(3^{k+h}+1)+1$. The prime $a=482\cdot3^{14}-1$ with $\|a\|\le64$ gives $K\ge14$,
$\delta_{st}<7.13$. For $2\le m\le1400$ the primes in $a_m=(2\cdot3^m-4)3^{3m-1}-1$
are precisely those for $m=5,7,18,155,295$. There is also $a_1=17$. The listed cases yield bounds
up to $K\ge884$ with $\delta_{st}<16.1073$. Infinite primality (H-0014a) remains open.
The growth consequence H-0014b follows independently from R-0399 and R-0358.

*Update 24 Dec (T0044, R-0372–R-0374).* Without primes: for $n,q\ge1$ take $U=(3^n-1)/2$, $c_0=2\sum_{i<q}3^{in}$ (so
$Uc_0+1=3^{qn}$), the seed head $a=3^\ell+3^{qn}+c_0$ (gap $n+1$ from the seed lemma) and $b=3^{\ell-qn}U+U+1$, so that
$3^{qn}b=Ua+1$. Every path from $(a,3^jb)$, $j<qn$, costs at least $C_*(a)+n+2$ (peeling a whole multiple of $a$ costs
$s(T)+s(y)\ge n+2$ by a carry argument), while the wrap costs $C_*(a)+n+1$. Hence $N=3^ka+b$ has $K(N)\ge qn$ and
$\delta_{st}(N)\le2q+n+2$, so $K\ge(\delta_{st}-2)^2/8$ infinitely often. Lean (`Atlas2/Quadratic.lean`) proves this and the
negation of H-0008 (a) with no axioms beyond the standard three. A carry count shows that, if the minimal column is a single wrap with $3\nmid T$ and the head is a seed, this scheme
cannot do better than quadratic (the general version is a conjecture, R-0374). Later results below supersede the earlier growth forecasts.

*Update 25 Dec (T0046, R-0376, R-0377).* The seed assumption cannot simply be dropped. Take two seeds $a_1=3^{\ell_1}+c_1$,
$a_2=3^{\ell_2}+c_2$ with $c_1=2\sum_{i<q_1}3^{in}$ and $c_2=\sum_{i<q_2}3^{iq_1n}$, so that $c_1c_2=2\sum_{i<q_1q_2}3^{in}$ and
$Uc_1c_2+1=3^h$ with $h=q_1q_2n$. The head $a=a_1a_2$ costs at most $C(a_1)+C(a_2)$ (defect about $2q_1+q_2$), but the wrap
$3^hb=Ua+1$ sees the tail $c_1c_2$ of weight $2q_1q_2$. With a relative gap for the product (the only cheap factorization is
$a_1\cdot a_2$) and a two-level path bound (paths may peel $a_1$ and then $a_2$, or the reverse), every column below $h$ costs
at least $C_*(a_1)+C_*(a_2)+n+2$ when $2q_1+1\le q_2$ and $q_2+1\le2q_1n$. Hence $K(N)\ge q_1q_2n$ with
$\delta_{st}(N)\le2q_1+q_2+n+1$, e.g. $K\ge4t^3+2t^2$ with $\delta_{st}\le6t+2$, i.e. $K\ge(\delta_{st}-2)^3/54$. Lean (`Atlas2/Cubic.lean`) proves the parameterized integer bounds and excludes every quadratic
upper bound. The factor $1/54$ follows by substitution. R-0399 below settles the many-seed question by hand.

*Update 25 Dec (T0048, R-0381, R-0382).* The upper bound $K\le2^{\delta_{st}+O(\log\delta_{st})}$ (R-0358) has a short proof
for $n>1$ through the leader $m=3^Kn$: its terminal factors $3^{v_i}u_i$ (a maximal tight product decomposition) are minimizers for their
own 3-free parts (Lean `min_split`), carry the whole defect, none is a power of 3, and $K\le\sum v_i$. Věta W bounds each $v_i$
and convexity of $2^d$ leaves one expensive factor: $K\le P(D)(2^D+10.1D)+15.7D$. Conversely, if a terminal factor has
$v\ge2.34d+8$, its large summand contains a node $Z=H3^{K'}-c$, $H\mid u$, $H>1$, with a long block of twos, $C(Z)\le C_*(H)+3K'-1$,
and $Z$ is a tight product bridge (the (P⁻) end of T0047). Write $K_{>1}^{st}(d)$ for the maximum restricted to $n>1$.
Since $K(1)=1$ and $\delta_{st}(1)=0$, we have $K_{\max}^{st}(d)=\max(1,K_{>1}^{st}(d))$ for $d\ge0$.
The restricted bound is $K_{>1}^{st}(d)\le(d/e)\max(W_{neg}(d)+O(d),\,2.34d+8)$, where
$W_{neg}(d)$ is the longest such "negatively sharing" block: an upper bound on $W_{neg}$ would improve the base of the
exponential in $K_{>1}^{st}$ (whether long negative sharing forces large $K$ is open). Unconditionally (relative to AZ2012) such
blocks exist with length $\gtrsim D^2/504$: relative additivity without a condition on the head length fails.

*Update 25 Dec (T0052, R-0385, R-0386).* A polynomial upper bound would imply a statement about primes. Composing T0040 Věta 1
with T0048 Důsledek 3: every prime $a\equiv-1\pmod{3^h}$ with $s((a+1)/3^h)\ge\lfloor\delta(a)\rfloor+3$ has
$h\le K_{>1}^{st}(\delta(a)+2)\le F(\delta(a)+2)$, $F(d)=(d/e)\max(W_{neg}(d)+O(d),2.34d+8)$. Hence a bound
$W_{neg}(d)$ (or $K_{>1}^{st}(d)$) $\le2^{\beta d}\mathrm{poly}(d)$ with $\beta<1/2$, in particular any polynomial bound, would make
$a_m$ composite for all large $m$ (the contrapositive of R-0366 and T0048); with $\beta<1$ every large prime $a_m$ would need
$\mathrm{popcount}(m-1)\ge(1/\beta-1)\log_2m-O(\log\log m)$. A Cramér-type heuristic with local factors ($\kappa\approx2.62$)
expects $\approx0.60\ln M$ prime $a_m$ up to $M$ (3.4 expected, 5 found in the heuristic range $5\le m\le1400$), so any bound with base below $2^{2/3}$
contradicts the standard heuristic; bases in $[2^{2/3},2)$ are not affected by this family. A pre-registered table test of
negative sharing ($729\le H<6561$) found no side-regime candidate at the observed cutoff $t=-0.93$
(R-0386). Of 6,688 rows, 309 show a drop of the head $H$ (118 distinct heads) and three a drop of
the node $Z$. Examples are $H=887$ and $Z=14564$. All heads have at least three shifts after first
attaining their observed minimum. The flag `shifts_after_observed_min_ge_3` measures follow-up length only. For nonempty tested bins $d\le4$,
$W^{obs}_{neg}(d)\le4$ with equality at $d=4$. These data do not determine the growth rate.
The first inequality
$h\le K_{>1}^{st}(\delta(a)+2)$ is machine-checked in integer form (`barrier_family`, R-0391).

*Update 25 Dec (T0049-self interim, R-0390).* Take $p$ nonempty peeled groups and the final remainder $R_{p+1}$.
Set $d(R)=\sigma(R)-\sigma_{\min R}$ for nonempty $R$ only and $d(\varnothing)=0$. In T, C, C′, Z and N\*
the convention is

$$\sum_{t=1}^{p+1}s(T_t)\ge n+2+\sum_{t=1}^{p+1}d(R_t).$$

Even when every seed is peeled, the last $s(y_p)$ is mandatory. For $n=3$, $q=(1,1)$ the two
contributions are 5 and 2 against a bound of 6. The needed digit
inequality (N) for the D-recurrence $3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}$ is proven for top-down peel orders (Věta T) and, for any
order, when every $D_t$ is level-clean with nodes in the unpeeled seeds (Věta C, sharp in tests), with no condition on $q_k$; the
tool is a windowed form of Kummer's carry identity (Lemma O). The per-step reduction (P) is false (red team), so the remaining
chains (digits in gaps, borrow blocks) need an argument amortized over several steps. An exact digit-DP test for $r=2$ supports
dropping the T0046 peel conditions (`OBSERVATION`). If (N) held without conditions, $q_k=2$ would give $K_{\max}^{st}(D)\ge2^{D/2-2}$
(not claimed).

*Update 25 Dec (T0049-self, R-0398, R-0399).* (N) holds for every peel order and every chain once the levels are spread:
$\ell_1\ge\Gamma$, $\ell_k\ge2\sum_{j<k}\ell_j+\Gamma$ with an explicit $\Gamma_0(C)$ that depends only on the cost bound $C$, $r$, $h$
and $n$ (Věta Z, Věta C′, Důsledek N\*; no condition on $q_k$). The proof does not follow chains step by step. It sums them into
the identity $\sum_tA_{P_{t-1}}X_t=AU+1$. A digit in a gap of some $D_t$ would then force a long run of twos in $X_1$ (2 per digit).
What remains are pieces at the windows $\ell(K)-\delta_1$, $K\subseteq S_t$, where Věta C applies. The reduction from (N) to $K$
generalizes `prod_head` (relative gap of a seed product, measured against the unpeeled seeds) and `two_aux` (paths over $r$
levels). It gives $K(N)\ge n\prod q_k$ with $\delta_{st}(N)\le2q_1+\sum_{k\ge2}q_k+n+1$. With $n=3$, $q_1=1$, $q_k=3$:
$$K_{\max}^{st}(D)\ge3^{\lfloor D/3\rfloor-1}\ge2^{(D/3-2)\log_2 3}\qquad(D\in\mathbb R,\ D\ge9).$$

Here $\delta_{st}\le3r+3$ and $K\ge3^r$. Choose $r=\lfloor D/3\rfloor-1$. The upper bound
$K_{\max}^{st}(D)\le2^{D+O(\log(D+2))}$ forces the actual defects of these witnesses to diverge.
The hand proof uses Věta Z. The Lean theorem `cubic_family` assumes $n,q_1\ge1$ and
$2q_1+1\le q_2\le2q_1 n-1$. Specializing to $(3,1,3)$ yields $K\ge9$ and $\delta_{st}\le9$,
enough for $9\le D<12$. General peel orders for arbitrary seed counts remain outside this formalization.
The liminf of $K_{\max}^{st}(D)^{1/D}$ is at least $3^{1/3}$ and the limsup is at most 2.
Existence of a limit is open.

- H-0014 (a) is no longer needed for "not polynomial", and the base $3^{1/3}\approx1.442$ beats the $2^{1/2}$ of H-0014 (b).
- The premise $\beta<1/2$ of the T0052 barrier is false for $K_{\max}^{st}$, and, through T0048 Důsledek 3, for $W_{neg}$.
- The heuristic window $[3^{1/3},2^{2/3})$ of the barrier remains.

The bounded-defect statement of R-0344 for unstable $n>1$ is compatible with the failure of every
polynomial upper bound in $\delta_{st}$. No corresponding super-polylogarithmic growth in input size
follows from these witnesses.

## Appendix A. Index of RESULTS rows R-0300–R-0406

Short status by scope. [RESULTS.md](../../RESULTS.md) records the full hypotheses and evidence.

| Row | Section | Status (short form) |
|---|---|---|
| R-0300 | 1.4 | `PROVEN` (elementary) |
| R-0301 | 1.4 | `PROVEN` (elementary) |
| R-0302 | 1.4 | `COMPUTATIONALLY VERIFIED` + `LITERATURE` |
| R-0303 | 1.5 | `COMPUTATIONALLY VERIFIED` |
| R-0304 | 5.2 | `COMPUTATIONALLY VERIFIED` |
| R-0305 | 7.1 | `COMPUTATIONALLY VERIFIED` (finite counts); trend `OBSERVATION`; no density statement |
| R-0306 | 4.1 | `PROVEN` (with a `LITERATURE` covering theorem and the manuscript's Lemma 2.2) |
| R-0307 | 4.2 | `PROVEN` relative to `LITERATURE` (Konyagin–Oganesyan Thm 2) |
| R-0308 | 3.1 | `PROVEN` (self-checked; AI checks, same model; no human review) |
| R-0309 | 5.1 | `PROVEN` (as R-0308) |
| R-0310 | 5.1 | `PROVEN` (self-checked; AI check, same model; no human review) |
| R-0311 | 5.1 | `PROVEN` (from §2 of the manuscript) |
| R-0312 | 5.2 | `COMPUTATIONALLY VERIFIED` |
| R-0313 | 5.4 | `COMPUTATIONALLY VERIFIED` + `LITERATURE` |
| R-0314 | 6.1 | `PROVEN` relative to `LITERATURE` (Konyagin–Oganesyan Thm 1) and R-0309 |
| R-0315 | 4.3, 6.1 | `PROVEN` (from R-0307) |
| R-0316 | 6.1 | `COMPUTATIONALLY VERIFIED` |
| R-0317 | 2.1 | `PROVEN`, conditional on R-0308 (first part also `FORMALLY VERIFIED` in qualitative form, R-0331) |
| R-0318 | 7.4 | `PROVEN` (elementary) + `LITERATURE` + `COMPUTATIONALLY VERIFIED` |
| R-0319 | 4.3 | `PROVEN` (elementary; uses the manuscript's Lemma 2.1 and R-0307) |
| R-0320 | 6.2 | `PROVEN` (elementary) |
| R-0321 | 6.2 | finite test `COMPUTATIONALLY VERIFIED`, H-0008 `REFUTED` |
| R-0322 | 3.2 | `PROVEN` (first part) + `COMPUTATIONALLY VERIFIED` (second part) |
| R-0323 | 4.4 | `PROVEN` (uses Lemma C(ii) and R-0319) |
| R-0324 | 4.4 | `PROVEN` (explicit expressions) |
| R-0325 | 4.4, 7.2 | reduction `PROVEN`; test `COMPUTATIONALLY VERIFIED` (finite); H-0009 `CONJECTURE` |
| R-0326 | 4.4 | `PROVEN` (conditional on (L1), (L2$_G$)); (L1) in universal form `REFUTED` |
| R-0327 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6; conditional on the `LITERATURE` theorems and pruning lemmas of R-0332) |
| R-0328 | 7.2 | `PROVEN` conditional on AZ2012 Thm 5.1 (`LITERATURE`); finite part `COMPUTATIONALLY VERIFIED` |
| R-0329 | 3.3 | `PROVEN` + `FORMALLY VERIFIED` (`dip`, `dip_corollary`); table check `COMPUTATIONALLY VERIFIED` |
| R-0330 | 7.3 | `OBSERVATION` |
| R-0331 | 2.2 | `FORMALLY VERIFIED` |
| R-0332 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6), conditional on `LITERATURE` theorems and pruning lemmas |
| R-0333 | 3.4 | `PROVEN`; `F_lower`, `dipA` `FORMALLY VERIFIED`; refutation of (L1) not formalized |
| R-0334 | 4.5 | first part `PROVEN`; test `COMPUTATIONALLY VERIFIED` (finite); H-0010 `CONJECTURE` |
| R-0335 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6; same conditions as R-0332) |
| R-0336 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6; same conditions as R-0332; negative controls at 40–43 in EXP-0013 run 3; two implementations) |
| R-0337 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6, level 42, both implementations) |
| R-0338 | 3.5 | `PROVEN` + `FORMALLY VERIFIED` |
| R-0339 | 3.5 | `COMPUTATIONALLY VERIFIED` (hypotheses of the FV theorem `dipG`) |
| R-0340 | 3.5 | first part `PROVEN`; search `OBSERVATION` |
| R-0341 | 4.5 | `PROVEN` conditional on the covering $S_{43}$ (finite step by two implementations) |
| R-0342 | 4.5 | `PROVEN` conditional on H-0010; small-$\Lambda$ part conditional as R-0341 |
| R-0343 | 4.5 | `PROVEN` under R-0341's conditions; density part relative to `LITERATURE` |
| R-0344 | 6.2 | `PROVEN` conditional on the covering $S_{43}$ (finite step `COMPUTATIONALLY VERIFIED`) |
| R-0345 | 5.4 | `COMPUTATIONALLY VERIFIED` (B-6, level 44) |
| R-0346 | 3.5 | `PROVEN` (conditional theorem) |
| R-0347 | 3.5, 8.1 | H-0012 and H-0013 `REFUTED`, historical EXP-0018 limited to its window |
| R-0348 | 4.5 | (a), (b) `PROVEN`; (c) `COMPUTATIONALLY VERIFIED` |
| R-0349 | 4.5 | `PROVEN` relative to `LITERATURE` (ESS statement from the abstract) |
| R-0350 | 2.1 | `PROVEN` (same conditions as R-0317) |
| R-0351 | 2.2 | `PROVEN` + `FORMALLY VERIFIED` |
| R-0352 | 2.3 | `PROVEN` + `FORMALLY VERIFIED` (qualitative) |
| R-0353 | 2.3 | `COMPUTATIONALLY VERIFIED` |
| R-0354 | 8.1 | `PROVEN` (conditional part (a)) |
| R-0355 | 2.3 | `PROVEN` + `FORMALLY VERIFIED` |
| R-0356 | 4.5 | `PROVEN` relative to `LITERATURE` |
| R-0357 | 4.5 | `PROVEN` relative to `LITERATURE` (effective via Bugeaud–Kaneko Cor. 1.5) |
| R-0358 | 4.5 | `PROVEN` relative to `LITERATURE` |
| R-0359 | 8.1, 2.4 | corrected implications for $\ell\ge3$ `FORMALLY VERIFIED`, premise open |
| R-0360 | 4.5, 2.4 | `COMPUTATIONALLY VERIFIED` + `FORMALLY VERIFIED` |
| R-0361 | 8.1 | `PROVEN` relative to `LITERATURE` with $k\ge\ell+2\sigma$ in Theorem 2 |
| R-0362 | 8.1 | `PROVEN` (conditional on the covering as R-0341; unconditional for $r\ge2501$ rel. to `LITERATURE`); data `COMPUTATIONALLY VERIFIED` |
| R-0363 | 8.1 | `PROVEN` (under the path-calculus conditions of T0030 Lemma 4); data `COMPUTATIONALLY VERIFIED`, trends `OBSERVATION` |
| R-0364 | 8.1, 2.4 | Lean part `FORMALLY VERIFIED`; conditional statement `PROVEN` relative to T0036 and R-0363 |
| R-0365 | 8.2 | `PROVEN` relative to the affine recurrence and T0030 Lemma 4; H-0008 `REFUTED` |
| R-0366 | 8.2 | algebra `PROVEN`; primality `COMPUTATIONALLY VERIFIED`; infinite statement conditional on H-0014 |
| R-0367 | 8.1, 2.4 | `FORMALLY VERIFIED` |
| R-0368 | 8.1, 2.4 | `FORMALLY VERIFIED` (digit-sum bounds as hypotheses) |
| R-0369 | 8.1 | `PROVEN` (Důsledek 5 relative to R-0356); structural part `FORMALLY VERIFIED` (R-0368) |
| R-0370 | 8.1 | `PROVEN` relative to (RA)/(RP), R-0356 and T0039 Věta 1 |
| R-0371 | 8.1 | counts `COMPUTATIONALLY VERIFIED`; trends `OBSERVATION` |
| R-0372 | 8.2, 2.4 | `FORMALLY VERIFIED` (`quad_family`) |
| R-0373 | 8.2, 2.4 | `FORMALLY VERIFIED` (`not_linear`, `not_H0008`) |
| R-0374 | 8.2 | lemma `PROVEN`; general version `CONJECTURE` |
| R-0375 | 8.2, 2.4 | `FORMALLY VERIFIED` |
| R-0376 | 8.2, 2.4 | `FORMALLY VERIFIED` (`cubic_family`, `cubic_t`, `cubic_t2`) |
| R-0377 | 8.2, 2.4 | `FORMALLY VERIFIED` (`not_quadratic`, `not_quadratic_large`); constant 1/54 analysis |
| R-0378 | 8.1, 2.4 | `PROVEN`; algebraic steps and Lemma 2⁻ `FORMALLY VERIFIED` |
| R-0379 | 8.1, 8.0 | `PROVEN` (conditional on the stated hypotheses) |
| R-0380 | 8.1 | counts `COMPUTATIONALLY VERIFIED`; sharing at small $W$ `OBSERVATION` |
| R-0381 | 8.2, 2.4 | `PROVEN` relative to `LITERATURE`; Lemma 1 (a), (c) steps `FORMALLY VERIFIED` |
| R-0382 | 8.2 | `PROVEN` relative to T0047 Věta 1 and `LITERATURE` (AZ2012 Thm 1.6) |
| R-0383 | 8.1, 8.0 | `PROVEN` (relative to Věta W, Věta 6′, T0039 Věta 1, `l1star_count_sub`; Lemma 3 elementary) |
| R-0384 | 8.1, 8.0 | counts `COMPUTATIONALLY VERIFIED`; growth of the longest violating block `OBSERVATION` (cannot discriminate) |
| R-0385 | 8.2 | barrier `PROVEN` relative to T0040 Věta 1 and T0048 Důsledek 3; heuristic counts computation (two implementations), heuristic no label |
| R-0386 | 8.2 | finite side-regime test `COMPUTATIONALLY VERIFIED`, observed lengths and drops `OBSERVATION` |
| R-0387 | 8.1 | `PROVEN` relative to T0047 Věta 6′, T0039 Věta 1 / R-0338, R-0364 and `LITERATURE` (BMOR2018); Lemma D, E elementary |
| R-0388 | 8.1 | $\Delta\ge3$ for six members and counts `COMPUTATIONALLY VERIFIED`; trends, post-hoc split `OBSERVATION` |
| R-0389 | 8.1 | conditional reduction `FORMALLY VERIFIED` (`dichotomy_count_sub`, $\ell\ge3$) |
| R-0390 | 8.2 | Lemma R, Věta T, Lemma O, Věta C (restricted) `PROVEN`; (P) `REFUTED`; $r=2$ exact test `COMPUTATIONALLY VERIFIED`, reading `OBSERVATION` |
| R-0391 | 8.1, 8.2 | `FORMALLY VERIFIED` (`barrier_family`, `unstable_of_margin`, `nval_inj`, `dichotomy_count`, `dichotomy_count_Q`) |
| R-0392 | 8.1 | Remark 1, Věta 2, Tvrzení 3, Pozorování 4 `PROVEN`; violations `COMPUTATIONALLY VERIFIED`; trends `OBSERVATION`; route via (Q) paused |
| R-0393 | 2.4, 8.2 | `FORMALLY VERIFIED` (`quad_family_two`, `cubic_head_lower`, `cubic_family_two`, `cubic_t2_two`, …) |
| R-0394 | 8.1, 2.4 | `PROVEN`, path criterion and applications with one or two positions `FORMALLY VERIFIED` |
| R-0395 | 8.1 | `PROVEN` subject to INV₃₄ and the symbolic computation |
| R-0396 | 8.1 | `PROVEN` conditional on R-0395 and T0041 Corollary 5 |
| R-0397 | 8.1 | H-0013 `REFUTED`, finite checks `COMPUTATIONALLY VERIFIED`, H-0015 `CONJECTURE` |
| R-0398 | 8, 8.2 | Věta Z, Věta C′, Důsledek N\* `PROVEN` (hand proof, AI red team); exact $r=3,4$ tests `COMPUTATIONALLY VERIFIED` |
| R-0399 | 8, 8.2 | `PROVEN` using corrected R-0398, `FORMALLY VERIFIED` only for the restricted cubic statement including $(3,1,3)$ |
| R-0400 | 2.4, 8.1 | `FORMALLY VERIFIED` (`horner_minus`, `horner_minus_delta`, `alt_plus`, `alt_plus_delta`, …) |
| R-0401 | 7.1, 8 | reduction `PROVEN`; counting barrier `PROVEN` relative to KO Thm 2; obstacle for named methods |
| R-0402 | 7.1 | counts `COMPUTATIONALLY VERIFIED`; collapse on $z\in[0.4,2.2]$ `OBSERVATION` |
| R-0403 | 7.1, 8 | H-0016a `CONJECTURE`, model heuristic, predictions `UNVERIFIED` |
| R-0404 | 4.5, 2.4 | `PROVEN` relative to literature and region computation, local lemmas `FORMALLY VERIFIED` |
| R-0405 | 4.5 | upper `COMPUTATIONALLY VERIFIED`, equality `PROVEN` from R-0404, standalone B-6 status `CONJECTURE` |
| R-0406 | 4.5 | `PROVEN` using expression costs and digits |

H-0005 and H-0007 are observations. The finite claim in H-0006 is `REFUTED` and its growth proposal is open.
H-0008, H-0011, H-0012 and H-0013 are `REFUTED`. H-0009, H-0010, H-0014a, H-0015 and H-0016
(positive lower density) remain conjectural. H-0014b follows from R-0399 and R-0358.

## Appendix B. Sources read (from BIBLIOGRAPHY.md) — basis of the "not found" statements

Only sources that BIBLIOGRAPHY.md marks as read (✅) or partially read (◐), with what was read:

- H. Altman, PhD thesis (2014): Questions 5.1.11 (p. 121) and 6.5.1 (p. 183), Table 6.1 (◐).
- H. Altman, *Integer complexity: algorithms and computational results*, Integers 18 (2018) A45: §2.4 pp. 9–11 incl.
  Question 2 and Table 1, Thm 9 with proof pp. 37–38 (◐).
- H. Altman, J. Arias de Reyna, *Integer complexity: stability and self-similarity*, arXiv:2111.00671v6: text search for
  "densit", "unstable", "stabiliz"; Defs 2.9–2.10, Thm 2.11, Prop. 2.12 (◐).
- H. Altman, J. Zelinsky, *Numbers with integer complexity close to the lower bound*, Integers 12 (2012),
  arXiv:1207.4841: Thm 1.6 and Thm 5.1 verbatim; proofs not checked (◐).
- J. Arias de Reyna, J. van de Lune, arXiv:1404.1850v1: Q6/A6 (◐).
- C. E. Shriver, arXiv:1511.07842v2: abstract, §§1–4.4 (◐).
- S. Konyagin, K. Oganesyan, arXiv:2603.20876v2: Thm 2 and Cor. 1 (p. 2) and the statement of §3 verbatim; Thm 1 used
  (BIBLIOGRAPHY notes that the closed form of $C_{avg}$ was garbled in extraction); proofs not checked (◐).
- J. Iraids et al. 2012, arXiv:1203.6462 (✅; Thm 1 used in R-0318).
- OEIS A117618 (✅), A005520 (◐, data lines and comments).
- Two web searches on 2026-12-23 ("integer complexity" + "unstable numbers" + density; Altman stability "natural
  density"), recorded in T0001.

- H. Altman, *Integer complexity and well-ordering*, Michigan Math. J. 64 (2015), arXiv:1310.2894: §2 and §4 incl.
  Def. 4.1–4.8, Prop. 4.2–4.9, Thm 4.10 with its constructive proof (◐, T0015).
- H. Altman, TCS 652 (2016), arXiv:1603.06122: §2–4 incl. Prop. 2.13–2.14, Prop. 3.23, Prop. 4.1, Cor. 4.7, Thm 4.8 (◐,
  T0015; proofs read, not re-derived line by line).
- H. Altman, A45 (above), additionally §6 with Lemma 6.1 and Algorithms 7–8 (T0015).
- H. Altman, J. Zelinsky (above), additionally Def. 3.1–3.5, Def. 4.3 and Thm 4.4 (T0015; proof of Thm 4.4 read by
  red team G, not re-derived).

These bibliography entries were added or extended on 2026-12-24 after the first draft of this summary noted that they were
missing; the theorems taken from them are conditions of R-0332, R-0335, R-0336. Altman–Arias de Reyna v6 Cor. 5.4/5.5
(Section 2.1) were cited after the manuscript and not read by us.

Not finding a result in these sources does not mean that it is not known.
