# Zdroje, reprodukce a záznam běhů

[Zpět na report](REPORT.md) · 18. prosince 2026 · RQ-9, H-0004

## Verze a původ

- Repozitář [Polik9000/integer-complexity-lab](https://github.com/Polik9000/integer-complexity-lab),
  vstup [536c5ddab793c271b338a2e0a3aad023664e9319](https://github.com/Polik9000/integer-complexity-lab/tree/536c5ddab793c271b338a2e0a3aad023664e9319).
  Při založení větve i opakované kontrole byl [PR #13](https://github.com/Polik9000/integer-complexity-lab/pull/13)
  otevřený s přesně tímto vrcholem ve větvi `research/mersenne-root-certificates`.
  Větev `main` měla vrchol `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`.
  PR B proto cílí na větev #13. Starších šest commitů #13 do výsledků B nezapočítávám.
- [40c35ff](https://github.com/Polik9000/integer-complexity-lab/commit/40c35ffb96898e40531b3cedfe58f67b65e4633d)
  zachycuje odvození před otevřením původní implementace. Vstupy pořízeny z pevného SHA přes GitHub.
  Práce nepoužívá jiné výstupy tohoto kola. Lokální kopie vybraných zdrojů byly porovnány podle Git blob SHA.
- [Iraids, Balodis, Čerņenoks, M. Opmanis, R. Opmanis, Podnieks, Integer Complexity: Experimental and Analytical Results](https://arxiv.org/abs/1203.6462v1),
  29. 3. 2012, [PDF, §3.1, s. 9–10](https://arxiv.org/pdf/1203.6462v1#page=9).
  Ověřeno přímo znění věty 6 a důsledku 2 pro $k>1$ i význam tamního $B$.
- [Výchozí český report §7.2–7.4](../../2026-12-18-mersenne-rank-cs.md),
  [H-0004](../../../hypotheses/H-0004-rare-tight-exponents.md),
  [structures.py](../../../experiments/EXP-0009-mersenne-rank/structures.py)
  a [referenční data](../../../experiments/EXP-0009-mersenne-rank/structures.json).
  Funkce `exponent_costs` a `cost_block` se používají při druhé kontrole.
  Hlavní generátor ani přenos je nevolají.
- [EXP-0002](../../../experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl)
  obsahuje pro 20 až 39 ceny. [early.json](early.json) nese odpovídající horní výrazy.
  [EXP-0008, 40 až 54](../../../experiments/EXP-0008-mersenne-k62plus/results_k40-54.jsonl)
  a [55 až 69](../../../experiments/EXP-0008-mersenne-k62plus/results.jsonl)
  poskytují přímo `ub_expression`. [Parser](../../../algorithms/expression.py)
  ověřuje hodnotu a listy každého stromu. Názvy polí `exact` a `v_exact`
  znamenají v této práci jen kontrolní cenu. Dolní certifikáty nejsou vstupem.

## Příkazy

Z kořene repozitáře po přepnutí na větev B. Stačí CPython 3.10+
a standardní knihovna. Na Linuxu lze před spuštěním zvolit jedno
dostupné logické CPU příkazem `taskset -c 0 bash` (číslo případně změnit).

```bash
set -eu
ulimit -v 2097152
ulimit -t 4500
export PYTHONDONTWRITEBYTECODE=1
cd research/sparse-exponents/B-constructions
w=$(mktemp -d)
python3 -m unittest -v
python3 construct.py "$w/rows.csv" > "$w/summary.json"
python3 verify.py "$w/rows.csv" > "$w/checked.json"
python3 transfer.py > "$w/projection.json"
python3 check_transfer.py "$w/projection.json"
cmp summary.json "$w/summary.json"
cmp checked.json "$w/checked.json"
cmp projection.json "$w/projection.json"
sha256sum "$w/rows.csv" "$w/summary.json" "$w/checked.json" "$w/projection.json"
```

Soubor `rows.csv` má 7 382 datových řádků. Sloupce `r,k,U` určují
případ. Pro každou variantu následují cena, začátek a slovo, pak
`origin` podle rozkladu v reportu. Slova jsou text, počáteční nuly
patří k nim. Hodnota `raw` značí shodnou přísnou cenu, `raw+extra`
další zlepšení, `seed-only` první přísnou úsporu díky archivu a
`unresolved` shodu s binární cenou. Větší CSV se regeneruje lokálně.

Ukázka doslovné expanze po přechodu do adresáře B

```bash
python3 - <<'PY'
import construct as c
seeds = c.anchors()
k = 259
p = c.solver(seeds)(k)
print(c.replay(k, 2*k+p.excess, p.start, p.steps, c.START | seeds, expand=True))
PY
```

### Volitelná obnova počátečních stromů

V běžném běhu se žádný starý výraz nehledá. Následující příprava
z kořene pouze rekonstruuje výrazy podle dříve zaznamenaných cen
za 20 až 39 stejnou procedurou jako EXP-0009. Pro odhad
`min_ones_lower` se od začátku používají celá čísla. Výsledný strom
se vždy parsuje bez důvěry v rekonstrukci.

```bash
python3 -B - <<'PY'
import json, sys
from pathlib import Path
sys.path.insert(0, "experiments/EXP-0009-mersenne-rank")
import upper
from algorithms import exact_single as ex

def lower(n):
    k = 0
    while 3**k < n**3:
        k += 1
    return k

ex.min_ones_lower = upper.min_ones_lower = lower
table = upper.complexity_table(10000)
out = {}
for line in Path("experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl").read_text().splitlines():
    d = json.loads(line)
    k = d["k"]
    if 20 <= k < 40:
        x = upper.reconstruct(2**k-1, d["exact"], ex.ExactSearch(table))
        v = upper.evaluate(x)
        assert v.value == 2**k-1 and v.ones == d["exact"]
        out[k] = x
path = Path("research/sparse-exponents/B-constructions/early.json")
assert json.dumps(out, indent=2) + "\n" == path.read_text()
PY
```

## Porovnání s §7 a H-0004

- V §7.2 souhlasí oba vektory přebytků na $2,\ldots,262143$
  i všechny čtyři archivované histogramy rozsahů. Nepouštíme celý
  `structures.py`, který má i nesouvisející části. Vlastní
  [verify.py](verify.py) odděleně vyhodnotí každý vybraný strom
  přesnými celočíselnými posuny a součty. Testy rozbalují malé
  stromy do gramatiky ICL a zahrnují záměrně chybné vstupy.
- V §7.3 kontrolujeme u 96 všech šest poloh trojky pro každou cifru.
  Součty pro $D=96,192,9216,1769472$ jsou postupně 945, 2161,
  176545 a 52526047. Všechny histogramy odpovídají výchozí revizi.
  Všechna čtyři $c_D$ jsou ostře nad $4/3$. Pro součet $W_D$ program
  ověřuje $30W_D>4Dt$ a $D^{10}<2^t$ s $t=66,76,132,208$.
  Na $S_r$ jde $B(k)/\log_2 k$ stejnoměrně ke $4/3$. I převod
  těchto čtyř průměrných odhadů na naši vrstvu by sám nestačil.
- V §7.4 vyšly přesně $D^{293}>2^{6080}$,
  $DM^{300}<(6/5)^{9120}$ a $4(15/16)^{600}<(7/8)^{279}$
  s momentem uvedeným v [checked.json](checked.json).
  Odhad $O(X^{299/300})$ z H-0004 by ani při platnosti nestačil.
  Pro $X=2^{3r}$ totiž
  $\#S_r=\binom{3r}{r}/3\le (27/4)^r/3$ podle binomické věty
  s pravděpodobností $1/3$, zatímco $X^{299/300}=2^{299r/100}$
  roste rychleji. Výjimečná množina může obsahovat celé tyto vrstvy.
  Původní stav H-0004 se nemění.

## Protokol měření a selhání

Stroj Linux 6.18.64 x86-64, Debian 13, Intel Xeon Platinum 8370C,
CPython 3.12.16. Výpočet na jednom logickém CPU, limit adresního
prostoru 2 GiB. Procesy běžely postupně. CPU je součet uživatelského
a systémového času, maximum RSS dle Linux `wait4`, čas na hodinách
podle monotónních hodin. Zaokrouhlení časů na ms nemá vliv na výpočty.

Generátory a kontroly ve verzi [f63ec31](https://github.com/Polik9000/integer-complexity-lab/commit/f63ec3100b2e3b04816e236f955a3ca0005b63b5)
a dále beze změny. [131c28e](https://github.com/Polik9000/integer-complexity-lab/commit/131c28e5954ab11354ec0b8ddab2863599aa9ddb)
přidává jen test prvního úspěšného rozpočtu. Všechny řádky v tabulce skončily s návratem 0.

| Běh | CPU ms | Uplynulo ms | Max. RSS KiB | Kontrola |
|---|---:|---:|---:|---|
| `unittest` po doplnění rozpočtů | 1322 | 1329 | 52532 | 13/13 |
| `construct.py` | 611 | 614 | 28192 | 4 vrstvy, 2 cesty na každý exponent |
| `verify.py` | 7654 | 7661 | 88824 | 14 764 hodnot a cen, oba vektory, 4 bloky |
| `transfer.py` | 13974 | 14047 | 132536 | maximum 52 376 stavů po zkrácení |
| `check_transfer.py` | 14924 | 15009 | 94988 | 2 479 710 přechodů, 13 kontrolních bodů, 138 poměrů |

Součet finálních běhů v tabulce je 38,485 CPU s. Jednorázová příprava
malých stromů zabrala dalších 5,82 CPU s a 11 732 KiB RSS. Dřívější
pokusy a opakování nejsou zahrnuty v těchto časech. Celý výzkum se
vešel do 75 CPU minut. Záznamy zde nahrazují úpravy společných
souborů mimo přidělený adresář.

**Zjištěné chyby a omezení.**

- V prvním testu bylo ručně uvedeno 85 pro primární cenu při $k=40$.
  Binární konstrukce má $80+5+2-3=84$. Opraveno očekávání a ověřen celý strom.
- Zkusil jsem zkracovat stav podle velikosti jednotlivých rozdílů.
  Pilot s hloubkou 6 měl po 20 krocích 873 172 stavů, 59,16 CPU s
  a dosavadní maximum 512 644 KiB. Byl přerušen kvůli růstu stavů.
  Čísla k okamžiku přerušení nejsou dostupná. Žádný závěr na něm
  nestojí. Pravidlo podle hmotnosti zachovává všechny nevyřazené větve.
- Rozhraní poskytlo jednotlivé soubory přes GitHub, přímé klonování
  vyžadovalo autentizaci. V prostředí nebyl nainstalovaný `pytest`.
  Celorepozitářový běh `python3 -m pytest -q` se proto nespustil.
  Všechny zdejší testy používají `unittest`. Neproběhlo ověření v Lean.
- Neprováděl se žádný nový výpočet minima pro M65 či M69 ani hledání
  výrazu pro M128. Archivní svědci se pouze validují. Tabulka na indexech
  pro porovnání s EXP-0009 pracuje s přebytky gramatiky.

### Otisky SHA-256

| Výstup | Bajtů | SHA-256 |
|---|---:|---|
| `rows.csv` | 536436 | `05aa0e56950a8ca53236b29bee671406ba7159bfd230625a7acca78dc46d8ae9` |
| [summary.json](summary.json) | 1936 | `b2e8f7fc7c4f6f123531c7291239c5ff4d4ad699e14e7056ecc39d08b1854c63` |
| [checked.json](checked.json) | 1418 | `2f8bd2e937b690cd933317bf32458f013729133366ec238983577731e73df7fc` |
| [projection.json](projection.json) | 5151 | `df703c9deaeaddf6d5dcaad0b8fcb70e026da3887b14d00481d02e5ff5d7bd38` |
| [early.json](early.json) | 4497 | `da3c71bee6defa8ba530eb4aa1dc3c0e568bfd41b64aba7be69366d43639922a` |
