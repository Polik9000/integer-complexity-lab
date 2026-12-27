# Atlas II D: nezávislá oponentura formalizace a nové horní meze (PR #34)

Oponentura PR #34 (`research/atlas2-exponential-lean`, hlava `afaa260`). Prověřuje obě hlavní věty:
- dolní mez $K^{\rm st}_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro reálná $D\ge9$;
- horní mez $K^{\rm st}_{\max}(D)\le4096(D+2)^2\,2^D$ pro reálná $D\ge0$.

**Začněte souborem [`POSUDEK.md`](POSUDEK.md)**: verdikt, kontrolní seznam zadání, nálezy, doporučené statusy a
doporučení pro článek.

## Obsah

| Cesta | Obsah |
|---|---|
| [`POSUDEK.md`](POSUDEK.md) | hlavní posudek (česky) |
| [`lean-audit/`](lean-audit/) | nezávislá Lean formulace obou vět: vlastní definice (`Spec.lean`), 21 předem připnutých výroků (`scripts/Pinned.lean`), důkazy z formalizace PR #34 (`Bridge.lean`, `Main.lean`), úplná kontrola `scripts/check.sh` |
| [`kontroly/jadro/`](kontroly/jadro/) | export důkazových termů a kontrola nezávislými jádry (`nanoda_lib`, `lean4lean`, `con-ron`, `con-leche`), pozměněné exporty |
| [`kontroly/negativni/`](kontroly/negativni/) | podvržené chyby v kopiích PR #34 (`skipKernelTC`, axiom, `sorry`), záměny definic v `lean-audit`, `native_decide` |
| [`kontroly/horni/`](kontroly/horni/) | numerické kontroly horní meze (všechny optimální součty do $3^{18}$, přehrání indukce), uzávěr závislostí, přímý důkaz bodové meze |
| [`kontroly/pr32/`](kontroly/pr32/) | kompatibilita s PR #32: aplikace diffu, `merge-tree`, plná kontrola sloučeného stromu |
| [`posudky/`](posudky/) | dílčí posudky: vrstva výroků dolní meze, aritmetické jádro dolní meze, horní mez a `UPPER.md`, původnost |
| [`posudky/overeni/`](posudky/overeni/) | protiověření každého dílčího posudku samostatným agentem, s vlastními skripty |

## Rychlá reprodukce

```bash
export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=2
# PR #34 sám (v čisté kopii): bash lean-real/scripts/check.sh
cd research/atlas2-formalization-audit/lean-audit
lake exe cache get
bash scripts/check.sh               # 21 připnutých výroků, axiomy, nezávislost, přehrání jádrem, mutace
```

Ostatní kontroly mají vlastní README s přesnými příkazy, časy a kontrolními součty.

## Zástupné cesty v textech

V posudcích a výstupech jsou lokální cesty nahrazeny zástupnými jmény:
- `$REPO`: kořen repozitáře;
- `$AUDIT`: tento adresář;
- `$PR34`: sestavená nedotčená kopie z `git archive afaa260 lean lean-real lean-cert`;
- `$SCRATCH`: dočasný pracovní adresář.

Velké soubory se nedávají do repozitáře: exporty kolem 90 MB, tabulka $C(n)$ s 387 MB, stažená PDF. U každého je
uvedena velikost, SHA-256 a způsob, jak ho znovu vytvořit.

## Co tato větev nemění

Žádný soubor PR #34, PR #32 ani PR #33 se nemění, stejně jako `RESULTS.md`, `RESEARCH_LOG.md` a `BIBLIOGRAPHY.md`.
Návrhy zápisů jsou v `POSUDEK.md`, oddíl 14. Nic se nemerguje a nikdo nebyl kontaktován.
