# F5 · Rozdíly mezi analytickým a formálním důkazem (bod 6)

Srovnání `PROOF.md` (PR #27, `6dfb0af`) s moduly `lean/IntegerComplexity/Atlas/*.lean` (PR #29, `3d8bf16`). Tabulka je sestavena z vlastního čtení obou textů, nikoli z F3 `FORMALIZATION-MAP.md`. Tu jsem použil jen jako rejstřík a jeho údaje jsem ověřil podle zdrojů.

**Zásadní pozorování.** Žádný z rozdílů se nedotýká výroku věty E. Všechny pomocné meze jsou ve formálním důkazu existenčně kvantifikované prahy (`Ev`, „pro všechna dost velká k“) a v závěru `fixed_family` se nevyskytují. Konzistenci odchylek tedy hlídá jádro. Rozdíly jsou ale podstatné pro bod 7: **analytická lemmata §2–§4 ve znění rukopisu formálně ověřena nejsou**, ověřeny jsou jejich formální náhrady.

| § rukopisu | Analytický argument | Formální náhrada (Lean) | Dopad |
|---|---|---|---|
| §1 normalizace | $C$ jen na kladných číslech. $L_j$, $d_j=L_{j-1}-L_j$ jako rozdíly. | `C` totální (`C 0 = 0`). `L n j := C(3^j n) - 3j` v ℕ s `price` (`3j ≤ C(3^j n)`), takže se nezkracuje. `Realizes` v aditivním tvaru. `drops` + `actual`. | Žádný. Ekvivalence s celočíselným zněním: F5 `Meaning.lean`. |
| §1 identity | $\Delta(n)=\sum d_j$, $K(n)=\max\{j: d_j>0\}$ | `telescoping`, `saving`, `last_iff`, `zero_iff` | Shoda (forma: „pro `Realizes n d`“). |
| §2 Selfridge | $n\le 3^{P(n)/3}$ indukcí přes strom | `cube : n^3 ≤ 3^C n` (z `PoC/Selfridge.lean`, beze změny od `main`) | Jen pro $P=C$. |
| §2 $s(x)\le P(x)$ | ternární délka, malé případy | `sC` přes `cube` a ruční malé případy | Jiný důkaz téže nerovnosti, jen pro $C$. |
| §2 lemma o číslicích | $s(x)\le 2^{\delta/e}$, defektová mezera $e$ | `Budget n c z := z·(n³)¹³ ≤ (3^c)¹³`, tj. $z\le 3^{13\delta}$. `defect`: odhad váhy `s n` i valuace `i+1` pro `Reduced n`, `n ≠ 3`, indukcí přes optimální kořen | **Hrubší** mez, bez konstanty $e$. Ostrá verze rukopisu není formalizována. |
| §2 uniformita | $K_P(n)\le V(D)$, $V(D)=\lfloor D/e\rfloor(B(D)+\lfloor M(D)/2\rfloor)$ | `uniform : 3^k ≤ n → C n ≤ 3k+D → K n ≤ (3^D)^13` | Celočíselné $D$, mnohem větší mez. $M,T,B,V$ se ve formálním důkazu nevyskytují. |
| §3 oddělení | přenosy číslic („carry lineages“), logaritmické prahy | `sep_add` s prahem `(3^(C a+b))^13+4 ≤ k`. `sep_weight`/`sep_mul`: zbytek `f mod 3^b`, váha `≤ b`, práh `2(M+b)+a+b ≤ k` | Jiný argument (zbytek místo přenosů), jiné prahy. |
| §3 věta A | rekurzivní minimum $F_P(a,b)$ přes značené operace | `inductive Path` (stop / plus / times s cenou `L u r = C(3^r u) − 3r`). `F a b` = nejmenší cena cesty. `affine`, `roots`, `trajectory`, `capture` | Ekvivalentní definice $F_C$ (rozbalení rekurze, ověřeno porovnáním konstruktorů s tabulkou věty A). Jen $P=C$. Jeden práh pro celou trajektorii s `V = (3^(C a+b))^13` místo $V(D)$. Vzorec $P_*(N)-3k=\min_{0\le i\le V}F_P(a,3^ib)$ s explicitním $V$ ve formalizaci není (je jen `stable_bound`). |
| §4 vlastní dělitelé | $\gamma(a)>H$ přes všechny rozklady | `Gap a H`. `transfer` = (2). `seed` = (3) a trajektorie $s(b)$. `paths`, `Full`: klasifikace soutěžních cest | Shoda v obsahu, ale vedlejší klasifikace §4 (rovnost $s(x)=C(x)$, remízy pro prvočíselný koeficient) nejsou formalizovány a nejsou potřeba. |
| §5 jeden pokles | volba $B_0$, $c$, $a=3^\ell+c$ | `single_seed`, `single_prices`, `single`, `witnesses`, `pairs`, `pair_iff`, `unbounded` | Shoda. Formalizace je jako v rukopisu nezávislá na vkládání. |
| §6 vkládání (4) | předpoklady s $W\ge s(a)$, $B=\lceil S/3\rceil$ | `insertion` s `Large a t S B` (`3^B < a`, `3^(B + s a·S/2)·t ≤ a`, `S ≤ 3B`, `t < a`), `C t = star t`, `Gap a S`, `record` = běžné minimum $C(3^va)$ | Formální znění je obecnější: předpoklady rukopisu implikují `Large` (ověřeno ručně, `W ≥ s(a)` zesiluje mez, `t < a` plyne z `B ≥ 1`). Závěr je přesně (4) pro `j = h+i`. |
| §7 plánování „pozpátku“ | zpětná konstrukce seznamu událostí | `Plan`: dopředný seznam, `loss p m i` s inflací `g + 3mh`, `Follows`, `prepend`, `records`, `encode` | Jiné pořadí konstrukce, týž cíl. |
| §8 parametry | volba bloků a číslic | `Blocks` (`U`, `block q v = 3^q v + U q + 1`, `adjust e = 3^e − 1`, `carry` (taktika `grind`), `digits`). `Construction`: `Rich p m q` s volnou polohou vysokého bloku, `rich_nil`, `rich_step`, `construction`, `fixed_family` | Jiná organizace indukce. Pořadí voleb parametrů hlídá typ `Rich` (∀ N ∃ W R … ∀ T H M ∃ a b …). |
| §9 prvočinitelé | řád 3 modulo $p^{e_p+1}$ | `many_primes` přes periodicitu modulo `n²` | Jiný argument, týž výrok (≥ r různých prvočinitelů). |
| gramatika $I$ | všechna přípravná tvrzení §2–§3 i pro $P=I$ | **nic** | Neformalizováno (věta E ji nepotřebuje). |

## Rozdíly, které F3 uvádí a které potvrzuji

F3 `REPORT.md` a `REMAINING.md` uvádějí: hrubší celočíselnou mez místo §2, zbytek modulo místo přenosů, indukci s volnou polohou vysokého bloku, chybějící gramatiku $I$, chybějící ostré konstanty, chybějící klasifikaci $s=C$ a chybějící kvantitativní větu B. To vše jsem ve zdrojích našel. Navíc upozorňuji na dvě věci:

1. vzorec pro $P_*(N)$ s explicitním $V$ (druhá rovnost v odstavci „One onset for the whole trajectory“) formalizován není. Jeho kvalitativní obsah pokrývá `trajectory`;
2. formální (4) je obecnější než znění rukopisu (připouští libovolné `B` s `S ≤ 3B` a místo $W$ používá přímo $s(a)$). Pro článek je to výhoda, kterou lze zmínit.

Žádný rozdíl jsem neshledal jako znak chyby v rukopisu. Rozdíly jsou volbou formalizátora a jejich správnost potvrzuje jádro.
