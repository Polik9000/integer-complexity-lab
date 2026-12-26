# T0045 · Lean: Věta 1 z T0040 a vyvrácení H-0008 přes prvočíslo 482·3¹⁴ − 1

Zadání `…/loop/tasks/T0045.md` (recenzent, normální priorita):
1. formalizovat Větu 1 z T0040 obecně;
2. pro $a=482\cdot3^{14}-1$ dokázat v kernelu prvočíselnost a $C(a)\le64$;
3. vyslovit H-0008 jako `Prop` a dokázat její negaci;
4. bez `sorry`, se záznamem `#print axioms`.

## Verdikt

**Outcome A. Všechny čtyři body jsou splněné (`FORMALLY VERIFIED`).** Soubor `lean/IntegerComplexity/Atlas2/ShiftPrime.lean`.

Negaci H-0008 mezitím dokázal i T0044 (`not_H0008`) jinou cestou, přes nepodmíněnou kvadratickou rodinu bez prvočísel.
T0045 přidává formální verzi původního protipříkladu z T0040 a obecnou Větu 1, kterou lze použít pro další hlavy (třeba $a_m$).

## Proč by úspěch byl kvalitativně nový (stručně)

T0040 vyvrátil hypotézu H-0008 konkrétním prvočíslem. Důkaz se ale opíral o ruční argumenty a o výpočet mimo Lean
(prvočíselnost a zápis 64 jedničkami). Teď celý řetězec kontroluje Lean: obecnou větu, prvočíselnost, horní mez i závěr.
Výsledek tak nezávisí na tom, že jsme někde neudělali chybu v ručním důkazu nebo ve skriptu.

## Tvrzení se štítky

- **`shift_family` (T0040 Věta 1, celočíselný tvar; `FORMALLY VERIFIED`).** Nechť $a>1$, $h\ge1$, $3^hA=a+1$, platí `Gap a H`
  a $C(a)+2<C_*(a)+\min(s(A),H+1)$ (tj. $\Delta(a)+2<\min(s(A),\gamma(a))$ s $\gamma=H+1$). Pak pro každé $X$ existuje $N\ge X$
  tvaru $3^ka+A$ s $K(N)\ge h$ a $3^{C_*(N)}a^3<3^{C(a)+2}N^3$, tedy $\delta_{st}(N)<\delta(a)+2$.
  Důkaz v Leanu: $3^jA<a$ pro $j<h$, takže platí T0030 Lemma 4 (`Path.gap_lower`) a dává $F(a,3^jA)\ge C_*(a)+\min(s(A),H+1)$.
  Obal $F(a,a+1)\le C(a)+2$ je `wrap_upper` z T0044 s $U=1$. Pak stačí `K_of_columns'`, varianta `K_of_columns` z T0044
  s ostrou nerovností pro defekt.
- **`prime_of_chk`, `a482_prime` (`FORMALLY VERIFIED`).** $2305391057=482\cdot3^{14}-1$ je prvočíslo. Kernel přímo ověří
  zkusmé dělení všemi $2\le m<2+2^{16}$ (vyvážená rekurze `chk` hloubky 16, `decide +kernel`, bez `native_decide`).
  `prime_of_chk` z toho a z $a<(2+2^{16})^2$ odvodí `IsPrime` (definice z `Atlas/Primes.lean`). Zkusmé dělení jsme
  zvolili místo Prattova certifikátu: v projektu bez Mathlibu je jednodušší a s aritmetikou nad GMP v kernelu trvá zlomek
  sekundy. Negativní kontroly: `chk` odmítne $48017\cdot47659$ (oba činitele $>47000$) i $2305391059$.
- **`a482_C` (`FORMALLY VERIFIED`).** $C(a)\le64$ z výrazu v certifikátu `certificates/atlas2/ATLAS2-T0040-482x3P14m1.json`
  (převedeno striktním parserem `algorithms.expression.to_lean`; `eval` a `ones` ověřené kernelem přes `rfl`).
- **`a482_star` (`FORMALLY VERIFIED`).** $C_*(a)\ge59$ z obecné meze $u^3\le3^{L(u,r)}$ (`cube_L`) a $3^{58}<a^3$.
- **`a482_family` (T0040 Důsledek 2; `FORMALLY VERIFIED`).** Pro každé $X$ existuje $N\ge X$ s $K(N)\ge14$
  a $3^{C_*(N)}a^3<3^{66}N^3$, tedy $\delta_{st}(N)<66-3\log_3a<7{,}13$ ($s(482)=10$ a $\Delta(a)+2\le64-59+2=7<10$).
- **`not_H0008_of`, `not_H0008'` (`FORMALLY VERIFIED`).** Obecně: rodina s $K\ge h\ge1$ a $3^{C_*(N)}a^3<3^EN^3$ vyvrací
  H-0008 (a), jakmile $3^{2E}\le3^{h+2}a^6$. Pro $h=14$, $E=66$ to kernel ověří přímo. Výrok `H0008` je tentýž
  jako v T0044: `∀ n ≠ 1, Unstable n → 3^(K n + 2)·n^6 ≤ 3^(2·C_*(n))`, ekvivalentně $K\le2\delta_{st}-2$.

Axiomy (`lake env lean scripts/CheckAxioms.lean`):
- `shift_family`, `a482_C`, `a482_star`, `a482_family`, `not_H0008_of`, `not_H0008'`, `K_of_columns'`:
  `[propext, Classical.choice, Quot.sound]`;
- `chk_spec`, `prime_of_chk`, `a482_prime`: `[propext, Quot.sound]`;
- `a482_chk`: žádné axiomy.

`sorryAx` se nevyskytuje. `lake build` (41 jobů) prošel.

## Jak reprodukovat

```
cd lean && lake build && lake env lean scripts/CheckAxioms.lean | grep -E "shift_family|a482|not_H0008"
```
Celý modul se zkompiluje asi za 4 s (4vláknový Xeon 2,1 GHz, Lean 4.35.0). Výraz v `e482` vznikl takto:
`python3 -c "import json; from algorithms.expression import to_lean; print(to_lean(json.load(open('certificates/atlas2/ATLAS2-T0040-482x3P14m1.json'))['expression']))"`
(spouštět z kořene repozitáře).

## Co ověřeno a co ne

- Ověřeno strojově: všechna tvrzení výše.
- Neověřeno: prvočíselnost dalších členů rodiny $a_m$ ($m=7,18,155,295$) v Leanu. Pro $m\ge18$ zkusmé dělení nestačí
  ($a_{18}\approx1{,}5\cdot10^{34}$) a byl by potřeba Lucasův/Prattův test s formalizovanou teorií řádu prvku. Pro
  vyvrácení H-0008 to není potřeba.

## Návrh dalšího kroku

- `shift_family` je obecná a přijímá libovolný okraj `Gap a H`. Spolu se `seed` dává formální verzi celé třídy konstrukcí
  T0040. Další přirozený formální krok je Prattův certifikát (Fermatova věta a řád prvku bez Mathlibu), pokud by bylo
  potřeba formálně ověřit $K\ge884$ z $a_{295}$. Matematicky je ale cennější víceúrovňová separace z T0044
  („Návrh dalšího kroku“), která by mohla dát nepodmíněnou superkvadratickou mez.
