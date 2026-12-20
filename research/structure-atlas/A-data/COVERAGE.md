# Rozsah vydání icl-atlas/1

Všechny intervaly mají oba konce zahrnuté. Přesná konečná výpočetní data
mají status `COMPUTATIONALLY VERIFIED`. Status předchozích zdrojů je
oddělen v [reportu](REPORT.md). Pro výběr slouží [schéma](SCHEMA.md).

| Data | Souvislý rozsah | Rozsah kontroly |
|---|---:|---|
| Referenční DP bez ořezu | 1–10 000 | Všechny součty a všechny dělitele zkoušené dělením. Ceny i množiny kořenů. |
| Plná SQLite | 1–1 000 000 | Přesné ceny, úplné kořeny včetně všech vazeb, reprezentant, úplná faktorizace a odvozená data pro všechny řádky. |
| Úplné textové stromy | 1–10 000 + vzorek | 10 129 různých rozvinutí při milionovém běhu, 10 114 při stotisícovém. U ostatních je kontrolován rekurzivní popis. |
| Kompaktní tabulka | 1–400 000 000 | Každá cena, možnost sčítání a násobení, možnost a povinnost $+1$. Všechny těsné páry spočítány do souhrnu. Individuální seznamy, počty, faktorizace a vlastnosti nejsou hromadně uloženy. |
| Dotaz `wide.py` | libovolný index dané kompaktní tabulky | Výpis všech těsných párů, cena, jeden rozvinutý strom a rozklad na prvočinitele počítaný při dotazu. Tři uložené dotazy. |
| Prvočíselné síto | 2–353 942 783 | Srovnání $C(p)$ s $C(p-1)+1$ pro každé z 19 003 808 prvočísel. Samostatná kontrola bez uložení seznamu prvočísel. |
| Vnější tabulky | 1–1 318 a Mersennovy exponenty 1–39 | Srovnání s dostupným výřezem A005245 a s tabulkou 3 Iraidsova týmu. Žádné převzetí cizí databáze. |

Pro čistou SQLite je `C(3n)` známo právě do $\lfloor N/3\rfloor$,
`C(2n)` do $\lfloor N/2\rfloor$, `C(n²)` do $\lfloor\sqrt N\rfloor$.
V milionové tabulce je to 333 333, 500 000 a 1 000 položek.
`C(n-1)` chybí u 1 a `C(n+1)` u posledního řádku. Řídká data
mohou po připojení doplnit další skutečně známé vazby.
Počet stromů, třídy modulo asociativitu a všechny tvary získané
distributivitou se nepočítají.

## Skutečné běhy a zdroje

Celé sekundy nejsou odhadem pro jiný hardware. Sloupec CPU zahrnuje
dokončené podprocesy kompilace, sestavení i kontrolu běhu.
Trvání je čas od startu daného běhu, včetně čekání na sdílené jádro.
RSS uvádíme samostatně pro rodiče a nejvyšší zaznamenanou hodnotu
podprocesu v KiB. Velikosti zahrnují hlavní data bez `run.json` a kontrolních
výpisů. Při kompaktních bězích je velikost součtem obou polí.

| Adresář | $N$ | CPU s | Trvání s | RSS rodič / potomek | Hlavní data B | Párů uloženo |
|---|---:|---:|---:|---:|---:|---:|
| `p1` | 10 000 | 16,245 | 36,096 | 26 112 / 18 688 | 2 504 465 | 34 039 |
| `p2` | 10 000 | 18,182 | 40,682 | 26 112 / 18 816 | 2 504 465 | 34 039 |
| `100k` | 100 000 | 35,181 | 100,591 | 48 508 / 18 688 | 27 473 569 | 390 331 |
| `1m` | 1 000 000 | 278,508 | 891,001 | 76 948 / 18 816 | 301 163 073 | 4 275 220 |
| `checkcompact` | 10 000 | 0,762 | 2,188 | 14 976 / 19 968 | 20 002 | 0 |
| `10m` | 10 000 000 | 3,860 | 10,890 | 22 320 / 20 096 | 20 000 002 | 0 |
| `100m` | 100 000 000 | 46,302 | 145,200 | 29 488 / 195 840 | 200 000 002 | 0 |
| `400m` | 400 000 000 | 251,269 | 749,599 | 49 968 / 781 824 | 800 000 002 | 0 |

