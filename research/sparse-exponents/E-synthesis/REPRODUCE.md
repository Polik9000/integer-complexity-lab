# Reprodukce pro matematika

[Report](REPORT.md) · [Důkaz](PROOF.md) · [Přesné vstupy](inputs.txt) · [Záznam úplného běhu](replay.txt)

## 1. Nejkratší kontrola hlavní věty

Z kořene větve E na Linuxu stačí Python 3.10+ se standardní knihovnou. [verify.py](https://github.com/Polik9000/integer-complexity-lab/blob/0512536886273074d6a654ec55fbb41c9e156c84/research/sparse-exponents/E-synthesis/verify.py) nepotřebuje žádnou z dalších větví, soubory CSV ani síť.

```bash
E=research/sparse-exponents/E-synthesis
python3 -I "$E/verify.py"
```

Krok `block(rebuild())` je kompletní konečná premisa důkazu. Generuje $h_{29}$ a volby při 30. kroku, pak znovu sestaví všechny skutečné podíly. Ověří původní nerovnost i přímou verzi $16T_x+p\le\lfloor\log_2(p^{16\cdot13289p})\rfloor$ po jednotlivých stavech. Rozpětí musí být pod 80 000. Očekávané krajní hodnoty jsou 74 655 pro rozpětí, −6 615 pro maximum A a 178 pro minimum přímé rezervy E. Následuje přesná kontrola chyby při doplnění kvót. Krok `threshold()` navíc přebírá čitatel $W$ z B a ověřuje obě strany hranice 883. Samotný $W$ znovu vytváří až úplný běh v §2.

Po konečném vstupu stačí sledovat [PROOF.md](PROOF.md). V §3 má skrytý podíl zůstat rovnoměrný při podmínění na **celou** historii a selhání se účtuje proti celé ideální dráze. V §4 musí být předchozí členy známé při sestupném pořadí indexů, přesná váha přichází až nakonec. V §5 zkontrolujte ostré překonání konstanty 4. To jsou rozhodující ruční kroky.

## 2. Úplná kontrola A, B, D2 a opravy

[Program](https://github.com/Polik9000/integer-complexity-lab/blob/33b5e3cee12d49ff4d770d22b15aa24a18e2adc8/research/sparse-exponents/E-synthesis/reproduce.py) používá Git, Python se standardní knihovnou a Node.js pro druhý celočíselný ověřovač. Z kořene klonu s větví E a s objekty všech čtyř revizí spusťte následující příkazy. První příkaz je potřebný jen při chybějících objektech. Čte vrcholy PR do `FETCH_HEAD` bez checkoutu či sloučení. Samotný program vybírá přesná SHA. Posunutá větev nezmění vstup.

```bash
set -eu
git fetch origin refs/pull/13/head refs/pull/14/head refs/pull/15/head refs/pull/16/head
E=research/sparse-exponents/E-synthesis
(
  ulimit -v 2097152
  ulimit -t 150
  python3 -I "$E/reproduce.py"
)
```

Alternativně lze předat `--export DIR` s přesnými soubory v jejich repozitářových cestách pod `DIR`. Takto byl spuštěn běh E s exportem přes GitHub a kontrolou každého souboru proti vrácenému Git blob SHA. Přímý klon v tomto prostředí nebyl autentizovaný. V obou režimech se před spuštěním kontroluje všech 21 blobů z [manifestu](https://github.com/Polik9000/integer-complexity-lab/blob/33b5e3cee12d49ff4d770d22b15aa24a18e2adc8/research/sparse-exponents/E-synthesis/inputs.txt). Každý řádek obsahuje commit, Git blob a cestu. Výpočet pracuje v dočasném adresáři. Režim s `git show` byl připraven pro plný klon, zde byl testován režim exportu.

**Očekávaný výsledek je `PASS`.** [Uložený výpis](https://github.com/Polik9000/integer-complexity-lab/blob/33b5e3cee12d49ff4d770d22b15aa24a18e2adc8/research/sparse-exponents/E-synthesis/replay.txt) obsahuje i úmyslná odmítnutí poškozených vstupů a původní čtyři kontroly A. Opravená kopie má pět. Časy se mezi běhy přirozeně mění.

| Kontrola | Přesný rozsah a shoda |
|---|---|
| A, D2 a E | 20 160 stavů. CSV A a D2 bajtově totožná, E shodný otisk. Meze v [§2 důkazu](PROOF.md). Node kontroluje původní sazbu $13290/10000$, mezera 24 ve stavu 16667. |
| A a D2, pomocné testy | 272 přechodových stromů, 93 cen pro 35–127, z nich 87 přísných. Na 1 890 vstupech 669 zastavených historií. U 127 cesta přes 63 stojí 260, přes 42 stojí 259. |
| H-0004 | Základy 96, 192, 9216, 1769472 mají součty cen 945, 2161, 176545, 52526047. Shodné histogramy, otisk posledního vektoru a racionální moment. |
| B a D2 | 13 testů B, 52 počátků, dvě gramatiky do 262 143, 7 382 řádků a 14 764 cest. Nově vyrobené `summary.json` a `projection.json` se shodují bajt po bajtu s B. |
| Přenos B | 2 479 710 přechodů, 13 kontrolních bodů, maximum 52 376 stavů po projekci, na konci 3 785. D2 kontroluje 138 poměrů při 1000 a součinový práh, E přímo všech 138 při 882 i 883. |
| Překážka B | D2 zkouší 11 718 slov o 1–6 krocích s koncovou trojkou, 4 095 skupin a 33 984 zkrácení. Kontroly valuací do 256 a podílů mocnin do 2048 jsou doplňkové. |

## 3. Oprava Pythonu bez změny cizí větve

Na základě #13 soubor A ještě neexistuje. [Oprava](https://github.com/Polik9000/integer-complexity-lab/blob/e966181015c65be4f8e14a154ab60628a7bf5caf/research/sparse-exponents/E-synthesis/fix-certificate.patch) je aplikovatelný sjednocený diff proti přesnému [certificate.py z A](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/certificate.py). [Regresní test](https://github.com/Polik9000/integer-complexity-lab/blob/e966181015c65be4f8e14a154ab60628a7bf5caf/research/sparse-exponents/E-synthesis/regression.py) ověřuje SHA-256 zdroje, vytváří dočasnou kopii, aplikuje na ni skutečný patch a spouští rozhraní `--emit` a `--check` před opravou a po ní. Lze jej spustit samostatně bez Node.

```bash
E=research/sparse-exponents/E-synthesis
python3 -I "$E/regression.py"
```

Volitelným argumentem je cesta k exportovanému originálu. Po kontrolách typů patch přidává `require(max(h) - min(h) < 8 * SCALE, "potential span")` a pátou negativní kontrolu. U kanonických akcí nemá 382 stavů vstupní hranu. V prvním z nich, $x=23$, změníme řádek 24 z `2808,2` na `1002808,2`. Vlastní levá strana klesne o dva miliony, ostatní se nezmění. Starý Python přijímá i tento soubor, ačkoli rozpětí 1 031 476 neopravňuje k použití chyby 8. Původní Node jej odmítá díky pevně danému intervalu hodnot.

Opravený Python odmítá tuto mutaci i rozpětí přesně 80 000 se zprávou `ValueError: potential span`. Přijímá 79 999, kanonický soubor i posun celého potenciálu o milion. Test tak rozlišuje šířku od absolutní výšky a kontroluje ostrou hranici. Generátor se nezměnil. K samostatné aplikaci v kopii s kódem A stačí z jejího kořene `git apply --check /cesta/fix-certificate.patch` a `git apply /cesta/fix-certificate.patch`. Na vzdálenou větev A se nezapisovalo.

| Artefakt | SHA-256 |
|---|---|
| Původní `certificate.py` | `220b044078dbc16d66b9d17cf0abc557f71aefa7b66e38f926326bae639b5bf3` |
| Opravená dočasná kopie | `e1d5e040d59f4fd4777fc41bbb3e9011f44842fbdcd405caf1bf81fed876b588` |
| Potenciál bez záhlaví, LF, 153 704 bajtů | `e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa` |
| Mutace ve stavu 23 | `70537d45cfe6d2fec3333df06e84839da5391580ec9744cac39a7898dfaa2d38` |
| Tabulka B, `rows.csv` | `05aa0e56950a8ca53236b29bee671406ba7159bfd230625a7acca78dc46d8ae9` |
| Projekce B | `df703c9deaeaddf6d5dcaad0b8fcb70e026da3887b14d00481d02e5ff5d7bd38` |

## 4. Provozní záznam a omezení

19. prosince 2026, Linux x86-64, Intel Xeon Platinum 8370C, CPU 0 přes `taskset`, 2 GiB virtuální paměti na proces. CPython 3.12.16, Node.js 24.24.0, Git 2.56.1. Vstupy z GitHubu byly exportovány vedle sebe v původní adresářové struktuře. Referenční příkaz byl `taskset -c 0 python3 -I "$E/reproduce.py" --export .` s limity výše.

| Běh | CPU v s | Uplynulo v s | Nejvyšší RSS v KiB |
|---|---:|---:|---:|
| Úplný souhrnný běh, včetně níže uvedených kontrol | 42,0094 | 42,0951 | 162 208 |
| E, samostatný přepočet v tomto běhu | 1,3491 | 1,3502 | 17 944 |
| D2, audit A | 2,2436 | 2,2437 | 27 628 |
| D2, audit B včetně přenosu | 19,2731 | 19,3138 | 162 208 |
| D2, kontrola překážky | 0,8714 | 0,8780 | 13 036 |
| Regrese E, samostatné měření mimo souhrnný běh | 2,3550 | 2,3536 | 17 272 |

CPU v souhrnu zahrnuje potomky. RSS je maximum jednotlivého potomka podle Linux `getrusage`. Včetně oddělených přepočtů zůstaly výpočty s rezervou pod limitem 15 CPU minut, součet všech pomocných příkazů nebyl měřen jediným čítačem. Matematické testy rozhodují přesná celá čísla či zlomky. Časy jsou pouze provozní údaje.

**Selhání a rozsah.** Původní chybné přijetí širokého potenciálu je doloženo výše. Záměrně cizí zdroj a poškozený export odmítly oba vstupní testy. Celorepozitářový `python3 -m pytest -q` nebylo lokálně možné spustit, chybí modul `pytest`. Zdejší kontroly jej nepotřebují. Žádné nové hledání přesných minim, opakování dolních certifikátů, výpočet obřího $D$, audit D1 ani Lean. Výsledek vznikl pomocí AI. Lidské recenzní řízení neproběhlo.

## 5. Přímé odkazy na použitý kód a data

| Vstup | Soubory na neměnném commitu |
|---|---|
| [#13](https://github.com/Polik9000/integer-complexity-lab/pull/13) | [EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl) · [EXP-0008-mersenne-k62plus/results_k40-54.jsonl](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0008-mersenne-k62plus/results_k40-54.jsonl) · [EXP-0008-mersenne-k62plus/results.jsonl](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0008-mersenne-k62plus/results.jsonl) · [EXP-0009-mersenne-rank/structures.json](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank/structures.json) · [EXP-0009-mersenne-rank/density.json](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank/density.json) · [algorithms/expression.py](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/algorithms/expression.py) |
| [#14](https://github.com/Polik9000/integer-complexity-lab/pull/14) | [audit.py](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/audit.py) · [certificate.py](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/certificate.py) · [replay.mjs](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/replay.mjs) |
| [#15](https://github.com/Polik9000/integer-complexity-lab/pull/15) | [checked.json](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/checked.json) · [construct.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/construct.py) · [early.json](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/early.json) · [projection.json](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/projection.json) · [summary.json](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/summary.json) · [test_barrier.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/test_barrier.py) · [test_construct.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/test_construct.py) · [test_transfer.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/test_transfer.py) · [transfer.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/transfer.py) |
| [#16](https://github.com/Polik9000/integer-complexity-lab/pull/16) | [audit_a.py](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/audit_a.py) · [audit_b.py](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/audit_b.py) · [audit_barrier.py](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/audit_barrier.py) |

Další varianty kontroly B jsou [verify.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/verify.py) a [check_transfer.py](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/check_transfer.py). Běh E používá původní generátory B a zvlášť přepočet D2 s jinou reprezentací stavů. Tyto dvě doplňkové varianty B nejsou v jeho manifestu.
