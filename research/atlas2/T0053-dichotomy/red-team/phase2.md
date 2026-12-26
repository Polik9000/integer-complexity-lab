# T0053 · Oponentura, fáze 2 (po přečtení README.md, PREREG.md, skriptů a výstupů)

Oponent: nezávislý kontext (stejný model), fáze 1 v `phase1.md` byla napsána před čtením README. Nic necommitováno.

## Verdikt

**Správně s opravami.** Matematika drží: Lemma D (dichotomie) je definiční, Lemma E je známé, Věta 1 je korektní složení
Věty 6′ (T0047) a Věty 1 (T0039), Důsledek 2 (prvočíselné hlavy, exponent 1/(22/3 + A₁)) i Důsledek 3 jsou správně.
Nenašel jsem žádné skryté použití struktury blokové rodiny ve Větě 6′ / Větě 4 / Větě 1 (T0047), které by u obecných
prvočísel selhalo (podrobně ve `phase1.md`). Všechna čísla v README sedí; předregistrovaný sken jsem nezávisle
přeimplementoval a dostal přesně stejné hodnoty; skripty autorů se reprodukují bajtově (kromě časů); všech šest členů
s poklesem 3 jsem certifikoval vlastní metodou bez tabulky EXP-0011. Pořadí commitů (PREREG před skripty) je v pořádku a
selhání P2 a P5 jsou hlášena poctivě. BLOCKER ani MAJOR nenacházím. Opravy jsou formulační (přesnost tvrzení „jediný
zbývající předpoklad“, „aritmetika“, štítky, citace) a drobná mezera v důkazu různosti v obecném znění Věty 1.

„Outcome A pro účel úkolu“: obhajitelné, ale hraniční (viz bod 14).

## Nálezy

1. **MINOR — „Cesta k X^c teď stojí jen na (Q) …“ (Verdikt, Návrh dalšího kroku 1) je formulace přesná jen
   s upřesněním.** Důsledek 2 sám je formulován správně, ale verdikt vynechává, že stačí/je potřeba (Q) jen pro
   *polynomiální podíl* 𝒫_ℓ (nestabilní prvočísla se počítají samy), a že řetězec dál stojí na Větě W (R-0356,
   `PROVEN` relativně k `LITERATURE`) a papírových Větách 4 (T0041), 1 a 6′ (T0047). Také stojí za jednu větu, že (Q) je
   přesně překážka, kvůli které T0047 doporučil cestu přes relativní aditivitu opustit, takže „ze tří podmínek zbývá
   jedna“ nemá vyznít jako přiblížení k nepodmíněnému X^c.
   *Oprava:* ve verdiktu psát „… stojí jen na hypotéze (Q_lin): (Q)(a; 2, A₁ℓ + B₁) pro polynomiální podíl stabilních
   prvočísel z 𝒫_ℓ (relativně k Větě W a k papírovým Větám 4, 1, 6′)“.

2. **MINOR — Přechod k obecným prvočíslům mění populaci hlav na husté hlavy; README to nezmiňuje.** Hlavy z 𝒫_ℓ mají
   s(a) ≈ ℓ a δ(a) lineární v ℓ (moje okna na úrovni ℓ = 18: průměr C(a) − 3log₃a ≈ 7,6–7,8, viz `my_window_bias.py`).
   T0041 (Verdikt bod 5, oddíl o (RA)) píše, že relativní aditivita „má smysl jen pro řídké hlavy bez periodické
   struktury“, a R-0371 vidí u hustých hlav H < 3⁷ trend sdílení. (Q) má jen konstantní rezervu (ne log₂W), takže to
   (Q_lin) nevyvrací, ale (Q_lin) pro obecná prvočísla není zjevně slabší než (Q) pro řídké hlavy rodiny, a data T0050
   (prvočíselné hlavy < 6561) lineární a exponenciální práh nerozliší.
   *Oprava:* jedna věta v Důsledku 2 nebo v Návrhu dalšího kroku (výhoda: počet hlav přes PNT; cena: hlavy jsou husté).

