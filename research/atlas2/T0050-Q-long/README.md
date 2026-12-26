# T0050 · Podmínka (Q) pro dlouhé úseky: platí asymptoticky?

Zadání: `…/loop/tasks/T0050.md` (priorita vysoká). Navazuje na T0047 (Věta 6′, Tvrzení 3) a T0041 (Důsledek 5, 7).
Předregistrace: `PREREG.md` (commit 5425aea, před napsáním testu).
Oponentura: `red-team/` (verdikt „správně s opravami“, zapracováno; viz oddíl Oponentura).

Značení jako v T0041 a T0047:
- $\delta(n)=C(n)-3\log_3n$, $\delta_{st}=C_*-3\log_3n$, $\Delta=C-C_*$;
- $s$ je trojkový ciferný součet, $\psi$ je funkce z Věty W (R-0356): $\log_2s(n)\le\delta(n)+\psi(\delta(n))$;
- $\ell$ je délka hlavy ($3^\ell\le a<3^{\ell+1}$).

Pro prvočíselnou hlavu $a$ je (Q) celočíselné tvrzení (T0047, Tvrzení 3 (c)):
- (Q⁻) v bodě $(K,c)$: každý rozklad $a3^K-c=xy$, $2\le x\le y$, s trojkově volnými částmi obou činitelů mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3K+C(a)+2$;
- (Q⁺) v bodě $(\beta,L)$: každý rozklad $a3^\beta+L=xy$, $2\le x\le y$, s trojkově volnou částí $x$ mimo $\{1,a\}$
  splňuje $C(x)+C(y)\ge3\beta+C(a)+3$.

Ekvivalence s $\delta(x)+\delta(y)>\delta(a)+2$ platí pro každé $W\ge1$ (oponent ji ověřil). Délka úseku je
$W_c=K-\mathrm{len}_3c$, resp. $W=\beta-\mathrm{len}_3L$. Definice (Q)$(a;t_0,T)$ žádá obojí pro $W\ge T$ a navíc ve vedlejším
režimu: $W_c\ge\mathrm{len}_3a+\mathrm{len}_3c+2$, resp. $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$.

## Verdikt

**Outcome B.** (Q) jsme nedokázali ani nevyvrátili. Otázku zadání ale umíme rozdělit podle růstu prahu $T$. Data mezi
rozhodujícími variantami nerozliší.

1. **Exponenciální $T$ platí, ale nic nedává** (Tvrzení 1, `PROVEN` relativně k Větě W):
   - pro prvočíselné $a$ a $\tau=\delta(a)+2$ platí (Q⁻) pro každé $W_c>2^{\tau+2\psi(\tau)-1}$, pro každé $c$ a každý rozklad
     (důkaz od oponenta, silnější než náš původní);
   - (Q⁺) platí pro $W>2^{\tau+2\psi(\tau)+1}$ ve vedlejším režimu.

   Přes `l1star_count_sub` exponenciální práh nedá **nic**: předpoklad o polynomiálním bodě selže pro každé $d$. Ručně
   v blokové rodině dá nejvýš $(\log X)^{1+o(1)}$. Tvar $\exp(c(\log\log X)^2)$ (R-0351) vychází jen z cesty „omezené $r$“, která
   (Q) ani prvočíselnost nepotřebuje. Bod 3 zadání proto **opravujeme**: $\exp(c(\log X)^{1/d})$ vyžaduje polynomiální $T$.
2. **Převod prahu na počet** (Tvrzení 2, `PROVEN` relativně k Větě 6′ z T0047 a `l1star_count_sub`; předpoklad (ii) a
   polynomiální podíl dobrých členů zůstávají):
   - $T=O(\delta(a))$, nebo i $T=O(\ell)$: $\#U(X)\ge X^c$ s $c\lesssim10^{-8}$. Konstantní $T$ tedy potřeba **není**, lineární
     stačí;
   - $T=O(\delta^e)$: $\#U(X)\ge\exp(c(\log X)^{1/e})$.
