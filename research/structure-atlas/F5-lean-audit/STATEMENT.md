# F5 · Shoda formálního výroku s větou E (body 1–3 zadání)

Auditovaný kód: PR #29, commit `3d8bf168b33fd57cdf6f79aa94b84076b9866d49` (strom `e12120a4…`). Podle `git ls-remote` ukazovalo `refs/pull/29/head` během auditu stále na tento commit.
Rukopis: PR #27, revize `6dfb0af`, `research/structure-atlas/E-synthesis/PROOF.md`, §1.

## 1. Postup: vlastní výrok místo čtení cizího

Závěry F3 o významu výroku jsem nepřevzal. Napsal jsem vlastní znění věty E a nechal Lean dokázat, že z auditovaných vět plyne.

- [`audit/F5Audit/Target.lean`](audit/F5Audit/Target.lean) importuje jen `Init` a nezmiňuje žádnou deklaraci z PR #29. Má 76 řádků. Je to jediný soubor, který musí člověk přečíst, aby věděl, co bylo dokázáno.
- [`audit/F5Audit/Meaning.lean`](audit/F5Audit/Meaning.lean) dokazuje `audit_E : TargetE`. Z auditovaného kódu používá jen *výroky* vět `complexity_iff`, `Expr.eval_pos`, `fixed_family`, `characterization`, `actual` a `necessary` a definice, které se v nich vyskytují (`Expr`, `eval`, `ones`, `HasComplexity`, `C`, `FiniteSupport`, `Realizes`, `drops`). Na podobě jejich důkazů nezáleží.
- Že typ `audit_E` je doslova konstanta `F5Audit.TargetE` a že uzávěr `TargetE` (140 deklarací) neobsahuje nic z `IntegerComplexity`, kontroluje můj čtecí program exportu [`scripts/f5_scan.py`](scripts/f5_scan.py). Nanoda tento výrok nezávisle vytiskne svou vlastní tiskárnou (viz [TRUST](TRUST.md)).

Výhoda tohoto postupu: případné nestandardní instance, notace nebo makra v auditovaných souborech nemohou změnit význam `TargetE`. Ten se elaboruje v prostředí obsahujícím jen `Init`.

## 2. Definice celočíselné složitosti (bod 2)

| Rukopis §1 | F3 (`Basic.lean`, `Spec.lean`) | F5 (`Target.lean`) |
|---|---|---|
| formule = konečný binární strom, listy 1, uzly `+`, `×` | `inductive Expr` (`one`, `add`, `mul`) | vlastní `inductive Fm` (`unit`, `sum`, `prod`) |
| hodnota | `Expr.eval` | `Fm.val` |
| cena = počet listů s opakováním | `Expr.ones` (list 1, oba uzly sčítají) | `Fm.size` (totéž) |
| $C(n)$ = minimum ceny pro $n>0$ | `C n := if h : 0 < n then (optimum h).choose else 0` | `IsCx n c`: existuje formule hodnoty `n` a ceny `c` **a** každá formule hodnoty `n` má cenu `≥ c` |

Ověřeno formálně v [`Meaning.lean`](audit/F5Audit/Meaning.lean):

- `isCx_iff (hn : 0 < n) : IsCx n c ↔ C n = c`. F3 hodnota `C` je tedy přesně skutečné minimum, a to včetně dosažení minima, nejen jako dolní nebo horní mez.
- `targetCx`: každé `n > 0` má právě jednu složitost a `0` žádnou. Tím jsou všechny výroky o `IsCx` neprázdné. Výrok `∀ c c', IsCx … c → IsCx … c' → …` není splněn naprázdno, protože `c` a `c'` existují.
- Hodnota `C 0 = 0` v F3 je jen totalizace. Žádný z výroků ji nepoužívá (všechny argumenty jsou kladné) a v F5 cíli se `0` nevyskytuje vůbec.
- Sémantiku `Fm.val` a `Fm.size` jsem ověřil i v exportu. Explicitní tisk nanody ukazuje list `1`, `+`/`*` pro hodnotu a `+`/`+` pro cenu.

## 3. Výrok věty E a jeho formální protějšky

Rukopis (§1): *posloupnost $(d_j)_{j\ge1}$ se vyskytuje jako $(d_j(n))_{j\ge1}$ právě tehdy, když je nezáporná a konečně podporovaná. Pro každou takovou existují kladná $a,b,k_0$, $3\nmid b$, s $C(3^{j-1}n)+3-C(3^jn)=d_j$ pro všechna $k\ge k_0$, $j\ge1$, $n=a3^k+b$. Zvláště se vyskytuje na nekonečně mnoha vstupech nesoudělných se 3.*

