# T0054 · Oponentura, fáze 2

Předmět: commit `b0a52c2` (README, PREREG z `f403e44`, `revsearch.py`, `posthoc.py`, `pumpcheck.py`, výstupy `.txt`).
Fáze 1 (`phase1.md`) byla napsána před čtením README T0054.
Soubory `deltaprime.py`, `deltaprime.txt` a změna `BIBLIOGRAPHY.md` se v pracovním stromu objevily až během oponentury
(necommitované, ne ode mě). Neposuzoval jsem je.

## Verdikt

**Správně s opravami.** Žádný BLOCKER. Tři nálezy MAJOR, všechny o výkladu, ne o chybě v důkazu.
- Poznámka 1, Věta 2 a Tvrzení 3 jsou matematicky správné. Přepočítal jsem je ručně i numericky.
- Data se reprodukují přesně (stejný výstup, stejné SHA-256 `viol.json`). Devět vybraných porušení prošlo přísným parserem.
- **Outcome B i doporučení odložit (Q) z dokladů plynou.** Opravy je neruší, spíš je posilují.
- Co je třeba opravit:
  - (MAJOR 1) Data neodlišují, co se (Q_lin) týká. Plus-strana nemá ani jedno porušení (Q) v režimu stran. Polovina
    minus-porušitelů jsou certifikovaně nestabilní hlavy. Hlavní příklady 6803, 10859 a 570107 jsou nestabilní a 6803
    navíc nepatří do $\mathcal P_\ell$.
  - (MAJOR 2) Předpovědi P2–P4 neměly v rozhodujících oknech **ani jeden** vyhodnocený bod. „Všechny čtyři platí“ nic nedokládá.
  - (MAJOR 3) Věta 2 omezuje **počet period**, ne délku $W$. Věta „periodický kofaktor nekonečnou rodinu s rostoucím $W$ nedá“
    z ní neplyne.

## Srovnání s fází 1

| Očekávání z fáze 1 | README | Shoda |
|---|---|---|
| (a) explicitní rodina (Q_lin) nevyvrátí (kvantifikátor „polynomiální podíl“, disjunkce „nestabilní“) | Poznámka 1, totéž | ano |
| (a) lineární $W$ (Q_lin) nevyvrací, nutný je superlineární růst | jen implicitně („jakkoli dlouhá“), PREREG „s libovolně velkou konstantou“ | skoro (úvod README opakuje nepřesné znění zadání; NIT) |
| (a) vyvrácení by muselo dokázat stabilitu skoro všech prvočísel | ano, i s daty 18,47 % | ano |
| (b) afinní pumpování $y'=3^ey+d$, $x\mid c(3^e-1)$, počet kroků $\le(\Delta+C(c)+2)/C(d)$ | Věta 2, přesně tato rekurence, mez o 1 ostřejší | ano |
| (b) lineární růst by šel přes dlouhou periodu $e\gtrsim\ell$ nebo přes velké $C(c)$; Věta 2 ho nevylučuje | README tvrdí, že periodicita $W\to\infty$ nedá | **ne** → MAJOR 3 |
| (b) plus-strana: pumpování potřebuje odčítání; nejspíš třída $x=3^p+1$ se střídáním znaménka | Tvrzení 3, přesně tato třída | ano |
| (c) zpětné hledání: jen existence porušení, cenzura u hrany, nic o velkých $\ell$ | ano | ano |
| (c) nejde certifikovat stabilitu hlavy; data je třeba dělit podle stability | data nedělí | **ne** → MAJOR 1 |
| (c) síla předpovědí musí být změřena | změřena není | **ne** → MAJOR 2 |
| podezřelé: novostní jazyk | „první mocninná dolní mez“, „nikdo neumí“ | MINOR 10 |

## Kontrola po bodech

### 1. Poznámka 1

- **Negace kvantifikátorů: správně.** Pro každé $A_1,B_1,q$ nekonečně mnoho $\ell$ s méně než $|\mathcal P_\ell|/q(\ell)$ dobrými.
  Množina $\ell$ smí záviset na $q$; README to tak píše.
