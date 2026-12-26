# T0044 red team — fáze 1 (nezávislá rekonstrukce, před čtením README.md)

- **Kdo:** nezávislý red-team (independent-context AI check, týž model), 2026-12-24.
- **Rozsah:** Věta 1 (kvadratická rodina pro K), Lean soubor `lean/IntegerComplexity/Atlas2/Quadratic.lean`
  (commit `6ab0885`, který autor vytvořil během této kontroly; obsah souboru jsem četl z pracovního stromu, je totožný).
- **README.md autora jsem v této fázi neotevřel.** Soubory `check_wrap.py` / `check_wrap.txt` autora jsem také nečetl;
  vlastní skript je `red-team/rt_wrap_bruteforce.py` (výstup `red-team/rt_wrap_bruteforce.txt`).

## 1. Rekonstrukce: proč K(N) ≥ h

Značení jako v zadání: U = (3^n−1)/2, c0 = 2(1+3^n+…+3^((q−1)n)), h = qn, c = 3^h + c0, a = 3^ℓ + c, b = 3^(ℓ−h)U + U + 1,
N = 3^k a + b. Pro velké k dává formální afinní rekurze (`trajectory`) L(N, j) = 3k + F(a, 3^j b) pro **všechna** j, takže
star N = 3k + min_j F(a, 3^j b) a K(N) je první j, kde se minimum nabývá. Stačí tedy

  (dolní) F(a, 3^j b) ≥ star a + n + 2 pro j < h,  (horní) F(a, 3^h b) ≤ star a + n + 1.

**Aritmetika (ověřeno ručně).**
- U·c0 = (3^n−1)/2 · 2(3^(qn)−1)/(3^n−1) = 3^h − 1, tedy U c0 + 1 = 3^h.
- 3^h b = U·3^ℓ + U·3^h + 3^h = U(3^ℓ + 3^h + c0) + 1 = U a + 1 (wrap identita).
- U + 1 má ternární číslice 1…12 (n číslic), takže s(U+1) = n+1; pro ℓ − h ≥ n+1 se bloky nepřekrývají a s(b) = n + (n+1) = 2n+1.
- c0 ≡ 2 (mod 3), tedy a ≡ 2 (mod 3), 3 ∤ a.

**Horní mez.** 3^k a + U a + 1 = (3^k + U)·a + 1. Certifikát: `plus 1` (cena C(1) = 1), pak `times` s u = a, c = 1, r = 0,
y = U (cena L(a,0) = C(a)), pak čistá cesta pro (1, U) (cena star 1 + s(U) = n). Celkem F(a, Ua+1) ≤ C(a) + n + 1, a protože
seed lemma dává a stabilní (C(a) = star a), je to star a + n + 1. ✔

**Dolní mez (j < h).** Certifikát `Path a x z` mění koeficient jen krokem `times` s u ≠ 1. Tři typy cest:
1. *Koeficient zůstává a až do konce* (jen `plus` a `times` s u = 1, tj. zdarma dělení 3): cena ≥ star a + s(x), protože
   s je subaditivní, s(3y) = s(y) a s(m) ≤ C(m) (`sC`). Zde s(3^j b) = 2n+1 ≥ n+2. ✔
2. *Netriviální rozklad a = u·c* (1 < u, 1 < c): cena ≥ L(u,r) + star c ≥ star u + star c > star a + (n+1) z `Gap a (n+1)`. ✔
3. *Odloupnutí celého násobku koeficientu* (u = a, c = 1): x = T + 3^v·a·y, y ≥ 1, kde T je součet odloupnutých `plus`
   kusů (posunutých). Cena ≥ s(T) + L(a,r) + s(y) ≥ star a + s(T) + s(y) (`Path.unit` dává s(y) ≤ cena zbytku na
   koeficientu 1). Tady offset x = 3^j b může být **větší než a** (pro j ≳ h − n), proto T0030 Lemma 4 / `Path.gap_lower`
   (předpoklad y < a) nestačí a je třeba tento případ vyřídit zvlášť.

   *Klíčové lemma:* pro j < h, v ≥ 0, y ≥ 1, 3^v a y ≤ 3^j b platí s(3^j b − 3^v a y) + s(y) ≥ n+2.
   Důkaz: i = h − j ≥ 1, 3^i T = U a + 1 − 3^(i+v) a y. Z T ≥ 0 plyne P := 3^(i+v) y ≤ U; m := U − P. Pak 3^i T = m a + 1.
   m = 0 je nemožné (3 ∣ 3^i T, ale 3 ∤ 1). Rozklad m a + 1 = m·3^ℓ + ((3^h + c0)m + 1) má pro ℓ ≥ h+n+1 nepřekrývající se
   bloky, takže s(T) = s(m) + s(W), W = ((3^h+c0)m+1)/3^i. Subaditivita: n = s(U) ≤ s(m) + s(P) = s(m) + s(y).
   Zbývá s(W) ≥ 2, tj. (3^h+c0)m + 1 není mocnina 3: pro mocninu 3^f s f < h je levá strana ≥ 3^h, pro f ≥ h by 3^h ∣ c0 m + 1,
   ale 0 < c0 m + 1 < c0 U + 1 = 3^h. Celkem s(T) + s(y) ≥ n + 2. ✔

