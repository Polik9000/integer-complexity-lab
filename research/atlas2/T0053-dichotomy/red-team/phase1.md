# T0053 · Oponentura, fáze 1 (naslepo, před čtením README.md)

Čteno jen: T0047 „Věta 6′ a nejslabší tvar“ (+ Věta 1 a Důsledek 2, na které se Věta 6′ odvolává), T0039 Věta 1
(+ Lemma 1a, Důsledek 2, Lemma 2b), T0041 Věta 4, Věta 6, Důsledek 7 (+ Značení, Lemma 3), T0050 Tvrzení 1, 2, Lemma 3,
Lean `l1star_count_sub` a `L1StarOn` (`lean/IntegerComplexity/Atlas2/SubCount.lean`), `Unstable` (`Atlas2/Target.lean`),
`l1star_unstable` (`Atlas2/Reduction.lean`), `star` (`Atlas/Stable.lean`), řádky R-0350, R-0356, R-0363, R-0364, R-0367
v `RESULTS.md` a zadání T0053.

## Co je (L1*) v Leanu a jak dává nestabilní čísla

- `Unstable n := 0 < n ∧ star n < C n`, kde `star n = min_j (C(3^j n) − 3j)`. Nestabilita je tedy v Leanu přímo
  definována jako Δ(n) ≥ 1.
- `L1StarOn G P good`: pro každého člena blokové rodiny (`es` rostoucí, mezery ≥ G, `es` pod `l`) s `good es l = true`
  platí `3·P(l, r) + C(a) + 3 ≤ C(N)`, kde a = `fama es l` = 3^l + Σ3^e + 11, N = `famN es l P` = a·3^P + b, b = (a+1)/3,
  r = `famr es` = |es| + 1.
- `l1star_unstable`: z C(N) ≥ 3k + C(a) + 3 plyne `Unstable N` (přes 3N = a(3^{k+1}+1) + 1, `triple_cost`).
- `l1star_count_sub`: (L1*) v polynomiálním bodě P(l, r) (P ≥ l+1, P + l + 1 ≤ A(l+r)^d) dává pro pevné n tolik
  *různých* nestabilních N ≤ X, kolik je vybraných členů bloku `goodBlk G n good`, jakmile A((5G+2)(n+1))^d < len3 X.
  Počítají se jen čísla N, ne hlavy a. Věta platí jen pro blokovou rodinu (pevná úroveň l = G(3+2n)+1); na obecná
  prvočísla se přímo nepoužije, tam se musí počítat ručně.

## Posouzení tvrzení

### (D) Δ(n) ≥ 1 ⇔ n ∈ U — správně, triviální (definice)

Δ(n) ≥ 1 ⇔ min_j (C(3^j n) − 3j) < C(n) ⇔ ∃j: C(3^j n) < C(n) + 3j; j = 0 dává rovnost, takže j ≥ 1. V Leanu je to
dokonce definice `Unstable`. Štítek `PROVEN` (elementární) je v pořádku; nic nového to není.

### (E) C(a3^k + b) ≥ 3k + C(a) + 3 ⇒ N ∈ U — správně, známé

3N = a3^{k+1} + 3b = a(3^{k+1} + 1) + 1, tedy C(3N) ≤ C(a) + (3k + 4) + 1 = 3k + C(a) + 5 ≤ C(N) + 2 < C(N) + 3.
Tohle je R-0350 (T0028) a Lean `l1star_unstable` (pro členy rodiny). Mělo by se citovat, ne prezentovat jako nové.

### (V1) — správně (relativně k Větě 6′ a Větě 1 z T0039), s drobnostmi

Pro stabilní a ∈ 𝒜 je t₀ = Δ(a) + 2 = 2, takže Věta 6′ žádá T ≥ 2^{t₀+2ψ(t₀)+1} = 2^{3+2ψ(2)} = T₀
(ψ(2) ≈ 9,290, T₀ = 2^{21,58} ≈ 3,13·10⁶; souhlasí s T0050 „A ≥ T₀(c₀) ≥ 2^{21,6}“ pro c₀ = 0). (iii) je doslova
podmínka na k_a. Podmínka (ii) Věty 6′: F(a,b) ≥ C_*(a) + Δ(a) + 3 = C(a) + 3. Věta 1 z T0039 dává
F(a,b) ≥ C(a) + min(s(b), 1 + μ + γ), takže stačí s(b) ≥ 3 a μ + γ ≥ 2. Sedí přesně s předpoklady (V1).

