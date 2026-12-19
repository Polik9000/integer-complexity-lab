# Referee dossier: "Integer complexity of Mersenne numbers with exponents of prescribed binary weight"

**Status (19 Dec 2026):** draft written with substantial AI assistance; checked only by AI sessions;
**no human referee yet**; not submitted; novelty `UNVERIFIED`. This dossier is for one external
mathematician who agrees to look at the draft. Nothing has been sent to anyone.

## 1. The claim in three lines

Let $A(k)=\mathsf C(2^k-1)-2k$ and let $k$ be uniform among $n$-bit integers with $h$ ones. For
$\eta\le h/n\le1-\eta$: $\Pr(A(k)\ge \tfrac{166}{125}n-4)\le C_\eta e^{-\gamma_\eta n}$. Hence equality
in the Balodis bound $A(k)\le n+h-4$ (Iraids et al. 2012, Cor. 2) is exponentially rare on these
layers when $h/n\ge41/125$.

## 2. Where to look (about 10 pages)

| Part | Manuscript | What to check | Our assessment |
|---|---|---|---|
| Tree accounting | §2, Lemmas 2.1–2.3 | Identities for $R_5,R_7$; remainders depend only on the digit | Elementary; also checked by evaluating ~2,900 explicit trees (`code/trees.py`) |
| Finite certificate | §4, Lemma 4.1 | Inequality (3) on 20,160 states; oscillation < 8 | Computer-verified by two independent programs, exact arithmetic |
| **Adaptive rule → fixed block** | §5, Prop. 3.1 | Hidden-quotient lemma; independence of cycles; Chebyshev; transfer of an ordering to the digit $Z_0 \bmod D$ | **Main new step. Please read this most carefully.** |
| Digits at fixed weight | §6, Prop. 3.2 | Conditioning on higher bits; Weyl averages; product along classes; change of measure | Not claimed new: follows from Shmerkin (Annals 2019) Thm 1.11 |
| Composition | §3 | $1\le q<2D$; absorbing $A(q)$ | Short |

## 3. Specific questions for the referee

1. Is there an earlier result giving, for some fixed $D$ with an odd prime factor, a realisable cost
   $w$ with $A(Dq+d)\le A(q)+w(d)$ and mean $w$ below $\tfrac43\log_2 D$? (That alone would give the
   qualitative theorem.)
2. Is the passage from the adaptive rule to a fixed base (§5) correct and, in your view, new?
3. Is the use of Weyl equidistribution with non-effective constants acceptable, or should the
   statement be weakened to "for all sufficiently large $n$" with explicit non-uniformity?
4. Which journal, if any, would you consider appropriate?

## 4. How the result was checked so far (all AI)

| Review | Branch / PR | Scope | Verdict |
|---|---|---|---|
| A (research) | #14 | quota route, constant 1.329 | – |
| B (constructions) | #15 | finite bound $25E_r<\#S_r$ for $r\ge883$ (not used in the paper) | – |
| D1 (blind derivation) | #16 | cycle route, constant 166/125 | – |
| D2 (adversarial audit of A, B) | #16 | found the checker span bug | accept with minor corrections |
| E (synthesis) | #17 | constant 1.3289 | publishable candidate |
| F (audit of D1) | #18 | both routes at 166/125 | accept |
| G (priority search) | #19 | literature | no earlier result found |
| H (this draft) | this PR | rewrote proof, re-derived each step, new independent verifier | – |

All reviewers were AI sessions (Claude models; ChatGPT for planning). **They are not independent
in the way human referees are**: they share training and may share blind spots.

## 5. Reproduction (2 minutes, Python ≥ 3.10, no dependencies)

```bash
git clone https://github.com/Polik9000/integer-complexity-lab
cd integer-complexity-lab/papers/mersenne-binary-weight/code
python3 -I verify_drift.py     # PASS, digest dd1a01d7..., tampered copies rejected
python3 -I trees.py            # PASS: explicit trees evaluated
```
A second, independently written checker: `research/sparse-exponents/F-d1-audit/verify.py`.

## 6. Known weaknesses

* Constants are ineffective; $D$ has about $10^{29}$ prime factors.
* The analytic part is not new.
* Bibliography was located by AI and spot-checked; page numbers must be verified by a human.
* No Lean formalisation of the new theorem.