3. **Lemma 3 (relativní dolní mez pro (Q⁻); `PROVEN`, elementární).** Každý rozklad $H3^K-c=xy$ splňuje
   $C(x)+C(y)\ge3K+C_*(H)-C(c)$, a to pro každé $W$. Porušení (Q⁻) proto leží v okně šířky $\Delta(a)+C(c)+2$. Pro (Q⁺)
   analogie není, protože by vyžadovala odčítání.
4. **Vedlejší režim (Q⁻) nestačí** (`COMPUTATIONALLY VERIFIED`, přesně z tabulky):
   - 101 porušení (Q⁻) leží uvnitř vedlejšího režimu (37 prvočíselných hlav $<2187$, $c\le26$). Po odečtení posunů
     $c\mapsto3c$ je jich 74. Dalších 25 je mezi hlavami T1;
   - (Q⁻) proto potřebuje práh $T$ nad vedlejším režimem: například pro hlavu 107 je $T\ge13$.
5. **Data délku porušujících úseků mezi lineárním a exponenciálním růstem nerozliší** (`OBSERVATION`):
   - necenzurovaná maxima splňují $W^*_-\le4\delta+0{,}17$, ale stejně těsně i $W^*_-\le2^\delta+2{,}94$, a v trénovacím rozsahu
     dokonce konstantu 12;
   - T2 vylučuje jen konstantu (certifikované $W^*_+\ge23$ při $\delta=5{,}62$);
   - předregistrovaný test (P1–P3, lineární model $T=4\delta+O(1)$) **neselhal, ale neměl téměř žádnou sílu**: P2 a P3 nešly
     v T1 testovat vůbec a v T2 jsme v okně P2 nevyhodnotili žádný bod;
   - na straně (Q⁺) jsou porušení **delší**, zhruba o 5 v $W$, ne kratší.

**Co z toho plyne pro cestu k $X^c$:**
- Tisíce protipříkladů (Q) při malém $W$ (T0047) cestu samy nezavírají. Lineární práh by stačil (Tvrzení 2) a data mu
  neodporují.
- Data ale neodporují ani exponenciálnímu prahu, který by nedal nic. Rozhodne jen **důkaz** (Q) s polynomiálním,
  nejlépe lineárním prahem, aspoň pro polynomiální podíl blokové rodiny.
- Na takový důkaz chybí metoda. Potřebná relativní dolní mez je přesně překážka z T0047. Lemma 3 ji pro (Q⁻) dává až na
  aditivní konstantu, ale bez růstu ve $W$. Pro (Q⁺) ji nedává vůbec.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: dnes umíme dokázat, že „nestabilních“ čísel do $X$ je aspoň $\exp(c(\log\log X)^2)$. To je jen o málo víc
než mocnina logaritmu. Cesta z T0041 a T0047 by dala mnohem víc, totiž aspoň $X^c$, kdyby platila jediná podmínka (Q). Ta
říká, že číslo tvaru „hlava, dlouhý úsek nul nebo dvojek, ocas“ nejde levně zapsat jako součin, který úsek „přemostí“.
(Q) má práh $T$: od jaké délky úseku má platit. Rozhoduje, jak rychle musí $T$ růst se složitostí hlavy:
- lineárně: dostaneme $X^c$;
- polynomiálně: dostaneme $\exp(c(\log X)^{1/e})$;
- exponenciálně: nedostaneme nic nového.

Recenzent se po T0047 obával, že tisíce protipříkladů při krátkých úsecích cestu zabíjejí. Ukazujeme, proč to samo nestačí:
podstatný je jen růst prahu. Exponenciální práh platí zadarmo a nepomůže. Lineární by stačil. Naše data (složitost hlavy
$\le6{,}7$) mezi těmito variantami rozhodnout nemohou.

## Tvrzení 1 (exponenciální práh; `PROVEN` relativně k Větě W)

Nechť $a$ je prvočíslo a $\tau=\delta(a)+2$.
- (a) (Q⁺) platí v každém bodě s $W\ge2(\mathrm{len}_3L+\mathrm{len}_3a+2)$ a $W>2^{\tau+2\psi(\tau)+1}$.
- (b) (Q⁻) platí v každém bodě s $W_c>2^{\tau+2\psi(\tau)-1}$, pro každé $c$. Pro tuto délku platí dokonce pro každý rozklad
  $a3^K-c=xy$, bez podmínky na trojkově volné části a bez vedlejšího režimu.
