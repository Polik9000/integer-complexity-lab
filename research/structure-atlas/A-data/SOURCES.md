# Prameny a jejich použití

Kontrola k 20. 12. 2026. Identitu určuje revize nebo verze uvedená zde a otisky
v [inputs.json](inputs.json). Rozsah přepočtu uvádějí [report](REPORT.md)
a [pokrytí](COVERAGE.md). `LITERATURE` zde označuje převzatý výrok i tehdy,
když jsme zkontrolovali jeho znění. Konečné lokální kontroly mají vlastní status.

## Repozitář

Výchozí [main](https://github.com/Polik9000/integer-complexity-lab/tree/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8)
má SHA `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. Při vstupní inventuře byly
PR 1–12 sloučené, 13–20 otevřené. Níže jsou konkrétní samostatné snímky.
PR nebylo třeba slučovat. Pro výpočet jsou z dalších větví potřeba jen 13 a 15,
a to při obnově dokladů. Odkazy v tabulce vedou do neměnných stromů.

| PR | Revize | Co patří do inventury |
|---|---|---|
| 13 | [536c5ddab793c271b338a2e0a3aad023664e9319](https://github.com/Polik9000/integer-complexity-lab/tree/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank) | EXP-0009, generátor, druhý ověřovač, 11 horních JSON, protokoly `old`, `rank`, `fermat`, `cover-{a,b,f}`, `structures.json`. |
| 14 | [5209806eee480e0d86f4a0b855612caebd8df7e5](https://github.com/Polik9000/integer-complexity-lab/tree/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature) | Literatura a konstrukční odhady. |
| 15 | [8bdfa203a14f51c1e2320ca29714ac12f4453423](https://github.com/Polik9000/integer-complexity-lab/tree/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions) | Z `early.json` čerpáme 20 výrazů. `checked.json`, `projection.json` a `summary.json` popisují konstrukce a kontroly. |
| 16 | [8554515335f5cca3c240f685e500edfce37fe4ac](https://github.com/Polik9000/integer-complexity-lab/tree/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee) | Oponentura a malé konstrukční testy. |
| 17 | [62d59f0ca8ad8e1309e49e47d6f2b5e417a49604](https://github.com/Polik9000/integer-complexity-lab/tree/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604/research/sparse-exponents/E-synthesis) | Syntéza, přehled tvrzení a ověřovač. |
| 18 | [37443ea0081981b8ca0da8f75f552d6c7bb72b74](https://github.com/Polik9000/integer-complexity-lab/tree/37443ea0081981b8ca0da8f75f552d6c7bb72b74/research/sparse-exponents/F-d1-audit) | Kontrola nerovností pro číslicovou konstrukci. |
| 19 | [9edd72d4a732219da6d35b44003027412c3e71e7](https://github.com/Polik9000/integer-complexity-lab/tree/9edd72d4a732219da6d35b44003027412c3e71e7/research/sparse-exponents/G-priority-review) | Priorita, konečné kontroly nákladů konstrukcí. |
| 20 | [84f51d136e502f2efa60099ff1bc3a503fc63273](https://github.com/Polik9000/integer-complexity-lab/tree/84f51d136e502f2efa60099ff1bc3a503fc63273/papers/mersenne-binary-weight) | Původní H, rukopis, `trees.py` a podklady pro recenzenty. |
| 20, později | [0f276e0eabd538b04821437118bcf3e26bb43d51](https://github.com/Polik9000/integer-complexity-lab/compare/84f51d136e502f2efa60099ff1bc3a503fc63273...0f276e0eabd538b04821437118bcf3e26bb43d51) | Dva nové commity. Kontrola seznamu změn a rozdílu `trees.py`, včetně explicitních kontrol přenosu zbytků. Žádný vstup atlasu se nezměnil. |

Minimum uvnitř určitého způsobu zápisu exponentu, cena bloku, skóre potenciálu
ani horní odhad nejsou obecné minimum stromu. Z těchto prací nepřebíráme
žádný dolní certifikát pro `C_exact` kromě samostatně přehrané metody z PR 13.
Neproběhla oponentura nebo sestavení článku H.

- [Přesná tabulka](../../../algorithms/exact_table.py), [C generátor](../../../algorithms/c/complexity_table.c),
  [parser](../../../algorithms/expression.py), [podmíněný důkaz](../../proof-exact-search.md),
  [pravidla](../../../CLAUDE.md), [výsledky a historie](../../../RESULTS.md).
- [EXP-0001](../../../experiments/EXP-0001-m61-benchmark-reproduction/),
  [EXP-0002](../../../experiments/EXP-0002-exact-mersenne-pilot/),
  [EXP-0003](../../../experiments/EXP-0003-independent-verification/),
  [EXP-0004](../../EXP-0004-independent-proof-audit/),
  [EXP-0005](../../../experiments/EXP-0005-checker-hardening/),
  [EXP-0006](../../EXP-0006-kernel-only-m61/),
  [EXP-0007](../../EXP-0007-kpilot-hardening/),
  [EXP-0008](../../../experiments/EXP-0008-mersenne-k62plus/),
  [RP-0002](../../../review-packages/RP-0002-mersenne-k62-69/).
- [Kontrola horních mezí](../../../certificates/verify.py),
  [v2](../../../certificates/lower/check_lower.py),
  [strict](../../EXP-0004-independent-proof-audit/tools/check_lower_strict.py),
  [Cover](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/certificates/lower/check_cover.py).
  [Hlavní Lean](../../../lean/) a [Lean pro dolní meze](../../../lean-cert/).
  [Licence repozitáře](../../../README.md#license) uvádí MIT pro kód a CC BY 4.0
  pro dokumentaci a výzkumné poznámky. Pro samostatné datové sady zde
  nedovozujeme další licenci. Externí materiály si zachovávají vlastní podmínky.
  Původní příspěvky z tabule zůstaly v původním umístění.

## Srovnání mimo projekt

| Pramen | Převzatelný údaj a skutečná kontrola |
|---|---|
| [OEIS A005245](https://oeis.org/A005245/internal), M. F. Hasler, [b-file](https://oeis.org/A005245/b005245.txt) | Stránka uvádí rozsah 1–10 000. Z dostupného textového výřezu jsme získali **souvislých 1 318 dvojic od 1**. Shoda 1 318/1 318 s lokálním DP. Žádné extrapolace. Stránka uvádí také programy, původ konkrétních bajtů souboru z jednoho z nich nedokládáme. [Podmínky OEIS](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement) zahrnují CC BY-SA 4.0. Výřez se dál nešíří, `sample.csv` pochází z vlastního výpočtu. |
| [Experimental Mathematics at UL-IMCS](https://expmath.lumii.lv/wiki/index.php/Integer_Complexity) | Wiki připisuje Jānisu Iraidsovi výpočet do $10^{12}$ a uvádí interaktivní přístup. Kontrola veřejného textu a prvního příkladu pro prvočísla v oddílu o nejlepších výrazech. Úplný soubor, algoritmus dané služby, její dostupnost pro dávky a oprávnění k redistribuci celé databáze jsme neověřili. Počet importovaných řádků ze služby je 0. |
| J. Iraids, K. Balodis, J. Čerņenoks, M. Opmanis, R. Opmanis, K. Podnieks, [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/pdf/1203.6462) | `LITERATURE`. Oddíl 4 popisuje tabulkový výpočet s prioritními frontami. V oddílu 5.3 tabulka 3 uvádí přebytek $C(2^k-1)-2k$. Zkontrolováno všech 39 polí včetně $k=1$. Dále důsledek 2 a pozorování 2. Kontrola výroku o výjimce v nule viz [report](REPORT.md). |
| H. Altman, J. Zelinsky, [Numbers with Integer Complexity Close to the Lower Bound](https://arxiv.org/pdf/1207.4841) | `LITERATURE`, věta 1.6 a definice 2.3. `wide.near_lower` omezuje sedm rodin na konečný interval. Shoda množiny a cen v tomto intervalu je samostatná kontrola. |
| H. Altman, [Integer Complexity: Algorithms and Computational Results](https://arxiv.org/pdf/1606.03635) | `LITERATURE`, věta 1.6 a závěr důkazu. $C(2^a3^b)=2a+3b$ pro celá $0\le a\le48$, $b\ge0$, $a+b>0$. Zde nové porovnání 280 případů v rozsahu tabulky. |
| V. Wang, [A counterexample to the prime conjecture of expressing numbers using just ones](https://doi.org/10.1016/j.jnt.2012.08.003), J. Number Theory 133(2), 2013, 391–397 | Autorka **Venecia Wang** dle [bibliografického indexu, položka 629](https://ftp.math.utah.edu/pub/tex/bib/jnumbertheory2010.pdf#page=140) a záznamu OEIS. Plný text přes DOI nebyl dostupný. Přesné tvrzení o prvním prvočísle testujeme podle wiki a R-0101 vlastním sítem. Nevyvozujeme z metadat prioritu ani znění důkazu v článku. |
| Q. He, [Improved Algorithms for Integer Complexity](https://arxiv.org/pdf/2308.10301), věta 8, [implementace](https://github.com/hqztrue/integer_complexity#license) | Algoritmus pro jedno číslo. README uvádí GNU GPL. Využity historické protokoly EXP-0003 a EXP-0008. Běh externího C++ řešiče jsme neopakovali a jeho kód nepřebíráme. |
| [kcordwel/Integer-Complexity](https://github.com/kcordwel/Integer-Complexity) | README uvádí kód k práci o algoritmech. Z kontrolovaného přehledu a kořene repozitáře se nepodařilo doložit licenci či získat verzovanou souvislou tabulku k importu. |

Z literatury přebíráme vzorce a srovnávací údaje, nikoli cizí soubory.
Ceny v atlasu pocházejí z lokálního výpočtu nebo z popsaných dvojic certifikátů.
Žádný údaj o dostupnosti velké tabulky nenahrazuje její kontrolu.
