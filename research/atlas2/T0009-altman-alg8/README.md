# T0009 · Altmanův Algoritmus 8 na nerozhodnutých svědcích z T0004

Atlas II, stopa B, vlastní úkol (`…/loop/tasks/T0009-self.md`).

## Program

- **Zdroj:** H. Altman, balík `lowdefect` (Haskell), https://hjaltman.github.io/lowdefect.tar.gz, SHA-256
  `485b3cb220bac66f6303ee006461e55de8865899be02e36158153e14eb62ef36` (staženo 2026-12-23). Algoritmus 8 je popsán i
  s důkazem správnosti v Altman, *Integers* 18 (2018) A45 = arXiv:1606.03635, §6.2. Správnost algoritmu je `LITERATURE`,
  důkaz jsme nekontrolovali.
- **Kontrola kódu před spuštěním (CLAUDE.md §3.12):** zdrojové soubory jsme přečetli. Jde o čistý výpočet: vstup jen
  z argumentů příkazové řádky, výstup jen tiskem, žádná síť ani zápis souborů. Kód jsme jen přeložili a spustili. Do
  repozitáře se nekopíruje, je mimo něj.
- **Překlad:** GHC 9.4.7 (apt), `ghc -O2 stabinfo.hs`. Prostředí: 4 vCPU Intel Xeon 2,3 GHz, 15 GB RAM, Linux.
- **Volání:** `timeout 900 ./stabinfo -s -a n`. Výstup `(C(n), [(j, d_j), …])` je složitost a seznam **všech** kladných
  poklesů (krok, velikost). Bez `-a` vypisuje `(K(n), C_*(n))`.

## Výsledky

| n | $\delta_{st}$ | výstup | čas | závěr |
|---|---:|---|---:|---|
| 107 (kalibrace) | 3,24 | `(1,15)` | s | $K=1$, $C_*=15$, shoda s tabulkou a s Altman A45 Thm 9 |
| 683 (kalibrace) | 2,18 | `(1,20)` | s | $K=1$, $C_*=20$, shoda |
| 1 787 | 3,55 | `(25,[(3,1)])` | 234 s | vzor přesně $(0,0,1)$, $K=3$ |
| 3 643 | 3,61 | `(27,[(5,1)])` | 267 s | vzor přesně $(0,0,0,0,1)$, $K=5$ |
| 10 929 | 3,61 | `(30,[(4,1)])` | 297 s | vzor přesně $(0,0,0,1)$, $K=4$; souhlasí s $10929=3\cdot3643$ |
| 14 513 | 3,83 | — | >900 s | nerozhodnuto |
| 3 019 | 4,12 | — | >900 s | nerozhodnuto |
| 38 249 | 4,19 | — | >900 s | nerozhodnuto |
| 166 571 | ≈6,3 | — | >300 s | nerozhodnuto |

Všechny rozhodnuté výstupy souhlasí s naší tabulkou do horizontu: poklesy jsou ve stejném kroku a stejně velké, a za
nimi je tabulka konstantní (1787: $L_j=25,25,25,24,\dots,24$ pro $j\le13$). Doba běhu roste s $\delta_{st}$ velmi strmě,
z asi 4 minut při $\delta_{st}=3{,}6$ na víc než 15 minut při $3{,}8$. Altman (§6, s. 13) píše, že dobu běhu určuje hlavně
$\delta_{st}$.

**Nová přesná minima.** Dolní meze dává tabulka (`COMPUTATIONALLY VERIFIED`): nejmenší $n$ s kladným poklesem v kroku
$h=3,4,5$ je 1 787, 10 929, 3 643 (přepočteno 2026-12-23, `leastdrop`). Číslo menší než tato mez tedy nemůže mít
$K=h$ ani vzor končící v kroku $h$. Horní meze dávají Altmanovy výstupy. Dohromady:
- $w((0,0,1))=1787$ a nejmenší $n$ s $K(n)=3$ je 1 787;
- $w((0,0,0,1))=10929$ a nejmenší $n$ s $K(n)=4$ je 10 929;
- $w((0,0,0,0,1))=3643$ a nejmenší $n$ s $K(n)=5$ je 3 643.

**Štítek.** Podle pravidla B-6 (CLAUDE.md §4) jsou to `CONJECTURE` se silnou podporou. Horní strana stojí na jediném
programu třetí strany, který implementuje algoritmus z literatury, a nemáme pro ni certifikát dolní meze s pevným zněním,
který by šel zkontrolovat naším checkerem. Dolní meze jsou `COMPUTATIONALLY VERIFIED`. Předtím byly přesně známy jen
$w((1))=1$, $w((2))=683$ a $w((3))=166571$, z Altmanovy Věty 9(2).

## Co dál

- 3 019 by rozhodlo $w((0,1))$; naše tabulka má interval $[3019,3641]$. Plán jednoho běhu s limitem 4 CPU-h a 8 GB je
  v `experiments/EXP-0012-alg8-3019/README.md`.
- Pro štítek `COMPUTATIONALLY VERIFIED` by bylo potřeba, aby program vypisoval pokrytí (dobré pokrytí $B_r$ z §3 Altmana),
  a k tomu nezávislý checker. To je samostatný úkol.

*Doplněk (2026-12-24):* štítek R-0327 byl v T0015 povýšen na `COMPUTATIONALLY VERIFIED` (vlastní certifikáty podle B-6,
shoda s Altmanovým programem) a 3019 bylo rozhodnuto: $w((0,1))=3019$ (R-0332).
