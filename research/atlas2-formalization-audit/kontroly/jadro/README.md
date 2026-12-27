# Kontrola důkazových termů nezávislými jádry

Tady je kontrola, že důkazové termy PR #34 a nezávislé formulace v [`../../lean-audit`](../../lean-audit) přijmou
i jiné typové kontroly než jádro Lean 4. Ke každé kontrole patří negativní kontrola. Pozměněný export musí být
odmítnut.

Vše proběhlo 2026-12-26/27 na stroji se 4 jádry (Intel Xeon @ 2,30 GHz, 15 GB RAM, Linux 6.18.44) s
Lean 4.35.0 (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`).

## Nástroje

| Nástroj | Původ | Verze |
|---|---|---|
| `lean4export` | přeloženo ze zdrojů (`run.sh setup`) | tag v4.35.0 = `5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`, formát NDJSON 3.1.0 |
| `nanoda_lib` (Rust) | přeloženo ze zdrojů | `7aa17cf6d5aca6a298db935f5a317076db2d1e25` (crate 0.4.33) |
| `lean4lean` (Lean, režim `--import`) | přeloženo ze zdrojů | větev arena-v4.35.0 = `396a638ba1c05439045caaefbb57d329840835bc` |
| `con-ron` (Rust, arénová implementace) | binárka z distribuce toolchainu v4.35.0 | dle toolchainu |
| `con-leche` (`--verified`) | binárka z distribuce toolchainu v4.35.0 | dle toolchainu |

`nanoda_lib` a `lean4lean` jsou samostatné implementace jádra, nesdílejí kód s jádrem Lean (C++). `con-ron` a
`con-leche` jsou součástí distribuce toolchainu. Jejich nezávislost na jádru Lean jsem nezkoumal, beru je jen jako
další, ne jako rozhodující svědky.

`run.sh setup` naklonuje připnuté revize a přeloží je (88,5 s). Ověří, že `lean4lean` používá týž `lean4export`.

## Postup

```bash
K=research/atlas2-formalization-audit/kontroly/jadro
TOOLS=<adresář nástrojů> bash $K/run.sh setup
# PR #34 (sestavená nedotčená kopie z git archive afaa260), 15 cílů:
TOOLS=... OUT=<výstup> bash $K/run.sh check --negative <kopie>/lean-real \
  AtlasReal,IntegerComplexity.Atlas2.Exponential.Regression \
  IntegerComplexity.Atlas.Exponential.{R0399,continuous_lower,attained_max,real_R,real_witnesses,theorem_R,exponential_family,upper_integer,upper_real,upper_pointwise,upper_ceil,envelope_bound,final_step_chain,N_recurrence,Z_recurrence}
# nezávislá formulace, 21 připnutých vět (první je cílem negativních kontrol):
TOOLS=... OUT=<výstup> bash $K/run.sh check --negative research/atlas2-formalization-audit/lean-audit AtlasAudit \
  AtlasAudit.main_lower <zbylých 20 jmen z lean-audit/scripts/Pinned.lean>
TOOLS=... bash $K/run.sh selftest
# binárky z toolchainu na týchž exportech:
con-ron --jobs=2 <export.ndjson>; con-leche --jobs=2 <export.ndjson>
```

`run.sh check`:

1. vyexportuje cíle se všemi závislostmi;
2. vlastním parserem (`nastroje/ndjson_summary.py`) ověří, že export obsahuje všechny cíle a jen axiomy
   `propext`, `Classical.choice`, `Quot.sound`;
3. nechá export zkontrolovat `nanoda_lib` (seznam povolených axiomů, neznámý axiom je tvrdá chyba) a `lean4lean`.

S `--negative` vyexportuje první cíl samostatně, takže je posledním řádkem souboru. `nastroje/tamper.py` z něj
vyrobí pozměněné, ale syntakticky platné kopie:

- `value`: důkaz nahrazený `Sort 0`;
- `lit`: číselný literál v typu změněný o 1, např. $9\to10$ v předpokladu $9\le D$;
- `swap`: prohozené argumenty `LE.le` v typu.

Obě jádra je musí odmítnout. Exporty mají desítky MB a do repozitáře se nedávají. Velikosti a SHA-256 jsou ve
výstupech.

## Výsledky

| Export | Deklarací | `nanoda_lib` | `lean4lean` | `con-ron` | `con-leche` |
|---|---|---|---|---|---|
| PR #34, 15 cílů (89 MB, sha256 `975ff307…`) | 18 600 | přijato, 14 s | přijato (17 357), 33 s | přijato (17 360), 6 s | přijato (17 360), 9 s |
| audit, 21 vět (91 MB, sha256 `d013cde3…`) | 19 009 | přijato, 4 s | přijato (17 759), 19 s | přijato (17 762), 4 s | přijato (17 762), 9 s |

Počty v závorkách jsou deklarace, které daný nástroj sám hlásí. Nezahrnuje do nich zabudované kvocienty a podobně.

Negativní kontroly:

| Pozměněný export | `nanoda_lib` | `lean4lean` | `con-ron` | `con-leche` |
|---|---|---|---|---|
| PR #34 `R0399`: `value`, `lit` (9→10), `swap` | odmítnuto (exit 101) ×3 | odmítnuto (exit 1) ×3 | odmítnuto (exit 1) ×3 | odmítnuto (exit 1) ×3 |
| audit `main_lower`: `value`, `lit` (9→10), `swap` | odmítnuto ×3 | odmítnuto ×3 | odmítnuto ×3 | odmítnuto ×3 |
| audit `cx_eq_C`: `value` (bez literálu `Nat` v typu) | odmítnuto | odmítnuto | — | — |
| nepozměněný základ (`base`) | přijato | přijato | přijato | přijato |

`selftest` (`kontrola-skiptc/`) zkouší samotné nástroje:

- Věta `SkipTC.bad : False` s důkazem `True.intro` přidaná s `debug.skipKernelTC` a věta `SkipTC.uses_bad`, která
  na ní stojí, mají podle `#print axioms` „žádné axiomy“. Odmítne je `leanchecker`, `nanoda_lib` (exit 101) i
  `lean4lean` (exit 1).
- Vlastní axiom a `sorryAx` v exportu zachytí skript i `nanoda_lib` („unpermitted axiom“). `lean4lean --import`
  axiomy nefiltruje. Proto se kontrola axiomů dělá vždy i ve skriptu a v `nanoda_lib`.

Výstupy jsou ve [`vystupy/`](vystupy/): `pr34-check-sh.txt` (plná kontrola `lean-real/scripts/check.sh` v čisté
kopii PR #34, exit 0, 60 s), `pr34-run.txt`, `audit-run.txt`, `audit-run-cx_eq_C.txt`, `selftest.txt`,
`con-checkers.txt` a `setup.txt`. Cesty k dočasným adresářům jsou nahrazeny `$SCRATCH` a `$REPO`.

## Závěr a status

Důkazové termy všech hlavních vět PR #34 (`R0399`, `continuous_lower`, `attained_max`, `real_R`, `theorem_R`,
`exponential_family`, `upper_integer`, `upper_real`, `upper_pointwise`, …) a 21 připnutých vět nezávislé formulace
přijaly čtyři typové kontroly mimo jádro Lean. V uzávěru jsou jen tři standardní axiomy. Všechny pozměněné exporty
byly odmítnuty. To podporuje status `FORMALLY VERIFIED` z CLAUDE.md §4 nad rámec požadovaného minima (sestavení bez
`sorry` a záznam `#print axioms`).

Meze kontroly:

- Kontroluje se export z `.olean` souborů vytvořených Leanem. Chybu elaborátoru, která by změnila **znění** věty,
  externí jádro nepozná. Proti tomu stojí připnutá znění (`lean-audit/scripts/Pinned.lean`, `lean-real/scripts/Targets.lean`).
- Externí jádra důvěřují definicím v exportu. Shodu definic se zadáním řeší `lean-audit` (vlastní definice z Mathlib
  a dokázaná ekvivalence).
- Rozšíření `Nat` a `String` (GMP literály) jsou v `nanoda_lib` zapnuta (`nat_extension`, `string_extension`), stejně
  jako v jádru Lean.
