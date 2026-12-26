# Phase 1 (written before reading T0028 README)

Sources read: T0003 README, T0007 README, manuscript main.tex (defs of F, gamma, path calculus, Lemma separate),
T0002 Cor C' and T0008 summary (for scope of barrier statements).

## (1) Lemma 1 — CORRECT
- If C(N) <= 3k+C(a)+2: delta(N) <= 3k+C(a)+2-3log3(a3^k+b) < delta(a)+2 =: Lambda (b>0, strict).
- Theorem A with real Lambda: kappa, M, V, T, B all defined for real D>=0 (eq:cutoff); Lemma S, P, Lemma 2.2'
  never use integrality. b=(a+1)/3>=1. So C(N)=3k+F(a,b)>=3k+C(a)+3: contradiction. Hence C(N)>=3k+C(a)+3.
- 3N = a3^{k+1}+a+1 = a(3^{k+1}+1)+1, C(3^{k+1}+1)<=3k+4 => C(3N)<=3k+C(a)+5 <= C(N)+2 => L_1<L_0, d_1>=1, N in U.
- "3∤a" redundant (b integer forces a≡2 mod 3). Uses ordinary C(a) consistently.
- Note: Theorem A is used only hypothetically; actual delta(N) >= delta(a)+3-o(1) > Lambda. C(N) is NOT determined
  (only 3k+C(a)+3 <= C(N) <= 3k+C(a)+s(b) by Horner).

## (2) Lemma 2 — CORRECT (in fact for every 1<=b<a)
Path from (a,b): (i) only powers of 3: exactly C_*(a)+s(b) (Lemma path). (ii) first non-3-power multiplier 3^r u,
u|a, 1<u<a: >= C_*(u)+C_*(a/u) >= C_*(a)+gamma(a). (iii) u=a: needs 3^r a | offset <= b < a, impossible.
gamma=+inf for prime a is harmless.

## (3) Theorem 3 — CORRECT, with slack
- c_r = sum_{i<r}3^{l_i}+11: 3∤c_r, s(c_r)=r+2 (l_1>=3, 11=(102)_3), c_r+1 <= 3^{l_{r-1}+1}/2 - 1.5 < 3^{l_{r-1}+1}
  (r=1: log3 12 = 2.26 <= 3). floor(log3 c_r) <= l_{r-1}, L(c_r) <= l_{r-1}+1.
- kappa_B(1,c)=2M(r+2)+V(r+3)+4log3(c+1)+3+4V(r+2)+L(c) <= 7Phi(r+3)+5l_{r-1}+9 < A_r+5l_{r-1}.
- gamma>2: Lemma S with Lambda=s(c)=r+2 (delta(3^l+c)<s(c) by Horner, l>L(c)), H=2: need
  l_r > 2(M(r+4)+l_{r-1})+l_{r-1}+1; M(r+4)<=Phi(r+4) -> covered. gamma integer => gamma>=3.
- a stable, C(a)=3l_r+r+2, delta(a)<r+2, s(b)=r+2>=3 => F(a,b)>=C(a)+3 by (2).
- kappa(delta(a)+2,a,b) <= 2M(r+4)+V(r+5)+4log3(a+b+1)+3 (M,V nondecreasing or Lemma 0 + Phi increasing; Lambda>=2);
  a+b+1=4(a+1)/3 < 3^{l_r+1} => <= 3Phi(r+5)+4l_r+7 <= A'_r+5l_r.
- Numerics (num.py): Lemma 0 holds on [0.5,80] grid; all three inequalities hold for r=1..39 with big slack
  (A_r could be 7Phi(r+3)+10 except the gamma term needs only 2Phi(r+4)).
- Lemma 3 (distinctness) still valid: k>=5l_r, l_1>=3, b<3^k.
- Only N in U (d_1>=1) is proved; NOT single drop, NOT d_1=r, NOT exact C(N).

## (4) Theorem 4 — CORRECT
r=floor(theta e log2 L): Phi(r+5) <= ((r+5)/e)2^{5/e}L^theta = o(L) => A_r,A'_r <= L/200; intervals nonempty
(A_r+L/8 <= L/7-1; A'_r+5L/7 <= 6L/7). Count >= C(floor(L/40)-2, r-1) >= (L/(50r))^{r-1} for L>=600.
(r-1)ln(L/(50r)) = theta e (lnL/ln2) lnL - O(lnL lnlnL) = (theta e/ln2 - o(1))(lnL)^2; lnL = lnlnX - O(1).
=> exp((e/ln2 - eps)(lnlnX)^2), e/ln2 = 0.15467 (doubling 0.07734).

## Nothing in T0007 silently needs single drop or gamma>s(b): counting uses only N in U + Lemma 3.

## Scope issues to flag (not errors in (1)-(4))
- New certificate is outside the class of T0002 Cor C' (needs Lambda >= delta(N)) and outside T0008 S_sep
  (k >= kappa_B(a,b) with Lambda_0 ~ 2r+4; for theta>1/2 no member has that). So statements "certified numbers have
  delta < e log2 log3 n" and T0008 "order exact for this method, constant in [0.077,1.525]" do not cover the new
  witnesses as stated; they must be re-scoped (an exp(O((lnlnX)^2)) cap for this family follows anyway from
  T0008 Thm 1 applied to a, since N is determined by (a,k) and delta(a) <~ e log2 log3 N).
- Comparison with T0007 remark "numbers with delta < e log2 log3 n are >= exp((e/ln2-o(1))...)" (UNVERIFIED there):
  new constant equals that one; new N may have delta(N) up to 2r+4 though.