3. **MINOR — Důsledek 3: „polynomiální podíl se tím převádí na aritmetiku“ je přehnané a Důsledek 3 nemá štítek.**
   Z odvození plyne #U(X_n) ≥ ½·|{členy s μ + γ ≥ 2, které jsou nestabilní nebo splňují (Q)}|. Na čistě aritmetickou
   podmínku μ ≥ 2 se to redukuje jen za předpokladu, že (Q)(a; 2, T̄) platí pro všechny (nebo skoro všechny) stabilní
   členy s μ ≥ 2; jinak je potřeba polynomiální podíl průniku. (Že aritmetický podíl sám dokázaný není, README říká.)
   Navíc chybí evidenční štítek (CLAUDE.md §3.2, §4).
   *Oprava:* „Za předpokladu (Q) pro stabilní členy s μ ≥ 2 se požadavek podílu redukuje na aritmetickou podmínku
   μ(a) ≥ 2 …“; štítek „`PROVEN` relativně k Větě 1 a k `l1star_count_sub` (`FORMALLY VERIFIED`, R-0364)“.

4. **MINOR — Věta o prvočíslech v aritmetických posloupnostech je označena `LITERATURE` bez přesné citace.** CLAUDE.md
   §3.6 a §4 žádají přesnou citaci s místem (číslo věty) a záznam ověření v `BIBLIOGRAPHY.md`; README sám přiznává, že
   zdroj nečetl, a `BIBLIOGRAPHY.md` žádný záznam nemá (grep „Dirichlet“, „arithmetic progression“ nic nenajde).
   *Oprava:* doplnit konkrétní učebnicovou větu (ověřenou) do `BIBLIOGRAPHY.md`, nebo výslovně říct, že stačí
   Čebyševova dolní mez ≫ 3^ℓ/ℓ pro prvočísla ≡ 2 (mod 3), a citovat tu.

5. **MINOR — Závislost (ii) u prvočísel je popsána slaběji a jinak, než je.** README („Co ověřeno a co ne“) píše, že
   Věta 1 z T0039 je relativní ke kalkulu cest rukopisu. Pro prvočíselné a je ale potřebná rovnost
   F(a,b) = C_*(a) + s(b) přímo R-0338 (Lean `F_prime`, `PROVEN` + `FORMALLY VERIFIED`), a Věta 1 z T0039 je formalizována
   jako `F_mu_lower` (R-0367; F je Lean `Path`-minimum a Věta 4 z T0041 staví certifikát `Path` přímo, rukopis tedy
   do řetězce nevstupuje). Pozor jen: `F_mu_lower` žádá `Gap a H` s H ∈ ℕ, tj. γ(a) ≥ 1; případ μ ≥ 2, γ = 0 ve Větě 1
   a Důsledku 3 je jen papírový. Odkaz „To je T0037 Tvrzení 2(a)“ se týká členů rodiny s r ≥ 19, ne obecných prvočísel.
   *Oprava:* citovat R-0338 (`F_prime`) pro Důsledek 2 a R-0367 pro Větu 1, s poznámkou o γ = 0.

6. **MINOR — Věta 1: důkaz různosti pokrývá jen stejné ℓ; mez „do max_a N_a“ je v obecném znění chybná.**
   - Důkaz různosti řeší jen a ≠ a′ se stejným ℓ. Tvrzení platí i pro různá ℓ (a dokonce bez předpokladu „k_a závisí
     jen na ℓ_a“): je-li N_a = N_{a′} a k_a > k_{a′}, mají obě čísla stejnou délku, takže ℓ_{a′} > ℓ_a; nejnižší číslice
     a′ (= 2) leží na pozici k_{a′}, ale N_a má na [ℓ_a, k_a) nuly a k_{a′} ≥ 5ℓ_{a′} > ℓ_a — spor.
   - „Nestabilních čísel do max_a N_a je aspoň |𝒜|/2“: když 𝒜 obsahuje nestabilní a s ℓ mnohem větším než všechna
     stabilní, nebo když stabilní a není žádné, mez neplatí / není definovaná. Správně „do max(max 𝒜, max_a N_a)“.
   Důsledek 2 to neovlivní (jedna úroveň ℓ, Y_ℓ omezuje obojí).
   *Oprava:* doplnit dvouřádkový argument výše a opravit mez.

7. **NIT — Lemma E a Lemma D nejsou nové; citovat.** Lemma E pro libovolné a je R-0350 (T0028: „Instability needs
   only C(N) ≥ 3k + C(a) + 3 (3N = a(3^(k+1)+1) + 1)“) a Lean `l1star_unstable` (T0025 Lemma 1). Věta „zde ho píšeme pro
   libovolné a“ budí dojem novosti. Lemma D je doslova Lean definice `Unstable n := 0 < n ∧ star n < C n`
   (`Atlas2/Target.lean`); to stojí za zmínku i proto, že formalizace dichotomie nad `l1star_count_sub` je pak triviální.

