# Phase 2 — comparison with T0011 (written after phase1.md)

Agreement: Lemma 1 = (1); Lemma 2 = (2) (different but equivalent case split); Veta 3 = (3) incl. c2 = 63.720,
both asymptotic thresholds; Tvrzeni 4 = (4); Tvrzeni 5 = (5) (note uses d=2 for c=11); Lemma 6 = (6);
Veta 7 = (7) (same construction; note's bookkeeping gives 5/16 L, mine 2.5c0^2 Y). R*-values in Rstar-250.txt
match mine for c<=29 and c=100. gamma-r123 r=1 rows match my table for l<=14 (C(a), gamma upper bounds).

Errors / fixes:
1. Veta 7 step 5: binom(m, floor(θm)) >= e^{mH(θ)}/(m+1) is false in general (θ=0.1, m=19: 19 < 24.07; fails up
   to m=29 for θ=0.1, m=79 for θ=0.05). Fix: >= e^{mH(floor(θm)/m)}/(m+1) = e^{mH(θ)-O_θ(1)}/(m+1). Conclusion intact.
2. §2 after H-0009 data: "2M(Λ) for Λ=3 ≈ 8·10^8" — actually 2⌈2^{3/e}⌉ = 530 313 916 ≈ 5.3·10^8.
3. Tvrzeni 5, c=11: proof needs "large r" (C_*(a)=3l+3 via Lemma C(ii)); heading omits it. With d=4:
   a/4 = 2∏_{1<=i<r}(3^{2^i}+1)+3 gives gamma <= r+1 for all r>=1 unconditionally and <= r-1 for large r,
   so "Totéž platí" becomes exact (λ(H) > 2^{H+1}); with the note's d=2 bound only λ(H) > 2^{H-1}.
   Also: the "λ(H) <= 2^{H+1} impossible" statement is for integer H. Lemma C(i) coverage needs the instance
   a=3, b=1 (0<b<a) — not said.
4. Verdict §4: "důkaz, že první z nich je artefakt metody vah (Tvrzení 4)" overclaims: Tvrzení 4 proves the
   weight method is necessarily exponential; that the width is an artefact is OBSERVATION (H-0009, sum part only;
   product part open). "druhé je pro obecné c skutečné": proven for c=1 (and c=11, large r); the d=2 argument
   extends to every odd c: gamma(3^{2^R}+c) <= R-1+C((c+1)/2)-s(c) for large R; not for all c.
5. Lemma 2: c depends on l; state l >= max_{c<=3q, 3∤c} κ_B(1,c). Otherwise correct, incl. 3|q case.
6. Veta 3: needs m integer (else only delta_st < s, use V(s), F(s,.)); s>=1 (else vacuous); V+1 can be V.
7. Lemma 6: Horner needs only k >= K(a)+L(b)-1 (base a·3^{k-L(b)+1}); "k-L(b) >= K(a)" sufficient, harmless.
   b=0 allowed needs L(0):=0. H-0009 file cites it as "Lemma 5" (note: Lemma 6).
8. H-0009 test: "porušení nemohou uniknout" is true for sigma, but δ_st(a) in the threshold ⌈2δ_st⌉+4 is also
   overestimated -> threshold too high -> not fully conservative (practically negligible: K(a)>=10 needed).
9. (L2_G) r=1 is exactly c=11 (ℓ0=2 fixed), so Tvrzení 5's obstruction does act on the family; by dichotomy
   (L2 => C_*(a)=3l+3) the r=1 data/expressions are rigorous refutations: l=16 (explicit 4·(2·10·82·6562+3))
   kills (c0,c1)=(2,1); their table rows l<=20 force 7c1+4c0 > 20. Not fatal (constants free).
Unchecked: C(3^16-1)=51 exact (only <=51); 3^20+119 C_*=65 and gamma data; tightfrac/onset data; §5
literature constants (3.56 is K–O's limsup bound; better almost-all upper bounds may exist — UNVERIFIED memory:
Shriver ~3.29); T0002 Lemma A.