- Pro složené $a$ platí totéž pro každý dělitel $H$, s $\tau_H=\delta_{st}(H)+\Delta(a)+2$ místo $\tau$.

*Důkaz.* Předpokládejme, že rozklad $Z=xy$ porušuje (Q), tj. $\delta(x)+\delta(y)\le\tau$. Protože $\psi$ roste, dává Věta W
$\log_2s(x)+\log_2s(y)\le\tau+2\psi(\tau)$.
- (a) Nechť $x=3^ru$, $u=\mathrm{tf}(x)\notin\{1,a\}$, takže $s(x)=s(u)$. Lemma 2 z T0041 dává $s(u)s(y)\ge2W-2\lceil\log_3u\rceil$.
  Dále $u\le\sqrt Z<3^{(\mathrm{len}_3a+\alpha+W)/2}$. Ve vedlejším režimu proto $s(u)s(y)\ge W-\mathrm{len}_3a-\alpha-1\ge W/2+1$.
  To je spor s $W/2>2^{\tau+2\psi(\tau)}$.
- (b) $Z=a3^K-c=(a-1)3^K+(3^K-3^l)+(3^l-c)$, kde $l=\mathrm{len}_3c$, má na pozicích $l,\dots,K-1$ samé dvojky. Proto
  $s(Z)\ge2W_c$. Ciferný součet je submultiplikativní, $s(xy)\le s(x)s(y)$, takže $2W_c\le2^{\tau+2\psi(\tau)}$. To je spor. ∎

Část (a) je přepis Důsledku 5 z T0041 do jazyka (Q). Část (b) navrhl oponent. Naše původní verze přes Lemma 2⁻ měla práh
posunutý o $\mathrm{len}_3a+\mathrm{len}_3c+2$, tedy závislý na $c$. Na otázku zadání „platí (Q) asymptoticky?“ tak odpovídáme:
**ano, s exponenciálním prahem, a to triviálně.** Pro počet to nic nedává (Tvrzení 2 (c)).

## Tvrzení 2 (práh → počet; `PROVEN` za předpokladů)

Nechť `good` vybírá členy blokové rodiny (T0041, Důsledek 7: $l\ge4$, $\Delta(a)\le\min(c_0,r-1,\mu(a)+\gamma(a)-2)$), pro
něž platí (Q)$(a;\Delta(a)+2,T(a))$. `l1star_count_sub` vyhodnocuje práh v bodě $(\ell,r)=(G(3+2n)+1,\,n+1)$. Platí
$\delta(a)\le r+2$ (Horner s vedoucí číslicí 1).
- (a) Nechť $T(a)\le A_1\ell+B_1$, nebo $T(a)\le A_1\delta(a)+B_1$. Protože (Q) je monotónní v $T$, platí (Q) i se stejnoměrným
  prahem $\bar T(\ell,r)=\max(A_1\ell+B_1,\ A_1(r+2)+B_1,\ T_0(c_0))$, kde $T_0(c_0)=2^{c_0+2+2\psi(c_0+2)+1}$ je člen z Věty 6′.
  Věta 6′ pak dává (L1\*) v bodě $P(\ell,r)=5\ell+7+\lceil2(r+4)/3\rceil+\bar T(\ell,r)$, který závisí jen na $(\ell,r)$. Dále
  $P+\ell+1\le A(\ell+r)$ se stupněm $d=1$, kde $A\ge T_0(c_0)\ge2^{21{,}6}$. Obsahuje-li `good` aspoň $2^n/q(n)$ členů bloku, dává
  `l1star_count_sub` $\#U(X)\ge X^c$ s $c\lesssim10^{-8}$ (srov. T0041, Důsledek 7).