8. **NIT — Slovní výklad (Q) v Důsledku 2 neodpovídá vzorcům.** „Součin … nesmí být o víc než o jedničku (resp. dvě)
   levnější, než by odpovídalo a3^K“ — vzorce říkají C(x)+C(y) ≥ C(a3^K)+2 (pod) a ≥ C(a3^β)+3 (nad); plusová strana je
   přísnější, výklad naznačuje opak.
   *Oprava:* „součin těsně pod a3^K musí stát aspoň o 2 víc než a3^K, těsně nad aspoň o 3 víc (tj. nejvýš o 1, resp. o 0
   méně než práh (L1*) C(a3^K)+3)“.

9. **NIT — „Maximum Δ v rodině roste“ (Oprava zadání) a „0,012 %“.** Certifikovaný fakt je Δ(a) ≥ 3 u šesti členů.
   Růst maxima certifikovaného poklesu (1–2 → 3) při měnícím se pokrytí j je `OBSERVATION`; o maximu Δ samém nic.
   0,012 % je podíl pro ℓ = 18 (4/32 768); pro ℓ = 19 je 0,003 %, dohromady 6/98 304 = 0,006 %.

10. **NIT — Srovnání podílu μ ≥ 2: „22,3 % u nových členů fama; v blokové rodině 29–40 % pro lichá n“** srovnává všechny
    členy (polovina sudých, tam μ = 1 automaticky) s lichými. Mezi lichými členy fama ℓ = 18 je to 7319/16 384 = 44,7 %.

11. **NIT — Dodatečné pozorování: Δ_obs = 0 stabilitu necertifikuje.** „(Q) ve vedlejším režimu neplatí ani pro stabilní
    hlavy“ → „ani pro hlavy s Δ_obs = 0“. Pro Důsledek 2 jsou relevantní jen hlavy a ≡ 2 (mod 3) (R-0384: 91 ze 101
    porušení); stálo by za to rozdělit i podle zbytku.

12. **NIT — Reprodukovatelnost.** „Jak reprodukovat“ neuvádí přesný příkaz pro `side_status.py`
    (`python3 side_status.py ../T0050-Q-long`), commit skriptů a výstupů (77968d1) ani verze Pythonu/numpy (CLAUDE.md §6).
    `drops3.py` tiskne pevný text „value ok“ bez ohledu na kontrolu (výsledné „certified“ kontrolu hodnoty zahrnuje,
    takže výstup je správně, jen zavádějící); tisknout skutečnou hodnotu `ev.value == 3**bj * a`.

13. **NIT — Číselná ilustrace (A₁ ≈ 8, c ≈ 0,065)** vybírá lineární fit 4δ + O(1) z T0050; R-0384 říká, že stejně dobře
    sedí 2^δ + O(1) (a na trénovacích datech i konstanta 12). Doplnit půlvětu; ilustrace je jinak správně spočtená
    (1/(22/3 + 8) = 0,0652) a označená „není tvrzení“.

14. **Komentář — „Outcome A pro účel úkolu“.** Zadání chtělo dokázat polynomiální podíl členů s omezeným Δ (krok 1:
    Δ ≤ B pro většinu členů). Dichotomie podmínku (ii) obchází, nedokazuje; krok 1 zůstává nedokázaný (README to říká).
    Účel (odstranit (ii) z cesty k X^c) je splněn úplně pro prvočíselné hlavy, pro blokovou rodinu jen částečně (zbývá
    nedokázaný aritmetický podíl μ ≥ 2 a (Q)). Podle definice ve `WORKER_PROMPT.md` (A = důkaz něčeho podstatného)
    je to hraniční: odstranění hypotézy z podmíněné věty je důkaz a zlepší i konstantu (z c ≲ 10⁻⁸ na
    c < 1/(22/3 + A₁)), ale argument je definiční a nic nepodmíněného nepřibylo. Přijatelné jako A, pokud README
    výslovně řekne, že jde o obejití definičním trikem a že celá cesta dál stojí na (Q) (body 1–3); jinak bych dal B.

15. **NIT (procedurální)** — commit 77968d1 zatím nemění `RESULTS.md`, `RESEARCH_LOG.md` ani `RESEARCH_QUESTIONS.md`
    (pravděpodobně se doplní po oponentuře, jako u T0052). Při zápisu: Lemma D/E `PROVEN` (elementární, ne nové),
    Věta 1 a Důsledek 2/3 `PROVEN` relativně (body 1, 3, 5), P2 a poklesy 3 `COMPUTATIONALLY VERIFIED`, trendy `OBSERVATION`.
    Pravidlo B-6 se netýká (tabulka EXP-0011 je úplná, R-0303).

