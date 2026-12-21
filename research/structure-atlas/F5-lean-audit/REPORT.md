# F5 · Nezávislý posudek formalizace věty E v Lean 4

**Předmět:** PR #29, head `3d8bf168b33fd57cdf6f79aa94b84076b9866d49` (větev `research/structure-atlas-f3-lean`, báze `main` `3a50dea`). Podle `git ls-remote` ukazoval `refs/pull/29/head` po celou dobu auditu na tento commit.
**Vzor:** věta E v `PROOF.md` z PR #27, revize `6dfb0af`.
**Datum:** 21. 12. 2026 · **Větev auditu:** `research/structure-atlas-f5-lean-audit` · Formalizace ani rukopis nebyly změněny.

## Verdikt

**PŘIJMOUT.** Formalizace dokazuje větu E v plném znění: hlavní klauzuli s pevnou rodinou, nutnost i nekonečnost. Definice složitosti je skutečné minimum počtu jedniček a důkaz nepoužívá nic mimo tři standardní axiomy Leanu. Vše jsem nezávisle reprodukoval z čisté kopie. Žádný nález nevyžaduje změnu formalizace. Doporučení se týkají kontrolního protokolu a formulací v dokumentaci a budoucím článku (F5-01 až F5-07).

## Odpovědi na body zadání

| # | Otázka | Odpověď | Podrobně |
|---|---|---|---|
| 1 | Odpovídá formální věta matematické větě E? | **Ano, přesně**, ve všech třech částech. Ověřeno vlastním zněním `TargetE` (jen `Init`) dokázaným z vět PR #29 | [STATEMENT](STATEMENT.md) |
| 2 | Odpovídá definice složitosti skutečnému minimu? | **Ano.** `IsCx n c ↔ C n = c` pro `n > 0` s nezávislou syntaxí formulí. `C 0 = 0` je jen totalizace a nikde se nepoužije | [STATEMENT §2](STATEMENT.md) |
| 3 | Kvantifikátory, předpoklady, nezávislost parametrů, stabilní konec, neprázdnost | **V pořádku.** ∀d ∃a b k₀ ∀k≥k₀ ∀j≥1. `d 0` volné. Past `j = 0` obejita. Obory neprázdné (`TargetCx`). Obsah prokázán odvozenými větami a vyvrácením posunuté varianty | [STATEMENT §3](STATEMENT.md) |
| 4 | Skryté axiomy, `sorry`, `admit`, nebezpečné konstrukce | **Žádné.** Jen `propext`, `Classical.choice`, `Quot.sound`. Sken bez komentářů přes celý uzávěr 17 souborů našel jen `deriving Repr`. Negativní testy zachyceny | [TRUST §1](TRUST.md) |
| 5 | Čisté nezávislé sestavení, kontrola axiomů, reprodukce | **Ano.** `git archive` → 25 úloh bez varování, `leanchecker --fresh`, deterministický export. Skript autorů prošel na kopii s identickými čísly | [TRUST §2](TRUST.md), [REPRODUCE](REPRODUCE.md) |
| 6 | Odlišnosti analytického a formálního důkazu | 15 položek. Žádná se nedotýká výroku E. Analytické odhady §2–§3 jsou nahrazeny hrubšími a gramatika $I$ chybí | [DIFFERENCES](DIFFERENCES.md) |
| 7 | Co lze označit jako formálně ověřené | věta E (3 části), věta A **pro $C$** kvalitativně, §5, (4), §9, identity §1. **Ne:** gramatika $I$, ostré konstanty $M,T,B,V$, explicitní práh, klasifikace $s=C$ | [SCOPE](SCOPE.md) |
| 8 | Nezávislost a omezení externích ověřovačů | nezávislé na jádru Leanu jsou dvě linie: nanoda a con-leche (con-ron není nezávislý na con-leche). Všechny sdílí exportér a distribuci. `leanchecker` není externí. lean4lean nefunguje. Žádný kontrolor neověřuje význam výroku | [TRUST §3](TRUST.md) |

## Co jsem udělal jinak než F3 (nezávislost auditu)