- (b) Je-li $T(a)\le A_1(\delta(a)+2)^e$, je stupeň $d=e$ a $\#U(X)\ge\exp(c(\log X)^{1/e})$.
- (c) Je-li jen $T(a)=2^{\kappa\delta(a)}$ (Tvrzení 1), je stejnoměrný práh $2^{\kappa(r+2)}$ a předpoklad
  $P+\ell+1\le A(\ell+r)^d$ selže pro každé $d$. `l1star_count_sub` tedy nedává nic. Podrodina s malým $\delta$ nepomůže,
  protože Věta W vynucuje $\delta(a)\ge\log_2(r+3)-\psi$. Ruční počítání v blokové rodině ($k=2^{n+O(\log n)}$) dává nejvýš
  $(\log X)^{1+o(1)}$.

*Důkaz.*
- Věta 6′ (T0047) s $t_0=\Delta(a)+2\le c_0+2$ a prahem $\bar T\ge T(a)$, $\bar T\ge T_0(c_0)$ dává (L1\*). Podmínka (ii) plyne
  z Věty 1 z T0039 jako v Důsledku 7 z T0041.
- Odhady $P+\ell+1\le A(\ell+r)^d$ plynou z $r+4\le4(\ell+r)$.
- `l1star_count_sub` (`FORMALLY VERIFIED`, `Atlas2/SubCount.lean`) žádá jen $P\ge\ell+1$ a $P+\ell+1\le A(\ell+r)^d$ pro
  $r\ge1$. Při $A((5G+2)(n+1))^d<\mathrm{len}_3X$ dává $|{\tt goodBlk}|\ge2^n/q(n)$ různých nestabilních čísel $\le X$. Volba
  $n\asymp(\log X)^{1/d}$ dává tvrzení. ∎

**Oprava proti zadání.** Bod 3 zadání očekával z $T=2^{O(\delta)}$ výsledek „možná jen $\exp(c(\log X)^{1/d})$“. Ten ale
vyžaduje polynomiální $T$. Exponenciální $T$ je zadarmo (Tvrzení 1) a přes (Q) nedá nic nového, viz (c). Známý tvar
$\exp(c(\log\log X)^2)$ dává jiná cesta (omezené $r$), bez (Q).

## Lemma 3 (relativní dolní mez pro záporný ocas; `PROVEN`)

Pro každé $H,K\ge1$, $1\le c<H3^K$ a každý rozklad $H3^K-c=xy$ platí
$$C(x)+C(y)\ \ge\ C(H3^K)-C(c)\ \ge\ 3K+C_*(H)-C(c).$$

*Důkaz.* $H3^K=xy+c$, tedy $C(H3^K)\le C(x)+C(y)+C(c)$. Dále $C(H3^K)=L_K(H)+3K\ge C_*(H)+3K$. ∎

