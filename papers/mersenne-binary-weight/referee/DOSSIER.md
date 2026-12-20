# Referee dossier: "Integer complexity of Mersenne numbers with exponents of prescribed binary weight"

**Status (revision 3, 20 Dec 2026):** draft written with substantial AI assistance; checked only by
AI; **no human referee yet**; not submitted; novelty `UNVERIFIED`. This dossier is for one external
mathematician who agrees to look at the draft. Nothing has been sent to anyone.

## 1. The claim in three lines

Let $A(k)=\mathsf C(2^k-1)-2k$ and let $k$ be uniform among $n$-bit integers with $h$ ones. For
$\eta\le h/n\le1-\eta$: $\Pr(A(k)\ge \tfrac{166}{125}n-4)\le C_\eta e^{-\gamma_\eta n}$, with
$C_\eta,\gamma_\eta>0$ not computed. Since $A(k)\le n+h-4$ for $k\ge2$ (Iraids et al. 2012, Cor. 2),
equality there is exponentially rare on the layers with $\max(\eta,41/125)\le h/n\le1-\eta$. For
$h/n<41/125$ the theorem says nothing about equality.

## 2. Where to look (11 pages)

| Part | Manuscript | What to check | Our assessment |
|---|---|---|---|
| Tree accounting | §2, Lemmas 2.1–2.3 | Identities for $R_5,R_7$; the division run on $Dq+u$ has the same remainders as on $u$ | Elementary; also checked by evaluating explicit trees and comparing division runs for all orderings (`code/trees.py`) |
| Finite certificate | §4, Lemma 4.1 | Integer inequality on 20,160 states; oscillation < 8; worked example $s=1590$ | Accepted by two separately written exact-arithmetic programs |
| **Adaptive rule → fixed block** | §5, Prop. 3.1 | Records $(X_0;J_1,\dots,J_{T_0})$; hidden quotient; independence of cycles; Chebyshev on five sums; an ordering fixed per $Z_0$ | **Candidate contribution. Please read this most carefully.** |
| Digits at fixed weight | §6, Prop. 3.2 | Conditioning on higher bits; Weyl averages; product along classes; change of measure | Not claimed new: follows from Shmerkin (Annals 2019) Thm 1.11 |
| Composition | §3 | $1\le q<2D$; absorbing $A(q)$ | Short |

## 3. Specific questions for the referee

1. **Priority.** Is there an earlier result giving, for some fixed $D$ with an odd prime factor, a
   realisable cost $w$ with $A(Dq+d)\le A(q)+w(d)$ and mean $w$ below $\tfrac43\log_2 D$? (With
   Prop. 3.2 that alone would give the qualitative statement on $S(3r,r)$, though not the
   quantitative one with 166/125.)
2. **Cycles (§5).** The length of the interval of hidden quotients depends on the history of the
   cycle. Is the law of the next record (the state $X_0$ and the choices $J_1,\dots,J_{T_0}$) really
   the same for every history, so that the cycles are i.i.d. as claimed?
3. **Digits (§6).** Within one class the free windows are disjoint, but the variables $W_i$ may
   depend jointly on the same higher bits. Is the bound obtained
   by conditioning on the higher bits, and averaging the conditional bounds per class, sufficient
   for the product estimate as written?
4. Is the passage from the adaptive rule to a fixed base (§5) correct and, in your view, new?

The choice of a journal is postponed until after a human check.

## 4. How the result was checked so far (all AI)

| Stage | PR | Scope | Outcome |
|---|---|---|---|
| A (research, ChatGPT) | #14 | quota route, constant 1.329 | – |
| B (constructions, ChatGPT) | #15 | constructions; equality on fewer than 4 % of $S_r$ for $r\ge1000$ (not used in the paper) | – |
| D1 (blind derivation, ChatGPT) | #16 | cycle route and certificate, constant 166/125 | – |
| D2 (audit, same conversation as D1) | #16 | audited A and B; found the checker span bug; refined B's threshold to $r\ge883$ | accept with minor corrections |
| E (synthesis, ChatGPT) | #17 | A + D2 at 1.3289; D1 kept separate as unaudited; rechecked 883 | publishable candidate |
| F (audit of D1, ChatGPT) | #18 | D1 at 166/125, both the cycle and the quota route | accept |
| G (priority search, ChatGPT) | #19 | literature | no earlier result found |
| H (manuscript, Claude Opus 5.5) | #20 | rewrote the proof; second verifier; tree checks | – |
| Internal review of H rev. 1 (ChatGPT) | – | text, quantifiers, citations, scripts | corrections made in rev. 2 |

So the cycle route of §5 was audited directly only by F and then rewritten by H; D2 and E checked
the parts shared with A. All checks were AI checks; **they are not independent in the way human
referees are.**

## 5. Reproduction (2 minutes, Python ≥ 3.10, standard library only)

The manuscript lives on an unmerged pull request, so fetch that and check out the frozen
revision (given in [../README.md](../README.md), "Revision", and in the PR description):

```bash
git clone https://github.com/Polik9000/integer-complexity-lab
cd integer-complexity-lab
git fetch origin refs/pull/20/head
git checkout --detach FETCH_HEAD
git rev-parse HEAD             # compare with the frozen revision
python3 -I papers/mersenne-binary-weight/code/verify_drift.py   # PASS, digest dd1a01d7..., 4 tampered copies rejected
python3 -I -O papers/mersenne-binary-weight/code/trees.py       # PASS, also with -O
python3 -I research/sparse-exponents/F-d1-audit/verify.py       # the second checker
```

## 6. Known weaknesses

* Constants are not computed; $D$ has about $10^{29}$ prime factors counted with multiplicity, so
  the threshold for $n$ is of no practical use.
* The analytic part is not new.
* Bibliography: entries were checked against publisher/Crossref records where noted in
  REVIEW-RESPONSE.md; theorem numbers inside the papers still need a human check.
* No Lean formalisation of the new theorem.
