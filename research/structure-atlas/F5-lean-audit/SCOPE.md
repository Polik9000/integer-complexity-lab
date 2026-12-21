# F5 · Co lze v článku označit jako formálně ověřené (bod 7)

**Podmínka pro všechny řádky „ano“.** Status `FORMALLY VERIFIED` ve smyslu CLAUDE.md §4 vyžaduje soubor v `lean/`, který se sestaví bez `sorry`, a zaznamenaný výpis `#print axioms`. To splní až sloučení PR #29 do `main`. Do té doby platí formulace „formálně ověřeno v revizi `3d8bf16` PR #29“. Formální ověření se vždy vztahuje k uvedenému Lean výroku, nikoli k próze rukopisu.

## Formálně ověřeno (Lean 4.35.0, jádro Leanu, axiomy `propext`, `Classical.choice`, `Quot.sound`; export přijat nanoda a con-leche)

| Výsledek v rukopisu | Lean (PR #29) | Nezávislé znění (F5) | Poznámka pro článek |
|---|---|---|---|
| **Věta E, hlavní klauzule** s pevnou rodinou $a3^k+b$, jedním prahem pro všechna $k\ge k_0$ a $j\ge1$ | `fixed_family`, `theoremE : TheoremE`, `tree_family` | `TargetSuff` | plné znění včetně $a,b,k_0>0$, $3\nmid b$ |
| **Věta E, nutnost** (poklesy nezáporné, konečný nosič) | `actual`, `necessary` | `TargetNec` | |
| **Věta E, „in particular“** (nekonečně mnoho vstupů nesoudělných se 3) | `characterization` | `TargetInf` | |
| Definice a dobrá definovanost $C$ | `C`, `complexity_iff`, `expression_min` | `TargetCx`, `isCx_iff` | $C$ je skutečné minimum počtu jedniček |
| Identity $\Delta(n)=\sum_j d_j(n)$, $K(n)=\max\{j:d_j>0\}$ | `telescoping`, `saving`, `last_iff`, `zero_iff` | — | ve tvaru pro `Realizes n d` |
| Věta A **pro $C$**: eventuální cena $C(a3^k+b)=3k+F(a,b)$, všechny optimální kořenové operace (remízy) pro $b>0$, jeden práh pro celou trajektorii | `affine`, `roots`, `trajectory` | — | jen kvalitativně (existence prahu), `F` jako nejmenší cena `Path` |
| §5: jediný pokles velikosti $G$ v kroku $h$, nezávisle na vkládání | `single_prices`, `single` | — | |
| §5: každá kladná dvojice $(K,\Delta)$ nekonečně často, $(0,0)$ ano, jiné ne | `pairs`, `pair_iff` | — | `pair_iff` je o něco víc, než rukopis formuluje |
| §5: současná neomezenost $K,\Delta$ | `unbounded` | `late_and_large` (odvozeno z E) | |
| Pravidlo vkládání (4) | `insertion`, `record` | — | formální znění je obecnější (viz [DIFFERENCES](DIFFERENCES.md)) |
| §9: libovolně velké realizace s alespoň $r$ různými prvočiniteli | `many_primes` | — | |
| Altmanova otázka 2.5 (poslední věta) v kladném smyslu | `unbounded`, `characterization` | `late_and_large` | pro článek doporučuji citovat výrok F5, protože jen ten používá vlastní definici |

## Formálně NEověřeno

| Tvrzení | Důvod | Doporučený status v článku |
|---|---|---|
| Všechna přípravná tvrzení pro gramatiku $I$ (jedna sčítanec = 1), včetně věty A pro $I$ | nejsou formalizována | `PROVEN` (analyticky), pokud projde recenzí F1 |
| Lemma o číslicích $s(x)\le2^{\delta/e}$, defektová mezera $e$ | formalizována je jen hrubší $s(x)\le3^{13\delta}$ | `PROVEN` (analyticky). Formálně je ověřena jen slabší mez |
| Uniformita s explicitním $V(D)$ a funkce $M,T,B,V$ | formalizováno jen $K(n)\le(3^D)^{13}$ | dtto |
| Explicitní práh ve větě A a vzorec $P_*(N)-3k=\min_{0\le i\le V}F_P(a,3^ib)$ | ve formalizaci není | dtto |
| Vedlejší klasifikace §4 (rovnost $s(x)=C(x)$, remízy pro prvočíselný koeficient) | nepotřebné pro E, nejsou formalizovány | dtto |
| Kvantitativní věta B, hustoty, prvočíselní svědci, praktický generátor svědků | mimo PR #29 | podle jejich vlastních podkladů |
| Výpočetní tvrzení (tabulky, M61, ALTMAN-QUESTION) | mimo PR #29 | `COMPUTATIONALLY VERIFIED` podle vlastních experimentů |
| Priorita, srovnání s literaturou, historické údaje | nejsou matematická tvrzení | `LITERATURE` / `UNVERIFIED` podle BIBLIOGRAPHY |
| Próza rukopisu řádek po řádku | jádro kontroluje formální důkaz, ne text | — |

## Navržené znění pro článek

> *Theorem E, together with its converse and the infinitude statement, has been formalized and machine-checked in Lean 4 (v4.35.0, core library only) [ref: repository, commit]. The proof uses only the standard axioms `propext`, `Classical.choice` and `Quot.sound`; the exported proof terms were additionally accepted by the independent checkers nanoda and con-leche. The formal development replaces the quantitative estimates of §2 (Lemma on digits, uniformity bound $V(D)$) by coarser integer bounds and treats only the complexity $C$, not the restricted cost $I$; these estimates are therefore verified only in the weaker form stated in the formalization.*

Česky: *Věta E včetně obrácené implikace a tvrzení o nekonečnosti byla formalizována a strojově ověřena v Lean 4 (v4.35.0, pouze základní knihovna). Důkaz používá jen standardní axiomy …; exportované důkazové termy přijaly i nezávislé kontrolory nanoda a con-leche. Formalizace nahrazuje kvantitativní odhady §2 hrubšími celočíselnými mezemi a pracuje jen se složitostí $C$, nikoli s omezenou cenou $I$.*

Doporučuji nepsat „verified by three independent kernels“. con-ron není nezávislý na con-leche (viz [TRUST §3](TRUST.md)) a lean4lean se spustit nepodařilo.