Tedy F(a, 3^j b) ≥ star a + min(2n+1, n+2, n+2) = star a + n + 2 > star a + n + 1 ≥ F(a, 3^h b), a proto K(N) ≥ h = qn. ✔

**Mez pro δ_st.** star N ≤ L(N,h) ≤ 3k + star a + n + 1, star a = C(a) = 3ℓ + s(c) = 3ℓ + 2q + 1 (seed lemma: L(a,j) = 3ℓ + s(c)
pro všechna j), N > 3^(k+ℓ). Tedy 3^(star N) ≤ 3^(2q+n+2)·N^3, tj. δ_st(N) ≤ 2q+n+2 (dokonce ostře, protože N > 3^(k+ℓ)).
S n = 2q: K ≥ 2q², δ_st ≤ 4q+2, a protože δ_st ≥ 0, je (δ_st−2)²/8 ≤ 2q² ≤ K. ✔ Volba n = 2q je pro tuto mez optimální
(maximalizace qn při 2q + n = D − 2).

**Doplňkové pozorování (moje, model bez rozkladů):** sloupec h stojí *přesně* star a + n + 1: stejným argumentem
(x = Ua+1 = T + 3^v a y ⇒ m = U − 3^v y ≥ 0; m = 0 ⇒ cena 1 + n; m ≥ 1 ⇒ s(T) + s(y) ≥ s(m) + 1 + s(y) ≥ n+1; rozklady ≥ n+2;
čistá cesta 2n+1). Takže δ_st(N) = 2q+n+2 − o(1), pokud žádný sloupec j > h není levnější; obecně jen
δ_st(N) ∈ [2q+1 − o(1), 2q+n+2). Mez δ_st ≤ 2q+n+2 je tedy pro tuto rodinu v podstatě těsná, rodina nedává víc než
K ≈ (δ_st − 2)²/8. Status: `OBSERVATION`/neformální úvaha, pro Větu 1 nepotřebné.

## 2. Hledání protipříkladu / mezery (brute force)

`red-team/rt_wrap_bruteforce.py` (bez prořezávání, přesná celá čísla): pro n = 1..8, q = 1..5, ℓ ∈ {h+n+1, h+n+2, h+n+4}
ověřuje wrap identitu, s(b) = 2n+1, a pro každé j < h počítá přesně
M(j) = min( s(3^j b), min_{v,y} s(3^j b − 3^v a y) + s(y) ) (= cena nad star a nejlevnější cesty bez netriviálního rozkladu,
za předpokladu stability a). Výsledek: **0 porušení** M(j) ≥ n+2 ve všech 120 konfiguracích; M(h) = n+1 (peel y = U).
Navíc empiricky min_{j<h} M(j) = n + min(2q, n+1) — mez n+2 je těsná jen pro q = 1 nebo n = 1; pro větší q je mezera mezi
sloupci j < h a sloupcem h větší (`OBSERVATION`, na Větu 1 nemá vliv). Běh < 1 s.

Numerická kontrola skutečného K(N) s tabulkou C je v tomto režimu bezcenná: Gap a (n+1) vyžaduje ℓ ≥ 2·(3^(s(c)+n+5))^13 + …
(astronomické). Pro malé ℓ podmínka Gap selhává (např. n = q = 1: a = 3^ℓ + 5 je vždy sudé). Neprováděl jsem ji.

Mezeru v matematice jsem nenašel.

## 3. Lean: věrnost formulací

Definice (přečteno): `C` = skutečná ‖n‖ přes `Expr` (`Basic.lean`, `Atlas/Spec.lean`, C 0 = 0); `L n j = C(3^j n) − 3j`
(odečítání v ℕ, ale `scale_lb` zaručuje 3j ≤ C(3^j n) pro n > 0); `star n` = minimum L; `K n` = nejmenší j s L n j = star n
(`least` na predikátu `L n i = star n`); `Path`/`F` jako v zadání; `Gap a H` = ∀ d f > 1, a = d f → star a + H < star d + star f;
`Unstable n := 0 < n ∧ star n < C n`; `s` = ternární ciferný součet.

