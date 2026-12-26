# T0052 · Předregistrace: záporné sdílení na tabulce (zapsáno před spuštěním testu)

**Co se měří.** Uzel $Z=H3^K-c$ ($H\ge2$, $3\nmid H$, $1\le c<3^K$, $3\nmid c$, $c\le242$) je *záporně sdílející*, když
$\delta(Z)<\delta^{obs}_{st}(H)-0{,}93$. Jde o podmínku z $W_{\mathrm{neg}}$ (T0048, Důsledek 3), v níž $\delta_{st}$ nahrazuje
pozorovaná hodnota $\delta^{obs}_{st}(H)=\min_j C(3^jH)-3j-3\log_3H$ přes $3^jH\le4\cdot10^9$. Ta je $\ge\delta_{st}(H)$, takže
nalezený uzel je jen kandidát. Délka bloku je $W=K-\mathrm{len}_3c$. Skript: `negshare.py` (přesná tabulka EXP-0011).

**Trénovací data (už viděná, `train_negshare.txt`, hlavy $2\le H<729$):**
- 868 564 bodů, 343 kandidátů u 105 hlav;
- nejdelší blok $W=4$ ($H=59$, $K=5$, $c=1$: $Z=14336=2^{11}\cdot7$);
- ve vedlejším režimu $W\ge\mathrm{len}_3H+\mathrm{len}_3c+2$ žádný kandidát (48 332 bodů);
- žádný kandidát není u hrany tabulky, takže data nejsou cenzurovaná;
- $W^{obs}_{\mathrm{neg}}(d)$: pro $d=2$ je 0, pro $d=2{,}5$ je 1 a pro $d\ge3$ je 4.

**Testovací data (zatím neviděná):** hlavy $729\le H<6561$, $3\nmid H$ (3 888 hlav), $c\le242$, $3\nmid c$, všechna $K$
s $Z\le4\cdot10^9$.

**Síla** (spočteno předem, bez hodnot $C$):
- 5 553 684 bodů;
- 16 412 bodů ve vedlejším režimu;
- 1 774 548 bodů s $W\ge6$.

**Předpovědi.**
- **P1:** ve vedlejším režimu není žádný kandidát (okno 16 412 bodů).
- **P2:** žádný kandidát nemá $W\ge6$ (okno 1 774 548 bodů).
- **P3:** každý kandidát splňuje $W\le3(\delta(Z)+0{,}93)-5$, tj. $W^{obs}_{\mathrm{neg}}(d)\le3d-5$.

**Pravidla.**
- Kandidát vyvrací předpověď jen tehdy, když vydrží i kontrolu stability: minimum v $\delta^{obs}_{st}(H)$ bylo dosaženo
  aspoň 3 posuny před hranou tabulky. Hlásíme obě čísla.
- Rozpočet: pod 2 CPU-min.

**Co test nemůže ukázat.** Rozsah je $W\le13$ a $d\lesssim5$. Asymptotický růst $W_{\mathrm{neg}}(d)$ test nerozhodne:
- nepodmíněně je $W_{\mathrm{neg}}(d)\gtrsim d^2/504$, ale až pro $d\ge1190$;
- za H-0014 je $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$;
- shora $2^{d-0{,}93}P(d)$.

Test jen ověří, zda je záporné sdílení u malých čísel stejně krátké a vzácné jako v tréninku. Kdyby P2 selhala, existovalo
by dlouhé záporné sdílení už u malých čísel. To by se týkalo pokusů zlepšit bázi 2 v horní mezi pro $K$.

## Dodatek (zapsáno před spuštěním testu, po kontrole tréninku)

Předpověď **P3** v původním znění neplatí ani na trénovacích datech. Byla to chyba zápisu: $W^{obs}_{\mathrm{neg}}(d)$ jsem četl
jen v bodech $d=2;2{,}5;3$. Kandidát $H=59$ ($W=4$, $\delta(Z)=1{,}866$) dává $4>3(1{,}866+0{,}93)-5=3{,}39$. Původní znění
nechávám a P3 nahrazuji tímto:
- **P3′:** každý kandidát splňuje $W\le3(\delta(Z)+0{,}93)-4$. Na tréninku je $\max\bigl(W-3(\delta(Z)+0{,}93)\bigr)=-4{,}39$,
  dosažené u $H=59$.

Pravidla ani P1, P2 se nemění. Kontrolu stability skript nově vypisuje u každého kandidáta. V tréninku jsou stabilní všichni
(343 z 343).
