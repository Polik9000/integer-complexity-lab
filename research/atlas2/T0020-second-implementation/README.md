# T0020 · Druhá, nezávislá implementace pokrytí a kontroly certifikátů

Zadání `…/loop/tasks/T0020.md`. Cílem je druhá implementace podle CLAUDE.md §4 („ideálně dvě nezávislé implementace“) pro
R-0327, R-0332, R-0335 a R-0336.

## Nezávislost

Kód napsal subagent v novém kontextu (stejný model) podle článků: Altman 2015 Thm 4.10, AZ2012 Def. 3.1–4.3 a Thm 4.4,
TCS 2016 Thm 4.8 a Prop. 2.14, A45 Lemma 6.1. Kód z T0015 a T0018 (`build.py`, `alg7.py` atd.) číst nesměl. Data směl
otevřít až po dopsání kódu, a to jen `covering_S34.txt`, `certs/*.json`, `t2_fixed.log` a `delta3.summary.json`. Altmanův
program nečetl ani nespouštěl. Doklad z časové osy jeho volání nástrojů: `ldp.py` zapsán 06:35, `build.py` 06:36,
`solver.py` 06:41, první otevření dat z T0015/T0018 v 06:46 (jen povolené datové soubory). Python stdlib, jeden malý
program v C (`scan.c`, výčet vůdců z tabulky).

## Konstrukce

- **Pokrytí `ldp.py`, `build.py`:** páry jsou low-defect stromy s explicitní cenou C. Všechna porovnání s $k\alpha$ jsou
  celočíselná: $D-3\log_3M<k\alpha\iff3^{D-2k}8^k<M^3$. Začíná se $S_1=\{(3,3)\}$ (AZ Prop. 5.3) a $T_\alpha=\{1,2,3\}$, krok
  podle důkazu Věty 4.10. Prořezávání P1–P6 je zdůvodněné v komentářích:
  - P1: páry $(1,1)$ a $(3,3)$ se nepoužívají jako činitelé;
  - P2: truncace na $k\alpha$ (TCS Thm 4.8);
  - P3: duplicitní stromy, ponechá se nejlevnější;
  - P4: páry se stromovou složitostí pod C nebo s kořenem, který vždy dává nevůdce;
  - P5: filtr solid čísel přes $\delta_f(0)$;
  - P6: filtr součinů.

  Prořezávání je jiné a slabší než v T0015, a proto jsou množiny větší (tabulka níže).
- **Řešitel `solver.py`:** rekurze po stromu, rovnice $f(3^e)=3^sn$ řešená přesně. Pár se přeskočí, jen když
  $C+3\log_3(n/f(1,\dots,1))>v-1$. To je korektní, protože low-defect polynomy mají v každé proměnné stupeň nejvýš 1, a tedy
  $f(3^{e})\le f(1)\,3^{\sum e}$. Díky tomu trvá kontrola sekundy místo stovek sekund. Srovnání s hrubou silou: 1 680
  případů, 0 neshod (`logs/test_solver.log`). Na 300 náhodných $n$ se všechna testovatelná pravdivá tvrzení přijala
  a všechna nepravdivá ($v=u+1$) odmítla (`logs/test_cert.log`).

| k | 20 | 30 | 34 | 40 | 43 |
|---|---:|---:|---:|---:|---:|
| $|S_k|$ zde | 430 | 10 824 | 42 653 | 358 834 | 1 135 638 |
| $|S_k|$ v T0015/T0018 | 168 | 2 749 | 8 280 | 48 966 | 129 294 |

Čas sestavení na jednom jádře: $S_{34}$ 22 s, $S_{40}$ 215 s, $S_{43}$ 1 031 s.

## Porovnání (vše bez neshody)

1. **Pokrytí proti tabulce:** pro $k=5,10,\dots,34$, 36, 38 a 40–43 reprezentuje $S_k$ efektivně každého vůdce
   $N<4\cdot10^9$ s $\delta(N)<k\alpha$ (524 523 vůdců pro $k=34$, 8 623 857 pro $k=43$) a nic s $\delta\ge k\alpha$
   (`logs/validate*.log`).