Maximální ceny v prvních třech hustých měřítcích byly 30, 39 a 46.
Největší počty kořenů jednoho čísla byly 31, 63 a 111. Při $10^7$, $10^8$
a $4\cdot10^8$ dosáhly ceny nejvýše 53, 60 a 65.
Po zpřísnění kontroly chybějících kořenů a překryvů byla celá milionová
databáze ještě jednou ověřena (`atlas.py check`, 249,943 CPU s).
Samostatné ověření R-0101 a kontrolních rodin trvalo 34,891 CPU s.

### Ověřené identity

| Soubor | SHA-256 |
|---|---|
| `p1/atlas.sqlite` i `p2/atlas.sqlite` | `caf8a8fe967d4bf0e9d3aa3c6ca882c1bea4019819e6dae0161b348c66b9e11d` |
| `1m/atlas.sqlite` | `ef94b0d92bb12d2f9a7462a3dbd12327f86c44b018fb8f01f6036d9671be8950` |
| `100m/cost.bin`, shoda s EXP-0003, EXP-0005 a EXP-0008 | `34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6` |
| `400m/cost.bin`, shoda s EXP-0001 | `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f` |
| `400m/flags.bin` | `23bdb7fc4629f11e4819d9a1fa60b17201bf6135fd0b581c87454177505d01f7` |

Všechny zbývající otisky, výstupní počty podle tabulek a původní měření
jsou v [MANIFEST.json](MANIFEST.json). `files` popisuje soubory auditované
revize `70d0c62`, `runs` vygenerovatelné soubory mimo Git. Otisky změněných
ověřovačů jsou [vedeny odděleně](AUDIT-RESPONSE.md).

