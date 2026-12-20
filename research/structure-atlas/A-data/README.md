# Atlas celočíselné složitosti · A

[Zjištění](REPORT.md) · [Přesné pokrytí](COVERAGE.md) · [Definice a důkaz úplnosti](SCHEMA.md) · [Manifest](MANIFEST.json) · [Prameny](SOURCES.md)

**Po oponentuře B** platí [omezení analytického použití a postup ověření oprav](AUDIT-RESPONSE.md).
Původní auditované vydání má revizi
[`70d0c62`](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data).
Tato verze nástrojů kontroluje stejné datové otisky. Pro nezávisle potvrzená
řídká minima použij výběr 606 záznamů podle [rozhodnutí B](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/AUDITED-RANGES.md).

Pro jedno $n$ vrací atlas cenu, jeden výraz, doložené optimální kořeny, vlastnosti a původ dokladu.
V tabulce [sample.csv](sample.csv) je prvních 100 čísel včetně výrazů a všech kořenů.
[sparse.csv](sparse.csv) je index řídkých případů. [wide-sample.jsonl](wide-sample.jsonl)
obsahuje tři dotazy nad rozsáhlou tabulkou. Klíče čísel včetně operandů načítej jako text.

## Nejdřív vyber rozsah

| Potřeba | Co vyrobit | Velikost hlavních souborů |
|---|---|---:|
| Malý pilot | SQLite pro 10 000 a ceny | 2 504 465 B |
| Všechny kořeny, faktorizace a odvozené veličiny | SQLite pro 1 000 000 a ceny | 301 163 073 B |
| Jen ceny a čtyři příznaky v celé tabulce | Kompaktní vrstva pro 400 000 000 | 800 000 002 B |
| Řídká data včetně velkých čísel | Pilot s `--archive` | jednotky MB |
| Nová kontrola dolních mezí | Samostatné soubory v `proofs/` | rezerva 250 MB |

Příkazy se spouštějí v kořeni repozitáře na revizi tohoto PR. Vyžadují
64bitový Linux, Python ≥3.10 se SQLite, GCC s `unsigned __int128` a pro testy
pytest. Bez externích výpočetních služeb. Referenční verze jsou v manifestu.
Jednotlivé adresáře výstupu musejí být nové. Pro celý níže uvedený postup počítej
s alespoň 2 GB volného místa mimo checkouty. Každý krok je jednovláknový.
Pracovní soubory ukládej mimo Git. Například na samostatný lokální svazek
s kontrolním součtem u každého objektu. Binární pole lze číst přes `mmap`.

## Před prvním dotazem

Pracuj s důvěryhodným checkoutem a uzavřenou kopií dat, kterou od kontroly
do posledního čtení nikdo nemění. Adresář musí nést jméno běhu z manifestu.
Nejprve ověř samotné vydání a po sestavení předej `release.py` i adresář
s daty. To platí i pro přímé SQL a vlastní čtečky nad `mmap`.

```bash
set -eu
A=research/structure-atlas/A-data
WORK=$(mktemp -d)
export A WORK
export LC_ALL=C.UTF-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 1950000
python3 "$A/release.py"
python3 "$A/atlas.py" build "$WORK/p1" --limit 10000
python3 "$A/release.py" "$WORK/p1"
python3 "$A/atlas.py" check "$WORK/p1"
python3 "$A/atlas.py" query "$WORK/p1" 10
python3 "$A/atlas.py" csv "$WORK/p1" --size 100 > "$WORK/sample.csv"
cmp "$A/sample.csv" "$WORK/sample.csv"
```

`build` spustí původní C generátor, sestaví databázi, uzavře ji a projde ji
celou znovu jen pro čtení. Dokončený adresář obsahuje `run.json`.
`check` porovná rozsah, režim archivu a seed s parametry běhu, cenovým
polem a metadaty databáze. Projde obsah i definice tabulek a obou pohledů.
Příkazy pro čtení znovu ověří deklarované parametry a SHA-256 všech
datových souborů vůči původnímu manifestu. Samotné přepsání `run.json`
nestačí. Časy, RSS a verze SQLite popisují prostředí konkrétního běhu.

Vlastní rozsahy a sestavy s jinou knihovnou SQLite či jiným zaokrouhlením
mohou mít odlišné bajty. Pro samostatnou logickou kontrolu takové databáze
zvol nové jméno mimo seznam běhů, například `vlastni`, a přidej `--local`
k `atlas.py check`, `query`, `csv` nebo `compare`. Každé takové čtení
projde celou databázi. Výstup nemá identitu auditovaného vydání. Pro názvy
z manifestu se kontrola shody vynucuje i s `--local`.