| Část věty E | F3 deklarace | F5 cíl (`Target.lean`) | Poznámka |
|---|---|---|---|
| hlavní klauzule (postačitelnost s pevnou rodinou) | `fixed_family`, `theoremE : TheoremE`, `specification` | `TargetSuff` | F5: `d : ℕ → ℤ`, předpoklad `d j ≥ 0` pro `j ≥ 1` a konečný nosič; závěr v ℤ bez odčítání v ℕ |
| nutnost (drop ≥ 0, konečný nosič) | `actual`, `necessary` | `TargetNec` | v F3 je nezápornost zakódována typem `ℕ` a aditivním tvarem rovnice, plyne z `actual` |
| „zvláště nekonečně mnoho vstupů nesoudělných se 3“ | `characterization` | `TargetInf` | `∀ N ∃ n > N, 3 ∤ n` |
| dobrá definovanost $C$ | `complexity_iff` | `TargetCx` | |

### Kvantifikátory, předpoklady a nezávislost parametrů (bod 3)

Pořadí v `TargetSuff` i v `fixed_family` je
$\forall d\;\exists a\,b\,k_0\;[0<a,\,0<b,\,0<k_0,\,3\nmid b]\;\forall k\ge k_0\;\forall j\ge1$.

- **Nezávislost parametrů.** `a, b, k₀` závisí jen na `d`, ne na `k` ani na `j`. Jeden práh platí pro všechny sloupce `j` zároveň. Lean kontroluje přesně toto pořadí, záměna `∀ j ∃ k₀` by měla jiný typ. Formálním testem je `same_drops_two_exponents` ([`Sharp.lean`](audit/F5Audit/Sharp.lean)): dva různé exponenty `k₀` a `k₀+1` dávají při téže dvojici `(a,b)` tentýž pokles.
- **Nekonečný stabilní konec.** `∀ k, k₀ ≤ k → …` dává celý konec. Testem citlivosti je varianta `TargetOneK` (záměna `∀ k ≥ k₀` za `∃ k ≥ k₀`), kterou otisk výroku odmítne ([TRUST §4](TRUST.md)).
- **Index `j ≥ 1` a `d 0`.** Omezuje se jen `j ≥ 1`, hodnota `d 0` je volná, stejně jako v rukopisu („initial complexity is free“). Proč je to nutné, ukazuje `index_zero_artefact`: při `j = 0` by se `3^(j-1)` v ℕ zkrátilo na `3^0` a „pokles“ by byl identicky 3. F3 i F5 tuto past obcházejí.
- **Odčítání.** F3 používá aditivní tvar `C(3^(j-1)m) + 3 = C(3^j m) + d j` v ℕ, takže se nic nezkracuje. F5 počítá v ℤ. Pro `d j ≥ 0` jsou obě formy ekvivalentní. Převod z aditivní formy v ℕ do ℤ dokazuje `drop_eq` v `Meaning.lean`.
- **Silnější podmínky, než rukopis žádá.** `0 < k₀` (rukopis jen „kladná a, b, k₀“, tedy shodně). Pro `k ≥ k₀ ≥ 1` plyne `3 ∤ a3^k+b`.

### Neprázdnost definičních oborů a obsah výroku

Odvozeno pouze z `audit_E` ([`Content.lean`](audit/F5Audit/Content.lean), [`Sharp.lean`](audit/F5Audit/Sharp.lean)):

| Věta | Co ukazuje |
|---|---|
| `tripling_saves_two` | existuje `n` s `‖3n‖ = ‖n‖ − 2` (pokles 5): výrok není prázdný a umí nečekané hodnoty |
| `no_constant_drop` | žádné `n` nemá konstantní pokles 1: nutnost má obsah |
| `late_and_large N` | pro každé `N` existuje `n > N`, `3 ∤ n`, s poklesem `> N+1` v kroku `N+1` a celkovou úsporou `> N` (Altmanova otázka 2.5, poslední věta) |
| `shifted_value_false` | věta E s poklesy posunutými o 1 je **nepravdivá**: kódování není tak volné, aby platilo cokoli |
| `index_zero_artefact` | zdůvodnění podmínky `j ≥ 1` |
| `same_drops_two_exponents` | jedna dvojice `(a,b)` pro dva exponenty |

### Závěr k bodům 1–3

Formálně dokázaný výrok (F3 `fixed_family` + `necessary`/`actual` + `characterization` + `complexity_iff`) **odpovídá přesně** větě E z PR #27, rev. `6dfb0af`, ve všech třech částech. F3 definice `C` je skutečné minimum počtu jedniček. Kvantifikátory, předpoklady, nezávislost parametrů, nekonečný konec i neprázdnost oborů jsou v pořádku. Status `TargetE`: **FORMALLY VERIFIED** (po sloučení PR #29, viz [SCOPE](SCOPE.md)).
