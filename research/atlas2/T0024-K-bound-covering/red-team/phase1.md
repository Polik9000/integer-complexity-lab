# Phase 1 — method analysis (written before reading T0024 README)

Notation: pair (f, C) in the covering, point e = (e_1..e_r) >= 0, m = f(3^e), pair cost
c(e) = C + 3*sum(e). Efficient: C(m) = c(e) (always C(m) <= c(e) for a valid pair).
delta_f(e) = c(e) - 3 log3 f(3^e); equals delta(m) iff efficient.

## (a) K(n) <= nu3(m), m leader, delta(m) = delta_st(n)
- Unstable means K(n) >= 1. m = 3^K n. C(m) = C_*(n) + 3K.
- m/3 = 3^{K-1} n, and since K is the LEAST minimiser, L_{K-1}(n) > C_*(n), so
  C(m/3) = L_{K-1} + 3(K-1) > C_* + 3K - 3 = C(m) - 3, i.e. C(m) < C(m/3) + 3: leader. OK.
- delta(m) = C_* + 3K - 3log3 n - 3K = delta_st(n). OK.
- nu3(m) = K + nu3(n) >= K. OK (loose when 3 | n, but only an upper bound is needed).
- Consequence: it suffices to prove, for every leader m with delta(m) < s and nu3(m) >= 1,
  m != 3: nu3(m) <= 2 delta(m) - 2. Points with nu3(m) = 0 are vacuous (no unstable n maps
  there) and MUST be skipped: e.g. m = 2 is a leader with 0 > 2*delta(2) - 2.
  m = 3 (n = 1, K = 1, delta = 0) must be excluded explicitly: 1 > -2.
  (3^k, k >= 2, are not leaders; 1 has nu3 = 0.)

## (b) Why no factor 3^i in an efficient representation of a leader
If the expression tree of f is, at the ROOT, a product A * B (product chain from the root, no
'+' above) where A evaluates to 3^i * a' (i >= 1) and C(a') + 3i <= cost(A) (e.g. A is the
constant 3^i with cost 3i, or a variable x_j with e_j >= 1 costing 3 e_j), then
C(m/3) <= C(3^{i-1} a') + cost(B) <= cost(A) - 3 + cost(B) = c(e) - 3, so if efficient,
C(m) = c(e) >= C(m/3) + 3: not a leader. Requires additivity c = cost(A) + cost(B)
(true for f (x) g in Altman's calculus, C(f (x) g) = C(f) + C(g)).
NOT valid: mere numerical divisibility 3 | f(3^e) or 3 | content(f); a leader can be
divisible by 3 (every m = 3^K n above is). Also not valid for a factor sitting under a '+'.
Generalisation: top-level factor A with value a at the point: if 3 | a and
C'(a/3) + 3 <= cost_A(e), then non-leader (if efficient); if C(a) < cost_A(e), not
efficient. With C'(1) = 0 allowed (multiplying by 1 is free) only if some other factor
remains, i.e. m/3 != 1 (m = 3 is the only case where all factors collapse to 1: C(1) = 1).

## (c) nu3(m) = nu3(P_0)
P_0 must be f with every LARGE variable's x_i := 0 (the monomials free of large
variables), evaluated at the fixed small values; NOT x_i := 1 (e_i = 0). Every other
monomial contains some x_i = 3^{e_i}, e_i >= E+1, with positive integer coefficient, so
has nu3 >= E+1; their sum ('rest') has nu3 >= E+1 (or is 0). If nu3(P_0) <= E then
nu3(P_0 + rest) = nu3(P_0). Correct. If P_0 = 0 (all monomials contain a large var, e.g.
augmented f*x), nu3(P_0) = inf and the rule does not apply; for non-augmented low-defect
polynomials the constant term is >= 1 so P_0 >= 1 (to be checked against Altman's def).
When nu3(P_0) > E the result must stay UNRESOLVED (refine E), never treated as passing.
Also need nu3 of fixed-variable monomials computed exactly (integers, not floats).

## (d) Which discarding tests are sound
At EVERY point of the region one must show one of:
 (i) delta_f(e) >= s (out of range): sound via monotone decrease of delta_f (TCS 2016
     Prop 2.14) — inf over a region with large vars is the limit e_i -> inf; floats need
     a safety margin when comparing with 43 delta(2);
 (ii) C(m) < c(e) strictly (not efficient) — any explicit expression with fewer 1s is
     fine (upper bounds OK); "<=" would be unsound;
 (iii) 3 | m AND C(m/3) + 3 <= c(e) (efficient => non-leader) — upper bounds on
     C(m/3) are fine; using floor(m/3) when 3 does not divide m is unsound; "<" is
     conservative;
 (iv) nu3(m) = 0, or m = 3.
Table lookups (exact C for n <= 4e9) are fine for (ii)/(iii) at individual points with
m <= 4e9 (and m/3 <= 4e9); must check the bound is enforced before indexing.
For infinite regions a test must hold uniformly: structural (root factor 3^i / variable
with e_j >= 1), or parametric cheaper expression valid for all e in the region.
Unsound patterns to look for: numerical 3 | m used as non-leader; table value for
n > 4e9 / out-of-range read; float delta comparisons without margin; refinement loop that
stops with unresolved regions or negative slack and still reports success; variable index
mismatch between factor decomposition and polynomial variable order (would apply
e_j >= 1 to the wrong variable); a test that needs e_j >= 1 applied in a region where e_j
can be 0.
Global dependency: correctness of the covering file itself (that it really covers all
leaders of defect < s, for the s claimed) is outside this check but is load-bearing; also
the claimed s (43 delta(2)) must match the covering's s.