Historický text `fnv1a` v poli `cost` označuje výstup původního C programu.
Jeho 64bitová rekurence XOR a násobení začíná hodnotou `1469598103934665603`.
Pro FNV-1a uvádí [RFC 9923, oddíl 5, tabulka 2](https://www.rfc-editor.org/rfc/rfc9923.html#section-5)
počáteční hodnotu `14695981039346656037`. Pro bajty 1 až 10 000 v `p1/cost.bin`
vychází postupně `ca0955af104cbfb2` a `c09273c0f26a8924`. Identitu určuje
SHA-256 celého souboru včetně bajtu 0. Původní program i jeho popisek zůstávají zachovány.
V Git jsou pouze kód, dokumentace, manifest a malé textové výřezy.
Přenositelný postup [obnovy](README.md) nevyžaduje uloženou binární tabulku.

## Řídká data

Následující počty popisují výsledky A. Oponentura B nezávisle potvrdila
606 z 672 minim. Pro další analýzu použij [omezení po oponentuře](AUDIT-RESPONSE.md)
a [tabulku po jednotlivých číslech](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/sparse-status.csv).

[sparse.csv](sparse.csv) obsahuje **739 odlišných hodnot nad 1**.
Z toho 672 má přesnou cenu, 671 má jen dílčí seznam optimálních
kořenů a jedna má úplný seznam ($M_{67}$). U 67 dalších hodnot
je známá pouze dvojice mezí, `c_exact` i souhrny kořenů jsou NULL.
Celkem je uloženo 714 různých doložených kořenů.
Záznamy vznikly z [horních výrazů](witnesses.jsonl),
[dolních kontrol](lower.jsonl) a nutné optimality podstromů podle
[reportu](REPORT.md). Záznam 1 přidává každá databáze automaticky.

| Skupina | Rozsah a omezení |
|---|---|
| Přímé přesné cíle | 50 čísel $M_{20},\ldots,M_{69}$, oba Coleovy činitele, masky 64 až 69. Všech 58 různých cílů má ověřený horní výraz a dolní kontrolu s negativním testem. |
| Odvozené ceny | Optimální podstromy a doplňkové masky 1 až 63. Překryvy jsou sloučené, každé $n$ má jen jeden klíč. |
| Pouze meze | $M_k$ pro $70\le k\le128$ a $k\in\{200,257,511,512,997,1024,2026,4095\}$. Přepočet konkrétního receptu neurčuje nejlepší možnou horní mez. |
| Faktorizace | 673 úplných rozkladů do $n<2^{70}$ uvnitř řídkého indexu. U 66 vyšších čísel zůstaly faktorizace a prvočíselnost neznámé. Valuace a číslicové údaje nevyžadují plný rozklad. |
| Průnik s velkou tabulkou | 324 společných klíčů a 326 doložených kořenů. Všechny ceny souhlasí a všechny známé kořeny jsou obsaženy v úplných množinách. U 348 čísel nad horní mezí široké tabulky je doložena přesná cena. |

Skutečně sestavená smíšená databáze `combined` má limit DP 10 000.
Obsahuje 10 605 řádků čísel a 34 618 řádků kořenů.
Nad pilotem přibylo 605 hodnot. Celkem bylo rozvinuto 10 605 výrazů.
SQLite má 2 953 216 B, celkový CPU čas byl 20,641 s a trvání 20,897 s.
RSS rodiče a potomka bylo 29 916 a 18 816 KiB. Samotný milionový snímek
a široké tabulky jsou vedeny bez této volby. Spojení řídkého indexu s celým
milionem lze získat přidáním `--archive`. Samostatný běh této kombinace
nebyl součástí měření.

## Rozpočet, přerušení a hranice závěrů

Jedno logické jádro, strop 90 CPU minut a 2 GiB RAM. Měřené úlohy
sdílely stejné jádro. Některé se překrývaly v čase, jejich náklady v CPU
sekundách se sčítají. Použitá mez virtuální paměti byla 1 950 000 KiB
na proces. Nejvyšší pozorovaná RSS jednotlivého procesu byla 781 824 KiB.
Nemáme časovou řadu celkové RSS všech procesů po vzorcích.

Po přerušení se zachovalo prvních 15 úplných kontrol končících $M_{68}$
(793,341 CPU s). Před navázáním se znovu prověřily otisky vstupů a sedmi
už uzavřených těl typu `rank/cover` vůči archivu PR 13. Nedokončený soubor
pro $M_{69}$ do výsledků nevstoupil. Místní pokračování vynechalo dokončené
iterace, zachovalo původní řádky a provedlo od $M_{69}$ zbývajících 51 kontrol
stejnou logikou jako `replay.py` (1 623,262 CPU s). Finální kontrola ověřila
i původní prefix a identitu všech pozitivních a negativních souborů.
[Vydaný postup](README.md) vytváří celý protokol v novém adresáři, bez
přeskakování kontrol. Kumulativní čas u checkpointů v manifestu začíná
v každé části znovu.

Doložený mezisoučet hlavních úloh včetně měřených sad testů je
3 587,422 CPU s. Do mezisoučtu nejsou zahrnuty první čtyři běhy pytest,
přerušená část rozpracovaného cíle, pomocné kontroly, exporty, hashování
a příprava souborů. Jejich CPU čas nebyl měřen souhrnně. První čtyři
běhy pytest trvaly celkem 638,28 s a část tohoto času
sdílely jádro s dalšími úlohami. Přesný celkový CPU čas proto neuvádíme.
Rozpočet byl řízen s rezervou na tyto položky. Úplná historická binární data a historické
dlouhé běhy se nenahrazují novým tvrzením o jejich provedení. Konkrétní
výjimky u EXP-0003, 0004, 0008 a 0009, rozsah kontroly Leanu a rozdíly ve
statusu zachycuje [zpráva](REPORT.md). Konfliktních číselných minim nalezeno 0.
Žádný další případ H-0003 nad $j=6$ se zde netvrdí.
