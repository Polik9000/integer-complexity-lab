# T0056 · oponentura v novém kontextu (25. 12. 2026)

Šest agentů v nových kontextech. Tři recenzenti dostali zadání, README a kód. Každého pak prověřil ověřovatel, který
nálezy reprodukoval a pokusil se je vyvrátit. Recenzenti a ověřovatelé jsou modely AI, ne lidé.

| role | co dělal | verdikt |
|---|---|---|
| důkaz | Lemma P, Důsledek P, Věta S, Věta 1 řádek po řádku. Vlastní nezávislé $F$ (shora dolů), přepočet všech čísel | fatální chyba žádná. F1 major, F2 a F3 minor, F4 a F5 poznámky |
| řešič | `expsolve.py` a `stab_r2.py` řádek po řádku. Asi 26 000 náhodných rovnic s podstrčeným řešením a 3 500 soustav typu $(\Sigma)$. Hrubá síla s exponenty až 13 (T0015) a 9 (T0020) | konečný krok nevyvrácen: 0 chybějících, 0 nekorektních. Čtyři poznámky N1–N4 |
| reimplementace | druhý řešič od nuly, bez čtení `expsolve.py`, `stab_r2.py` a `check_alg7.py` (shlukové lemma, jiný algoritmus) | stejná množina řešení jako README. Jedna poznámka k počítání rodin |

Ověřovatelé potvrdili všechny nálezy jako skutečné. Navíc přestavěli pokrytí T0020 od nuly (SHA-256 souhlasí), instrumentovali
řešič a hrubou silou prošli všech 31 132 přeskočených dvojic obou pokrytí: 0 řešení.

## Nálezy a co se s nimi stalo

- **F1 (major): H-0013 neplatí přímo na svém prahu.** V přesné tabulce ($N\le4\cdot10^8$) je pět dvojic (člen, $k$) s
  $k\ge\ell+\ell_{r-1}$ a $C(N)\le3k+C(a)+2$, vždy s $\ell\le6$:
  $r=1$: $(\ell,k)=(3,5),(5,7)$; $r=2$: $(\ell,\ell_1,k)=(5,4,9),(6,3,9),(6,3,11)$. EXP-0017 je minul, protože začínal
  až u $k=\ell+6$. EXP-0018 měl jen $\ell\ge17$. Bod $(5,4,9)$ už zmiňuje `T0025-gapped-members/red-team/phase1.md`
  (jako vyvrácení konstant $(1,1,1)$), do H-0013 se ale nepropsal.
  **Oprava:** `h0013_refute.py` (sken celé tabulky, $C(a)$ i z vlastního prostého DP) a pět certifikátů
  `certificates/atlas2/ATLAS2-T0056-H0013-*.json` (přijímá je `verify.py`, upravené kopie odmítá). H-0013 má štítek `REFUTED`
  a opravené znění H-0015 ($\ell\ge7$) má předregistrovaný test T1, který prošel. Opraveny R-0347 a RQ-10 a README
  (oddíl „H-0013 na svém prahu“).
- **F2 (minor): indexace v Důsledku P.** Zápis $\sum_{i<r}$ s $\ell_0$ dával $r$ mocnin navíc, zatímco počty v důkazu
  počítají $r$ mocnin včetně $3^\ell$. Při té konvenci a $r=1$ chybělo $\ell\ge3$: pro $a=20=3^2+11$, $b=7$ je
  $F=C_*(a)+2$. **Oprava:** $a=3^\ell+\sum_{i=1}^{r-1}3^{\ell_i}+11$, $3\le\ell_1<\dots<\ell_{r-1}<\ell$, pro $r=1$ navíc
  $\ell\ge3$, stejně v poznámce za Větou 1. Lean (`plus_three_r1`) už $\ell\ge3$ předpokládal.
- **F3 (minor): Lemma P(ii) pro $b=0$.** **Oprava:** přidán předpoklad $b\ge1$ (Důsledek P se netýká, tam je $b>2$).
- **F4 (poznámka): štítek Věty S.** Věta je o všech $\ell$ a její konečný krok je výstup nového řešiče.
  **Oprava:** štítek zní `PROVEN` za podmínek (INV$_{34}$) a správnosti počítačového kroku. Ten je doložen dvěma nezávislými
  implementacemi s různými algoritmy (`expsolve.py`; `red-team/reimpl/clusolve.py`) a hrubou silou. Slova `COMPUTATIONALLY
  VERIFIED` pro tvrzení o všech $\ell$ už se nepoužívají.
- **F5 (poznámka): chyběl oddíl o Leanu.** Doplněn.
- **N1:** docstring řešiče vynechal třetí důvod zahození větve (gcd koeficientů rovnosti nedělí konstantu). Doplněno.
  Instrumentace ukázala, že se tento důvod v reálných bězích uplatní 1,3–2,5 tisíckrát. Je korektní.