*Důsledek.* Pro prvočíselné $a$ leží cena každého porušení (Q⁻) v bodě $(K,c)$ v intervalu
$[3K+C_*(a)-C(c),\ 3K+C(a)+1]$. Ten má $\Delta(a)+C(c)+2$ celočíselných hodnot. Pro $c=1$ a $\Delta(a)=0$ jsou to tři hodnoty.
Šířka nezávisí na $\delta_{st}(a)$ ani na $W$. Platila-li by stejnoměrná nerovnost
$C(x)+C(y)-3K-C_*(H)+C(c)\ge g(W)$ s $g\to\infty$ („přebytek“ roste s délkou úseku), plynula by z ní (Q⁻) s prahem
$T=g^{-1}(\Delta(a)+C(c)+2)$. **Výhrada (oponent):** práh je nezávislý na $\delta_{st}$ jen pro omezené $c$. Ve Větě 6′ má ocas
v konci (P⁻) délku až $1{,}06(\delta(a)+2)+3$, takže $C(c')$ může být řádu $\delta(a)$. Při lineárním $g$ to nevadí, při
logaritmickém $g$ vyjde exponenciální práh.

Pro kladný ocas ($a3^\beta+L=xy$) analogie neplatí: $a3^\beta=xy-L$ potřebuje odčítání. Proto je (Q⁺) těžší polovina. Data
tomu odpovídají: porušení (Q⁺) jsou delší než porušení (Q⁻), viz níže.

## Data

Tabulka $C(n)$ pro $n\le4\cdot10^9$ (EXP-0011). Porušení je *certifikované*, pokud $C(x)+C(y)$ shora odhaduje přesná hodnota
z tabulky nebo explicitní výraz z `ub.py`, ověřený přísným parserem `algorithms/expression.py` (hodnota i počet jedniček).
$C(a)$ je vždy přesně z tabulky. Na straně (Q⁺) skripty vynechávají $3\mid L$ (ty jsou posunuté kopie), na straně (Q⁻)
$3\mid c$ nevynechávají.

**Trénovací data (před předregistrací).**
- `train.py` → `train.txt`: 224 prvočíselných hlav oponenta T0047. Hlavy mají až 19 cifer a tabulka dovoluje jen $W\le1$ až
  $9$. Podle kritéria skriptu ($W^*\ge$ hrana $-1$) je 196 hlav cenzurovaných aspoň na jedné straně (162 na straně (Q⁻), 195
  na straně (Q⁺)), takže jde o cenzuru, ne o měření. Původně jsme psali 220, číslo jsme opravili po oponentuře.
- `explore_small.py` → `explore_small.txt` (prvočíselné hlavy $2\le a<2187$, $c,L\le26$, přesně). Tabulka: hlavy $a\ge5$, přesné
  $\delta$, 325 hlav:

  | $\delta(a)$ | hlav | max $W^*_-$ | max $W^*_+$ |
  |---|---|---|---|
  | $[0,1)$ | 4 | 4 | 8 |
  | $[1,2)$ | 32 | 6 | 10 |
  | $[2,3)$ | 110 | 10 | 13 |
  | $[3,4)$ | 133 | 13 | 14 |
  | $[4,5)$ | 40 | 12 | 13 |
  | $[5,6)$ | 5 | 12 | 13 |
  | $[6,7)$ | 1 | 12 | 12 |

  - Od $\delta\ge3$ jsou maxima plochá (12–13), což je cenzura hranou tabulky.
  - Necenzurované hlavy (312 pro (Q⁻), 247 pro (Q⁺)) splňují $W^*_-\le4\delta+0{,}17$ a $W^*_+\le4\delta+5{,}58$. Stejně dobře ale
    i $W^*_-\le2^\delta+2{,}94$ a $W^*_+\le2^\delta+6{,}48$ (oponent, `red-team/envelope.txt`).
  - Oprava R-0384. Pro $a=19$ je $C(a)=9$ a $W^*_-=4$ při hranici 16. Skutečně $19\cdot3^5-1=2\cdot2308$ s cenou
    $2+23=25<15+9+2$. Protože $19^{1200}>3^{3216}$, stará obálka $4\delta+0{,}16$ selže.
    Kontrola $a^{1200}\le3^{400C(a)+17-100W}$ platí pro celou uvedenou necenzurovanou množinu.
- `side.py` → `side.txt`: 101 porušení (Q⁻) ve vedlejším režimu, 37 hlav (nejmenší 59, 89, 107):
  - 27 z nich má $3\mid c$ a jsou to posunuté kopie jiných bodů seznamu, takže nezávislých je 74;
  - 91 ze 101 porušení (30 ze 37 hlav) má $a\equiv2\pmod3$;
  - svědek má většinou $x=2$ (83 ze 101), ale $x$ jde až do 8755;
  - (Q⁺) ve vedlejším režimu: 0 porušení. **Rozsah je ale malý**: uvnitř tabulky má vedlejší režim (Q⁺) body jen pro hlavy
    $a\le79$ (21 hlav, 378 bodů s $3\nmid L$). Pro $a\ge81$ je tvrzení prázdné.
- `excess.py` → `excess.txt` (přidáno po oponentuře, přesně z tabulky, $c=1$): přebytek nejlevnějšího mostu
  $f_a(K)=\min(C(x)+C(y))-3K$. Porušení nastává, když $f_a(K)<C(a)+2$.
  - Hlava 107 ($C(a)+2=18$), $K=1..16$: 14, 15, 15, 16, 15, 16, 16, 17, 16, 17, 17, 18, 17, 18, 18, 19. Porušení končí u $K=13$
    ($W_c=12$).
  - Hlavy 59 a 347 vypadají podobně.
  - Přebytek roste zhruba o $1/4$ na cifru. Optimální rozklad je typu $2\cdot y$ s Hornerovým schématem se základem $81$,
    například $(107\cdot3^{13}-1)/2=85\,296\,280=40\cdot(1+81(1+81(1+4\cdot81)))$.
  - Za hranou tabulky jsme to nezkoumali systematicky. Dřívější výpis v textu jsme odstranili, protože k němu nebyl skript.

**Předregistrovaný test (`test.py` → `test.txt`, 25 CPU-min).**
- T1 (520 prvočíselných hlav $2187\le a<6561$, přesně):
  - 78 437 certifikovaných porušení (malé $W$);
  - $\max(W-4\delta)$ je $-1{,}01$ pro (Q⁻) a $4{,}15$ pro (Q⁺);
  - **síla** (oponent, nezávislá implementace): hrany jsou $W\le12$. Okno P1 obsahuje 276 přesných bodů v 10 hlavách s
    $\delta<2{,}5$, okna P2 a P3 neobsahují **žádný** bod;
  - P1 neselhala. Nehlášených 25 porušení (Q⁻) ve vedlejším režimu dále posiluje bod 4 Verdiktu.
- T2 (24 hlav s největším $\delta$ v $[2187,19683)$, $\delta=5{,}55$ až $6{,}69$; $c,L\in\{1,2\}$; za hranou tabulky):
  - vyhodnoceno 69–75 z 88–92 bodů na hlavu. Vynechané body jsou hlavně ty, kde `ub.py` překročil 200 000 uzlů (u hlav 10859
    a 7727 19 z 22 a 20 z 20), ne časový strop;
  - certifikovaná porušení mají $W^*_-\ge18$ a $W^*_+\ge23$ (hlava 10859, $\delta=5{,}62$; u $W=23$ chybí do vedlejšího režimu
    (Q⁺) jediná jednotka), jinak $W^*_-\le14$ a $W^*_+\le19$;
  - **síla:** okna předpovědí leží u největších $K$. U hlav 10859 a 7727 (oponent je přepočítal přesně stejně) nebyl v okně
    P2 vyhodnocen žádný bod, okna P1 a P3 mají jen body „bez certifikátu“ (`unk`). Většina vyhodnocených bodů T2 je `unk`
    (48 ze 70, resp. 59 ze 72);
  - kalibrace (`red-team/ub_power.txt`): u 24 známých přesných porušení, předstíráme-li hranu tabulky o 6–12 cifer níž, je
    certifikováno jen 15. Bod `unk` proto znamená „certifikát nenalezen“, ne „porušení není“;
  - všechny nalezené certifikáty prošly přísným parserem.
- **P1, P2, P3 neselhaly, ale test měl téměř nulovou sílu.** P2 nešla testovat, P3 v T1 také ne, P1 měla přesnou oporu jen pro
  $\delta<2{,}5$. Výsledek testu proto nic nedokládá.
- Odchylka od předregistrace: první běh T2 spotřeboval paměť (memo `ub.py` asi 13 GB) a byl zastaven. Přidali jsme strop
  paměti a počtu uzlů (docstring `test.py`). Parametry testu jsou beze změny, oponent je porovnal s PREREG. První verze
  `test.py` není v gitu, takže „jen oprava paměti“ z historie ověřit nejde. Strop uzlů ale zmenšil pokrytí velkých $K$.
  Příště zapisovat stav každého bodu.

## Rozbor: odkud jsou dlouhá porušení (není tvrzení)

- Porušitelé (Q⁻) ve vedlejším režimu mají většinou $a\equiv2\pmod3$, tedy hlavu končící dvojkou. Most je většinou
  $a3^K-c=2\cdot y$. Činitel $y$ má optimální výraz typu „blokové slovo krát Hornerovo schéma s periodou $p$“. Přebytek nad
  podlahou z Lemmatu 3 pak roste zhruba o $1/p$ na cifru ($p=4$ u 107, 59, 347; `excess.txt`). Okno z Lemmatu 3 má šířku
  $\Delta+C(c)+2$, takže porušení končí u $W\approx p(\Delta+C(c)+2)$ plus počáteční odstup od podlahy.
- Exponenciální práh by vyžadoval mosty, jejichž cena roste nad mez (Q⁻) jen jako $\log_2W$ (zdvojování bloků
  $R_{2^t}=\prod(3^{2^i}+1)$). Hlava ale zdvojování brání: horní část čísla se v součtu platí dvakrát.
- Takový most známe jen pro *dlouhé* $c$: pro $a'=(3^m+1)/4$ je $a'(3^{2M}-1)=2\cdot(3^m+1)\cdot R^{(2)}_M$ s $R^{(2)}_M=(9^M-1)/8$.
  - Pro $M=2^t$ stojí most nejvýš $3K+C(a')+2+t-\delta(a')-1{,}2$ (papírový odhad), takže (Q⁻) s $c=a'$ selže pro
    $t\lesssim\delta(a')+1{,}2$.
  - Kontrola pro $m=7$ ($a'=547$, $C(a')=20$): při $M=8$ cena 69 proti mezi 70 (porušení), při $M=16$ rovnost 118 = 118.
    Oponent obojí potvrdil.
  - Protože $\delta(a')=3\log_34\approx3{,}79$ je pro $m=11,13,15$ konstantní, dává konstrukce porušení jen pro omezené $t$,
    ne rostoucí rodinu.
  - Takové $c$ ale Věta 6′ nepoužívá: tam je $\mathrm{len}_3c'\le1{,}06(\delta(a)+2)+3$. **Doporučení:** v definici (Q⁻) omezit
    $\mathrm{len}_3c$, aby nežádala víc, než Věta 6′ potřebuje.
- Pro řídké hlavy (bloková rodina) neznáme mechanismus sdílení *při dlouhém* $W$. Při malém $W$ sdílení existuje (T0047, F2).

## Jak reprodukovat

Z kořene repozitáře, větev `research/loop`; tabulka EXP-0011 (`cost.bin`, 4 GB):
- PREREG a trénovací skripty: commit 5425aea;
- `test.py`, `test.txt`, README: commit b36b6e6;
- oprava po oponentuře (`excess.py`) a soubory oponenta: commit s touto verzí README.

```bash
cd research/atlas2/T0050-Q-long
python3 train.py <cesta>/cost.bin > train.txt                          # 2 s
python3 explore_small.py <cesta>/cost.bin 2 2187 > explore_small.txt   # 8 s
python3 side.py <cesta>/cost.bin 2 2187 > side.txt                     # 8 s
python3 excess.py <cesta>/cost.bin 59 107 347 > excess.txt             # < 1 s
python3 test.py <cesta>/cost.bin > test.txt                            # 4 procesy, 25 CPU-min, 7 min
```

Prostředí: 4vláknový Xeon 2,1 GHz, 15 GB RAM, Python 3.13 + numpy. Faktorizace vlastní (Miller–Rabin, deterministický pro
$n<3{,}3\cdot10^{24}$, a Pollard rho; `qlib.py`). T2 závisí na časovém stropu a stropu uzlů, takže počty vyhodnocených bodů se
mezi stroji mohou mírně lišit. Certifikovaná porušení jsou deterministická (oponent je u dvou hlav reprodukoval přesně).

## Co ověřeno a co ne

- `PROVEN`:
  - Lemma 3 (elementární);
  - Tvrzení 1: (a) relativně k Větě W a Lemmatu 2 z T0041, (b) relativně k Větě W;
  - Tvrzení 2 relativně k Větě 6′ (T0047), Větě 1 z T0039 a `l1star_count_sub` (`FORMALLY VERIFIED`).
- `COMPUTATIONALLY VERIFIED` (konečná tvrzení, přesně z tabulky, reprodukováno nezávislou implementací oponenta):
  - 101 porušení (Q⁻) ve vedlejším režimu mezi prvočíselnými hlavami $<2187$ ($c\le26$; 74 bez posunů) a 25 dalších v T1;
  - 0 porušení (Q⁺) ve vedlejším režimu, jen pro 21 hlav $a\le79$ (378 bodů);
  - certifikovaná porušení z T2 (výrazy ověřené parserem).
- `OBSERVATION`:
  - na všech datech ($\delta\le6{,}7$, $W\lesssim29$) je $W^*(a)\le4\delta(a)+O(1)$, ale stejně tak i $W^*(a)\le2^{\delta(a)}+O(1)$.
    Data růst nerozliší;
  - porušení (Q⁺) sahají asi o 5 dál než porušení (Q⁻).
- **Nedokázáno:** (Q) s polynomiálním ani lineárním prahem pro jedinou nekonečnou rodinu hlav. Ani vyvrácení.
- Neformalizováno: nic nového v Leanu. Lemma 3 a Tvrzení 1 (b) jsou dvouřádkové nerovnosti, `l1star_count_sub` už ověřený je.

## Návrh dalšího kroku

1. Cestu k $X^c$ přes (Q) **neopouštět jen kvůli protipříkladům při malém $W$**: rozhoduje růst prahu a ten data neurčí.
   Závěr T0047 („opustit“) se tím zpřesňuje: opustit, dokud nebude nová relativní dolní mez. Konkrétní cíl je **(Q) s prahem
   polynomiálním v $\ell$** pro polynomiální podíl blokové rodiny.
2. Kandidát na metodu je jen pro (Q⁻): zesílit Lemma 3 o růst přebytku, například přes strukturu optimálních výrazů
   periodického činitele. Pro (Q⁺), která je podle dat těžší, chybí i kandidát.
3. Omezit v definici (Q⁻) délku $c$ na $O(\delta)$ (Rozbor). Aktualizovat znění v T0047, RQ-17 a v článku.
4. Výpočetně už nepokračovat. Rozlišit lineární a exponenciální růst by vyžadovalo $W\approx50$ až $100$ při $\delta\approx6$, tedy
   čísla daleko za tabulkou, kde horní odhady certifikují jen část porušení. To by bylo „zvyšování exponentů“ s malou
   výpovědní hodnotou. Rozhodnout může jen nové tvrzení.

## Oponentura

Nezávislá kontrola v odděleném kontextu (tentýž model), `red-team/phase1.md` (psáno před čtením poznámky; oponent předem
viděl jen název commitu) a `red-team/phase2.md`. Verdikt: **správně s opravami**. Matematika je správná a fáze 1 došla ke
stejným tvrzením nezávisle.

Zapracované nálezy:
- **MAJOR 1:** předregistrovaný test neměl sílu. Doplněny počty bodů v oknech a formulace „neselhal, nic nedokládá“.
- **MAJOR 2:** data nerozliší lineární a exponenciální růst. Verdikt, „Proč“, Co ověřeno a Návrh přepsány.
- **MAJOR 3:** rozsah „0 porušení (Q⁺)“ je jen $a\le79$ a strana (Q⁺) má delší porušení. Opraveno, věta „příznivější“
  odstraněna.
- MINOR 4: kalibrace `unk`.
- MINOR 5: silnější Tvrzení 1 (b), důkaz od oponenta.
- MINOR 6: Verdikt 1 a Oprava přepsány: exponenciální $T$ nedá nic, $\exp(c(\log\log X)^2)$ jen cestou omezeného $r$.
- MINOR 7: stejnoměrný práh $\bar T(\ell,r)$ a konstanta $c\lesssim10^{-8}$.
- MINOR 8: výhrada k Lemmatu 3 pro dlouhé $c$.
- MINOR 9: 196 místo 220.
- MINOR 10: skript `excess.py`, výpis za hranou tabulky odstraněn, doplněny commity.
- MINOR 11: 74 bez posunů, 25 v T1.
- MINOR 12: „při dlouhém $W$“.
- NITy 13–18: tabulka s přesným $\delta$ a $a\ge5$, počty hlav a svědků, příčina vynechání, mez $1{,}06(\delta+2)+3$, $3\mid L$,
  rozsah $x$.

Skripty a výstupy oponenta jsou v `red-team/`.