Kontrola skrytých předpokladů z rodiny ve Větě 6′ / Větě 6 / Větě 4 / Větě 1 (T0047):
- Věta 6′ potřebuje 1 ≤ b < 3^ℓ. Pro a ≡ 2 (mod 3), a < 3^{ℓ+1} je b ≤ 3^ℓ a b = 3^ℓ právě když a = 3^{ℓ+1} − 1,
  tj. s(b) = 1. Předpoklad s(b) ≥ 3 to vylučuje. (Pro nestabilní a se nic nepotřebuje.)
- D < δ(a) + 2 ≤ s(a) + 2 ≤ 2ℓ + 4 je obecné (Horner C(a) ≤ 3ℓ + s(a)). Nikde jsem nenašel použití s(a) malého, r,
  Δ ≤ r − 1 ani podmínek `fam_info`. Věta 4 potřebuje jen W ≥ α + λ = 2ℓ + 1 a W > D/3 + 2; Věta 1 (T0047) W_c ≥ 2δ(y) + 6;
  přepočítal jsem odhady W′ ≥ W − 1,06D − 3 ≥ T a W′ − len₃H′ − len₃c′ − 2 ≥ 0,1ℓ + T − 7,8. Vše obecné.
- ℓ_a ≥ 4 se ve Větě 6′ nepoužívá (je to relikt `fam_info` z Důsledku 7). Neškodí.
- Distinktnost N_a: platí i bez předpokladu „k_a závisí jen na ℓ_a“. Je-li N_a = N_{a′}, k_a > k_{a′}, pak
  len₃ N je společná, takže ℓ′ > ℓ; nejnižší číslice a′ (= 2) leží na pozici k_{a′}, která je buď v nulovém úseku
  [ℓ_a, k_a) čísla N_a (spor), nebo < ℓ_a, ale k_{a′} ≥ 5ℓ′ > ℓ_a (spor). Při k_a = k_{a′} je a = a′. Předpoklad je tedy
  zbytečný (NIT).