- `quad_family (n q X) (hn : 1 ≤ n) (hq : 1 ≤ q) : ∃ N, X ≤ N ∧ q*n ≤ K N ∧ 3^(star N) ≤ 3^(2q+n+2) * N^3` — věrně vyjadřuje
  Větu 1 („pro každé X existuje N ≥ X“ = nekonečně mnoho). 3^(star N) ≤ 3^D N^3 ⇔ star N ≤ D + 3 log₃ N ⇔ δ_st(N) ≤ D. ✔
- `not_linear (c X) : ∃ N D, X ≤ N ∧ 3^(star N) ≤ 3^D * N^3 ∧ c*D < K N` — tj. K(N) > c·D ≥ c·δ_st(N) pro N libovolně velká;
  pro reálné c stačí ⌈c⌉, pro afinní mez c·δ_st + d stačí c + d (D ≥ 1). ✔ (Netvrdí nic o nestabilitě, ale K ≥ 1 ji implikuje.)
- `H0008 := ∀ n, n ≠ 1 → Unstable n → 3^(K n + 2) * n^6 ≤ 3^(2 * star n)`: 3^(K+2) n^6 ≤ 3^(2 star) ⇔ K + 2 + 6 log₃ n ≤ 2 star
  ⇔ K ≤ 2(star − 3 log₃ n) − 2 = 2δ_st − 2. `Unstable` ⇔ star < C ⇔ K ≥ 1 (K = 0 ⇔ L n 0 = star n). Totéž jako znění
  H-0008 (a) v `hypotheses/H-0008-…md` („every unstable n ≠ 1“). ✔ `not_H0008 : ¬ H0008` (q = n = 7: K ≥ 49 > 44 ≥ K). ✔
- Důkazová struktura: `gen_aux`/`F_gen_lower` přesně implementují tři případy výše (invariant x = T + 3^w y, u = 1 / c = 1 / rozklad),
  `wrap_cond` je klíčové lemma (včetně `no_pow`), `quad_lower`, `wrap_upper`, `K_of_columns` (z `trajectory`), `quad_family`.
  Používají jen dříve formalizované `trajectory`, `seed_explicit`, `Path.unit`, `sC`, `sa`, `blocks`.

**Drobnost:** docstring souboru (ř. 13) píše „With `n = 2q` this gives `K > (δ_st-2)^2/8`“ (ostře). Matematicky to platí
(δ_st < 2q+n+2 ostře, protože N > 3^(k+ℓ)), ale z Lean tvrzení (neostré 3^(star N) ≤ 3^D N^3) plyne jen `≥`. Doporučuji
v docstringu psát `≥` (souhlasí se zněním Věty 1 v zadání).

## 4. Build a axiomy (spuštěno mnou)

- `lake build`: `Build completed successfully (40 jobs)` (z cache); navíc `lake env lean IntegerComplexity/Atlas2/Quadratic.lean`
  znovu zkontroloval soubor ze zdroje bez chyb a varování (3 s). `Quadratic` je importován v `IntegerComplexity.lean`.
- `lake env lean scripts/CheckAxioms.lean`: `F_gen_lower, no_pow, wrap_cond, quad_lower, wrap_upper, K_of_columns, quad_family,
  not_linear, not_H0008` → `[propext, Classical.choice, Quot.sound]`; `qTail_spec` → `[propext, Quot.sound]`. Žádný `sorryAx`.
- `grep` v `Quadratic.lean`: žádné `sorry`, `admit`, `native_decide`, `axiom`, `implemented_by`, `extern`, `unsafe`, `opaque`.
  (V celém `lean/IntegerComplexity/` jediný zásah grepu je slovo „admits“ v komentáři `Construction.lean`.)

## Verdikt fáze 1

Věta 1 je správná; její Lean formalizace (`quad_family`, `not_linear`, `not_H0008`) je úplná (bez `sorry`, jen standardní axiomy)
a věrně vyjadřuje tvrzení včetně integer formy H-0008 (a). Status `FORMALLY VERIFIED` je oprávněný (s výhradou důvěry v dřívější
formální `trajectory` a `seed_explicit`, které jsou součástí téhož buildu). Jediná nalezená vada: ostrá nerovnost v docstringu (minor).
