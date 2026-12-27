# Atlas II C · nezávislá oponentura rozšíření z auditu (PR #33)

Tato složka obsahuje druhou, nezávislou oponenturu pěti rozšíření z [auditu Atlasu II](../atlas2-independent-audit/REPORT.md)
v revizi `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35`. Původní výzkum ani soubory auditu se nemění.

**Hlavní text je [POSUDEK.md](POSUDEK.md).** Obsahuje verdikty, rekonstrukce důkazů, závislosti, originalitu
a návrhy oprav. [VYPOCTY.md](VYPOCTY.md) obsahuje přesné příkazy, prostředí, doby běhu, otisky a negativní kontroly.

## Verdikty ve zkratce

| # | Tvrzení | Verdikt |
|---|---|---|
| 1 | $\#U(X)\ge\exp((1/\ln2-\varepsilon)(\ln\ln X)^2)$, i pro $F_1$ | CORRECT (pro $F_1$ s doplněným krokem $F(1,x)=s(x)$, formálně v `HeadOne.lean`) |
| 2 | přesná konstanta H-0010 $c_5$ pro $\delta<4{,}75$ | CORRECT, CONDITIONAL (Altmanova věta a jediná implementace pokrytí) |
| 3 | minima předepsaných vzorů | CORRECT, není nové (nezávislé znovupotvrzení) |
| 4 | `AllHeads.lean` pro libovolný počet pozic | CORRECT, `FORMALLY VERIFIED` |
| 5 | opravená redukce `DomainMargin` | implikace CORRECT a formální, premisa otevřená, sourozenecké redukce potřebují stejnou opravu domény |

## Soubory

| Soubor | Účel |
|---|---|
| [POSUDEK.md](POSUDEK.md) | český posudek |
| [VYPOCTY.md](VYPOCTY.md) | reprodukce výpočtů |
| [ctable.c](ctable.c) | třetí nezávislý generátor tabulky $C(n)$ |
| [ubound.py](ubound.py) | nezávislé vyhodnocení meze H-0010 nad pokrytím, režim `strict` jako negativní kontrola |
| [covercheck.py](covercheck.py) | test úplnosti pokrytí proti tabulce |
| [tailcert.py](tailcert.py) | nezávislý certifikát ocasu $C_*(n)\ge v$ |
| [patscan.c](patscan.c) | nezávislý test minimality vzorů nad tabulkou |
| [heads.py](heads.py), [heads.txt](heads.txt) | pomocná data k bodům 4 a 5 |
| [HeadOne.lean](HeadOne.lean) | `Review.F_one`: $F(1,b)=s(b)$ |
| [Siblings.lean](Siblings.lean) | nesplnitelnost premis sourozeneckých redukcí s triviálním filtrem |
| [N5-upper.json](N5-upper.json) | výraz s 243 jedničkami pro $N_5$, ověřený `certificates/verify.py` |
| [DODATEK-PR37-38.md](DODATEK-PR37-38.md) | dodatek po uložení verdiktu: jak PR #37 a #38 mění význam tvrzení |
| [h0010scan.c](h0010scan.c) | konečná kontrola věty PR #37 pro všechna $n\le4\cdot10^9$ (dodatek) |

## Zaslepení

Výsledky PR #37 a #38 jsem před uložením posudku nečetl. Posudek a všechny jeho výpočty jsou v prvním commitu
této složky (`8851718`), odeslaném před otevřením obou PR. [Dodatek](DODATEK-PR37-38.md) vznikl až potom.
Verdikty o správnosti nemění. Popisuje, jak se mění jejich role. Hlavně bod 1 je řádově překonán mezí PR #38
a bod 2 je speciálním případem ruční věty PR #37.
