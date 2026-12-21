# F1 — kontrola důkazu krok za krokem

**Předmět:** `research/structure-atlas/E-synthesis/PROOF.md` @ `6dfb0af8a752e8113a3c94cca9c653ac443e9076` (PR #27).
**Fáze:** tabulka vznikla po fázi 2. Verdikty v ní pocházejí ze slepé rekonstrukce ve fázi 1
([`BLIND.md`](BLIND.md), commit `86c76a7`). Fáze 2 je nezměnila; přidala jen sloupec „kdo to dříve
auditoval“ a oddíl B o změnách mezi C a E.

Legenda verdiktů:

* ✔ = krok jsem nezávisle odvodil a je správný;
* ✔* = krok je správný, ale v textu je zhuštěný a jeho doplnění je v `BLIND.md`;
* — = krok není pro větu E potřeba.

Sloupec „num.“ odkazuje na vlastní konečné kontroly v [`checks/`](checks/README.md). Ty nic nedokazují,
jen hledají protipříklady.

Doporučené statusy podle CLAUDE.md §4 jsou ve sloupci „status F1“. `PROVEN*` znamená: úplný psaný
důkaz existuje a nezávisle ho zkontroloval jeden AI posuzovatel (F1). Lidská kontrola chybí, takže
v `RESULTS.md` by měl zůstat nejvýš „PROVEN (pending human check)“. Viz ISSUES F1-04.

## A. Kroky důkazu

| # | Místo v PROOF | Tvrzení | Verdikt F1 | Jak ověřeno | Num. | Dříve auditováno | Status F1 |
|---|---|---|---|---|---|---|---|
| 1 | §1 | $d_j\ge0$, konečný nosič (nutnost v E) | ✔ | ručně (BLIND §2) | — | C, D1, D2 | PROVEN* (klasické) |
| 2 | §1 | Selfridge $n\le3^{P(n)/3}$ pro $P\in\{C,I\}$; $P(3^r)=3r$ | ✔ | ručně, indukce přes strom | `digits` | klasické | LITERATURE + PROVEN* |
| 3 | §1 | $P_*(3^rn)=P_*(n)+3r$, $P_*(xy)\le P_*(x)+P_*(y)$, $K(1)=1$ | ✔ | ručně | — | C, D1, D2 | PROVEN* |
| 4 | §1 | $\Delta=\sum d_j$, $K=\max(\{0\}\cup\{j:d_j>0\})$ | ✔ | ručně | — | C, D1 | PROVEN* |
| 5 | §2 | $s$ subaditivní, submultiplikativní, $s(3x)=s(x)$ | ✔ | ručně | — | C, D2 | PROVEN* |
| 6 | §2 | $s(x)\le P(x)$, rovnost jen pro $x\in\{1,2\}$ | ✔ | ručně (případy podle délky) | `digits` | C, D2 | PROVEN* |
| 7 | §2 | lemma o číslicích $s\le2^{\delta_*/e}\le2^{\delta/e}$ a mezera $\delta\ge e$ mimo $3^r$ | ✔ | ručně, včetně konstant $2e$, $3\log_3\frac65$ | `digits`, $n\le3^{18}$ | C, D1, D2 | PROVEN* |
| 8 | §2 | menší sčítanec těsného součtu $x\le2\cdot3^{\delta/3}$ | ✔ | ručně | — | C, D2 | PROVEN* |
| 9 | §2 | lemma o uniformitě $K_P(n)\le V(D)$, $V=\lfloor D/e\rfloor(B+\lfloor M/2\rfloor)$ | ✔* | ručně; nejednoznačné „expansion“ (F1-07) | — | C (slabší $B+M+1$), D2 (zostření), D1 | PROVEN* |
| 10 | §3 | odhad defektu $\delta(a3^k+b)\le D$ stejnoměrně v $k$ | ✔ | ručně | — | C, D1, D2 | PROVEN* |
| 11 | §3 | separace — součty: $x\le b$ nakonec | ✔ | ručně | — | C, D1, D2 | PROVEN* |
| 12 | §3 | separace — součiny (i se stabilním přebytkem $H$): $d\mid b$, $d\mid a3^k$ | ✔* | ručně; model slévání jednotek (BLIND §4.1, kroky 1–5) | — | **D2** (tato verze); C/D1 jinou cestou | PROVEN* |
| 13 | §3 | věta A: $P(a3^k+b)=3k+F_P(a,b)$ nakonec | ✔ | ručně, indukce podle $b$ | `recurrence` | C, D1, D2, D3 (jinou cestou) | PROVEN* |
| 14 | §3 | věta A: minimalizující štítky = všechny optimální kořenové operace | ✔ | ručně | `ties` | C, D2 | PROVEN* (pro E nepotřebné) |
| 15 | §3 | jeden práh pro celou trajektorii; stabilní vzorec $\min_{i\le V}$ | ✔ | ručně; identita $F(a,3^jb)=F(a,3^Vb)$ pro $j>V$ nezávislá na $k$ | `recurrence` | **jen F1** (formulace nová v E) | PROVEN* |
| 16 | §4 | (1) $C_*(a)\le F(a,b)\le C_*(a)+s(b)$; $F(1,b)=s(b)$ | ✔* | ručně (potenciálový argument; F1-01) | `recurrence` | C, D2 | PROVEN* |
| 17 | §4 | odhad ceny prvního nečistého násobitele $\ge C_*(a)+\gamma(a)$ | ✔ | ručně | — | C, D2 | PROVEN* |
| 18 | §4 | transfer (2) | ✔ | ručně; nesoudělnost $a,b$ není potřeba | — | C, D1, D2 | PROVEN* |
| 19 | §4 | (3) $3^\ell+c$ nakonec stabilní s cenou $3\ell+s(c)$, $\gamma\to\infty$ pro $3\nmid c$ | ✔ | ručně | `powerplus` | C, D2 | PROVEN* |
| 20 | §5 | jediný pokles libovolné velikosti v libovolném čase | ✔ | ručně; formulace „$a\nmid3^{j-h}(a+1)$“ neúplná (F1-10) | `single` | C, D1, D2 | PROVEN* (pro E nepotřebné) |
| 21 | §6 | vkládací lemma (4), horní meze | ✔ | ručně | `insertion*` | C, D1, D2 | PROVEN* |
| 22 | §6 | (4), klasifikace cest s cenou $\le C_*(a)+S$ | ✔* | ručně; pojem cesty neformální (F1-01) | `insertion*` | C, D1, D2 | PROVEN* |
| 23 | §6 | (4), identita podél cesty, $w\ge1$, vynucení $y=3^u$ | ✔* | ručně (BLIND §7, kroky 4–6), včetně lichého $WS$ | `insertion*` | D2 (explicitní práh), D1 (jiný práh) | PROVEN* |
| 24 | §6 | (4), Hornerovo účtování s exponenty $\le r-v$ | ✔ | ručně (BLIND §7, krok 7) | `insertion*` | C, D2 | PROVEN* |
| 25 | §7 | běžné minimum se mění přesně v koncových bodech starých poklesů | ✔ | ručně | `planning` | C, D2 | PROVEN* |
| 26 | §7 | jeden krok vložení: nový seznam $(h,g)$, $(q,f-3q)$; zachování nul | ✔ | ručně | `planning` (5 884 seznamů) | C, D2 | PROVEN* |
| 27 | §7 | zpětné plánování (6), $g_i=G_i+3(R-i)h_i\ge1$ | ✔ | ručně + příklad $(2,1),(3,4)$ | `planning` | C, D2 | PROVEN* |
| 28 | §8.1 | formální volby $Q_i$, $\epsilon_i$, $z_i$, $W_i$, $S_i$, $r_i=U_h+(3^\epsilon-1)3^{p_i}$ | ✔ | ručně | `construction` | **jen F1** (verze $0,2,8$ a $U_{Q_0}+1$ nová v E) | PROVEN* |
| 29 | §8.1 | stabilita $t_i$ s cenou $3z_i+h_i+2\epsilon_i$ (přes (3)) | ✔ | ručně | — | C, D2 (stará verze) | PROVEN* |
| 30 | §8.1 | identita $S_i-1-C(t_i)-D_{i-1}=g_i$ | ✔ | ručně dosazením | `construction` | **jen F1** (nová verze) | PROVEN* |
| 31 | §8.2 | číslice $a_{i-1}+t_i$: bez přenosu v $z_i$, $h+\epsilon_i$ přenosů dole, $s=S_i$, $3\nmid b_i$, $s(a_i)=W_i$ | ✔* | ručně; invariant $(\mathrm I_i)$ dopsán v BLIND §9 (F1-06) | `construction` (939 běhů) | **jen F1** (nová verze); D2 testoval starou | PROVEN* |
| 32 | §8.3 | invariant $\gamma(a_{i-1})>\sum_{l\ge i}S_l$, pořadí voleb $m\to t_i\to\ell\to k_1\to\dots\to k_R$ | ✔ | ručně | — | C, D1, D2 | PROVEN* |
| 33 | §8.3 | $R=0$: $n=3^k+1$ | ✔ | ručně | — | **jen F1** (přímá verze nová v E) | PROVEN* |
| 34 | §1+§3+§8 | **věta E** včetně rodinného tvaru, $3\nmid b$, všech $j$ současně a nekonečně mnoha realizací | ✔ | složení řádků 1–33 | — | C, D1, D2 (starší verze) | PROVEN* |
| 35 | §9 | libovolně mnoho různých prvočinitelů | ✔ | ručně (periodicita modulo prvočísla) | — | C | PROVEN* (pro E nepotřebné) |

**Shrnutí A.** Všech 35 kroků je správně. Žádný nevyžaduje opravu matematického obsahu.
Sedm kroků (✔*) potřebuje před externí recenzí rozepsat; viz ISSUES F1-01, F1-02, F1-06, F1-07.

## B. Změny mezi původním důkazem (C) a závěrečnou syntézou (E)

Za původní považuji text C (`research/structure-atlas/C-patterns/`, `PATTERNS.md`, `RIGIDITY.md` a
`THEOREMS.md` @ `48f5a47`). Za audity považuji D1 @ `341dba2`, D2 @ `cafce77` a D3 @ `14f494b`.

| Změna | C (původně) | E (syntéza) | Kdo auditoval verzi v E | Verdikt F1 |
|---|---|---|---|---|
| separace součinů | extrémní exponenty $i,I',j,J$; podmínky $k-M>2L$ a $2(k-M-L)>k+\lfloor\log_3a\rfloor$ | rozpětí bloku $\le\frac12\log_3N$ (D2) | D2 (autor), F1 | obě verze správné; ověřil jsem obě |
| uniformita | $V=\lfloor D/e\rfloor(\lceil\log_3T\rceil+M+1)$ | $B+\lfloor M/2\rfloor$ (D2) | D2, F1 | obě správné; zostření je platné |
| práh v (4) | „$a$ dostatečně velké“ | explicitní (D2): $a>3^B$, $a\ge t3^{B+\lfloor WS/2\rfloor}$ | D2, F1; D1 má jiný explicitní práh | správné; D1-práh implikuje D2-práh (ověřeno: $\lceil\log_3\lceil3^{S/3}\rceil\rceil=\lceil S/3\rceil$) |
| jeden práh pro trajektorii | porovnání sloupců do $\max(V,h+K(a))$ | identita $F(a,3^jb)=F(a,3^Vb)$ pro $j>V$ | **jen F1** | správné; čistší než v C |
| nízký blok | jedničky, později poslední číslice 2; $W_0=m+Q_0+1$ | $U_{Q_0}+1$ od začátku; $W_0=m+Q_0+2$ | **jen F1** (+ vlastní testy E) | správné |
| úpravy číslic | $\lambda\in\{0,2,5\}$, $r_i=3^h-(a\bmod3^h)+\lambda3^p$; $S_i=W_{i-1}+1+s(r_i)-2(h+\epsilon)$ | $3^\epsilon-1\in\{0,2,8\}$, $r_i=U_h+(3^\epsilon-1)3^p$; $S_i=W_{i-1}+1-h_i$ | **jen F1** (+ vlastní testy E) | obě správné; v C se $s(r_i)$ v (5) vykrátí, $5=12_3$ dá 2 přenosy |
| případ $R=0$ | přes obecnou konstrukci | přímo $3^k+1$ | **jen F1** | správné |
| §5, důvod $a\nmid\cdot$ | „$a\nmid3^jb$“ | „$a\nmid3^{j-h}(a+1)$“ | F1 | formulace v E je slabší; F1-10 |
| tvar věty | dvojice $(K,\Delta)$, vzory | celá posloupnost v pevné rodině $a3^k+b$, $3\nmid b$ | D2 (část), F1 | správné; konstrukce v C dává totéž |

**Shrnutí B.** Syntéza E nezavedla žádnou chybu. Matematicky nové v E jsou čtyři věci: jeden
práh pro trajektorii, nízký blok, úpravy $0,2,8$ a přímý případ $R=0$. Kromě vlastních
testů E je nezávisle prověřil až F1. To ukládá ISSUES F1-11 a doporučuje se tam soustředit
lidskou recenzi.

## C. Konstanty a numerické údaje, které jsem přepočítal

| Údaj | Hodnota | Ověření |
|---|---|---|
| $e=2-3\log_3 2$ | $0{,}10721\ldots=\log_3(9/8)$ | přímý výpočet |
| $1-3\log_3\frac43$ | $=2e$ | algebraicky: $3\log_3\frac43=3\log_3 4-3=6\log_3 2-3$ |
| $3\log_3\frac65$ | $0{,}4979\ldots>e$ | přímý výpočet |
| $(9/8)^{10}>3$ | $3{,}247\ldots$, tedy $e>1/10$ | přímý výpočet (použito v ALTMAN-QUESTION E) |
| exponent $3(1-\log_3 2)/e$ | $10{,}33\ldots$ | přímý výpočet |
| $U(107)$ | $\approx6{,}24$ | přímý výpočet |
| D1-mez $K(107)$ | $\approx1{,}9\cdot10^{19}$ (skutečně $K(107)=1$) | přímý výpočet |
| separační práh pro $(1,17)$ | $\approx2^{94}$ ($D=10$), $\approx2{,}2\cdot10^{14}$ ($D=5$) | přímý výpočet |