- **Disjunkce „nestabilní“: správně.** Z negace plyne, že podíl nestabilních je nekonečně často pod každým $1/q(\ell)$.
  Data T0053 (18,47 %) jsou jedno okno. Doplňuji podporu napříč úrovněmi (`rt_power.txt`): certifikovaně nestabilních
  prvočísel $a\equiv2\pmod3$ je na úrovních $\ell=8..15$ **16,2–20,3 %**, s mírně rostoucím trendem (`OBSERVATION`,
  jen posuny $3^ja\le4\cdot10^9$).
- **Řídké rodiny nevyvrátí: správně.** Rodina s $|\mathcal F\cap\mathcal P_\ell|\le(1-1/q_0)|\mathcal P_\ell|$ nechává doplněk
  velikosti $|\mathcal P_\ell|/q_0$, o kterém nic neříká. Platí pro $a_m$, pro $a\equiv-1\pmod{3^h}$ i pro dvoublokové hlavy.
- **Mez $\delta(a)\le1{,}76\ell+O(1)$: správně.** $C(n)\le3\log_2n$ pro $n\ge2$ (binární Horner, indukce: $2m\mapsto+2$,
  $2m+1\mapsto+3$). Pak $\delta(a)\le C(a)-3\ell\le3(\ell+1)\log_23-3\ell=1{,}755\ell+4{,}75$.
- **Slabina (MINOR 4).** Věta „disjunkce k důkazu nepomůže“ je příliš silná. Disjunkce dovoluje v důkazu (Q) předpokládat
  stabilitu, tj. $\Delta(a)=0$. Přesně to zužuje okno v Lemmatu 3, ve Větě 2 i v Tvrzení 3. Cíl $(\mathrm Q^{\mathrm Q}_{\mathrm{lin}})$
  je silnější, než je třeba.

### 2. Věta 2

Ověřeno řádek po řádku.
- Rekurence: $a3^{K+e}-c=3^e(a3^K-c)+c(3^e-1)$. Oba sčítance dělí $M$, protože $M\mid c(3^e-1)$. Dělením
  $y_{t+1}=3^ey_t+d$. Podmínka je správně $M\mid c(3^e-1)$, ne $M\mid3^e-1$. Pro $c$ nesoudělné s $M$ je to totéž.
- $d=c(3^e-1)/M\ge1$ plyne z dělitelnosti, takže $C(d)$ má smysl. $C(y_{t+1})\le3e+C(y_t)+C(d)$, odtud $B_t$.
- Nerovnost: $a3^{K_0}=My_0+c$ dává $C(a3^{K_0})\le C(M)+C(y_0)+C(c)$. Dosazením do $B_t\le3(K_0+te)+C(a)+1$ vyjde
  $tC(d)\le\Delta_{K_0}(a)+C(c)+1$. Správně.
- $\Delta_{K_0}(a)\le\Delta(a)$: $C(a3^{K_0})-3K_0\ge C_*(a)$ z definice $C_*$. Správně. $\Delta_{K_0}\ge0$, protože
  $C(a3^K)\le C(a)+3K$.
- Skryté předpoklady: $y_0\ge1$ je v textu; podmínky na 3-volné části nerovnost nepotřebuje (text to říká). Nic dalšího.
- Příklad 6803 (`rt_certify.txt`): $M=3280=(3^8-1)/2$, $d=2$, báze $K_0=3$, $y_0=56$, $t=2$. Hornerova mez je $88$, hranice
  porušení $87$. Věta 2 dává $4\le\Delta_3+2=3$, takže Hornerův certifikát porušovat nesmí, a neporušuje. Skutečný
  certifikát stojí $86$, je tedy levnější než Hornerův. To souhlasí s README.