- **N2:** rovnost bez koeficientu $\pm1$ a limit uzlů končí výjimkou, nikdy tichým vynecháním. Doplněno do README a docstringu.
  Všechny reálné běhy doběhly s návratovým kódem 0.
- **N3:** přeskočené dvojice se uvnitř nástroje nekontrolovaly hrubou silou. **Oprava:** `stab_r2.py --brute` je teď
  kontroluje také (výpis „MISSED by skip“). Přepočet: 0 u obou pokrytí v obou režimech.
- **N4:** rodiny bez bodu v krabici by se nepočítaly. Ve všech bězích jich je 0, sloupec doplněn do tabulky.
- **Reimplementace F1:** počet „rodin“ závisí na parametrizaci (10 u `expsolve`, 8 maximálních, 14 u `clusolve`).
  **Oprava:** README vypisuje množinu řešení pro $J=0$ explicitně.

## Druhá implementace (`reimpl/`)

`clusolve.py` od recenzenta (jen cesty změněny na relativní). Metoda: rozdělení $e\in\mathbb N^d$ ($d\le3$) podle uspořádání,
každý parametr malý (výčet) nebo velký ($\ge H$, $3^H>f(1)$). Shlukové lemma: shluky členů levé strany oddělené mezerou
$\ge H$ nesou po sobě jdoucí úseky trojkových „atomů“ pravé strany $2\cdot3^J,3^{J+2},3^{J+p},3^{J+p+q}$. Odtud afinní
rodiny a přesný test neprázdnosti.

```
cd <scratch>; export PYTHONPATH=<repo>/research/atlas2/T0056-H0013-r2/red-team/reimpl
python3 $PYTHONPATH/run.py a 0      # 29 surových rodin (14 po sloučení), vše na E, přebytek 0; 39 s
python3 $PYTHONPATH/run.py lead 0   # 0 rodin; 37 s
python3 $PYTHONPATH/report.py a 0   # sloučený výpis
python3 $PYTHONPATH/verify.py a 0 pkl 80 40 14   # hrubá síla, exponenty do 80/40/14 podle d: 44/44 bodů
python3 $PYTHONPATH/synth.py        # syntetické testy s 1–3parametrickými rodinami
```
`run.py` zapisuje `res_*.pkl` do pracovního adresáře. Výstup přepočtený 25. 12. je, až na časy, totožný s výstupem
recenzenta. Bez přeskakování dvojic dává `clusolve` stejný výsledek. Je to tedy nezávislá kontrola i pro přeskakovací
pravidlo.

Ověřovatel reimplementace ještě kontroloval, že shoda řešičů není artefaktem společného parseru: vlastní parser formátu
pokrytí se na všech 8 280 řádcích shoduje s `ldp.t_poly` až na pořadí proměnných.

## Hlášení a závěrečná kontrola

Strukturovaná hlášení všech šesti agentů jsou v `reports/proof.md`, `reports/solver.md` a `reports/reimpl.md`. Jsou
neupravená, jen lokální cesty jsou zkrácené. Pomocné skripty recenzentů (náhodné testy, větší krabice hrubé síly,
instrumentace) zůstaly v dočasném adresáři a uložené nejsou. Hlavní kontroly jde zopakovat uloženými nástroji:
`stab_r2.py --brute E` s větším `E`, `reimpl/verify.py` a `reimpl/synth.py`.

Po zapracování proběhla **kontrola záznamu** na commitu c05ebbd (`reports/record-check.md`). Reprodukce z čisté kopie dala
stejné výsledky a certifikáty bajt po bajtu. Auditor konzistence našel jednu věcnou chybu: v RQ-10 stálo, že pro $X^c$
stačí práh subexponenciální v $r$. Potřeba je práh lineární v $\ell+r$ (R-0354(a), $d=1$). Dál našel několik
nepřesností, mimo jiné: okno R1 testu T1 nebylo celé nové, protože 6 ze 150 dvojic už viděl sken tabulky a 23 leží
v rozsahu tabulky $4\cdot10^9$ z T0025. U některých tvrzení chyběly podmínky. Štítek u Algoritmu 7 neodpovídal pravidlu
B-6. Hash výstupu `check_alg7.py` závisel na čase běhu. Všechno je opravené v následujícím commitu.

## Co oponentura nepokrývá

- Správnost pokrytí $S_{34}$ (INV$_{34}$): převzato z T0015/T0020 (oponentura G), zde nepřezkoumáno.
- Důsledek 5 z T0041 a Věta W (R-0356): zkontrolována jen použitelnost, ne důkaz.
- Recenzenti i ověřovatelé jsou stejný model v nových kontextech, ne lidé.
