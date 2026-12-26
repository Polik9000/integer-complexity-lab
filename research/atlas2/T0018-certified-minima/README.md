# T0018 · Přesná minima vzorů a nejmenší Δ = 3, 4 přes certifikáty z T0015

Vlastní úkol `…/loop/tasks/T0018-self.md`. Stojí na certifikátech stabilní složitosti z
[`../T0015-alg8-certificate/`](../T0015-alg8-certificate/README.md). Moduly odtud (`ldp.py`, `build.py`, `alg7.py`,
`certlib.py`) se importují beze změny.

## Hromadný režim

`batch_cert.py` sestaví pokrytí $S_2,\dots,S_{k_{\max}}$ jedním během `build.Builder`. Kanonické SHA-256 kontroluje proti
T0015 ($S_{34}$ `ea030a66…`, $S_{40}$ `bc26e1f5…`) a pak pro každou dvojici $(n,v)$ provede:
1. přesný celočíselný test proveditelnosti $(v-1)-3\log_3n<K\delta(2)$;
2. Algoritmus 7 v obou implementacích (`solve` a `solve_brute` se musí shodovat);
3. kontrolu konzistence s tabulkou.

Vypíše pevné znění tvrzení a verdikt. Položky s $3^{v-1}<n^3$ jsou triviální (ACCEPT z $\|m\|\ge3\log_3m$).
`shared_brute.py` sdílí výčet `solve_brute` pro všechny cíle jedné úrovně. Podle Lemmatu 6.1 dává tytéž množiny jako
výpočet po jednotlivých $n$, ověřeno na 6×120 cílech bez rozdílu.
**Negativní kontrola:** 40 nepravdivých tvrzení (opraveno z 45 po oponentuře H; úrovně 23–30) ($v=v_{obs}+1$) odmítl Algoritmus 7 ve všech případech (`logs/negctl.log`).

## Přesná minima vzorů (`logs/t2_fixed.log`)

Dolní meze jsou minima prefixu z T0004 (tabulka). Certifikát $C_*(n)=v_{obs}$ k nim dodá celý vzor poklesů, takže
$w(\text{vzor})=n$ přesně. Výsledek: **23 vzorů certifikováno, 0 REJECT, 8 mimo dosah $S_{40}$.**

| vzor | $w$ | $C_*$ | K | | vzor | $w$ | $C_*$ | K |
|---|---:|---:|---:|---|---|---:|---:|---:|
| 01 | 3 019 | 26 | 34 | | 012 | 11 553 779 | 49 | 34 |
| 02 | 55 997 | 34 | 34 | | 021 | 30 450 419 | 52 | 40 |
| 03 | 2 657 849 | 44 | 34 | | 101 | 127 507 | 36 | 34 |
| 04 | 40 324 589 | 52 | 34 | | 102 | 2 272 463 | 45 | 40 |
| 11 | 22 643 | 32 | 34 | | 201 | 1 150 763 | 43 | 40 |
| 13 | 93 019 847 | 55 | 40 | | 0001 | 10 929 | 29 | 34 |
| 21 | 203 999 | 38 | 34 | | 0002 | 229 553 | 38 | 34 |
| 001 | 1 787 | 24 | 34 | | 0003 | 44 812 401 | 53 | 40 |
| 002 | 85 523 | 35 | 34 | | 1001 | 153 071 | 37 | 34 |
| 003 | 6 586 523 | 48 | 40 | | 1002 | 9 224 819 | 49 | 40 |
| 011 | 670 739 | 41 | 34 | | 2001 | 1 377 359 | 43 | 34 |
| 4 | 4 721 323 | 46 | 34 | | | | | |

Mimo dosah $S_{40}$ (potřebná úroveň v závorce): 12 (48), 22 (45), 31 (54), 111 (46), 202 (41), 0011 (43), 0012 (42),
0101 (43). Pro tyto vzory zůstávají v T0004 jen dolní meze.

## Nejmenší n s Δ(n) = 3 a Δ(n) = 4 (`logs/delta3.*`, `logs/delta4.*`)

$\Delta(n)=C(n)-C_*(n)$. Pro dolní mez je potřeba certifikovat $\Delta\le2$ (resp. $\le3$) pro všechna menší $n$. Použité
nástroje: triviální případy; násobky tří přes $\Delta(3m)\le\Delta(m)$, což plyne z $C_*(3m)=C_*(m)+3$ a
$C(3m)\le C(m)+3$ (u 500 vzorků navíc přímo, vše ACCEPT); a certifikáty Algoritmu 7.
- **Δ = 3:** první kandidát z tabulky je 166 571 a certifikát dává $C_*=36$, tedy $\Delta=3$ přesně. Pro všechna menší $n$
  dává certifikát $\Delta\le2$: 22 151 triviálních, 42 221 přes násobky tří a 102 196 certifikátů Algoritmu 7. Výjimkou jsou
  **98 999 a 103 319**, které vyžadují $K=43$, resp. 42. **Nejmenší n s Δ = 3 je tedy jedno z {98 999, 103 319, 166 571}**
  (dříve interval $[1439,166571]$).