- **Co Věta 2 neříká (MAJOR 3).** Omezuje počet period, ne délku. Prodloužení je $te\le e(\Delta+C(c)+1)/C(d)$ číslic. Při
  rostoucím $e$ (nebo rostoucí bázi $K_0$) může $W$ růst. Při $C(c)$ řádu $\delta(a)$ (Věta 6′ připouští
  $\mathrm{len}_3c'\le1{,}06(\delta+2)+3$) může být i period řádově $\ell$. Účinné pumpování ($C(d)$ malé) ale chce
  $M\approx c3^e$. Pro $e>\ell+1$ je pak $M>a$ a každá trojice $(M,K_0\bmod e,c)$ připouští nejvýš jednu hlavu na úroveň.
  Jde tedy o řídké rodiny, které (Q_lin) podle Poznámky 1 nevyvrátí. Verdikt se nemění, ale tvrzení musí být užší.
  V datech se dlouhá perioda jako báze opravdu vyskytuje: $a=42\,515\,441=M+81$, $M=(3^{24}-1)/6643$, $e=24>\ell+1=16$.
- `pumpcheck.py`: reprodukováno přesně (4230 / 262 / max $t=3$ / 0 selhání / 57 těsných). Jen poznámky: „hlavy“ jsou náhodná
  čísla $a\not\equiv0\pmod3$, ne prvočísla; bere nejmenší dělitele $M$, kde je pumpování beztak k ničemu; běh trvá 0,6 s, ne 5 s.

### 3. Tvrzení 3

- Identita: $a3^{j+p}+1=q(k(q+1)+1)+1=(q+1)(kq+1)$. Krok: $(q+1)y_{t+1}=q^2(q+1)y_t-q^2+1$, tedy
  $y_{t+1}=q^2y_t-(q-1)=1+q(q^2G_t+q-1)$. Správně, $G_{t+1}=q^2G_t+(q-1)$.
- Mez $B_t$: $C(y_t)\le1+3p+C(G_t)$ a $C(G_{t+1})\le6p+C(G_t)+C(q-1)$. Správně.
- Nerovnost: $C(a3^j)\le C(k)+C(q+1)+1$, odtud $tC(3^p-1)\le\Delta_j(a)+2$. Správně ($\Delta_j$ v textu chybí definice; NIT).
- Důsledek $t=0$ pro $p\ge2$, $\Delta\le2$: $C(3^p-1)\ge3\log_3(3^p-1)>3p-1$ platí pro $p\ge2$. Správně.
- Příklad $a=10859$, $j=3$, $p=7$, $k=134$: $10859\cdot27=293193=134\cdot2188+1$. Identita pro $t=0,1,2$ i tvar
  $y_1=134\cdot3^{21}+3^{14}-3^7+1$ ověřeny (`rt_certify.txt`). Hornerova mez pro $t=1$ je 126, hranice 105. Skutečné porušení
  (104 jedniček, výraz z `ub.py`) prošlo přísným parserem.
- **Výhrady.**
  - $W^+=23$ u 10859 **není** porušení (Q)$(a;2,T)$: režim stran plus-strany žádá $W\ge2(1+9+2)=24$. Hlava 10859 je navíc
    certifikovaně nestabilní ($\Delta_{obs}=1$). Pro (Q_lin) je tedy irelevantní dvakrát (patří k MAJOR 1).
  - „Pro jednu třídu analogie Lemmatu 3 platí“ je přehnané. Lemma 3 je dolní mez pro **všechny** rozklady. Tvrzení 3 omezuje jen
    Hornerovy certifikáty třídy (NIT).
  - Pozorování navíc (NIT 12): třída Tvrzení 3 je posunutá minus-strana. Je-li $a3^K-1=(3^p+1)r$ porušení (Q⁻), pak
    $a3^{K+p}+1=(3^p+1)(3^pr+1)$ stojí nejvýš o $3p+1$ víc, a mez (Q⁺) je o $3p+1$ výš. Vzniká plus-porušení s $W^+=W^-+p$, zadarmo.
    U 10859 je to přesně posun minus-porušení $K=17$, $W=16$ ($M=2188$, $r=G_1=640\,920\,032$) o $p=7$ na $W^+=23$
    (`rt_chain.txt`). To vysvětluje pozorování T0050, že plus-porušení jsou „asi o 5 delší“.

### 4. Data

- **Reprodukce.** `revsearch.py … 8 15 36 20 6` dal stejný výstup (mimo řádky s časem) a `viol.json` se stejným SHA-256
  `ec01c7ac…f1ca7f` (55 s). `posthoc.py` a `pumpcheck.py` totožné. Kód `revsearch.py` se mezi commity PREREG a výsledku nezměnil.
- **Tabulka README** souhlasí s výstupem ve všech číslech. Výjimka: „max $W$ = 18–21 na každé úrovni“; pro $\ell=9$ minus je 17 (NIT).
- **Nezávislá certifikace** (`rt_certify.py`, vlastní rekonstrukce výrazu z tabulky, ne `ub.py`; pro čísla za tabulkou
  `ub.expr_ub`; kontrola parserem `algorithms/expression.py`, hodnota i počet jedniček; pozměněná kopie zamítnuta;
  $C(a)$ pro $a\le40\,000$ potvrzeno vlastním DP, které souhlasí s tabulkou na všech $n\le40\,000$). Všech 9 případů prošlo:

  | případ | strana | $W$ | cena / hranice−1 | režim stran | $\Delta_{obs}$ | $s(b)$ |
  |---|---|---|---|---|---|---|
  | 6803, $M=3280$ | − | 18 | 86/87 | ano | **1 (nestabilní)** | **2** (mimo $\mathcal P_\ell$) |
  | 10859, $M=2188$ | − | 16 | 82/83 | ano | **1** | 10 |
  | 13121, $M=19684$ | + | 17 | 88/88 | ne | 0 | **2** |
  | 24077, $M=8752$ | + | 18 | 92/92 | ne | 0 | 6 |
  | 570107 ($\ell=12$ max) | − | 20 | 106/106 | ano | **1** | 10 |
  | 42515441 ($\ell=15$ max) | − | 19 | 113/113 | ano | 0 | 10 |
  | 38263031 ($M>$ LIM, `ub.py`) | + | 21 | 122/122 | ne | 0 | 20 |
  | 10859 (T0050) | + | 23 | 104/105 | ne | **1** | 10 |
  | 10859 (T0050, $x=2$) | − | 18 | 89/89 | ano | **1** | 10 |

- **Režim stran a stabilita** (`rt_sr.py`, stejné hledání, ale záznam nejdelšího porušení v režimu stran zvlášť):
  - počty hlav s minus-porušením v režimu stran souhlasí s README (52, 34, 41, 17, 14, 3, 1, 1); obava z podhodnocení
    (záznam jen při zvýšení $W$) se nepotvrdila;
  - z nich certifikovaně nestabilních: 37, 18, 21, 7, 10, 1, 1, 0; se $s(b)\le2$: 4, 3, 0, 1, 2, 2, 0, 0;
  - **relevantních** (v $\mathcal P_\ell$, pokles nenalezen): 13, 13, 20, 9, 3, **0, 0**, 1. Max $W$ mezi nimi: 15, 16, 18, 16, 17, –, –, 19;
  - plus-strana: v režimu stran **0** na všech úrovních;
  - celkem: z 1766 minus-porušitelů je 891 (50 %) certifikovaně nestabilních, z 5687 plus-porušitelů 1858 (33 %). Základní
    podíl je 16–20 %. Porušení se u nestabilních hlav hromadí (jako v T0053).
- **Síla předpovědí** (`rt_power.py`, počet vyhodnocených kandidátů v okně předpovědi):

  | $\ell$ | vyhodnoceno | okno P2 ($W\ge2\ell$) −/+ | okno P3 ($W\ge3{,}5\ell+4$) | okno P4 (plus, režim stran) |
  |---|---|---|---|---|
  | 8 | 66 109 | 1099/1034 | 0 | 0 |
  | 9 | 98 862 | 293/227 | 0 | 0 |
  | 10 | 106 660 | 52/27 | 0 | 0 |
  | 11 | 86 050 | 4/5 | 0 | 0 |
  | 12–15 | 54 736 … 4 976 | **0/0** | 0 | 0 |

  - P3 a P4: v okně **nikdy** žádný bod. Selhat nemohly.
  - P2: na úrovni 15 v okně žádný bod, podíl 0 byl předem jistý. Selhat nemohla.
  - P1: max $W$ je dán pokrytím (stojí na 17–21), takže $\max W/\ell$ klesá mechanicky. Slabá, ale aspoň testovatelná.
  - Vyhodnocení P1–P4 je aritmeticky správné. Doklad z něj ale žádný není.
- **Výhrada pokrytí.** Závěr (pokles $\max W/\ell$ je hlavně pokrytí) je správný a data ho podporují ještě silněji: počet
  vyhodnocených kandidátů klesá z 106 660 ($\ell=10$) na 4 976 ($\ell=15$), zatímco hlav přibude 165×. Formulace ve Verdiktu
  „vždy … $\log_3r\approx19{,}5$–$20{,}1$“ je ale nepravdivá: vyskytují se i 16,5; 17,4; 18,6; 19,0 (post-hoc oddíl má správně
  „$[16{,}5;20{,}1]$, většinou“).
- **Obálka T0050.** Čtyři minus-porušení v režimu stran překračují pozorování T0050 $W^*_-\le4\delta+0{,}16$ (`rt_envelope.txt`).
  Největší překročení je 2,70 u $a=42\,515\,441$ ($\delta=4{,}03$, $\ell=15$, $W=19=\ell+4$; v $\mathcal P_\ell$, pokles nenalezen).
  U strukturovaných hlav s omezeným $\delta$ tedy $W$ roste s $\ell$. Práh $O(\delta(a))$ pro **všechny** hlavy vypadá
  nepravděpodobně, práh $O(\ell)$ zůstává věrohodný (`OBSERVATION`). README to nezmiňuje (MINOR 8).

### 5. Přehánění a štítky

- `PROVEN` u Věty 2 a Tvrzení 3: oprávněné (elementární, zkontrolováno).
- `COMPUTATIONALLY VERIFIED` u porušení: `revsearch.py` výrazy nestaví a parserem nekontroluje. Opírá se o skládání přesných
  hodnot z tabulky a o `ub.UB` pro bloky nad tabulkou. V T0050 patřil parser ke standardu certifikace. Mých 9 kontrol prošlo,
  riziko je malé, ale štítek má říct, na čem stojí (MINOR 7).
- Trendy `OBSERVATION`: správně. Heuristický oddíl je zřetelně „bez štítku“. Obsahuje ale logicky chybnou větu
  „Pohřbení by vyžadovalo, aby rezerva rostla s $W$, což odporuje Lemmatu 3“ (MINOR 6).
- Novost: „měli bychom první mocninnou dolní mez … Dnes je známé jen $\exp(c(\ln\ln X)^2)$“ – to je výsledek repozitáře (R-0351),
  literatura prověřena nebyla. „Dolní mez, kterou nikdo neumí“ – tvrzení o všech (MINOR 10).
- Altman: štítek `UNVERIFIED` je správně. Doporučení se o něj opírá jen jako o kandidáta.
- Outcome B: plyne. Doporučení odložit (Q): plyne. Třetí útok narazil na tutéž chybějící mez $g(W)\to\infty$. Moje doplňky
  (stabilita, síla testu) ho posilují.

## Nálezy

1. **MAJOR – data neodlišují, co se (Q_lin) týká.**
   (i) Plus-strana nemá na žádné úrovni porušení v režimu stran, takže podle definice v README („(Q)$(a;2,T)$ žádá obojí …
   v režimu stran“) žádné plus-číslo v tabulce není porušení (Q). (ii) Minus: 50 % porušitelů je certifikovaně nestabilních
   (základ 16–20 %) a ty (Q_lin) nepotřebuje. Relevantních hlav v režimu stran je 13, 13, 20, 9, 3, 0, 0, 1; na $\ell=13,14$
   žádná. (iii) Příklady 6803 (nestabilní, $s(b)=2$, mimo $\mathcal P_\ell$), 10859 (nestabilní), 570107 (nestabilní, max $\ell=12$).
   (iv) Jmenovatel podílů jsou všechna prvočísla $\equiv2\pmod3$, ne $\mathcal P_\ell$.
   **Oprava:** rozdělit tabulku na „v režimu stran“ a „mimo“ a podle $\Delta_{obs}\ge1$ / $s(b)\le2$ (čísla z `rt_sr.txt`);
   ve Verdiktu 3 psát „u relevantních hlav ($\mathcal P_\ell$, pokles nenalezen) na $\ell=13,14$ žádné“; u příkladů uvést
   nestabilitu, nebo je nahradit relevantními (např. 133103, $\ell=10$, $W=18$; 42515441, $\ell=15$, $W=19$).
2. **MAJOR – předregistrované předpovědi neměly sílu.** Okna P3 a P4 neobsahovala žádný vyhodnocený bod na žádné úrovni,
   okno P2 žádný na $\ell\ge12$ (`rt_power.txt`). Totéž vytkla oponentura T0050 (MAJOR 1) a poučení se neuplatnilo.
   **Oprava:** ve Verdiktu „P1 platí (slabě, max $W$ je dán pokrytím); P2–P4 netestovatelné, 0 bodů v okně“; přidat tabulku
   počtů bodů v oknech; v příští předregistraci spočítat počty bodů v oknech na pilotu.
3. **MAJOR – Věta 2 omezuje počet period, ne $W$.** Verdikt 2 („nekonečnou rodinu s rostoucím $W$ nedá“) a Rozbor („nedají tedy
   $W\to\infty$“) z Věty 2 neplynou. Délka může růst přes délku periody $e$, přes bázi $K_0$, nebo přes $C(c)$ řádu $\delta$.
   **Oprava:** „Hornerovo pumpování přidá nejvýš $\lfloor(\Delta+C(c)+1)/C(d)\rfloor$ period; při pevném modulu je prodloužení
   omezené. Rodiny s rostoucí periodou nevylučujeme; potřebují $M\approx c3^e>a$, tedy nejvýš jednu hlavu na $(M,K_0\bmod e,c)$,
   a podle Poznámky 1 (Q_lin) nevyvrátí.“ Případně zmínit $a=42\,515\,441$ jako příklad báze s periodou $24>\ell+1$.
4. **MINOR – Poznámka 1 podceňuje disjunkci.** Disjunkce dovoluje dokazovat (Q) jen pro stabilní hlavy ($\Delta=0$). Cíl
   $(\mathrm Q^{\mathrm Q}_{\mathrm{lin}})$ je zbytečně silný. **Oprava:** cíl „existuje rodina $\mathcal F_\ell\subseteq\mathcal P_\ell$
   polynomiální hustoty, v níž každá *stabilní* hlava splňuje (Q)$(a;2,A_1\ell+B_1)$“; uvést, že pak Věta 2 dává $tC(d)\le C(c)+1$
   a Tvrzení 3 $tC(3^p-1)\le2$. Sjednotit Verdikt („podíl stabilních prvočísel“) se vzorcem („prvočísel z $\mathcal P_\ell$“).
5. **MINOR – formulace pokrytí.** „Vždy … $\log_3r\approx19{,}5$–$20{,}1$“ opravit na „většinou u hranice, $\log_3r\in[16{,}5;20{,}1]$“.
   Lepší míra pokrytí je počet vyhodnocených kandidátů (106 660 → 4 976 při 165× více hlavách). „Je artefakt pokrytí“ →
   „je slučitelné s artefaktem pokrytí; data trend nerozliší“.
6. **MINOR – chybná věta v heuristice.** „Pohřbení by vyžadovalo, aby rezerva rostla s $W$, což odporuje Lemmatu 3“ neplatí.
   Pohřbení potřebuje, aby přebytek **nerostl**; Lemma 3 (podlaha) to nezakazuje. Rezervu spotřebovávají jen periodické
   mechanismy. **Oprava:** větu škrtnout nebo omezit na periodické mechanismy.
7. **MINOR – základ certifikace.** Porušení z `revsearch.py` nejsou kontrolována parserem. **Oprava:** projet `viol.json` (aspoň
   vypsaná porušení) přes `algorithms/expression.py`, nebo ve Štítcích napsat „horní mez složená z přesných hodnot tabulky a
   `ub.UB`; 9 případů ověřila oponentura parserem“.
8. **MINOR – obálka T0050 překročena.** Uvést v Datech (`OBSERVATION`): 4 minus-porušení v režimu stran nad $4\delta+0{,}16$,
   max o 2,70 u $a=42\,515\,441$. Je to relevantní pro premisu zadání („zhruba $4\delta(a)$“) i pro bod 2 zadání (práh $c\,\delta(a)$
   pro všechny hlavy vypadá nepravděpodobně, práh v $\ell$ ne).
9. **MINOR – bod 3 zadání.** README neříká nic o zbývající cestě $\exp(c(\log X)^{1/e})$. **Oprava:** jedna věta: polynomiální
   práh potřebuje $g(W)\ge W^{1/e}$, tedy tutéž chybějící mez; dostupný je jen exponenciální práh (T0050 Tvrzení 1), který nedá nic.
10. **MINOR – novostní jazyk.** „První mocninná dolní mez … dnes je známé jen …“ → „v repozitáři zatím $\exp(c(\ln\ln X)^2)$ (R-0351);
    literaturu o počtu nestabilních čísel jsme neprověřili“. „Kterou nikdo neumí“ → „kterou neumíme a v přečtených zdrojích není“.
11. **NIT – Tvrzení 3.** Doplnit definici $\Delta_j(a)$. „Analogie Lemmatu 3 platí“ → „pro Hornerovy certifikáty třídy“. U příkladu
    10859 napsat, že $W^+=23$ je mimo režim stran ($\ge24$) a hlava je nestabilní.
12. **NIT (návrh) – přenos minus → plus.** Elementární tvrzení: minus-porušení v $(K,1)$ s $x=3^p+1$ dává plus-porušení v $(K+p,1)$
    s $W^+=W^-+p$. Třída Tvrzení 3 je přesně tento posun; vysvětluje „plus delší o ~5“ z T0050. Stojí za jeden řádek v README.
13. **NIT – čísla.** „$W=18$–21 na každé úrovni“ → „17–21“. `pumpcheck`: „náhodná čísla $a\not\equiv0\pmod3$“, ne „hlavy“; 0,6 s.
14. **NIT – odkazy a definice.** PREREG odkazuje na „README, Tvrzení 1“ (je to Poznámka 1) a na `viol_l8_15.json` (README `viol.json`).
    V Značení u (Q⁻) chybí $2\le x\le y$. Úvod README opakuje „roste lineárně v $\ell$“; přesně je „s libovolně velkou konstantou“
    (jak má PREREG), lineární růst (Q_lin) nevyvrací.
15. **NIT – oddíl „Proč“.** „Chybí jediný dílek“ (výtka MINOR 1 už v T0053) → „jediná nedokázaná hypotéza, vedle papírových důkazů a
    Věty W“. „Kdybychom (Q) vyvrátili pro skoro všechna prvočísla“ → „pro skoro všechna a skoro všechna by byla stabilní“
    (podle Poznámky 1). Plus-strana jsou bloky nul, ne dvojek.
16. **Procedurální.** `RESULTS.md`, `RESEARCH_LOG.md` a `RESEARCH_QUESTIONS.md` commit `b0a52c2` neaktualizuje (patrně až po
    oponentuře). Do Poznámky 1 doplnit podporu 16–20 % napříč $\ell=8..15$.

## Přesné příkazy

Z adresáře `research/atlas2/T0054-Qlin/` (worktree `research/loop`, commit `b0a52c2`), Python 3.13.18, numpy 2.5.3,
4 vlákna, 15 GB RAM. Všude `PYTHONDONTWRITEBYTECODE=1` (žádné `__pycache__` nevzniklo). Celkem asi 2,5 CPU-min.
```
python3 revsearch.py <cost.bin> 8 15 36 20 6 red-team/viol_rerun.json > red-team/revsearch_rerun.txt   # 55 s
sha256sum red-team/viol_rerun.json        # ec01c7ac0ec32c40463b73559639dd7246d09744ca0e71785bc3617056f1ca7f
diff <(grep -v '^#.*done\|^# candidates\|^# blocks\|^# sieve' revsearch_l8_15.txt) \
     <(grep -v '^#.*done\|^# candidates\|^# blocks\|^# sieve' red-team/revsearch_rerun.txt)                               # žádný rozdíl
python3 pumpcheck.py <cost.bin> 4000 54 > red-team/pumpcheck_rerun.txt      # 0,6 s, totožné
python3 posthoc.py red-team/viol_rerun.json > red-team/posthoc_rerun.txt                          # totožné
cd red-team
python3 rt_certify.py <cost.bin> <kořen repozitáře> > rt_certify.txt        # < 1 s
python3 rt_sr.py <cost.bin> <kořen repozitáře> 8 15 36 20 6 > rt_sr.txt     # 44 s
python3 rt_power.py <cost.bin> <kořen repozitáře> 8 15 36 20 6 > rt_power.txt   # 40 s
python3 rt_envelope.py viol_rerun.json > rt_envelope.txt                                          # < 1 s
python3 rt_chain.py <cost.bin> <kořen repozitáře> > rt_chain.txt            # < 1 s
```
`viol_rerun.json` (1 397 808 B) jsem po použití smazal; regeneruje se prvním příkazem (deterministický, SHA-256 výše).
