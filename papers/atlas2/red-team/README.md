# Oponentura H souhrnu Atlasu II (independent-context AI check, same model)

Oponent H prošel `main.md` a `PREHLED.md` (stav `4bc1430`) proti RESULTS.md, poznámkám, Leanu a logům a hledal tvrzení
silnější než jejich doklad. Řídicí repozitář ani recenze nečetl (`timeline-H.txt`). Výsledek: 11 nadhodnocení,
12 nepřesností a překlepy (`notes-H.md`). Shodu potvrdil u všech 27 položek tabulky přesných minim (proti logům), u citací
Leanu (doslovně) a u konstant.

Opravy (commit po `4bc1430`): všechny body zapracované v `main.md` a `PREHLED.md`. Dva body se týkaly přímo RESULTS.md:
- R-0322: věta „žádný práh bez Λ nefunguje“ byla silnější než příklad $C(3^{14}+17)=46$, přeformulováno;
- R-0329: štítek `FORMALLY VERIFIED` se týká jen nerovnosti `dip`/`dip_corollary`, důsledky pro prahy jsou ruční.

U R-0332, R-0335 a R-0336 chyběly negativní kontroly na úrovních 40–43. Dodatečně běží jako EXP-0013 run 3. Bibliografie
je doplněná o Altman 2015, TCS 2016 a AZ2012 Thm 4.4. Počet negativních kontrol v T0018 je opravený ze 45 na 40.