- **Δ = 4:** 4 721 323 má certifikované $\Delta=4$. Pro všechna $n<590\,399$ je certifikováno $\Delta\le3$ (296 672
  certifikátů, 194 528 triviálních, 99 198 odvozených). Číslo 590 399 vyžaduje $K=44$. **Nejmenší n s Δ = 4 leží
  v $[590\,399,\ 4\,721\,323]$** (dříve dolní mez 11 807). Z toho také $\Delta(98\,999)\in\{2,3\}$, $\Delta(103\,319)\in\{1,2,3\}$
  a přesné $\Delta=3$ pro 166571, 203999, 241883, 377387, 498347, 555287, 564779, 575819.

## Štítky

`COMPUTATIONALLY VERIFIED` podle B-6 (certifikát přijatý checkerem s pevným zněním, nepravdivé varianty odmítnuté), jednou
implementací pokrytí. Podmínky jsou stejné jako u R-0332: věty z literatury (AZ2012 Thm 4.4, Altman 2015 Thm 4.10,
TCS 2016 Thm 4.8 a Prop. 2.14, A45 Lemma 6.1) a tabulka EXP-0011. Pravidla prořezávání prošla oponenturou G.

## Reprodukce

```
export ICL_COST_BIN=/path/to/cost.bin
python3 batch_cert.py --file t2_items.txt --kmax 40 --policy fixed     # vzory, asi 14 min (sestavení S_40 asi 4 min)
python3 least_delta.py ...                                             # viz hlavička skriptu, asi 10 + 6 min
```
Velké výstupy se necommitují: `logs/delta3.jsonl` (13 MB, SHA-256 `b3725745…91e6c`), `logs/delta4.jsonl` (38 MB,
`6f03b861…2530`) a pomocné pole $\Delta_{obs}$ do $10^7$ (`92452d6e…7ff9`). Souhrny `*.summary.json` a logy commitnuté jsou.
Zbylé případy by rozhodly úrovně $S_{41}$ až $S_{44}$ (plán EXP-0013).

## Doplněk: EXP-0013 (pokrytí $S_{41..43}$)

Všech šest certifikátů prošlo (`experiments/EXP-0013-coverings-41-43/`): $C_*(98999)=37$, tedy $\Delta(98999)=2$;
$C_*(103319)\ge37$, tedy $\Delta(103319)\le2$. **Nejmenší $n$ s $\Delta(n)=3$ je tedy 166 571.** Dále přesně
$w((2,0,2))=54208439$, $w((0,0,1,2))=36727331$, $w((0,0,1,1))=2671367$ a $w((0,1,0,1))=1902899$, takže certifikovaných vzorů je
27 z 31. Mimo dosah zůstávají 22 (45), 111 (46), 12 (48), 31 (54) a nejmenší $\Delta=4$ (590 399 potřebuje $K=44$).

## Co by stálo rozhodnout nejmenší Δ = 4 (`needK.py`)

V intervalu $(590\,399,\ 4\,721\,323)$ je 2 613 766 netriviálních čísel nedělitelných třemi, pro která je potřeba
certifikovat $C_*(n)\ge C(n)-3$. Úroveň nad 40 z nich potřebuje 91, nad 44 jich potřebuje 8 a nad 48 dvě. První překážka
je 1 081 079 (realizace vzoru 12), které potřebuje $K=48$. Úroveň 44 by tedy zvedla dolní mez nanejvýš na 1 081 079.
K úplnému rozhodnutí je potřeba aspoň $S_{48}$. Odhad podle růstu $\times1{,}4$ párů a $\times1{,}7$ času na úroveň je přes 3 h
jen na sestavení, což se do jednoho běhu s limitem 2 h nevejde bez ukládání úrovní.

## Doplněk: negativní kontroly 40–43 a druhá implementace (2026-12-24)

EXP-0013 run 3: nepravdivá tvrzení na úrovních 40, 41, 42 a 43 byla všechna odmítnuta. Druhá, nezávislá implementace
(`../T0020-second-implementation/`) přijala všech 23 položek dávky i čtyři položky z úrovní 41–43 a potvrdila 98 999
a 103 319. Navíc $C_*(217697)=39$, tedy nejmenší $n$ s $K=8$ je 217 697. To potvrdila i tato implementace (EXP-0013 run 4,
R-0337).