1. **Vlastní výrok.** `Target.lean` (76 řádků, jen `Init`) s vlastní syntaxí `Fm` a celočíselnými poklesy. Most `Meaning.lean` používá jen výroky šesti vět (pěti z PR #29 a `Expr.eval_pos` z `Basic.lean`). Tím je význam výroku nezávislý na případných instancích, notacích či makrech v auditovaném kódu.
2. **Vlastní čtení exportu.** `f5_scan.py` nesdílí kód s `lean-cert/scripts/scan_export.py`. Rekonstruuje uzávěr, axiomy a výrok ze surového ndjson a počítá strukturální otisk výroku invariantní vůči přejmenování proměnných.
3. **Nezávislý tisk výroku** tiskárnou nanody, s explicitní kontrolou typů (`HSub` nad `Int`).
4. **Testy schopnosti odmítnout.** Sedm mutací exportu, čtyři negativní zdroje a pět variant výroku. U každého kontroloru je doloženo, co odmítne a co ne. Bez toho by „kontrolor přijal“ nic neznamenalo.
5. **Reprodukce místo převzetí.** Každé číslo z F3 (axiomy, 42/42, hash exportu, počty deklarací) jsem získal vlastním během. Tvrzení F3 o lean4lean a o hlášce nanody jsem prověřil a upřesnil.

## Nálezy

Žádný nález není blokující. Závažnost: **D** drobný (doporučená úprava), **I** informativní.

| ID | Záv. | Nález | Doporučení |
|---|---|---|---|
| F5-01 | D | **Výrok není svázán s exportem.** Otisky v `AxiomCheck` (včetně `TheoremE#3581…`) se kontrolují v prostředí Leanu, ne v exportu, který čtou nanoda a con-leche. Že externí kontrolor přijal *tentýž* výrok, plyne jen nepřímo (tytéž `.olean`). Test `Vacuous` ukazuje, že externí kontroloři přijmou i výrok zaměněný za `True`. | připnout strukturální otisk výroku přímo v exportu (jako `f5_scan --pin`) a vytisknout výrok tiskárnou nanody |
| F5-02 | D | **Zdrojový sken F3 je úzký.** `check-atlas.sh` prohledává jen `Atlas/*.lean` a sedm slov, bez `Basic.lean` a `PoC/Selfridge.lean` z uzávěru a bez konstrukcí měnících význam (`instance`, `notation`, `macro`, `set_option`, `attribute`, `#eval`). Grep navíc nerozlišuje komentáře. Rozšířený sken F5 nic nenašel kromě `deriving Repr`. | převzít sken bez komentářů přes celý modulový uzávěr |
| F5-03 | D | **`leanchecker` není externí ověřovač.** Komentář ve skriptu ho nazývá „standalone checker“, ale vlastní docstring nástroje říká *„not an external verifier, simply a tool to detect environment hacking“*. F3 `AXIOMS.md` to správně uvádí („Stále se používá jádro Leanu“). | sjednotit formulaci, nepočítat jej mezi nezávislé kontroly |
| F5-04 | D | **Nezávislost kontrolorů je v F3 popsána příliš obecně.** con-leche a nanoda sdílí exportér a distribuci. con-ron (F3 nepoužil) je jen jinou implementací návrhu con-leche. Meta-věty con-leche jsou tvrzení z `--help`, nikým v projektu neověřená (`UNVERIFIED`). | v článku psát „two independent checkers (nanoda, con-leche)“, ne „three kernels“, viz [SCOPE](SCOPE.md) |
| F5-05 | I | **Hláška nanody `Unable to print axioms`** je chyba tiskárny při prázdném `pp_declars`. S konfigurovaným tiskem nanoda vytiskne axiomy i výrok bez chyby. F3 ji správně neinterpretuje jako chybu kontroly, ale příčinu neuvádí. | využít tisk nanody pro nezávislé čtení výroku |
| F5-06 | I | **Počty 3 918 / 3 606** se liší jednotkou: nanoda počítá konstanty (induktivní blok jako typy + konstruktory + rekursory), con-leche záznamy. Ověřeno vlastním sčítáním (u exportu F5: 3 637 = 3 337 − 128 + 428). | uvést v dokumentaci |
| F5-07 | I | **Formulace věty A ve F3 REPORT** („věta A“) platí jen pro $C$, kvalitativně, bez explicitního prahu a bez vzorce pro $P_*$ s $V$. F3 REMAINING to uvádí, tabulka v REPORT jen zkratkovitě („pro běžnou složitost“). | v článku psát „Theorem A for $C$ (existence of the threshold)“ |
| F5-08 | I | `native_decide` se v Lean 4.35 projeví pomocným axiomem `…_native.native_decide.ax_1_1`, ne jménem `Lean.ofReduceBool`. Whitelist axiomů (F3 i F5) jej zachytí, hledání jména by ho minulo. | ponechat whitelist, nespoléhat na jména |
| F5-09 | I | Odmítnutí mají různé podoby: nanoda panikou (exit 101), con-leche/con-ron `declined` (exit 2) u nestandardních axiomů a `sorryAx`. „Declined“ není vyvrácení, jen odmítnutí rozhodnout. | v protokolech testovat jen nenulový kód (F3 tak činí) |
| F5-10 | I | lean4lean z distribuce neumí číst `.olean` Leanu 4.35 (ani vlastní `Lake/*.olean`) a nemá režim `--from-export`. Potvrzuje F3. | necitovat jako použitý kontrolor |
| F5-11 | I | Kódování F3 `d : ℕ → ℕ` s aditivní rovnicí je správné, ale nezápornost skutečných poklesů je vidět až přes `actual`. Znění F5 v ℤ (`TargetE`) ji má explicitně. | pro článek citovat celočíselné znění |
| F5-12 | I | `fixed_family` a `insertion` jsou formálně silnější/obecnější, než rukopis žádá (`0 < k₀`. (4) s libovolným `B`, `S ≤ 3B`, a s $s(a)$ místo $W$). | lze zmínit jako zesílení |

## Co tento audit neověřuje

- Korektnost jádra Leanu, exportéru a kontrolorů samotných (jen jejich schopnost odmítnout konkrétní vady). Zdroje kontrolorů nejsou v distribuci.
- Analytický rukopis řádek po řádku. To je předmětem F1 (PR #28).
- Dodavatelský řetězec nad rámec SHA-256 binárek z jediného tarballu. Jiná distribuce ani jiný stroj nebyly použity.
- Lidské čtení zůstává nezbytné pro 76 řádků `Target.lean` (resp. F3 `Spec.lean` a `Basic.lean`). Žádný stroj neověřuje, že formální výrok je ta věta, kterou chceme.

## Statusy podle CLAUDE.md §4

| Tvrzení | Status |
|---|---|
| Věta E (všechny tři části), znění `F5Audit.TargetE` / F3 `fixed_family` + `necessary`/`actual` + `characterization` | `FORMALLY VERIFIED` po sloučení PR #29 (do té doby „formálně ověřeno v revizi `3d8bf16`“). Doplňkově `COMPUTATIONALLY VERIFIED` přijetím exportu nanoda a con-leche |
| F3 `C` = skutečná složitost pro `n > 0` | `FORMALLY VERIFIED` (F5 `isCx_iff`, tatáž podmínka) |
| Další výsledky dle [SCOPE](SCOPE.md) | `FORMALLY VERIFIED` v uvedeném Lean znění |
| Meta-věty con-leche/con-ron | `UNVERIFIED` (tvrzení nástroje) |
| Analytická lemmata §2–§3 v ostrém znění, gramatika $I$ | beze změny (`PROVEN` analyticky podle F1, nikoli formálně) |

## Dokumenty a artefakty

- [STATEMENT](STATEMENT.md) — body 1–3
- [TRUST](TRUST.md) — body 4, 5, 8 a regresní testy
- [DIFFERENCES](DIFFERENCES.md) — bod 6
- [SCOPE](SCOPE.md) — bod 7 a navržené znění pro článek
- [REPRODUCE](REPRODUCE.md) — reprodukční protokol, [log posledního běhu](logs/run-f5.log)
- Lean: [`audit/`](audit/) (`Target`, `Meaning`, `Content`, `Sharp`, `negative/`)
- Skripty: [`scripts/`](scripts/) (`run-f5.sh`, `f5_scan.py`, `lean_tokens.py`, `mutate_export.py`, `check_mutants.sh`). Jednotkové testy: [`tests/test_f5_audit_tools.py`](../../../tests/test_f5_audit_tools.py)
