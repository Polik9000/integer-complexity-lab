# Phase 2 (after README)
Agree: Veta 1, Lemma 1a, Dusledek 2, Lemma 2b, T3(a)(b), T4(a)(b), Lean, data counts (25/552, 27/1047 checked).
Errors/gaps:
1. "bez malych prvocinitelu ani neni potreba": false for y<=l+1 (ord_p 3 <= p-1 <= l) -> mu>=2 implies (l+2)-rough; explains
   "temer vsechny 100-drsne" (forced for l>=99; rows l=101..166 have both==coprime).
2. Step-1 "does not work": no argument in README. Add: Veta W gives delta_st ~ log2 l vs needed ~ r (T0037 2(c)); d>=y gives
   no lower bound on s(T) (d|3^m-1 -> s(T)=1).
3. T3(c): roughness necessary not sufficient -> sieve gives only upper bound; heuristic + exhaustive n=5 data: mu>=r+1 ~ primes
   for G=2. T3(b) uses r~l/G; block family r~l/(2G) -> 4G factors > a^{1/(4G)}.
4. "horni odhady mu (do 4)": min(mu,4) <= mu, exact up to 3; harmless (no (4,D) key).
5. mu_data: with replacement (n=7: 128 members, 400 draws); mu_le docstring unimplemented; 30-39% claim has exception G=4,n=11.
6. stab: mu>=2 certified-unstable share ~2x (l=14 12.1% vs 4.8%; l=17 10.1% vs 5.2%), "o neco vic" understates.
7. Minor: "uplne prevadi na aritmetiku" only after dropping gamma; Veta 5 "bez mostu (B)" should be negation of T0036 (B) at k=P.