2. **$S_{34}$ proti `covering_S34.txt` (T0015), na úrovni polynomů:**
   - Všech 8 280 párů T0015 je pokryto: 6 402 jsou totožné stromy se stejnou cenou, zbytek jsou substituční instance.
   - Z 42 653 párů zde je 6 402 totožných, 31 290 substitučních instancí a 4 961 nepokrytých jedním párem. Těch 4 961 se po
     rozdělení na minimální proměnné ($x=3^0$ nebo $x\to3x$) rozpadne na kusy, z nichž každý je buď instance páru z T0015,
     nebo podle P4 nic nereprezentuje.
   - Pro $N<4\cdot10^9$ pokrývají obě množiny přesně tytéž vůdce (`logs/leadercmp34.log`).
3. **Certifikáty T0015:** všech 8 ACCEPT, při daném K i při nejmenším přípustném K (`logs/items.jsonl`).
4. **Dávka T0018:** všech 23 ACCEPT; u 8 neproveditelných se nejmenší potřebné K shoduje přesně.
5. **Úrovně 41–43 (`logs/items43.jsonl`):** ACCEPT pro 54208439, 36727331, 2671367, 1902899 (vzory z R-0336) a pro 98999,
   103319 (nejmenší Δ = 3). Totéž dala implementace T0015 v EXP-0013.
6. **Negativní kontroly** (nepravdivá tvrzení $v=u+1$, kde stačí $K\le43$) na úrovních 41, 41, 42, 42 a 43: všechna REJECT,
   s hodnotou svědka rovnou tabulkové $u$.
7. **Nejmenší Δ = 3, výběr:** kategorie pro $n<166571$ sestavené nezávisle dávají přesně tytéž počty jako T0018 (22 151
   triviálních / 102 196 certifikátů / 42 221 násobků tří / 2 vyžadující $K>40$). Výběr 5 000 + 1 000 položek: vše ACCEPT.
   Z 2 000 negativních kontrol 1 256 REJECT a zbytek vyžaduje $K>40$; 0 rozporů (`logs/d3_spot.summary`).

**Nový výsledek:** se $S_{42}$ prošlo silnější tvrzení $C_*(217697)\ge39$. S tabulkou ($L_8=39$) tedy $C_*(217697)=39$
a $K(217697)=8$. Ověření implementací T0015 je zapsáno v EXP-0013 run 4.

## Velké soubory (necommitnuté, SHA-256)

`S34.txt` (862 kB) `a95eee43…c0b168`, `S40.txt` (8,1 MB) `81f69742…20025`, `S43.txt` (27 MB) `26e7896b…37a50`,
`cmp_mine_by_theirs.jsonl` `26684ab6…089e`, `cmp_theirs_by_mine.jsonl` `f0bdd143…15e5`, `decomp34.jsonl` `22c58a3b…9e67`,
`d3_spot.jsonl` `e9632a6c…318e`. Vyrobí je `python3 build.py K` (zapíše `S_upto_K.pkl` a `SK.txt`, který potřebují
`test_solver.py`, `test_cert.py` a `run_items.py`), dále `validate.py`, `compare.py`, `decomp.py` a `delta3_spot.py`.
Proměnná `ICL_COST_BIN` ukazuje na tabulku EXP-0011.

## Štítky

Shoda dvou nezávislých implementací (independent-context AI, stejný model) posiluje R-0327, R-0332, R-0335 a R-0336.
Ty nyní mají „two independent implementations“. Podmínky zůstávají: věty z literatury (A1) a tabulka. Konstrukce pokrytí
je v obou implementacích ověřená jen pod $4\cdot10^9$, ne formálně dokázaná.

## Bod 3 zadání

`S12.txt` pro `../T0015-alg8-certificate/test_alg7.py` je doplněný. Vyrábí se příkazem `python3 build.py 12 | grep " : "`.
Test `test_S34_sample_pairs` teď čte commitnutý `covering_S34.txt`. `test_alg7.py` i `test_ldp.py` procházejí (10 testů).
