# T0059 · oponentura

Spuštěno 25. 12. 2026 po commitu a292b07 jako workflow se třemi posudky. Každý posudek měl vlastního ověřovatele, který se
snažil nálezy vyvrátit. Agenti pracovali v nezávislém kontextu se stejným modelem jako autor a do repozitáře nezapisovali,
jen do dočasného adresáře.

| posudek | úkol | výsledek | nálezy (ověřené) |
|---|---|---|---|
| reimpl | postavit $S_{k,0{,}99}$ a meze znovu z textu článku, dřív než přečte náš kód (fáze 1 je v `reimpl/phase1.md`), pak porovnat | žádná věcná chyba; stejné množiny dvojic i $C$ pro $k=2,3,4$, stejná suprema | 1 menší ($\delta(13)$), 2 poznámky; F2 ověřovatel zamítl (štítek odpovídá zvyklosti repozitáře) |
| proof | kontrola každého kroku důkazu proti doslovnému zdroji, přepočet čísel | matematika drží | 2 hlavní (věta o „druhé stavbě“ psaná dřív, než stavba existovala; Důsledek 1 bez štítku podle B-6), 6 menších, 3 poznámky; F3 ověřovatel zamítl |
| code | audit `build_cover.py`, `bound.py`, `cover_check.py`, mutační testy, kontrola v C do $4\cdot10^8$ | žádná chyba, která by zmenšila maxima nebo porušila pokrytí | 4 menší, 2 poznámky |

Úplné texty jsou v `reports/` (anglicky, jak je agenti vrátili, s cestami zkrácenými na `<scratch>` a `<repo>`).

## Co jsme opravili

- **Věta o druhé stavbě** (proof F1, hlavní). V commitu a292b07 stálo „Druhou nezávislou stavbu dodala oponentura“, ačkoli
  oponentura ještě neběžela. Šlo o chybu: tvrzení jsme napsali předem. Teď druhá implementace existuje. Je to
  `reimpl/` (kód oponentury, cesty přes proměnnou `ICL_COST_BIN`) a z repozitáře jsme ji znovu spustili pro $k=3$ a $k=4$:
  1 346 459 dvojic, $U=A=2{,}391885156051$, největší mez odříznutého listu $2{,}391885155529$.
- **Důsledek 1 a B-6** (proof F2). Rovnost v $N_4$ teď README odvozuje jen z výrazu se 122 jedničkami (certifikát
  `certificates/atlas2/ATLAS2-T0059-N4-122.json`, upravená kopie odmítnuta). $\|N_4\|=122$ má štítek `CONJECTURE` podle B-6
  a odvozuje se z části $k=3$, jak upozornil ověřovatel.
- **Štítky** (proof F3, reimpl F2). Věta 1 je teď `PROVEN` za předpokladu `LITERATURE` (L1), (L2), s výslovnou poznámkou, že
  důkazy jsme nepřepočítali. Důsledek 2 má štítek a místo „nepodmíněná“ říká „nezávislá na (A2)“.
- **Deduplikace a $\delta_{\min}\ge0$** (proof F4, F5). Obojí je teď v README (krok 2 a 3) i v docstringu `build_cover.py`.
  Do (L1) jsme přidali Prop. 4.2 a 4.5.
- **Neprořezaná stavba** (proof F6, code F3, reimpl F4). Přibyl přepínač `--no-prune`. Pro $k=2,3,4$ dává bajt po bajtu
  stejný výsledek (k=4: 7 879 029 dvojic na úrovni 4, 207 s). Řez v cyklu součinů zůstává a jeho bezpečnost je zdůvodněná
  a hlídaná assertem.
- **Pokrytí** (code F1, F2, F4). `cover_check.py` zahrnuje $n=1$. Výsledky pro $k=2,3,4$ jsou v `out/`: 970, 22 855 a
  290 338 vůdců, nikdo nechybí. Slepá místa (prvky $T_\alpha$, prvek 244, $b=6$) kontroluje nový
  `tests/test_t0059_cover_sets.py` druhým výpočtem z definic. Kontrolu oponentury v C (`code/ccheck.c`, `code/dump.py`)
  přikládáme.
- **Drobnosti:** $\delta(13)=0{,}9958$ (reimpl F1), oprava `\rfloor` (proof F7), „Lemma R“ → „Krok 4“ v Lean souboru (proof F9),
  zdroj maxima tabulky do $4\cdot10^9$ a štítek u rodiny $N_k$ (proof F10, teď Tvrzení 3), formulace odhadu pro $k=5$
  (proof F11), přísný test pro dosaženou hodnotu v `bound.py` (proof F12, code F5; výstupy pro $k=2,3,4$ beze změny) a
  popis rozvoje polynomu jako stejného algoritmu jako `ldp.t_poly` (code F6).
- **Záznamy** (proof F8): RESULTS, RESEARCH_LOG, H-0010, RQ-14 a BIBLIOGRAPHY, včetně neúspěšného běhu $k=5$ pro $\alpha=0{,}99$.

## Soubory

- `reports/reimpl.md`, `reports/proof.md`, `reports/code.md`: posudky s verdikty ověřovatelů.
- `reimpl/`: druhá implementace (`basics.py`, `cover.py`, `bnb.py`, `verify.py`, `compare.py`, `dpcheck.py`, `tablecheck.py`)
  a záznam fáze 1. Spouští se z prázdného adresáře:
  `ICL_COST_BIN=/path/to/cost.bin PYTHONPATH=<tento adresář> python3 cover.py 4 litcut`, pak `bnb.py 4 litcut` a
  `verify.py 4 litcut 1e-10`. `compare.py` porovnává s `repo_S{2,3,4}.txt` (výstupy `build_cover.py`), potřebuje k tomu
  `S{2,3,4}_litcut.pkl`.
- `code/ccheck.c`, `code/dump.py`: kontrola pokrytí v C (`gcc -O2 -o ccheck ccheck.c -lm`;
  `python3 dump.py S4.txt 400000000 p4`; `./ccheck cost.bin p4 400000000 3.96`).
- `code/bc_mut.py`: kopie starší verze `build_cover.py` s mutacemi přes proměnné prostředí `DROPB`, `DROPT`, `KEEPT`, `DROPS`,
  pro mutační testy kontroly pokrytí.