## Co jsem ověřil (pozitivně)

- **Matematika:** Lemma D, Lemma E, Věta 1 (t₀ = 2 ⇒ T₀ = 2^{3+2ψ(2)}, ψ(2) ≈ 9,290, T₀ ≈ 2^{21,58} ≈ 3,13·10⁶; (ii) z
  min(s(b), 1 + μ + γ) ≥ 3; rozsah b < 3^ℓ ze s(b) ≥ 3), Důsledek 2 (k(ℓ) s ⌈(4ℓ + 8)/3⌉ z δ(a) ≤ s(a) ≤ 2ℓ + 2;
  log₃Y_ℓ = ℓ + 2 + k(ℓ) = (22/3 + A₁)ℓ + O(1); |𝒫_ℓ| ≍ 3^ℓ/ℓ; s(b) ≤ 2 jen O(ℓ²); varianta ℓ^e), poznámka
  „nepodmíněně nic nového“ (T0050 Tvrzení 1 + Věta 6′; totéž dává T0041 Důsledek 5). Dichotomie v repozitáři dříve
  použita nebyla (grep, viz `phase1.md`).
- **Předregistrovaný sken (nezávislá implementace `my_newmembers.py`, psaná jen podle PREREG):** μ ≥ 2 testováno přímo
  z definice (t = 3^{m−1} < b, gcd(3t − 1, a)), ne přes součin z Lemmatu 2b; D vektorově přes všechna použitelná j.
  Výsledky se s README/`newmembers.txt` shodují ve všech číslech: ℓ = 18: 32 768 členů, j_max {1: 20 480, 2: 12 288},
  D {0: 31 060, 1: 1601, 2: 103, 3: 4}, P1 5,212 %, P2 max 3, P3 22,336 %, P4 565/7319 vs 1143/25 449, P5 25,824 %;
  ℓ = 19: 65 536, j_max {0: 40 960, 1: 24 576}, D {0: 64 251, 1: 1205, 2: 78, 3: 2}, P1 1,961 %, P3 22,340 %,
  P4 428/14 641 vs 857/50 895, P5 23,648 %. Seznam členů s D = 3 shodný se `drops3.txt`. Prvočíselné okno: 504 914,
  D {0: 411 660, 1: 81 352, 2: 11 284, 3: 609, 4: 9}, 18,469 %.
- **Vysvětlení selhání P5 (ℓ = 19) pokrytím** podporuje můj kontrolní výpočet: mezi 24 576 členy s použitelným j = 1
  je podíl D ≥ 1 5,229 % a „μ ≥ 2 nebo D ≥ 1“ 25,846 % (P5 by prošla). Pokrytá podmnožina (a ≤ 4·10⁹/3) je ale
  vychýlená k menším součtům, takže je to jen podpora, ne důkaz.
- **Max D pro ℓ = 10..17** (1, 2, 1, 2, 2, 2, 2, 2) přepočteno mým skriptem; souhlasí s větou README „1 pro ℓ = 10, 12,
  2 pro ℓ = 11 a 13..17“. Prereg odkazy na T0039 (3,9–6,8 %; 24,4 % a 24,3 %) sedí se `stab_data.txt`.
- **Reprodukce skriptů autorů** (příkazy z README): `newmembers.txt`, `drops3.txt`, `side_status.txt` jsou po odečtení
  řádků s časem identické.
- **Tabulka:** SHA-256 souboru `<cost.bin>` = `3e0f0db5…c37284`, shodné s R-0303 (úplná, nezávisle ověřená tabulka).
- **Nezávislá certifikace poklesů 3 (`my_certify2.py`, bez EXP-0011):** vlastní přesná DP tabulka C(n) pro n ≤ 60 000
  (všechny součty a součiny; kontrolně 0 neshod s EXP-0011 na 1..60 000), pak větvení s mezí (Selfridge C(m) ≥ 3log₃m)
  přes řetězové kroky n → n/d (d | n, d ≤ 60 000) a n → n − x (x ≤ 8). Výrazy pro 3a zkontrolovány `evaluate()`
  z `algorithms/expression.py`. **Všech šest** členů certifikováno s C(3a) ≤ C(a), např.
  3·393 859 055 = 5·(1 + 2·667·(3¹¹ + 1)) s 62 jedničkami, 3·1 181 572 715 = 5·(1 + 2·667·(3¹² + 1)) s 65.
  Dolní mez C(a) bere z R-0303; `my_certify.py` navíc kontroluje lokální konzistenci tabulky v a (minimum přes všechny
  rozklady a = x + y, x ≤ a/2, a a = de se rovná C(a)) pro a = 393 859 055, 1 181 572 715, 575 789 807 — konzistentní.
  Δ(a) ≥ 3 je tedy `COMPUTATIONALLY VERIFIED` (horní mez dvěma nezávislými výrazy, dolní mez z R-0303).