## Reprodukce dalších hustých tabulek

```bash
python3 "$A/atlas.py" build "$WORK/p2" --limit 10000
cmp "$WORK/p1/atlas.sqlite" "$WORK/p2/atlas.sqlite"
cmp "$WORK/p1/cost.bin" "$WORK/p2/cost.bin"
python3 "$A/atlas.py" build "$WORK/100k" --limit 100000
python3 "$A/atlas.py" build "$WORK/1m" --limit 1000000
python3 "$A/release.py" "$WORK/p1" "$WORK/p2" "$WORK/100k" "$WORK/1m"
```

Příklad dotazů v SQLite nad `1m/atlas.sqlite`. Číslo 10 má cenu 7 a oba typy
kořenů. U 11 se kromě $1+10$ musí vrátit i $2+9$.

```sql
SELECT n, c_exact, category, add_count, mul_count, plus_one, plus_one_required
  FROM atlas WHERE n IN ('10','11') ORDER BY length(n), n;

SELECT * FROM root_splits WHERE n='10' ORDER BY op,length(a),a;

SELECT category, count(*) FROM atlas
 WHERE evidence_id='dp' AND root_scope IN ('LEAF','ALL')
 GROUP BY category;

SELECT n, c_exact, c_triple, triple_gap FROM atlas
 WHERE evidence_id='dp' AND triple_gap<0
 ORDER BY length(n), n LIMIT 20;
```

Volitelné srovnání s vlastním, oprávněně získaným výřezem OEIS. Vstupem je
text UTF-8 bez komentářů, po jedné dvojici `index cena` od 1 bez mezer v indexech,
jedna mezera mezi sloupci a LF na konci každého řádku pro shodu otisků.
Příkaz `python3 "$A/atlas.py" compare "$WORK/p1" "$BFILE"` kontroluje každý řádek.
Referenční výřez má 1 318 řádků. Viz [licenční poznámky](SOURCES.md).

## Kompaktní tabulky a jednotlivé rozklady

```bash
python3 "$A/compact.py" "$WORK/checkcompact" 10000
python3 "$A/release.py" "$WORK/checkcompact" "$WORK/1m"
for d in 10m 100m 400m
do
  python3 "$A/compact.py" "$WORK/$d" "$(printf '%s000000' "${d%m}")"
  python3 "$A/release.py" "$WORK/$d"
  python3 "$A/wide.py" "$WORK/$d" "$WORK/1m" > "$WORK/$d-cross.json"
done
for n in 193707721 353942782 353942783
do
  python3 "$A/wide.py" "$WORK/400m" "$n"
done > "$WORK/wide-sample.jsonl"
cmp "$A/wide-sample.jsonl" "$WORK/wide-sample.jsonl"
python3 "$A/controls.py" "$WORK/400m" > "$WORK/prime-check.json"
```

`compact.py` ověřuje rekurenci a každý příznak při výrobě. `wide.py` pracuje
s pojmenovanými běhy z vydání. Po kontrole celých polí buď dopočte
úplné kořeny a výraz jediného čísla, nebo
srovná tabulku s adresářem husté vrstvy a literárními kontrolami.
Samotná funkce `wide.single` předpokládá ověřená pole. Přezkoušení
jednoho výrazu nezachytí chybu ceny jiného operandu, která může skrýt shodu.
`controls.py` potřebuje cenu a příznaky nejméně do 353 942 783.
Nekomprimované datové soubory lze mezi stroji přenést po bezeztrátové kompresi.
Při obnově porovnávej otisky rozbalených bajtů.

## Řídké hodnoty ze zkontrolovaného vydání

```bash
python3 "$A/sparse.py" > "$WORK/sparse.csv"
cmp "$A/sparse.csv" "$WORK/sparse.csv"
python3 "$A/release.py" "$WORK/400m"
python3 "$A/sparse.py" "$WORK/400m" > "$WORK/sparse-cross.json"
python3 "$A/atlas.py" build "$WORK/combined" --limit 10000 --archive
python3 "$A/release.py" "$WORK/combined"
python3 "$A/atlas.py" query "$WORK/combined" 147573952589676412927
python3 "$A/atlas.py" query "$WORK/combined" 340282366920938463463374607431768211455
```

