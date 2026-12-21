# Response to the reviews

G compares the [F2 manuscript as received](https://github.com/Polik9000/integer-complexity-lab/tree/81d6c29439bb827f5fb1bb4db325c33e237d4bbb/papers/integer-complexity-drop-patterns) with the fixed inputs in [INTEGRATION-PLAN.md](INTEGRATION-PLAN.md). References below are to the revised [paper](manuscript/main.pdf). The theorem and the order of its quantifiers are unchanged. The proof was rechecked without assuming that any review verdict implies correctness. No outstanding mathematical gap was identified in this pass. External human review is pending.

## F1, mathematical review of E by Claude

The [report](https://github.com/Polik9000/integer-complexity-lab/blob/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit/REPORT.md), [issues](https://github.com/Polik9000/integer-complexity-lab/blob/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit/ISSUES.md), [proof check](https://github.com/Polik9000/integer-complexity-lab/blob/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit/PROOF-CHECK.md) and [recommendations](https://github.com/Polik9000/integer-complexity-lab/blob/7cb9e724e8e45d32d3c8d6db29a5c04af90d56dd/research/structure-atlas/F1-independent-audit/RECOMMENDATIONS.md) concern E. The assessment “ACCEPT MINOR CORRECTIONS” predates this integration. The following distinguishes what F2 already contained from G's changes.

| Issue | At F2 | Disposition in G |
|---|---|---|
| F1-01, paths | Described the labels and charges verbally. | §4 defines states, transitions, terminal payment and the minimizing recursion. §5 proves the weighted identity by induction before the first non-pure multiplier and recovers (18). |
| F1-02, separation | Included a short ancestor argument. | Lemma 3.1 now separates expansion, carries, displacement, conservation of the low total and whole copies. At most $\lfloor(M'-1)/2\rfloor$ merges are possible. Use the safe weak inequality “at least $k-M'$” for initial high positions. The gap between groups is strict. |
| F1-03, notation | Already distinguished $l,L_j$ and $r_i,\rho_i$. | §1.3 adds a table. Use $\beta$ for the insertion bound, $J_i,J$ for cumulative waits, and $P$ for the high position, keeping $H$ for excess. Updated all supporting material. |
| F1-04, status | Working manuscript without scientific byline or unconditional project status. | Retained. §9 names the verified revisions and the final page records the actual use of AI. The central records were left untouched. |
| F1-05, thresholds | Warned against a moving offset. | §§1.2 and 3 explain the size issue. For $(1,17)$ a sufficient condition exceeds $2^{91}$ at the indicated $D$. A cheap expression at $k=3$ shows a real transient. A huge sufficient bound proves no lower bound of comparable size. |
| F1-06, positions | Three regions were described in prose. | Lemma 7.1 states the exact middle positions and proves the invariant by induction. It covers the last stage $Q_i=1$ and the maximal correction 8. |
| F1-07, tight factors | Used a terminal decomposition. | Lemma 2.2 now explicitly allows any available tight product split and gives termination. Excluding a factor equal to three leaves open divisibility by three inside a terminal sum. |
| F1-08, inequalities | Used $t<a$. | §5 gives $S\ge1$, $\beta\ge1$, $a\ge3t$, hence $t<a$ and $a+t<2a$. This suffices both before $h$ and for the bound on $r$. |
| F1-09, ties | Stated the full tie result as part of the affine proposition. | Kept the same mathematical conclusion as a separate observation following Proposition 3.2. The inverse construction needs only the price. |
| F1-10, single drop | Explained why pure divisions cannot create divisibility. | Proposition 4.3 spells out $\gcd(a,b)=1$ from $3^h b=a+1$, and $3\nmid a$. Without a subtraction even the original shifted offset is indivisible by $a$. |
| F1-11, changes since C | Used E's simultaneous threshold, uniform low block, correction set and direct empty case. | Rechecked the finite-column argument, $U_{Q_0}+1$, $W_0=m+Q_0+2$, corrections $0,2,8$, $S_i=W_{i-1}+1-h_i$ and $3^k+1$. Kept them as explicit review targets. Earlier audits of a different low block are insufficient. |
| F1-12, priority | Already attributed the specific affine price and identified the announced paper. | Retained in §1.1 and the brief. The contribution for assessment is full prescription in one fixed family. The possible extent of overlap remains open. |
| F1-13, Altman | Identified the journal and preprint numbering. | Checked Question 2, §2.4, p. 10 against Question 2.5 in v2, p. 8. Answer the third part, give coarse bounds with prior context for the second and leave density open. Retain the bound $D_n$ valid at 1. An unqualified bound $\Delta(n)\le3\log_2 n-3\log_3 n$ would fail there since $\Delta(1)=1$. |
| F1-14, erratum to F1 | E and F2 already used the correct expression. | §7.3 uses $3^j(3^k+1)$, with cost at most $3(j+k)+1$. The expression $3^{j+k}+1$ is different for $j>0$. No change to the review itself. |

The numbered recommendations 1–5 correspond to issues 01, 02, 06, 03 and 04. Numbers 6–10 correspond to 07, 08, 10, 09 and 05. For 11–13 see [PRIORITY.md](PRIORITY.md). Any approach to the authors of the announced work is left to a later human decision. No contact was made. For 14 and 16 no central status or log was edited. For 15 the scope of the existing Lean work is recorded below. The four proposed reading priorities are reflected in the [dossier](referee/DOSSIER.md) and [checklist](referee/CHECKLIST.md).

## F4, supplementary review by Gemini

The project lead reports a revised assessment of “ACCEPT MINOR CORRECTIONS”. Only the four supplied recommendations were available. The following checks are G's mathematical reasons for adopting them.

1. **Horner evaluation.** At least one subtraction has occurred since $w>0$. Group equal exponents, start at their maximum and descend through zero. An empty group costs no leaves for addition. The number of multiplications by three is at most $r-v$ even if the lowest occupied exponent is positive. Stability therefore forces the compensating $3v$ in §5.
2. **Complement.** In the branch $z>0$ the size assumption gives $0<w<3^u$. Thus $az=(t-1)3^u+(3^u-w)$ has disjoint blocks. Complementing $w-1$ against $u$ twos gives $s(az)=s(t-1)+2u-s(w-1)$. The extra nonnegative term may now be dropped for a lower bound. The condition $w<3^u$ is proved before this calculation.
3. **Separation.** The extra explanation under F1-02 proves that no carry joins the two groups. Otherwise some final unit would descend from both groups, contradicting the displacement bound.
4. **Digit sum and cost.** §2 distinguishes positional weight from a leaf minimum. The example $s(9)=1$ and $C(9)=6$ illustrates why a bound on weight alone cannot certify cost. The proof of (16) and the study guide emphasize the ordinary cost in the record.

## F3 and F5, formal proof and separate audit

The [F5 report](https://github.com/Polik9000/integer-complexity-lab/blob/9d346cb7d8ec2bba4f0563eb237d692ef7e00340/research/structure-atlas/F5-lean-audit/REPORT.md) accepts the formalization. Its findings table continues through F5-12. All twelve are addressed here. [FORMALIZATION.md](FORMALIZATION.md) gives the declaration map, separate treatment of all fifteen proof differences, trust assumptions, commands and reproduced checks. No change has been made to either development.

| Finding | Response |
|---|---|
| F5-01 | F3 checks fingerprints in the Lean environment. F5 separately checks the exported type of `audit_E` and the fingerprint of its target. The altered proof and the vacuous target demonstrate complementary failure modes. |
| F5-02 | Used the F5 scan on the closure of 17 F3 files and five audit files. Only `deriving Repr` on the expression syntax was flagged. A source scan is supplementary evidence. |
| F5-03 | §9 describes `leanchecker` as Lean kernel replay. Its export mode alone supplies no axiom policy. |
| F5-04 | Two external designs accepted the exports. The tools share the exporter and release. `con-ron` shares the `con-leche` design and pinned data. No claim is made for independent verification of the checkers' own metatheorems. |
| F5-05 | Reproduced the default `nanoda` printing diagnostic and the successful audit run with `pp_declars` configured. The former had zero type-checking errors. |
| F5-06 | Reported constants versus declaration records separately, including the F5 count reconciliation. |
| F5-07 | The paper claims ordinary affine prices and a common threshold. It excludes the explicit $V$ formula in (11) from certification. |
| F5-08 | Retained the standard axiom allowlist. The `native_decide` control generated its own extra axiom and was detected. Searching only for a particular spelling would miss it. |
| F5-09 | Distinguished invalid proof, declined check and tool failure. Codes 1 and 2 of the two related checkers have different meanings. A Rust panic with code 101 on malformed proof data provides no mathematical refutation. |
| F5-10 | The F3 and F5 reports document an incompatible `lean4lean` input format. It was neither rerun nor counted here. |
| F5-11 | §9 states the relation between the additive equation on naturals and the separately defined signed target. Both leave index zero unconstrained. |
| F5-12 | Positive $k_0$ was already part of Theorem 1.1 in F2. It is not a new strengthening. The hypothesis `Large` admits more parameter choices, and the map proves that (15) suffices. We keep the printed hypotheses. |

Two details merit care in reading the comparisons. In difference 7 the quantity proved at most $b$ is the low product $d(f\bmod 3^b)$, as the proof in `Separation.lean` shows. The digit sum of a general residue modulo $3^b$ can be $2b$. In difference 13 the free high block is a formal replacement for the positional induction. Acceptance of that proof gives no line-by-line guarantee for the interval in Lemma 7.1.

## Questions still for a person

The strongest remaining checks are the lower bound in (16), the exact choices in Lemma 7.1, the constants and quantifiers in §§2–3, the interpretation of `TargetE`, and the scope of previous work. No judgment about authorship, publication or priority is inferred from the reviews.
