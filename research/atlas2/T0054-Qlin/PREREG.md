# T0054 · Předregistrace: zpětné hledání dlouhých porušení (Q) u prvočíselných hlav

Zapsáno 2026-12-25 09:37 UTC, před během pro $\ell\ge8$. Commit s tímto souborem předchází všem výsledkům pro $\ell\ge8$.

## Otázka

Úkol T0054 chce rozhodnout (Q_lin) pro prvočíselné hlavy $a\equiv2\pmod3$. (Q_lin) je (Q) s prahem $A_1\ell+B_1$, a to pro
polynomiální podíl hlav každé úrovně. Krok 1 zadání: pokusit se sestrojit rodinu porušení, jejichž délka $W$ roste lineárně
v $\ell$ s libovolně velkou konstantou.

Měření vyhledává porušení „zpětně“. Pro levného dělitele $M$ (součin až dvou bloků $3^e\pm1$, $(3^e\pm1)/2,4,8$ a malého
násobku $s\le20$) dopočte hlavy $a$, pro které $M$ dělí $a3^K-c$ (minus), resp. $a3^K+L$ (plus), kde $c,L\in\{1,2,4,5\}$.
Porušení se certifikuje explicitní horní mezí $C_{ub}(M)+C(r)<3K+C(a)+2$ (minus), resp. $+3$ (plus). Zde $r=Z/M\le4\cdot10^9$
a $C(r)$, $C(a)$ jsou přesné hodnoty z tabulky EXP-0011. Podmínky na 3-volné části jsou stejné jako v T0050 (`qlib`).
Hledají se jen úseky s $W\ge\mathrm{len}_3(a)=\ell+1$.

Na otázku odpovídají dvě veličiny:
- **nejhorší případ**: $\max W/\ell$ na úrovni $\ell$;
- **typický případ**: podíl prvočísel $a\equiv2\pmod3$ úrovně $\ell$ s certifikovaným porušením pro $W\ge A\ell$, kde
  $A\in\{1,1{,}5,2,2{,}5,3\}$.

Pohřbení (Q_lin) by vyžadovalo, aby podíl pro každé $A$ šel k 1 (README, Tvrzení 1).

## Pilot (už proběhl, zveřejněno)

`pilot_l6_7.txt` obsahuje běh stejného skriptu na $\ell=6,7$ (EMAX 30), 14 s. Výsledky:

| $\ell$ | max $W/\ell$ (minus, plus) | podíl $W\ge2\ell$ (minus, plus) | podíl $W\ge3\ell$ |
|---|---|---|---|
| 6 | 2,83 · 2,67 | 0,071 · 0,283 | 0 · 0 |
| 7 | 2,29 · 2,29 | 0,011 · 0,061 | 0 · 0 |

Plus-strana nemá žádné porušení v režimu stran ($W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$). Dřívější verze skriptu s limitem
50 hlav na třídu běžela na hlavách 729–6561, s podobným výsledkem (max $W/\ell$ 3,00 a 2,83 pro $\ell=6$).

## Plánovaný běh

```
cd research/atlas2/T0054-Qlin
python3 revsearch.py <cost.bin> 8 15 36 20 6 viol_l8_15.json > revsearch_l8_15.txt
```
Kód je na commitu s tímto souborem. Předpokládaná doba je pod 30 min CPU, 1 jádro; paměť do 1 GB (síto do $3^{16}$, mapovaná
tabulka). Časový limit 30 min. Pokud běh limit překročí, uvedu hotové úrovně a nedokončené nebudu vyhodnocovat.

## Předpovědi

- **P1 (nejhorší případ neroste):** pro každou stranu platí $\max_{\ell\in[12,15]}\max W/\ell\ \le\ \max_{\ell\in[8,11]}\max W/\ell$.
- **P2 (dlouhá porušení řídnou):** pro každou stranu je podíl hlav s $W\ge2\ell$ na úrovni 15 menší než na úrovni 8.
- **P3 (žádné extrémy):** pro $\ell\in[8,15]$ neexistuje certifikované porušení s $W\ge3{,}5\ell+4$.
- **P4:** pro $\ell\in[8,15]$ neexistuje certifikované plus-porušení v režimu stran.

## Co výsledek znamená a co ne

- **Pokrytí s $\ell$ klesá:** kofaktor musí splnit $r\le4\cdot10^9$, tedy $M\ge a3^K/(4\cdot10^9)$. Potvrzení P1 a P2 je proto
  slabý důkaz, protože pokles může být artefakt pokrytí.
- Selhání P1 nebo P2 (růst navzdory klesajícímu pokrytí) je silnější signál:
  - růst podílu u $W\ge2\ell$ by mluvil pro pohřbení (Q_lin) s $A_1\le2$;
  - růst $\max W/\ell$ by zpochybnil heuristiku „$W^*\approx\ell+O(\log\ell)$ pro typické hlavy, strukturované do $\approx3{,}5\ell$“.
- Nenalezené porušení neříká nic o platnosti (Q): hledání pokrývá jen certifikáty tvaru „levný $M$ krát kofaktor v tabulce“.
- Výsledek bude mít štítek `COMPUTATIONALLY VERIFIED` pro nalezená porušení (každé je explicitní horní mez s přesnými
  hodnotami z tabulky) a `OBSERVATION` pro trendy.
