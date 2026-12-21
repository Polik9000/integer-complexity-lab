# D1 · Zjištěné chyby a hranice platnosti

**Jedna věcná oprava vedlejšího tvrzení.** Ve větách A a E jsem nenašel důkazní mezeru. Zjištění I1 vyvrací zobecnění o grafu kořenů. Nezasahuje do cenové rekurence ani do konstrukce předepsaných poklesů. Původní soubory jsem neměnil.

## I1 · Při jediném optimálním součinu může chybět největší společný dělitel

**Verdikt `REFUTED` pro automatickou uzavřenost.** [COUNTEREXAMPLES.md, řádek 11](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/COUNTEREXAMPLES.md#L11) považuje komplementární dvojice a případy s jediným řezem za automatické. [dense.py, řádky 116–122](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/dense.py#L116-L122) testuje uzavřenost pouze při alespoň dvou neuspořádaných optimálních součinech. U [definice $T(n)$](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/TRANSFER.md#L21-L25) ale i jediný řez dodává dvě potenciálně nesrovnatelné hodnoty.

Protipříkladem je $n=3772$ s $C(n)=25$. Zde jsou všechny možnosti součinů s činiteli nad 1. Přesné ceny jsem přepočetl bez prořezávání až do 3772.

| Menší činitel | Druhý činitel | Součet cen |
|---:|---:|---:|
| 2 | 1886 | 26 |
| 4 | 943 | 26 |
| 23 | 164 | 26 |
| 41 | 92 | 26 |
| 46 | 82 | 25 |

Tedy $T(3772)=\{1,46,82,3772\}$. Chybí $\gcd(46,82)=2$ i $\operatorname{lcm}(46,82)=1886$. Obecně pro jediný řez $x\le y$ je uzavřenost ekvivalentní podmínce $\gcd(x,y)\in\{1,x\}$, protože největší společný dělitel je nejvýše $x$ a komplementární operace převádí gcd na lcm. Bez jakéhokoli součinového řezu je $T=\{1,n\}$ uzavřená.

### Dopad na čísla

**Stav `COMPUTATIONALLY VERIFIED`.** Nová enumerace ze souvislých cen, včetně všech případů se dvěma a více řezy, dává následující počty porušení uzavřenosti. Ve jmenovateli jsou vždy právě čísla v dané třídě.

| Počet optimálních součinů | 2 až 200 000 | 200 001 až 1 000 000 | První porušení v celém rozsahu |
|---|---:|---:|---:|
| 0 | 0 / 38 161 | 0 / 148 303 | žádné |
| 1 | 183 / 53 823 | 930 / 210 670 | 3 772 |
| Alespoň 2 | 12 204 / 108 015 | 65 362 / 441 027 | 230 |
| Všechna čísla | 12 387 / 199 999 | 66 292 / 800 000 | 230 |

Celkem je to 78 679 porušení, z toho 1 113 v opomenuté třídě. V [MEASUREMENTS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/MEASUREMENTS.md#L54-L64) je skupina s alespoň dvěma řezy výslovně označena. Její výsledky a stejným způsobem omezené podskupiny ponechat. Uvést podmínku i u podskupin, pokud se přenesou mimo tuto tabulku. První porušení v 230 zůstává správné i bez podmínky, jeho původní zdůvodnění úplností průchodu však vyžaduje doplnění. Nekonečná rodina $230\cdot3^j$ nestojí na minimalitě.

**Nejmenší oprava.** V řádku 5 tabulky nahradit závěr o automatické uzavřenosti větou „The scan with at least two product roots first fails at 230. A separate check of single product roots first fails at 3772, so the unrestricted minimum is also 230.“ Ponechat registrovaný test s původním jmenovatelem. Chce-li autor měřit i nepodmíněné četnosti, stačí doplnit zvláštní vyhodnocení jednoho řezu pomocí uvedeného kritéria. Regresní test má ověřit množinu $T(3772)$, obě chybějící hodnoty a pro srovnání uzavřený případ $T(4)=\{1,2,4\}$.

### Reprodukce I1

Po přípravě a ověření dat popsaných v [CLAIMS.md](CLAIMS.md) použít `python3 -` s následujícím úplným vstupem, bez `-O`. Proměnná `W` označuje kořen znovuvytvořených dat. Nečte se výstup funkce `dense.py` ani její seznam kořenů. Nejprve se znovu spočtou všechny ceny do 3772. Poté se z cen ověřené vrstvy 1m vytvoří všechny součinové řezy postupně přes násobky menšího činitele. Dvojice s 1, s $n$ nebo se stejnými členy nemohou způsobit selhání. Komplementární dvojice se testují. Výpočet na jednom CPU AMD EPYC 9V45, Debian 13, CPython 3.12.16 trval 9,43 s.

```python
import os
from collections import Counter
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
C = (Path(os.environ["W"])/"1m"/"cost.bin").read_bytes()
N = 10**6
assert len(C) == N+1
dp = [0,1]
for n in range(2,3773):
    q = [dp[x]+dp[n-x] for x in range(1,n//2+1)]
    q += [dp[x]+dp[n//x] for x in range(2,isqrt(n)+1) if n%x == 0]
    dp.append(min(q))
assert bytes(dp) == C[:3773]
cuts = [[] for _ in range(N+1)]
for x in range(2,isqrt(N)+1):
    for n in range(x*x,N+1,x):
        if C[x]+C[n//x] == C[n]:
            cuts[n].append(x)
assert sum(map(len,cuts)) == 3864022
for lo,hi in [(2,200000),(200001,N)]:
    den,bad,first = Counter(),Counter(),{}
    for n in range(lo,hi+1):
        a = cuts[n]
        r = min(2,len(a))
        den[r] += 1
        T = set(a).union(n//x for x in a)
        if any((g:=gcd(x,y))>1 and g not in T for x,y in combinations(T,2)):
            bad[r] += 1
            first.setdefault(r,(n,a))
    print([(r,den[r],bad[r],first.get(r)) for r in range(3)])
print([(x,3772//x,C[x]+C[3772//x]) for x in range(2,62) if 3772%x == 0])
```

Výstup obsahuje třídu počtu součinů zastropovanou na 2, velikost třídy, počet porušení a první chybný vstup s menšími činiteli. Poslední řádek uvádí všechny potenciální řezy protipříkladu s cenami.

```text
[(0, 38161, 0, None), (1, 53823, 183, (3772, [46])), (2, 108015, 12204, (230, [2, 5]))]
[(0, 148303, 0, None), (1, 210670, 930, (200572, [82])), (2, 441027, 65362, (200008, [2, 4, 8, 46, 92, 184]))]
[(2, 1886, 26), (4, 943, 26), (23, 164, 26), (41, 92, 26), (46, 82, 25)]
```

## Další námitky prověřené při oponentuře

Tyto body nejsou dalšími chybami důkazu.

| Možná námitka | Verdikt a důvod |
|---|---|
| Omezení na konečně mnoho posunů předpokládá stabilitu celé rodiny | **Zamítnuta.** §2 rekonstrukce omezuje první stabilní index pomocí defektu původního čísla. Stabilita rodiny se teprve odvozuje. |
| Součin obou činitelů s velkými číslicemi by mohl přenést jednotky přes mezeru | **Zamítnuta.** Každý přenos spotřebuje dvě jednotky, počet přenosů je omezen i pro rozklady ve zvolené rezervě. Smíšené exponenty nutí jeden celý činitel do malého rozsahu. |
| Při přechodu na nový koeficient je vyžadována nesoudělnost $a,t$ | **Zamítnuta.** V (2) se děliteli společnému s $b$ zaplatí rezerva. V (4) se používá pouze $3\nmid a$ a $0<t<a$. |
| Jediný pokles používá nestabilní $t=1$ | **Bez vady.** Přímý důkaz §2 původního textu neaplikuje (4). Stabilita $t$ se používá až v cestě s více poklesy. |
| Pro velké $k$ by měla (4) fungovat i pro každé malé $a$ | **Zesílení vyvráceno.** Příklad 79, 53 dává odchylku i asymptoticky v $k$. Viz §13 rekonstrukce. |
| V (7) by výběr čísel mohl záviset na dosud neznámé ceně | **Zamítnuta.** $D_i$ se předepisuje z čekání a velikostí. Nízký blok určuje zbytek a (8) dává předběžnou váhu. Skutečná váha je ověřena následnou indukcí. |
| Skutečná stabilita pro $73\cdot3^{21}+79$ je důsledkem D | **Nevyplývá.** Práh D není lokalizován k tomuto exponentu a konečné kontroly nepostihnou celý konec. |

Pro čtenáře by pomohlo doplnit do C konkrétní postačující práh z §6 rekonstrukce a do diskuse Altmanovy otázky výslovnou substituci z §2. Obojí je odvoditelné z původního důkazu. Původní označení asymptotických výsledků nemusí kvůli I1 oslabit.
