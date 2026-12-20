# Atlas A po nezávislé oponentuře B

20. prosince 2026 · [Připomínky B](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/CORRECTIONS.md) · [Rozsah auditu](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/AUDITED-RANGES.md) · [Změny kódu a testů](https://github.com/Polik9000/integer-complexity-lab/compare/70d0c6226ec4da40e581334ff473f6e300f90d73..8e440e6429938e5777367fd798252676f33a8154)

**Datové vydání se nezměnilo.** Auditovaná revize A
[`70d0c6226ec4da40e581334ff473f6e300f90d73`](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data)
je přímým rodičem opravy `8e440e6429938e5777367fd798252676f33a8154`.
Původní [report](REPORT.md) popisuje tehdejší běhy. Změny se týkají čtení,
ověření, testů a dokumentace. Žádné tvrzení nezískává vyšší matematický status.

| Předmět | Výsledek porovnání |
|---|---|
| [MANIFEST.json](MANIFEST.json) | Shodné bajty. SHA-256 `73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb` |
| [inputs.json](inputs.json) | Shodné bajty. SHA-256 `f40383a641b2e3b5b8650e115d6f9e4381542709b60f880962bcd5127337d96b` |
| Tabulky, indexy, svědci, protokoly, citace, schéma SQL a uložené certifikáty | Bez změny v Gitu. Nově sestavené `history.jsonl` (100 řádků) i `witnesses.jsonl` (128 řádků) jsou bajtově shodné. |
| Generované soubory mimo Git | Znovu sestaveny `p1`, `checkcompact` a `combined`, každý do 10 000, poslední včetně archivu. Shoda všech 7 souborů po bajtech i proti původnímu manifestu. V místních `run.json` se změnila pouze měření `built` a `total`. |
| Rozsah tohoto opakování | 3 z 9 běhů, 7 z 22 datových souborů. Milionová databáze a velká pole až do 400 milionů nebyly znovu generovány. Jejich původní otisky a výsledky auditu B platí pro auditovanou revizi. |

## Jak se kontroluje původ

Důvěryhodným vstupem je konkrétní revize kódu z Gitu.
[`snapshot.py`](snapshot.py) kontroluje SHA-256 původního manifestu před jeho
použitím. Z jeho 24 souborů kontroluje [`release.py`](release.py) 16 přímo
pod původními otisky. Osm upravených skriptů Pythonu, zpřísněný
[ověřovač certifikátů](../../../certificates/verify.py) a
[nové testy](../../../tests/test_atlas_corrections.py) mají přesné otisky
v `REVISED_TOOLS`. Samotný `snapshot.py` je součástí důvěryhodného commitu.
Výjimky pro data neexistují. V historickém seznamu 71 vstupů
(32 hlavních, 38 z PR #13, jeden z PR #15) má pro spuštění nové verze
odlišný otisk jen `main/certificates/verify.py`. Archivní otisk zůstává v `inputs.json`.

Kontrola B zahrnuje i původní zdrojové soubory. Proto jí vždy předej checkout
`70d0c62` a vedle něj adresář s obnovenými daty. U nové revize použij
[aktualizovaný postup](README.md). Během kontroly i čtení musí být kopie
uzavřená a neměnná. Kontrola otisků nezajišťuje ochranu před souběžným zápisem.

## Reakce na reprodukované chyby

Záměny z oponentury se provedly na pracovních kopiích. Původní lokální kontroly
přijaly všech šest případů v tabulce. Nové ověřovače je odmítly.

| Zásah | Co nově selže |
|---|---|
| V `p1` se pouze změní `N` z 10 000 na 10 001 | Parametry běhu se kontrolují ještě před otevřením. Logická kontrola zvlášť porovná `N` s délkou cen a `metadata.limit`, `archive` s příznakem v databázi a `seed` s konstantou generátoru. |
| Pohled `atlas` přičte k ceně 1 a místní otisk se obnoví | Vydaný běh odmítne nový otisk. I pro vlastní databázi se definice tabulek a obou pohledů porovnají se schématem vytvořeným v paměti. Chybná cena 8 u výrazu za 7 pro číslo 10 se nevydá. |
| `C(4)=5` a obnovený otisk | Kontrola ověří celé pole ještě před dotazem na 12. Samotný bodový dotaz by ztratil $3\cdot4$ při správné ceně i příznaku. |
| `C(6)=6`, příznak 5 a obnovené otisky | Stejná kontrola odmítne podvrh. Výraz se šesti listy dává jen horní mez, součin $2\cdot3$ stojí pět. |
| Vynulovaný otisk těla `m21` | `check_lower` ověří i otisk úplného kanonického protokolu. U historického `q` se kontroluje navíc záznam zdroje. Shoda protokolu sama o sobě nedokazuje dolní mez. |
| `n=2.5` a `ones=2.5` pro `1+1` | `n` musí být kanonický kladný desetinný řetězec ASCII a `ones` kladné celé číslo JSON. Zlomkové, booleovské a duplicitní položky tohoto typu neprojdou. |

U pojmenovaných běhů se vyžaduje shoda druhu, parametrů, výsledků,
úplné mapy souborů, délek a SHA-256. Čtení odmítne duplicitní klíče JSON
i soubory SQLite `-wal`, `-shm` a `-journal`. Testy dále kontrolují
smazanou shodu s upraveným počítadlem, záměny operandů i cen dětí,
okrajový sousední údaj a neoprávněnou změnu neznámých údajů na známé.

## Omezení pro použití výsledků

- B zkontroloval všechny ceny a čtyři příznaky do 400 000 000 a všech
  4 275 220 optimálních kořenových rozkladů do 1 000 000. Nad milionem
  ověřil jednotlivé seznamy u 389 vybraných dotazů. Ostatní seznamy je nutné
  odvodit z ověřených cen pro konkrétní výběr.
- Spojení `sparse.csv` s [`sparse-status.csv` z B](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/sparse-status.csv)
  podle 739 unikátních textových klíčů potvrdilo shodu všech **606** neprázdných
  hodnot `independent_exact` s `c_exact`. Zbývá 66 minim podle A bez nezávislé
  kontroly minima v B a 67 intervalů. U všech 739 klíčů B ověřil horní výrazy.
- B přehrál 35 z 66 historických dvojic. V této opravě se znovu přehrály
  čtyři uložené dvojice $M_{20},M_{24},M_{30},M_{40}$ oběma ověřovači v2 a strict.
  Každý originál prošel, každý zesílený nárok byl odmítnut. Všech osm otisků
  rozbalených souborů odpovídá `proof-files.jsonl`. Tyto kontroly se překrývají.
- `PARTIAL` nedokládá absenci dalšího kořene. Ve 224 ze 324 překryvů
  byl seznam z archivu přísnou podmnožinou. U $M_{67}$ B nepotvrdil
  nezávisle minimum ani úplnost seznamu. Žádná z těchto poznámek nemění archiv.
- [Schéma](SCHEMA.md) uvádí dvě odchylky posledního místa defektu a přesná
  celočíselná porovnání. Kontrola s 60 číslicemi je numerická regrese.
  [Pokrytí](COVERAGE.md) vysvětluje historickou inicializaci `fnv1a`.
- R-0204 zůstává označením výchozího stavu. Jeho poznámka k chybějícím
  dokladům R-0201 předchází doplnění pro 40–54. Původní výsledky řešiče
  EXP-0008 pro 68 a 69 a pozdější doklady PR #13 mají různý původ.
  [Historická diskuse A](REPORT.md) tento rozdíl zachovává.

## Reprodukce opravy

Příkazy se spouštějí v kořeni opraveného checkoutu s dostupnými objekty obou PR.
Pro kontrolu samotného archivu použij také příkazy `audit.py` a `cmp`
v [návodu](README.md). Nová sada zahrnuje cílené přehrání čtyř dvojic.

```bash
set -eu
A=research/structure-atlas/A-data
B=research/structure-atlas/B-audit
old=70d0c6226ec4da40e581334ff473f6e300f90d73
audit=c847aec7416d14e6d1ba49b5699003cedb3f62a4
git merge-base --is-ancestor "$old" HEAD
git diff --name-status "$old" HEAD
git diff --exit-code "$old" HEAD -- "$A"/*.json "$A"/*.jsonl "$A"/*.csv \
  "$A/schema.sql" "$A/compact.c" "$A/compact.py" "$A/core.py" algorithms \
  ':(glob)certificates/**/*.json'
sha256sum "$A/MANIFEST.json" "$A/inputs.json"
python3 -m pytest -q
python3 certificates/verify.py
T=$(mktemp -d)
git worktree add --detach "$T/original" "$old"
git worktree add --detach "$T/audit" "$audit"
build_three() {
  python3 "$1/release.py"
  python3 "$1/atlas.py" build "$2/p1" --limit 10000
  python3 "$1/compact.py" "$2/checkcompact" 10000
  python3 "$1/atlas.py" build "$2/combined" --limit 10000 --archive
  python3 "$1/release.py" "$2/p1" "$2/checkcompact" "$2/combined"
}
build_three "$T/original/$A" "$T/before"
build_three "$A" "$T/after"
python3 "$T/audit/$B/preflight.py" "$T/original/$A" \
  "$T/after/p1" "$T/after/checkcompact" "$T/after/combined"
for f in p1/atlas.sqlite p1/cost.bin checkcompact/cost.bin checkcompact/flags.bin \
         checkcompact/controls.json combined/atlas.sqlite combined/cost.bin
do
  cmp "$T/before/$f" "$T/after/$f"
done
python3 "$A/atlas.py" csv "$T/after/p1" --size 100 > "$T/sample.csv"
cmp "$A/sample.csv" "$T/sample.csv"
python3 - "$A/sparse.csv" "$T/audit/$B/sparse-status.csv" <<'PY'
import csv, sys
from collections import Counter

def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        result = list(csv.DictReader(f))
    assert len(result) == len({r["n"] for r in result}) == 739
    assert all(str(int(r["n"])) == r["n"] and int(r["n"]) > 1 for r in result)
    return {r["n"]: r for r in result}

a, b = map(rows, sys.argv[1:])
assert a.keys() == b.keys()
counts = Counter()
for n, row in b.items():
    price = row["independent_exact"]
    assert not price or a[n]["c_exact"] == price
    counts[bool(a[n]["c_exact"]), bool(price)] += 1
assert counts == {(True, True): 606, (True, False): 66, (False, False): 67}
PY
```

Lokálně prošlo **305 testů** včetně 56 nových. Jediné varování pochází
z doplňku AnyIO pro pytest. Všechny tři horní certifikáty prošly.
Prostředí bylo Linux x86-64, jedno logické CPU AMD EPYC 9V45, limit
virtuální paměti 1 950 000 KiB, Python 3.12.16, SQLite 3.55.0 a GCC 14.2.0.
Úplný běh pytest po úpravě kódu trval 38,44 s. Dlouhé úlohy CI, sestavení
Leanu a zbývající velké proudy dolních dokladů se v této opravě nespouštěly.