První dotaz ukazuje původní záznam A pro $M_{67}$. Oponentura B nepotvrdila
nezávisle jeho minimum ani úplnost kořenů. Druhý dotaz je $M_{128}$
a vrací pouze meze a horní výraz.
`--archive` lze spojit i s jiným `--limit`. V překryvu se kontroluje kompatibilita
a přednost má úplný řádek DP. Volba `--archive` přehrává horní výrazy a ověřuje
konzistenci uloženého protokolu s manifestem. K ověření samotné dolní meze
z původních zdrojů je třeba další krok.

## Reprodukce původních dokladů

Připrav dvě izolované pracovní kopie. Následující příprava vyžaduje síť,
pokud už objekty nejsou v místním klonu. `git worktree add --detach` ponechá
obě původní větve i tento checkout beze změn. Při použití připravených
kopií stačí nastavit `P13` a `P15`. Další výpočet probíhá offline.

```bash
h13=536c5ddab793c271b338a2e0a3aad023664e9319
h15=8bdfa203a14f51c1e2320ca29714ac12f4453423
P13="$WORK/snapshot13"
P15="$WORK/snapshot15"
git fetch origin "$h13" "$h15"
git worktree add --detach "$P13" "$h13"
git worktree add --detach "$P15" "$h15"
```

```bash
python3 certificates/verify.py
python3 "$A/audit.py" "$P13" "$P15" "$WORK/catalog"
cmp "$A/history.jsonl" "$WORK/catalog/history.jsonl"
cmp "$A/witnesses.jsonl" "$WORK/catalog/witnesses.jsonl"
python3 "$A/bindings.py"
python3 "$A/replay.py" "$P13" "$WORK/proofs" > "$WORK/proofs.log"
cmp "$A/lower.jsonl" "$WORK/proofs/lower.jsonl"
python3 "$A/inventory.py" "$WORK/proofs" > "$WORK/proof-files.jsonl"
cmp "$A/proof-files.jsonl" "$WORK/proof-files.jsonl"
python3 -m pytest -q
```

`audit.py` a `replay.py` spouštěj odděleně v čistém prostředí bez jiných
verzí balíku `algorithms` na cestě. Nejprve kontrolují hashe vstupů. Použij
celý checkout PR atlasu, protože původní `RESULTS.md` i soubory pod `lean-cert/`
jsou součástí ověřovaných vstupů. `bindings.py` porovnává vygenerované soubory
po bajtech s checkoutem. Nevolá Lean. `replay.py` ukládá po každé dokončené
kontrole řádek do `lower.jsonl`. Při přerušení zachovej protokol, pro
nezávislou reprodukci použij nový adresář a vyžaduj shodu celého souboru.
Pro gzip je přenosnou identitou SHA-256 rozbalených dat. `inventory.py`
kontroluje i to, že se při mutaci změnil pouze zamýšlený nárok, s tolerancí
změny serializace hlavičky a posledního nároku.

### Starší sada chybných a platných vstupů

Zde se použije i již vyrobená tabulka do $10^8$. První průchod odpovídá
permisivnímu režimu EXP-0005. Druhý předá oběma ověřovačům pevná zadání.

```bash
E=experiments/EXP-0005-checker-hardening
D="$E/corpus"
python3 -I "$E/run_corpus.py" --tables "$D"/tables/*.bin "$WORK/100m/cost.bin" \
  --certs "$D" > "$WORK/corpus.txt"
grep -c ^ACCEPT "$WORK/corpus.txt"
grep -c ^REJECT "$WORK/corpus.txt"
sha=08a4522f04e1d611d1760cb5478d04ab682b2b9818f438683cfbd1e44e7d515b
cmp -n 2001 "$D/tables/t2000.bin" "$WORK/1m/cost.bin"
for f in baseline.jsonl gz_ok.jsonl.gz header_reserialised.jsonl trivial_claim_ok.jsonl
do
  n=2097151 j=43
  if test "$f" = trivial_claim_ok.jsonl
  then
    n=3486784401 j=1
  fi
  python3 -I certificates/lower/check_lower.py "$D/impl/$f" "$D/tables/t2000.bin" \
    --target "$n" --claim-gt "$j" --table-sha256 "$sha"
  python3 -I research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py \
    "$D/impl/$f" "$D/tables/t2000.bin" "$n" "$j" "$sha"
done
```

Běžné testy pracují s malými vstupy. Dlouhé výpočty a úplná kontrola cizích
revizí se spouštějí pouze výše uvedenými příkazy.