- Počítání „≥ |𝒜|/2“: nestabilní a jsou různá, N_a (stabilní a) jsou různá, ale N_a se může teoreticky rovnat nějakému
  nestabilnímu a′ ∈ 𝒜 s velkým ℓ′ (N_a ≡ b (mod 3) a b může být ≡ 2). Proto max(#nestab., #stab.) ≥ |𝒜|/2 — správně.
  Mez „≤ max N_a“ je nedefinovaná, když žádné stabilní a není; má být ≤ max(max 𝒜, max N_a) (NIT).
- Štítek: Věta 1 z T0039 je pro F (Lean `Path`) formálně ověřená (R-0367, `F_mu_lower`, `muGe_prime`, `gap_prime`).
  Pozor: Lean verze žádá `Gap a H` s H ∈ ℕ, tj. γ ≥ 1; případ μ ≥ 2, γ = 0 kryje jen papírový důkaz. Věta 6′ sama
  stojí na Větě W (R-0356, `PROVEN` relativně k `LITERATURE`, Altman 2015). Řetězec štítků by to měl říct.

### (C2) prvočísla — matematicky správně; formulace „jediný zbývající předpoklad“ je přesná jen s upřesněním

- Pro prvočíslo a: μ = ∞ (a | 3t − 1 ⇒ t ≥ b) a γ = ∞ (prázdné minimum), takže F(a,b) ≥ C_*(a) + s(b) (formálně
  `gap_prime`, `muGe_prime`). Pro stabilní prvočíslo s s(b) ≥ 3 je (ii) splněna. Nestabilní prvočíslo se počítá samo.
  Podmínka (ii) i jakákoli mez na Δ tedy opravdu mizí.
- Počet: prvočísel a ≡ 2 (mod 3) v [3^ℓ, 3^{ℓ+1}) je (1 + o(1))·3^ℓ/(ℓ ln 3) (PNT v AP mod 3; stačí i Čebyšev).
  s(b) ≤ 2 má jen O(ℓ²) hodnot b ∈ (3^{ℓ−1}, 3^ℓ], tedy zanedbatelné. |𝒫_ℓ| ≍ 3^ℓ/ℓ.
- Velikost: k(ℓ) = 5ℓ + 7 + ⌈2(2ℓ + 4)/3⌉ + max(A₁ℓ + B₁, T₀) (δ(a) ≤ s(a) ≤ 2ℓ + 2; (Q) je monotónní v T, takže lze
  vzít stejnoměrné k pro celou úroveň). N_a < 3^{ℓ+1+k} = 3^{(1 + 5 + 4/3 + A₁)ℓ + O(1)} = 3^{(22/3 + A₁)ℓ + O(1)}.
  Exponent 22/3 sedí. Počet ≥ |𝒫_ℓ|/(2q(ℓ)) = 3^{ℓ − O(log ℓ)}, odtud #U(X) ≥ X^{1/(22/3+A₁) − o(1)}, tj. pro každé
  c < 1/(22/3 + A₁) a velká X (mezilehlá X: vezmi největší vhodné ℓ, ztráta je jen O(1) v exponentu ℓ). Aditivní T₀ se
  asymptoticky ztratí — proti T0050 (c ≲ 10⁻⁸) je to skutečné zlepšení konstanty, protože se počítá ručně, ne přes
  `l1star_count_sub` (tam musí A pohltit T₀). Varianta A₁ℓ^e + B₁: log X ≍ ℓ^e, počet 3^{ℓ − o(ℓ)} = exp(c(log X)^{1/e}). OK.
- „Jediný zbývající předpoklad je (Q) pro stabilní prvočíselné hlavy“: logicky přesné, pokud se dodá (1) „s lineárním
  prahem A₁ℓ + B₁ a pro polynomiální podíl 𝒫_ℓ (počítaje i nestabilní)“, (2) „relativně k Větě W (LITERATURE) a papírovým
  Větám 4 (T0041), 1 a 6′ (T0047)“. Silnější riziko je věcné: přechodem od řídkých hlav rodiny ke **všem** prvočíslům
  ≡ 2 (mod 3) se populace hlav mění na *husté* hlavy (s(a) ≈ ℓ, δ(a) lineární v ℓ). T0041 (bod 5, rozbor RA) sám píše,
  že relativní aditivita „má smysl jen pro řídké hlavy bez periodické struktury“, a R-0371 vidí u hustých hlav trend
  sdílení. (Q) má jen konstantní rezervu, ne log₂W, takže argument proti hustým hlavám se nepřenáší přímo, ale README by
  mělo říct, že (Q) pro obecná prvočísla není zjevně slabší než pro řídké hlavy a že data T0050 (prvočíselné hlavy < 6561)
  lineární a exponenciální práh nerozliší. Jinak je věta „cesta k X^c teď stojí jen na (Q)“ formálně pravdivá, ale
  zakrývá, že (Q) je přesně ta překážka, kvůli které T0047 doporučil cestu opustit.
- Pozorování mimochodem: kdyby polynomiální podíl prvočísel byl nestabilní, plyne rovnou #U(X) ≥ X^{1−o(1)};
  dichotomie tedy říká „buď je nestabilních prvočísel hodně, nebo stabilních prvočísel hodně a (Q) na nich dá X^c“.

### (C3) bloková rodina — správně jako podmíněná věta; „požadavek se stává aritmetickým“ je přehnané

- good′ = {l ≥ 4, Δ = 0, μ + γ ≥ 2, (Q)(a; 2, T̄)}: (ii) plyne z Věty 1 T0039 (s(b) = r + 2 ≥ 3), Věta 6′ s t₀ = 2,
  T̄ ≥ T₀. Podmínka Δ ≤ r − 1 ani c₀ už nejsou potřeba. `l1star_count_sub` na good′ + nestabilní členy úrovně n zvlášť
  (oba jsou ≤ X), počet ≥ ½·(|good′| + #nestab.). V pořádku, pokud je faktor ½ (nebo argument distinktnosti) uveden.
- „Požadavek polynomiálního podílu se stává aritmetickým (μ ≥ 2 ⇔ gcd(a, ∏(3^m − 1)) = 1)“: platí jen za předpokladu,
  že (Q) platí pro *všechny* (nebo skoro všechny) stabilní členy s μ ≥ 2. Při (Q) jen pro polynomiální podíl je potřeba
  polynomiální podíl průniku {μ ≥ 2} ∩ {(Q)} ∪ U — to aritmetické není. A i aritmetická verze (polynomiální podíl členů
  řídké rodiny nesoudělných s ∏_{m≤ℓ}(3^m − 1), modul roste s ℓ) dokázaná není: T0039 Tvrzení 4 má jen pevné Q.
  Heuristicky ∑_{p | ∏(3^m−1)} 1/p ≤ log log ℓ + O(1), takže podíl ≫ 1/log ℓ, ale pro řídkou rodinu to je síto s rostoucím
  modulem — otevřené. Data T0039: 29–40 % (OBSERVATION).
- Případ γ = 0, μ ≥ 2 viz výše (Lean nekryje).

## Byla „dichotomie“ v repozitáři už použita?

`grep -ri dichotom research/` (mimo T0053) najde jen nesouvisející „digit/carry dichotomies“ v red-team poznámkách
T0037, T0041, T0048, T0011. Hledání „nestabilní člen/hlava“, „unstable member/head“, „Δ(a) ≥ 1“ nic nenašlo. Pokud
vím, trik „člen s Δ ≥ 1 je sám nestabilní, počítej ho zvlášť“ dosud použit nebyl, ačkoli je to přímo definice
`Unstable` v Leanu. (Je to tak triviální, že je překvapivé, že T0039/T0041/T0050 podmínku omezeného Δ nesly.)

## Je „Outcome A pro účel úkolu“ férové?

Zadání T0053: dokázat polynomiální podíl členů s omezeným Δ (cesta: průměrování přes exponenty, Věta W), stačí podíl
X^{−ε}, předregistrovaný test před důkazem. Dichotomie podmínku (ii) **obchází**, nedokazuje ji: krok 1 zadání (Δ ≤ B pro
většinu členů) zůstal nedokázaný. Účel úkolu (odstranit (ii) z cesty k X^c) je splněn pro prvočíselné hlavy úplně, pro
blokovou rodinu jen částečně (zbývá aritmetický podíl μ ≥ 2 a stále (Q)). Podle definice v `WORKER_PROMPT.md`
(A = důkaz/vyvrácení něčeho podstatného) bych to bral jako hraniční A: odstranění hypotézy z podmíněné věty je důkaz,
ale elementární (jednořádkový) a podmíněný výsledek (X^c) se tím nestává nepodmíněným. Férové, jen pokud README
výslovně řekne (a) že jde o obejití, ne o důkaz omezeného Δ, (b) že pro rodinu zbývá neověřený aritmetický podíl,
(c) že celá cesta k X^c dál stojí na (Q) s lineárním prahem, která je hlavní otevřenou překážkou (T0047, T0050), a (d) že
pro obecná prvočísla jde o husté hlavy. Jinak bych doporučil B.

## Co čekám ve fázi 2 zkontrolovat

1. Zda README neprezentuje (D)/(E) jako nové (citace R-0350, Lean `Unstable`, `l1star_unstable`).
2. Štítky řetězce (Věta W = LITERATURE-relativní; T0039 Věta 1 Lean jen pro γ ≥ 1).
3. Faktor ½ / distinktnost při sčítání nestabilních hlav a N_a.
4. Formulace „jediný zbývající předpoklad“ a „aritmetický“ podíl.
5. Zmínka o hustých hlavách u obecných prvočísel.
6. Předregistrovaný test: co přesně předpovídá a zda se poctivě hlásí selhání.
