# T0044 red team — fáze 2 (kontrola README.md autora)

- **Kdo:** nezávislý red-team (independent-context AI check, týž model), 2026-12-24. Fáze 1: `phase1.md` (napsána před
  otevřením README).
- **Čteno:** `research/atlas2/T0044-quadratic-K/README.md`, `check_wrap.py`/`.txt`; RESULTS R-0344, R-0358, R-0365, R-0366,
  R-0367 a nové R-0372–R-0374; `T0003-witness-size/README.md` (Věta D); `T0040-K-general/README.md`; `T0039-rough-members`;
  `hypotheses/H-0008-…md`; záznam T0044 v `RESEARCH_LOG.md` a RQ-15 v `RESEARCH_QUESTIONS.md` (verze z HEAD); zadání T0044.
- **Poznámka k pracovnímu stromu:** během kontroly přibyly commity `6ab0885` (T0044) a `f8450fb` (T0045, jiná souběžná
  session ve stejném worktree). Moje soubory jsou jen v `red-team/` (neverzované).

## Shrnutí

Matematika Věty 1 a Důsledku 2 v README odpovídá mé nezávislé rekonstrukci (fáze 1) i Lean souboru; štítek
`FORMALLY VERIFIED` je oprávněný. Krok (B) je v README popsán správně (důkaz „f ≥ h“ přes 3^h ∣ U − m je správný a jiný než
v Leanu). Lemma Tvrzení 3 je správné (počet přenosů v bázi 3: s(X)+s(T) = s(X+T) + 2·#přenosů). Heuristika „Návrh dalšího
kroku“ je jasně označena a její algebra sedí. Vážnou chybu jsem nenašel. Problémy jsou ve štítkování dosahu Tvrzení 3 v
souhrnech, v jednom kroku bariérového rozboru (μ-cesta) a v drobnostech.

## Kontrola jednotlivých tvrzení

| Místo | Tvrzení | Štítek v README | Můj verdikt |
|---|---|---|---|
| Verdikt 1, §Věta 1 | K(N) ≥ qn, δ_st(N) ≤ 2q+n+2 | `FORMALLY VERIFIED` | ✔ (`quad_family`, přečteno a zkontrolováno) |
| Verdikt 1 | K ≥ (δ_st−2)²/8 „na posloupnosti s δ_st → ∞“ | `FORMALLY VERIFIED` | nerovnost ✔ (triviální důsledek); **δ_st → ∞ není v Leanu ani v README dokázáno** (pravda: C_*(N) ≥ 3k + C_*(a) z `stable_bound`/`Path.lower`, tedy δ_st(N) ≥ 2q+1 − o(1)) — minor m1 |
| Verdikt 2, Důsledek 2 | `not_linear`, `not_H0008`, ekvivalence integer tvaru | `FORMALLY VERIFIED` | ✔ (3^(K+2) n^6 ≤ 3^(2C_*) ⇔ K ≤ 2δ_st − 2; `Unstable` ⇔ K ≥ 1; q = n = 7 dává K ≥ 49 > 44) |
| §(A) | `F_gen_lower` | (Lean) | ✔ tři případy cest jako ve fázi 1 |
| §(B) | každé odloupnutí stojí ≥ n+2, s(b) = 2n+1 | (Lean) + `COMPUTATIONALLY VERIFIED` | ✔; druhá nezávislá implementace (moje `rt_wrap_bruteforce.py`): n ≤ 8, q ≤ 5, 3 hodnoty ℓ, 54 270 odloupnutí, 0 porušení |
| §(B) poslední věta | bez číslice 3^h jen remíza n+1 | kontrola | ✔ (`rt_control.py`: 120/120 sad má min ≤ n+1) |
| §(C) | F(a, Ua+1) ≤ C(a)+n+1 | (Lean) | ✔ |
| §Velikost | log₃N ≥ ℓ ≈ 2·3^(13(2q+n+6)) | — | ✔ (s(c)+H+4 = 2q+n+6) |
| §Volba parametrů | max qn = ⌊(D−2)²/8⌋ „až na zaokrouhlení“ | — | ✔ (ověřeno pro D−2 ≤ 10) |
| Tvrzení 3, lemma | s(T)+s(a′)s(y) ≥ 2h+1 | `PROVEN` | ✔ (předpoklad 3 ∤ a′ je zbytečný, neškodí) |
| Tvrzení 3, rozbor | K ≲ (δ_st−1)²/8 pro schéma | „rozbor“, obecná verze `CONJECTURE`-úroveň | v těle README poctivé; **ve Verdiktu 3 a v bariéře „Separace“ podáno jako fakt** — moderate M1 |
| Bariéry | prvočíselná, μ, ciferné součty, separace | rozbor | prvočíselná ✔; **μ: krok „δ(a) ≥ log₂(2h) … takže D → ∞“ nenavazuje** — moderate M2; ciferné součty: závěr ✔, zápis ω nepřesný — minor m2; separace: přehnané „ukazuje … kvadraticky“ (M1) |
| Novost | „V přečtených zdrojích jsme … nenašli“ | — | ✔ forma; jedna věta bez kvalifikace (minor m3) |
| Verdikt 5 | δ_st²/8 ≲ K_max ≤ 2^(δ_st+O(log δ_st)) „víme“ | — | ✔ konzistentní s R-0358, ale R-0358 je `PROVEN relative to LITERATURE` (minor m4) |
| Návrh dalšího kroku | c₀ = 2R(q₁;n)·R(q₂;q₁n), K ≈ t³/2 při δ_st ≈ 3t, (δ_st/(r+1))^(r+1)/2, 2^(0,53δ_st) | „heuristika, ne tvrzení“ | rozklad ✔ (Σ_{i<q₁q₂}x^i = Σ_{i<q₁}x^i · Σ_{j<q₂}x^(q₁j), x = 3^n), s = 2q₁, q₂, 2q₁q₂ ✔, čísla ✔ (1/(e ln 2) = 0,5307); konstanta 0,53 je křehká (minor m7) |

**Konzistence s repozitářem.**
- R-0365/R-0366/T0040: README správně říká, že T0040 potřeboval prvočíslo (a R-0308 / Lean `column` + `Path.gap_lower`) a že
  nekonečný růst K/δ_st byl dosud podmíněný H-0014. ✔ (Pozn.: souběžná T0045, R-0375, mezitím formalizovala i T0040 verzi;
  README T0044 to v době psaní nemohl zmínit.)
- T0003 Věta D: hlava a = 3^ℓ + 3^h B₀ − 1, s(c) = G + 2h, jediný pokles v kroku h, δ_st ≈ 2h ⇒ K ≈ δ_st/2. README to cituje
  správně (a T0040 README říká totéž).
- R-0344 (H-0008 platí pro δ_st < 4,61): nerozporuje. Lean dává protipříklad jen pro qn > 4q + 2n + 2, což vyžaduje q ≥ 2, a pak
  δ_st(N) ≥ 2q+1 − o(1) ≥ 5 − o(1) > 4,61. README to nezmiňuje (minor m8).
- R-0367 (μ-mez v Leanu): forma podmínky „gcd(m−1, a) = 1 pro m ≡ 0 (mod 3), m ≤ a, s(m) < D“ odpovídá `MuGe` (t = m/3 < b);
  práh D viz M2.
- R-0372–R-0374, RESEARCH_LOG, RQ-15: R-0374 je formulováno poctivě (lemma `PROVEN`, důsledek za dvou předpokladů, obecná verze
  `CONJECTURE`); RESEARCH_LOG a RQ-15 ale říkají bez podmínky „so the one-wrap scheme with seed heads is at most quadratic“ /
  „cannot beat quadratic (R-0374)“ (M1).
- Verdikt „Outcome A pro minimální cíl (K/δ_st → ∞), superpolynomiální cíl nesplněn“: souhlasím. Zadání chtělo „aspoň K/δ_st → ∞“;
  to je splněno nepodmíněně a formálně. Bod 2 zadání (horní mez) README odkazuje na R-0358; „sevření“ nenastalo (mezera δ²/8 vs 2^δ),
  což README také říká.

**Osobní data / absolutní cesty:** v README ani `check_wrap.py` žádné (`/home`, `/root`, e-maily, jména nenalezeny; cesta k zadání je
zkrácena na `…/loop/tasks/T0044.md`). ✔

## Seznam problémů

### Vážné (serious)
Žádné.

### Střední (moderate)

**M1. Dosah Tvrzení 3 je v souhrnech podán jako dokázaný.** Verdikt bod 3 (ř. 20–22) pod štítkem „`PROVEN`, elementární“ říká
„Proto schéma Věty 1 … nedá víc než K ≈ δ_st²/8. Kvadratický exponent je pro toto schéma optimální“; bariéra „Separace“ (ř. 126–127)
„Kam až to vede, ukazuje Věta 1 s Tvrzením 3: kvadraticky“; RESEARCH_LOG „so the one-wrap scheme with seed heads is at most
quadratic“; RQ-15 „cannot beat quadratic (R-0374)“. Přitom horní mez pro schéma vyžaduje nedokázaný předpoklad, že minimum sloupců
nabývá jediné odloupnutí 3^h b = T + a y s 3 ∤ T (README ř. 102–107 sám přiznává, že posun o řád pro obecné cesty není dotažen —
správně: kusy T nad úrovní násobitele stojí C(x), ne s(x)). Je to tedy i pro „schéma se seed hlavou“ jen podmíněný důsledek.
*Oprava:* Verdikt 3 rozdělit na „Lemma (`PROVEN`): s(T)+s(a′)s(y) ≥ 2h+1“ a „Důsledek (`PROVEN` za předpokladů (i) minimum sloupců
nabývá jediné odloupnutí s 3 ∤ T, (ii) δ_st(a) ≥ s(a mod 3^h) − o(1)): K ≲ (δ_st−1)²/8; bez (i) jen `CONJECTURE`“. Stejně upravit
bariéru „Separace“ („naznačuje“ místo „ukazuje“), RESEARCH_LOG (dopsat „under the assumption …“) a RQ-15 („cannot beat quadratic
if the minimal column is attained by a single wrap with 3 ∤ T (R-0374); in general open“). V těle README sjednotit s R-0374
(README říká „dosah je rozbor“, R-0374 „consequence PROVEN under the two stated assumptions“ — formulace R-0374 je lepší; do
předpokladu (i) výslovně zahrnout, že optimální certifikát v tom sloupci je jediné odloupnutí).

**M2. μ-cesta: „D ≥ Δ(a)+2 … Podle Věty W je ale δ(a) ≥ log₂(2h) − O(log log h), takže D → ∞“ nenavazuje.** Věta W omezuje zdola
δ (a δ_st), ne Δ(a) = C(a) − C_*(a); Δ(a) může být 0 (stabilní a), a pak práh D ≥ Δ(a)+2 neroste. Správně: z `F_mu_lower`
(min(s, M+H+2) ≥ Δ(a)+3) je potřeba M ≥ Δ(a)+1−H, obecně D ≳ Δ(a)+2−γ(a). Bez jakékoli informace o okraji (jen triviální
γ(a) ≥ −δ_st(a)) to dává D ≥ δ(a)+2, a teprve to jde podle Věty W do nekonečna; s okrajem je překážkou okraj složeného a sám
(tatáž jako u separace). *Oprava:* přepsat odstavec v tomto smyslu (závěr bariéry zůstane, ale s platným odůvodněním).

### Drobné (minor)

- **m1.** „na nekonečné posloupnosti s δ_st → ∞“ (Verdikt 1, R-0372) a „With R-0358: …“ (R-0373) jsou v řádcích/odstavcích
  se štítkem `FORMALLY VERIFIED`, ale nejsou formální. *Oprava:* doplnit jednořádkový důkaz δ_st(N) ≥ 2q+1 − o(1)
  (`stable_bound`: C_*(N) ≥ 3k + C_*(a) = 3k+3ℓ+2q+1, N ≤ 3^(k+ℓ)(1+o(1))) se štítkem `PROVEN` (nebo ho formalizovat), a u věty
  s R-0358 uvést „`PROVEN relative to LITERATURE` (R-0358)“. Pro samotné závěry (K/δ_st neomezené, `not_linear`) δ_st → ∞ potřeba není.
- **m2.** Ciferné součty: Věta W dává log₂ s ≤ δ + ψ(δ), tedy δ_st ≥ ω(log₂ s), ne ω(s). „Superaditivní: ω(x)+ω(y) ≤ ω(xy)“ míchá
  dvě věci: superaditivita ω je ω(u)+ω(v) ≤ ω(u+v) (platí, protože ψ je konkávní s ψ(0) > 0), a z ní plyne Ω(x)+Ω(y) ≤ Ω(xy) pro
  Ω = ω∘log₂. Navíc „Podmínka (*) z T0040 je ekvivalentní s C_*(d)+C_*(f) ≥ C(a)+3“ platí jen pro γ-část (*) (část s(A) > Δ(a)+2 zůstává).
  *Oprava:* opravit zápis a „γ-část podmínky (*)“; případně dodat, že z s(d)s(f) ≥ s(a) a d, f ≥ 2 nelze vyloučit s(d)s(f) ≈ s(a),
  kdy certifikát dá jen ≈ Ω(s(a)) ≤ δ(a) < δ(a)+3.
- **m3.** „Dosud nejlepší nepodmíněná byla lineární (T0003, Věta D)“ — doplnit „v repozitáři a v přečtených zdrojích, asymptoticky
  (T0040 dává jednotlivá N s K > 54 δ_st)“. Také „šlo jen o konečně mnoho příkladů“ → „o konečně mnoho hodnot meze K (každé prvočíslo
  dává nekonečně mnoho N, ale se stejným K ≥ h)“.
- **m4.** Verdikt 5: „víme … ≤ 2^(δ_st+O(log δ_st))“ — dodat status R-0358 (`PROVEN relative to LITERATURE`) a definovat
  K_max(D) := sup{K(n) : n ≠ 1, δ_st(n) ≤ D}; „≲“ zpřesnit na K_max(D) ≥ max{qn : 2q+n+2 ≤ D}.
- **m5.** „Jak reprodukovat“: po `cd lean && …` běží druhý řádek `python3 research/…` z `lean/` a cesta nesedí; použít
  `(cd lean && …)`. Místo „commit s tímto README“ uvést hash `6ab0885` (CLAUDE.md §4/§6).
- **m6.** Docstring `Quadratic.lean` ř. 13: „this gives `K > (δ_st-2)^2/8`“ (ostře); z Lean tvrzení plyne jen `≥` (ostrost platí
  matematicky, protože N > 3^(k+ℓ), ale formálně není). Opravit na `≥`. Komentář v `check_wrap.py` mluví o „lemma (A)“, README
  o kroku (B) — sjednotit.
- **m7.** Návrh dalšího kroku: konstanta 2^(0,53 δ_st) je idealizovaná (t = 2q₁ musí být sudé, t ≈ e není celé; jakákoli režie O(1)
  na úroveň ji výrazně sníží — např. +1 na činitel dává optimum t ≈ 3,59 a 2^(0,40 δ_st)). *Oprava:* psát „heuristicky exponenciálně,
  s konstantou závislou na zatím neznámé ceně víceúrovňové separace“ a 0,53 uvést jen jako ideální hodnotu.
- **m8.** Doplnit dvě věty: (a) konstrukce se odchyluje od zadáním navrženého tvaru a ≡ −1 (mod 3^h) — používá obecnější obal
  U·a ≡ −1 (mod 3^h); pro a ≡ −1 je s(a mod 3^h) = 2h a schéma dává jen lineární poměr (T0003 Věta D, v souladu s Tvrzením 3);
  (b) souhlas s R-0344 (protipříklady z Lean vyžadují q ≥ 2, tedy δ_st ≥ 5 − o(1) > 4,61).
- **m9.** „Data a kontroly“ uvádí jednu implementaci; nyní existuje druhá nezávislá (`red-team/rt_wrap_bruteforce.py`,
  `rt_control.py`, výstupy `.txt`), takže krok (B) na malých parametrech je `COMPUTATIONALLY VERIFIED` dvěma implementacemi.
- **m10.** Doplňkové pozorování (moje, `OBSERVATION`, pro Větu 1 nepotřebné): v modelu bez rozkladů je min_{j<h} cena přesně
  n + min(2q, n+1) (n ≤ 8, q ≤ 5) a sloupec h stojí přesně C_*(a)+n+1 (dokazatelné stejným argumentem jako (B)); tedy
  δ_st(N) ∈ [2q+1−o(1), 2q+n+2), a pokud žádný sloupec j > h není levnější, δ_st(N) = 2q+n+2 − o(1). Mez δ_st ≤ 2q+n+2 je tedy pro
  rodinu v podstatě těsná. Může se hodit do README jako poznámka.

## Verdikt fáze 2

README je věcně správné a s Leanem konzistentní; hlavní výsledky (R-0372, R-0373) mají oprávněný štítek `FORMALLY VERIFIED`.
Doporučuji opravit M1 (štítkování dosahu Tvrzení 3 ve Verdiktu, bariéře „Separace“, RESEARCH_LOG a RQ-15) a M2 (odůvodnění
μ-bariéry); drobnosti m1–m9 podle chuti. Novost je formulována přípustně („v přečtených zdrojích jsme nenašli“), s výjimkou m3.
