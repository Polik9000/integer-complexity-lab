# T0050 · Předregistrace testu délky porušujících úseků (Q)

Zapsáno a commitnuto 2026-12-25 kolem 02:05 UTC, **před** spuštěním `test.py` na testovacích hlavách. Trénovací data a průzkum
(níže) už proběhly.

## Co se měří

Pro prvočíselnou hlavu $a$ je (Q) z T0047 (Tvrzení 3 (c)) celočíselné tvrzení:
- (Q⁻) v bodě $(K,c)$: každý rozklad $a3^K-c=xy$, $2\le x\le y$, s trojkově volnými částmi obou činitelů mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3K+C(a)+2$;
- (Q⁺) v bodě $(\beta,L)$: každý rozklad $a3^\beta+L=xy$, $2\le x\le y$, s trojkově volnou částí $x$ mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3\beta+C(a)+3$.

Porušení je *certifikované*, pokud $C(x)+C(y)$ shora odhaduje přesná hodnota z tabulky ($\le4\cdot10^9$) nebo explicitní výraz
(`ub.py`, ověřený přísným parserem `algorithms/expression.py`). $C(a)$ je vždy přesná hodnota z tabulky. $W^*_-(a)$, resp.
$W^*_+(a)$, je nejdelší certifikovaně porušující úsek ($W_c=K-\mathrm{len}_3c$, resp. $W=\beta-\mathrm{len}_3L$).

## Trénovací data (už spočítaná, `explore_small.py`, `side.py`, `train.py`)

- Data oponenta T0047 (224 prvočíselných hlav blokové rodiny, `train.py` → `train.txt`): hlavy jsou dlouhé (do 19 cifer) a
  tabulka dovoluje jen $W\le1$ až $9$. U 220 z 224 hlav sahá porušení až k hraně tabulky. **Růst se z nich změřit nedá**
  (cenzura).
- Všechny prvočíselné hlavy $5\le a<2187$ (325 hlav, přesně, $c,L\le26$; `explore_small.py` → `explore_small.txt`):
  - necenzurované hlavy (porušení končí aspoň 2 kroky před hranou): $W^*_-(a)\le4\delta(a)+0{,}16$ a $W^*_+(a)\le4\delta(a)+5{,}6$;
  - 101 porušení (Q⁻) **uvnitř vedlejšího režimu** definice ($W_c\ge\mathrm{len}_3a+\mathrm{len}_3c+2$; `side.txt`), všechna s
    $x=2$ nebo malým $x$, hlavně u hlav $a\equiv2\pmod3$; (Q⁺) ve vedlejším režimu $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$: 0 porušení;
  - průzkum za hranou tabulky (`ub.py`, hlavy 107, 59, 347, $c=1$): cena nejlepšího mostu minus $3K$ roste zhruba o $1/4$ na
    cifru (Hornerovo schéma s periodou 4), porušení končí u $W_c\approx12$.

## Předpovědi (testují se jen na nových hlavách)

Testovací hlavy, žádná z nich není v trénovacích datech:
- **T1 (přesně):** všechna prvočísla $2187\le a<6561$, $c,L\le26$, jen tabulka;
- **T2 (za hranou tabulky):** 24 prvočísel z $[2187,19683)$ s největším $\delta(a)$ (při shodě menší $a$). Pro každé
  $K$, resp. $\beta$, od hrany tabulky do $\min(34,\lceil4\delta(a)\rceil+12)$ a pro $c\in\{1,2\}$, $L\in\{1,2\}$ hledáme
  certifikované porušení přes `ub.py`. Strop je 25 CPU-min: co se nestihne, se zapíše jako nezkoumané.

Předpovědi (lineární model $T(\delta)=4\delta+O(1)$):
- **P1:** v T1 ani T2 není certifikované porušení (Q⁻) s $W_c>4\delta(a)+2$;
- **P2:** v T1 ani T2 není certifikované porušení (Q⁺) s $W>4\delta(a)+8$;
- **P3:** v T1 ani T2 není certifikované porušení (Q⁺) ve vedlejším režimu $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$.

Vyhodnocení:
- Porušení P1 nebo P2 vyvrací lineární model, což je **doklad pro nadlineární, např. exponenciální $T(\delta)$**.
  Porušení P3 vyvrací domněnku, že (Q⁺) platí už ve vedlejším režimu.
- Splnění je jen slabý doklad: `ub.py` je horní odhad, takže nenalezené porušení nic nedokazuje. Také rozsah $\delta\le7$ je
  malý.
- Nic z testu není důkaz ani vyvrácení (Q) s polynomiálním $T$.
