# Phase 1 — independent check (written before reading T0031 README)

Contamination note: a `grep R-0314` over the loop worktree printed lines 33–34 and 104 of the T0031 README
(the statement of its "Důsledek 3", K(n) ≤ 2^{δ_st+O(log)}, K_max ≤ N^{0.3503+o(1)}, and the symbol V_W). Nothing
beyond the corollary already stated in the task. The rest of the README was not read before this file.

## Main claim: s(n) ≤ 2^{δ+1}(δ+2)²(14.5 + 2.53 log₂(δ+2))

Verdict: **correct** (PROVEN relative to LITERATURE: WO Thm 4.10 *proof*, AZ2012 Thm 4.4 = WO Thm 2.9, AZ2012 Thm 1.6).

(a) WO Thm 4.10 proof is explicitly stated "in the following form: for any real α∈(0,1) and any integer k ≥ 1 there is a
finite S_{k,α}, degree ≤ k−1, covering B_{kα}". Induction on k for fixed α; only input is Thm 2.9 (AZ 4.4), whose sole
hypotheses are 0<α<1, k≥1 (read in az.txt l.518). So any α works. With α=(D+1)/(D+2) ∈ [1/2,1):
k−1 = ⌊D/α⌋ ≤ D(D+2)/(D+1) < D+1, kα > D, so m ∈ B_{kα}, k < D+2. ✓ (Using WO's own choice α=r/(⌊r⌋+1) would give
degree ⌊D⌋ but 1/(1−α) unbounded; the chosen α trades one degree (factor 2) for 1/(1−α)=D+2. Sensible.)

(b) Constants in S_{K,α}: S_1 = B_α; K=2: double/triple products of B_α; (2) f⊗x+b, b solid, ‖b‖<Kα+3log₃2 ⇒ b<2·3^{Kα/3};
(3) v(f⊗x+b), v∈B_α; (4) n∈T_α; (5) vn. All covered by W2. Case (3) is written v⊗(f⊗x+b), still low-defect. ✓

(c) W1. AZ Thm 1.6 list; leaders with δ<1 are {3, 2^a (1≤a≤9), 5·2^a (a≤3), 7·2^a (a≤2), 13, 19, 3^j+1 (j≥1)}
(complexities in the list are 3k-shifted, so the leader is the 3-free member; 1 excluded since δ(1)=1).
Data check: all leaders with δ<1 for n ≤ 10^9 from cost.bin = exactly this list (34 numbers, no extra, none missing;
`leaders.py`, 15 s). 3^j+1 ∈ B_α ⇔ 3log₃(1+3^{−j}) > 1−α ⇒ 3^j < 3/(ln3·(1−α)) = 2.73072/(1−α). ✓
T_α: n−1 < 1/(3^{(1−α)/3}−1) ≤ 3/((1−α)ln3). ✓ (numerically checked).

(d) W2, L_K := max log₃ f(1,…,1) over S_{K,α}, c = log₃(βt):
K=1: L ≤ log₃β ≤ c. K=2 triple: 3log₃β ≤ 4c. K≥3 products: c(i²+j²) ≤ c(4+(K−1)²) ≤ cK² iff K ≥ 2.5 ✓.
(2)/(3): log₃β + L_{K−1} + log₃(1+b), 1+b < 3^{K/3+1}; need log₃β + K/3 + 1 ≤ c(2K−1): true since c ≥ log₃β and
2c(K−1) ≥ 2·2.52(K−1) ≥ K/3+1 (β ≥ 16 as 16 ∈ B_{1/2}; with β:=max(512,…) even easier). (4)/(5): ≤ c. ✓
Simulated recursion (`w2.py`): L_K/K² ≤ c with large slack (actual growth ≈ K²/6).

(e) c ≤ 6.75+1.262log₂(D+2): max of LHS−RHS over D∈[0,10^6] is −0.635. 2c+1 ≤ 14.5+2.524log₂ ✓. 2ck²+2 ≤ (2c+1)(D+2)² ✓.
Full chain 2^{k−1}(2ck²+2) ≤ RHS checked numerically on a grid: max log-ratio −0.19 (`consts.py`).
Other steps: multilinear in ≤k−1 vars ⇒ ≤2^{k−1} monomials; nonneg coeffs ⇒ each ≤ f(1,…,1); s subadditive (carries
subtract 2), s(c3^e)=s(c), s(c) ≤ 2⌊log₃c⌋+2. ✓

(f) Data: s(3^{2^r}−1)=2^{r+1}, δ = 0.32, 1.034, 2.0004, 3.00000006 (r=1..4) ⇒ log₂s−δ → 2: base 2 is sharp; bound
consistent. 2^15: s=16, δ=1.6082 ✓. Any scan of the table is vacuous: RHS ≥ 116 > s(n) for n < 3^57.

(g) T0022 §3 / T0026 Lemma 2 concern bounds 2^{δ+β} with *constant* β proved by per-node induction (constants'
weights add while constants multiply). Lemma 2 is true but is not an obstruction to this global argument, which never
compares weight with defect node by node: it bounds coefficient *size* via B_α, T_α with α tied to D and pays poly(δ).
No hidden flaw found. Note: T0026 §3 ("δ(2^k)→∞ not known; maybe via subspace theorem") is too pessimistic: for each
fixed r, WO 4.10 alone gives sup{s(n): δ(n)<r} < ∞, so δ(2^k)→∞ follows from N₃(2^k)→∞ (Senge–Straus/Stewart, UNVERIFIED by me).

## Corollaries
(C1) ✓. log₂s ≤ δ+1+2log₂(δ+2)+log₂(14.5+…) ⇒ δ ≥ log₂s − (2+o(1))log₂log₂s (split δ ≤ 2log₂s or not); s(2^a3^b)=s(2^a) ≥ N₃.
With Stewart Ω(log a/loglog a) (LITERATURE via AZ p.5; Stewart not read; effectivity from memory = UNVERIFIED) ⇒
(1−o(1))log₂log a. Manuscript bound (e = δ(2) ≈ 0.1072, not Euler's e) gives δ ≥ e·log₂N₃: weaker asymptotically, but
better for small s (below roughly s ≈ 2^{10}).
(C2) ✓ in form, conditional on T0022 Věta 2's list of the three uses. Caution: product use needs
s(d)s(f) ≤ 4·2^{Λ+H}P(Λ+H)² (P² — not g(Λ+H)); M_new(D)=⌈2^{D+2}P(D)²⌉, V_new(D)=⌊D/e⌋(B(D)+⌊2^{D+1}P(D)/2⌋); still
2^{Λ+O(logΛ)}; threshold should be min(κ, κ_new) since κ_new is worse for small Λ.
(C3) ✓. K(n) ≤ V_new(δ_st) = 2^{δ_st+O(log(δ_st+2))}; R-0314 (δ ≤ 0.55517log₃n + o) ⇒ exponent 0.55517·log₃2 = 0.35027.
Relative to R-0314 (itself relative to Konyagin–Oganesyan 2026 Thm 1).