- **Prvočíselné okno [3¹⁸, 3¹⁸ + 2·10⁷) je reprezentativní** (`my_window_bias.py`): podíl s poklesem už v j = 1 je
  14,29 % v tomto okně a 14,46–14,74 % v oknech u 4,2·10⁸, 6·10⁸, 9·10⁸, 1,15·10⁹; 18,47 % v README je vyšší jen díky
  j ≤ 2. (Zajímavé: u prvočísel ≡ 2 (mod 3) je nestabilita asi 3× častější než u členů fama.)
- **Pořadí commitů:** `PREREG.md` 573f31e (2026-12-25 08:03:35 UTC, jen PREREG), README + skripty + výstupy 77968d1
  (08:08:57 UTC). Prereg poctivě uvádí, že dichotomie byla známa předem a predikce nejsou pro důkaz potřeba. Selhání
  P2 (vyvrací „Δ ≤ 2 pro všechny členy“) a P5 (chyba odhadu pokrytí v prereg) README hlásí na viditelném místě.
- **Osobní údaje / absolutní cesty:** grep na absolutní cesty (domovské adresáře, adresář roota, `/Users`), e-maily, tokeny v adresáři T0053 — nic
  (jediný zásah `@functools.lru_cache`). README používá `…/loop/tasks/T0053.md`, `<cost.bin>`, `<repo>`.

## Příkazy (spuštěno z adresáře `research/atlas2/T0053-dichotomy`, resp. `red-team/`; `<cost.bin>` = tabulka EXP-0011, `<repo>` = kořen worktree)

```
# nezávislý sken (podle PREREG)
python3 red-team/my_newmembers.py <cost.bin> fama 18
python3 red-team/my_newmembers.py <cost.bin> fama 19
python3 red-team/my_newmembers.py <cost.bin> primes 387420489 20000000      # 2,3 min (pomalé vlastní síto)
for l in 10 11 12 13 14 15 16 17; do python3 red-team/my_newmembers.py <cost.bin> fama $l; done
# reprodukce skriptů autorů (výstup do scratchpadu, pak diff bez řádků real/user/sys)
python3 newmembers.py <cost.bin> fama 18; python3 newmembers.py <cost.bin> fama 19
python3 newmembers.py <cost.bin> primes 387420489 20000000
python3 drops3.py <cost.bin> <repo>
python3 side_status.py ../T0050-Q-long
# tabulka
sha256sum <cost.bin>
# certifikace poklesů 3
python3 red-team/my_certify.py <cost.bin> <repo> 393859055 1181572715 575789807
python3 red-team/my_certify2.py <repo> 62:393859055 65:1181572715 63:575789807 63:538057496 63:538016213 66:1206931061
# reprezentativnost prvočíselného okna
python3 red-team/my_window_bias.py <cost.bin> 387420489:20000000 420000000:20000000 600000000:20000000 900000000:20000000 1150000000:10000000
# kontrola citací, štítků, předchozího použití
git log --format='%h %ad %s' --date=iso-strict -- research/atlas2/T0053-dichotomy
grep -rn -i dichotom --include=*.md research    # mimo T0053 jen nesouvisející „digit/carry dichotomies“
grep -n -i "dirichlet\|arithmetic progression" BIBLIOGRAPHY.md   # nic
```

Prostředí: Linux x86-64, Intel Xeon 2,3 GHz (4 jádra, použito 1), Python 3.13, numpy 2.5. Celkem CPU asi 5 min.

Soubory oponenta: `phase1.md`, `phase2.md`, `my_newmembers.py`, `my_certify.py`, `my_certify2.py`,
`my_window_bias.py` (výstupy nejsou uloženy; reprodukují se příkazy výše za pár sekund až minut).
