# F1 — numerické kontroly (záznam experimentu)

**Otázka.** Lze najít konečný protipříklad k některému mezikroku PROOF.md (Atlas E,
SHA `6dfb0af`)? Kontroly hledají chyby, nedokazují asymptotická tvrzení.

**Nezávislost.** Kód napsal posuzovatel F1 bez čtení kontrol Atlasu E
(`E-synthesis/checks/`, `evidence/`) a bez čtení D1/D2/D3. Repozitářový
`algorithms/c/complexity_table.c` byl použit jen jako černá skříňka pro
bytovou shodu tabulky.

## Soubory

| Soubor | Obsah |
|---|---|
| `ctable.c` | vlastní tabulka $C(n)$, $n\le N$ (definiční rekurence, přesné prořezání součtů v 128bitové aritmetice) |
| `f1_checks.py` | kontroly po oddílech PROOF.md (viz níže) |
| `results.json` | výstup posledního běhu všech sekcí |

## Prostředí

Intel Xeon 2,10 GHz, 4 jádra, 15 GB RAM, Linux 6.18; gcc 13.3.0 (`-O2`);
Python 3.13.18, numpy 2.5.3. Základní commit větve: `3a50dea` (`main`).
Kód je ve stejném commitu jako tento soubor.

## Příkazy

```bash
cd research/structure-atlas/F1-independent-audit/checks
gcc -O2 -Wall -o /tmp/ctable ctable.c
/tmp/ctable 387420489 /tmp/C.bin            # ~40 s, 387 MB, není commitováno
# křížová kontrola (druhá implementace):
gcc -O2 -o /tmp/repo_table ../../../../algorithms/c/complexity_table.c
/tmp/repo_table 387420489 /tmp/repo.bin && cmp /tmp/C.bin /tmp/repo.bin
python3 f1_checks.py /tmp/C.bin > all.out   # ~2 min CPU
```

Tabulka $N=3^{18}=387\,420\,489$: SHA-256
`2d196bed70e8ef1edda1357f3be95097f91bf22bbb7dd55eca824991d4450e0c`,
obě implementace byte po bytu shodné, prvních 20 hodnot = A005245.
Celkový čas CPU pod 5 minut (pod hranicí pravidla 11 v CLAUDE.md).

## Sekce a výsledky (běh 2026-12-21)

| Sekce | Co kontroluje (PROOF.md) | Rozsah | Výsledek | Status |
|---|---|---|---|---|
| `digits` | §2: $s\le 2^{\delta/e}$, mezera $\delta\ge e$ mimo $3^r$, $s\le C$ s rovností jen v 1, 2 | $1\le n\le3^{18}$ | 0 porušení (min. rezerva $-1{,}2\cdot10^{-14}$ = zaokrouhlení v rovnostních případech $2\cdot3^k$) | COMPUTATIONALLY VERIFIED (konečný rozsah) |
| `recurrence` | §3 věta A: $C(a3^k+b)-3k$ vs. $F(a,b)$; trajektorie $L_j(N)-3k$ vs. $F(a,3^jb)$ | $a,b\le60$, $a3^k+b\le3^{18}$ | horní mez nikdy porušena ($k\ge6$); shoda v největším $k$ u 3 479/3 600 párů; zbylých 121 párů je **pod** $F$ (před nástupem), např. $(1,17)$: $8,6,4,3,2,2,3,3,3,3,4,4,5,4,4,5,5,4$ vs. $F=5$ | OBSERVATION; žádný protipříklad, ale ani potvrzení asymptotiky |
| `ties` | §3 tvrzení o remízách | $a,b\le20$ s dosaženou cenou | 393 shod, 4 páry ($b=17$) mají navíc remízující součiny — před nástupem | OBSERVATION |
| `powerplus` | §4: $C(3^\ell+c)=3\ell+s(c)$ nakonec | $c\le400$ | horní mez nikdy porušena ($3^\ell>c$); 109 hodnot $c$ je v největším $\ell$ stále pod $s(c)$ | OBSERVATION |
| `planning` | §7 zpětné plánování s orákulem (4) | 1 884 úplně + 4 000 náhodných seznamů | 0 selhání | COMPUTATIONALLY VERIFIED (kombinatorika §7 za předpokladu (4)) |
| `construction` | §8.1–8.2 číslice, váhy, nízké bloky, přenosy, identita (5)–(8) | 939 běhů, $R\le4$, skutečná velká čísla (až ~$10^5$ ternárních číslic) | 0 problémů | COMPUTATIONALLY VERIFIED (aritmetika §8, ne složitostní tvrzení) |
| `insertion` | §6 (4) na úrovni $F$ pro sady splňující všechny předpoklady | 46 sad ($t\in\{2,5,7,8,10\}$) | 0 selhání (ve všech vítězí první skóre) | OBSERVATION |
| `insertion_drop` | §6 (4) se skutečným poklesem $g>0$ | 18 sad ($t=2$, $h=1$, $W=S=5$) | 0 selhání; pokles $g=2$ v $j=h$ ve všech 18 | OBSERVATION |
| `single` | §5 na úrovni $F$ | 3 sady | 0 selhání | OBSERVATION |

**Co kontroly neukazují.** Žádná z nich neověřuje větu E pro konkrétní posloupnost:
realizující vstupy mají v §8 počet číslic, který se v každé fázi zhruba zdvojí
($a_i\approx a_{i-1}^2$), a prahy „eventually“ jsou astronomické. Hodnoty $C_*$ a
$\gamma$ v sekcích `insertion*` a `single` jsou odhadnuty z tabulky (minimum přes
dostupná $j$), takže jde o konzistenční test vzorce (4), ne o jeho ověření.
