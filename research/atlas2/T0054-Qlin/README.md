# T0054 · (Q_lin) pro prvočíselné hlavy: protipříklad, nebo důkaz?

Úkol `…/loop/tasks/T0054.md` (vysoká priorita, stopa A). Zadání: rozhodnout (Q_lin). Buď sestrojit nekonečnou rodinu prvočísel,
u které délka porušení (Q) roste lineárně v $\ell$, nebo převést místo, kde konstrukce selže, na důkaz (Q) s prahem $c\,\delta(a)$.

**Značení** (T0047, T0050, T0053):
- $a\equiv2\pmod3$ je prvočíselná hlava, $3^\ell\le a<3^{\ell+1}$, $\Delta(a)=C(a)-C_*(a)$, $\delta(a)=C(a)-3\log_3a$.
- **(Q⁻)** v bodě $(K,c)$: každý rozklad $a3^K-c=xy$, ve kterém 3-volné části $x$ a $y$ nejsou v $\{1,a\}$, má
  $C(x)+C(y)\ge3K+C(a)+2$. Délka úseku je $W=K-\mathrm{len}_3c$.
- **(Q⁺)** v bodě $(\beta,L)$: každý rozklad $a3^\beta+L=xy$ s $2\le x\le y$ a 3-volnou částí $x$ mimo $\{1,a\}$ má
  $C(x)+C(y)\ge3\beta+C(a)+3$.
- (Q)$(a;2,T)$ žádá obojí pro všechny úseky délky $W\ge T$ v režimu stran (T0047 Věta 6′).
- Porušení nastává právě tehdy, když $\delta(x)+\delta(y)\le\delta(a)+2$ (minus), resp. $+3$ (plus), až na zlomky.
- **(Q_lin)** (T0053 Důsledek 2): existují $A_1,B_1$ a polynom $q$ takové, že pro všechna velká $\ell$ je aspoň $|\mathcal P_\ell|/q(\ell)$
  prvočísel z $\mathcal P_\ell$ nestabilních, nebo splňuje (Q)$(a;2,A_1\ell+B_1)$. Pak $\#U(X)\ge X^c$ pro každé $c<1/(22/3+A_1)$.

## Verdikt

**Outcome B.** (Q_lin) jsme nerozhodli. Výsledky:
1. **Poznámka 1 (co by znamenalo pohřbení):** konstrukcí (Q_lin) pohřbít nelze.
   - Selhání (Q_lin) by vyžadovalo, aby pro každý polynom $q$ nekonečně často bylo nestabilních méně než $1/q(\ell)$ prvočísel
     úrovně.
   - Data T0053 ukazují aspoň 18,47 % certifikovaně nestabilních prvočísel u $3^{18}$.
   - Rodina hlav, která pokrývá menší než „skoro úplný“ podíl úrovně, (Q_lin) nevyvrátí, ať má porušení jakkoli dlouhá.
   - Disjunkce „nestabilní“ ale zároveň není cesta k důkazu. Polynomiální podíl nestabilních prvočísel by dal rovnou
     $\#U(X)\ge X^{1-o(1)}$, což je otázka hustoty sama.
   - Smysluplný cíl je proto (Q)-část: (Q) s lineárním prahem pro polynomiální podíl stabilních prvočísel.
2. **Věta 2 (pumpování periodických certifikátů, `PROVEN`, elementární).**
   - Zadání navrhovalo využít periodicitu kofaktoru. Periodický (Hornerův) certifikát porušení (Q⁻) přidá jen omezeně mnoho
     period: nejvýš $(\Delta(a)+C(c)+1)/C(d)$.
   - Pro plus-stranu platí obdoba pro střídavou třídu (Tvrzení 3), kde se navíc nepřidá skoro nic: $t\,C(3^p-1)\le\Delta(a)+2$.
   - Konstrukce s periodickým kofaktorem tedy nekonečnou rodinu s rostoucím $W$ nedá. Selže přesně tam, kde se počítá cena
     jedné periody.
   - Převod na důkaz (Q) ale nefunguje, protože skutečná porušení periodické certifikáty nepoužívají (například hlava 10 859
     z T0050).
3. **Data** (předregistrováno, `PREREG.md`; zpětné hledání pro $\ell=8..15$, 838 056 hlav na úrovni 15):
   - všechny čtyři předpovědi P1–P4 platí;
   - porušení (Q⁻) v režimu stran existují na každé úrovni $8..15$;
   - nejdelší nalezené porušení má $W=18$–$21$ na každé úrovni. Nejdelší porušení ale vždy používají kofaktor u hranice
     tabulky ($\log_3r\approx19{,}5$–$20{,}1$). Pokles $\max W/\ell$ z 2,25 na 1,27 je tedy artefakt pokrytí, ne trend.
4. **Rozbor (bez štítku).** Heuristicky je (Q_lin) věrohodná. Chybějící krok je stejný jako v T0050: dolní mez pro složitost
   čísel s dlouhým periodickým blokem, která roste s délkou bloku.

**Doporučení.** Je to třetí útok na (Q) (T0047, T0050, T0054) a narazil na stejnou překážku. Podle pravidel smyčky doporučuji
přímé útoky na (Q) a cestu k $X^c$ odložit, dokud nebude nová metoda pro dolní meze. Jediný kandidát, kterého známe, je
klasifikace čísel s malým defektem pomocí polynomů nízkého defektu (Altman). Zda je použitelná, je `UNVERIFIED`; dnes umí
jen pevný defekt, ne lineárně rostoucí.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: chceme dokázat, že čísel, která se po vynásobení trojkou zlevní, je hodně, aspoň $X^c$ mezi čísly do $X$.
Cesta k tomu je postavená a chybí jí jediný dílek, hypotéza (Q). Ta říká, že čísla tvaru „prvočíslo, pak dlouhý blok
dvojek“ (v trojkové soustavě) nejdou levně rozložit na součin.
- Kdybychom (Q) dokázali s lineárním prahem, měli bychom první mocninnou dolní mez pro počet nestabilních čísel. Dnes je
  známé jen $\exp(c(\ln\ln X)^2)$.
- Kdybychom (Q) vyvrátili pro skoro všechna prvočísla, víme, že cesta je mrtvá, a ušetříme další práci.

Ani jedno se nepovedlo. Teď ale přesně víme proč: vyvrácení nejde konstrukcí, a důkaz potřebuje dolní mez, kterou nikdo neumí.

## Poznámka 1: co by znamenalo pohřbení (Q_lin)

Negace (Q_lin) zní: pro každé $A_1,B_1$ a každý polynom $q$ existuje nekonečně mnoho $\ell$, pro která je
$$\#\{a\in\mathcal P_\ell:\ a\ \text{nestabilní, nebo (Q)}(a;2,A_1\ell+B_1)\}\ <\ |\mathcal P_\ell|/q(\ell).$$
Plynou z toho dvě věci (obě přímo z definice):
- Podíl nestabilních prvočísel v $\mathcal P_\ell$ je nekonečně často menší než $1/q(\ell)$, pro každý polynom $q$.
  - T0053 našel u 504 914 prvočísel $a\equiv2\pmod3$ u $3^{18}$ aspoň 18,47 % certifikovaně nestabilních (`OBSERVATION`, jedna
    úroveň).
  - Pohřbení by tedy vyžadovalo, aby tento podíl později spadl pod každou polynomiální mez.
- Rodina $\mathcal F$, pro kterou $|\mathcal F\cap\mathcal P_\ell|\le(1-1/q_0(\ell))|\mathcal P_\ell|$ pro nějaký polynom $q_0$, (Q_lin)
  nevyvrátí, ať mají její členy porušení jakkoli dlouhá.
  - Takové jsou všechny explicitní rodiny: $a_m$ z T0040, hlavy $a\equiv-1\pmod{3^h}$ z T0048 i dvoublokové hlavy z dat níže.

**Výklad.** Část „nestabilní“ v (Q_lin) dělá z negace tvrzení o hustotě, které je mimo dosah a data mu odporují. Tatáž část
ale k důkazu nepomůže. Polynomiální podíl nestabilních prvočísel by dal $\#U(3^{\ell+1})\ge3^\ell/\mathrm{poly}(\ell)$
rovnou, bez (Q). Rozhodovat má smysl jen (Q)-část:
$$(\mathrm Q_{\mathrm{lin}}^{\mathrm Q}):\ \text{aspoň }|\mathcal P_\ell|/q(\ell)\text{ prvočísel z }\mathcal P_\ell\text{ splňuje (Q)}(a;2,A_1\ell+B_1).$$
Ta implikuje (Q_lin). Práh $c\,\delta(a)$ z návrhu úkolu je lineární v $\ell$, protože $\delta(a)\le C(a)-3\ell\le1{,}76\ell+O(1)$
podle $C(n)\le3\log_2n$ (binární Hornerovo schéma, elementární). Důkaz (Q) pro $W\ge c\,\delta(a)$ by tedy dal (Q_lin) s $A_1\approx1{,}76c$.

## Věta 2: pumpování periodických certifikátů (minus-strana)

Nechť $e\ge1$, $c\ge1$ a $M\ge2$ dělí $c(3^e-1)$. Položme $d=c(3^e-1)/M$. Předpokládejme, že $M\mid a3^{K_0}-c$ pro nějaké
$K_0\ge0$ a že $y_0=(a3^{K_0}-c)/M\ge1$. Pro $t\ge0$ je pak $M\mid a3^{K_0+te}-c$ a
$$y_t:=\frac{a3^{K_0+te}-c}{M}\quad\text{splňuje}\quad y_{t+1}=3^ey_t+d .$$
**Hornerův certifikát** v bodě $K=K_0+te$ je rozklad $Z=M\cdot y_t$ s horní mezí
$$B_t=C(M)+C(y_0)+t\,(3e+C(d))\ \ge\ C(M)+C(y_t).$$

**Věta 2** (`PROVEN`). Je-li $B_t\le3(K_0+te)+C(a)+1$ (certifikát dokazuje porušení (Q⁻), pokud platí podmínky na 3-volné
části), pak
$$t\,C(d)\ \le\ \Delta_{K_0}(a)+C(c)+1\ \le\ \Delta(a)+C(c)+1,\qquad\Delta_{K_0}(a):=C(a)+3K_0-C(a3^{K_0}).$$

*Důkaz.*
- Rekurence: $a3^{K+e}-c=3^e(a3^K-c)+c(3^e-1)$. Vydělením $M$ dostaneme $y_{t+1}=3^ey_t+d$, a odtud indukcí mez $B_t$.
- $a3^{K_0}=My_0+c$, tedy $C(a)+3K_0-\Delta_{K_0}(a)=C(a3^{K_0})\le C(M)+C(y_0)+C(c)$. To je Lemma 3 z T0050 pro $t=0$.
- Dosazením do $B_t\le3K_0+3te+C(a)+1$ vyjde $C(a)+3K_0-\Delta_{K_0}-C(c)+3te+tC(d)\le3K_0+3te+C(a)+1$.
- Nakonec $\Delta_{K_0}(a)\le\Delta(a)$, protože $C(a3^{K_0})-3K_0\ge C_*(a)$. ∎

**Důsledek.** Hornerův certifikát prodlouží úsek o nejvýš $e\,(\Delta(a)+C(c)+1)/C(d)$ číslic za bázi $K_0$. Pro $d=c$ (tj.
$M=3^e-1$) je to nejvýš $e\,(1+(\Delta(a)+1)/C(c))$. Při omezeném $\Delta$ a $c$ jde o pevný počet period.

**Co Věta 2 neříká.**
- O bázi $K_0$ a o rozkladu $y_0$ neříká nic. Certifikát v bázi je obecný rozklad.
- Týká se jen Hornerových certifikátů. Optimální zápis $y_t$ může být levnější, protože obsahuje jiné rozklady, odečtení
  malých čísel v cestě a podobně.
- Nalezená dlouhá porušení (Data) takové jiné zápisy používají. Například pro hlavu 10 859 z T0050 vede cesta
  $y=(a3^{19}-1)/2$ přes děliče 2, 3 a 2188.

Kontrola: `pumpcheck.py` (4000 náhodných hlav z $[3^6,3^9)$, $e\le8$). Vyšlo 4230 porušujících Hornerových certifikátů, z toho
262 s $t\ge1$ (nejvýš $t=3$). Mez nikdy neselhala, 57 případů je těsných (`pumpcheck.txt`).

## Tvrzení 3: střídavá třída (plus-strana)

Lemma 3 z T0050 pro plus-stranu obecně neplatí, protože $a3^\beta=xy-L$ potřebuje odčítání. Pro jednu přirozenou třídu
analogie platí. Je to třída, kam patří porušení $W^+=23$ u hlavy 10 859 (T0050).

Nechť $p\ge1$, $q=3^p$ a $a3^j=k(q+1)+1$ pro nějaké $j\ge0$, $k\ge1$. Pak pro $t\ge0$ a $K_t=j+p+2pt$ platí
$$a3^{K_t}+1=(q+1)\,y_t,\qquad y_t=1+qG_t,\qquad G_0=k,\quad G_{t+1}=q^2G_t+(q-1).$$
(Ověření: $a3^{j+p}+1=kq(q+1)+q+1=(q+1)(kq+1)$ a $(q+1)y_{t+1}=q^2(q+1)y_t-q^2+1$.) Hornerův certifikát má mez
$B_t=C(q+1)+1+3p+C(k)+t\,(6p+C(q-1))$.

**Tvrzení 3** (`PROVEN`). Je-li $B_t\le3K_t+C(a)+2$, pak $t\,C(3^p-1)\le\Delta_j(a)+2\le\Delta(a)+2$.

*Důkaz.* Z $a3^j=k(q+1)+1$ plyne $C(a)+3j-\Delta_j(a)\le C(k)+C(q+1)+1$. Dosazením dostaneme
$B_t\ge3p+C(a)+3j-\Delta_j(a)+t(6p+C(q-1))$. Porovnání s $3K_t+C(a)+2=3j+3p+6pt+C(a)+2$ dává tvrzení. ∎

Protože $C(3^p-1)\ge3\log_3(3^p-1)>3p-1$, je pro $p\ge2$ a $\Delta(a)\le2$ vždy $t=0$. Střídavá periodicita tedy porušení
neprodlouží vůbec. Porušení u 10 859 ($p=7$, $k=134$, $j=3$, $t=1$) má proto levnější zápis než Hornerův. Kofaktor je
$y_1=134\cdot3^{21}+3^{14}-3^7+1$.

## Data: zpětné hledání (předregistrováno)

**Metoda** (`revsearch.py`, `PREREG.md`):
- Levný dělitel $M$ je součin malého $s\le20$ a nejvýš dvou bloků $3^e\pm1$, $(3^e\pm1)/2,4,8$ s $e\le36$. Bereme jen $M$
  s defektem horní meze $\le6$; takových $M$ je 35 040.
- Pro každé $M$ a $K$ se dopočtou hlavy $a$ v příslušné zbytkové třídě.
- Porušení se certifikuje mezí $C_{ub}(M)+C(r)<3K+C(a)+2$ (resp. $+3$) s přesnými $C(r)$ a $C(a)$ z tabulky EXP-0011.
- Hledají se jen úseky s $W\ge\ell+1$.
- Běh pro $\ell=8..15$ trval 52 s.

**Výsledky** (`revsearch_l8_15.txt`; podíl = část prvočísel $a\equiv2\pmod3$ úrovně s certifikovaným porušením):

| $\ell$ | hlav | max $W$ (−/+) | max $W/\ell$ (−/+) | podíl $W\ge\ell+1$ (−/+) | podíl $W\ge1{,}5\ell$ (−/+) | podíl $W\ge2\ell$ (−/+) | hlav v režimu stran (−) |
|---|---|---|---|---|---|---|---|
| 8 | 690 | 18 / 17 | 2,25 / 2,12 | 0,320 / 0,725 | 0,077 / 0,235 | 0,0101 / 0,0043 | 52 |
| 9 | 1 879 | 17 / 18 | 1,89 / 2,00 | 0,202 / 0,575 | 0,008 / 0,032 | 0 / 0,0005 | 34 |
| 10 | 5 082 | 18 / 18 | 1,80 / 1,80 | 0,079 / 0,300 | 0,003 / 0,008 | 0 / 0 | 41 |
| 11 | 13 908 | 18 / 18 | 1,64 / 1,64 | 0,029 / 0,083 | 1,4·10⁻⁴ / 4,3·10⁻⁴ | 0 / 0 | 17 |
| 12 | 38 449 | 20 / 19 | 1,67 / 1,58 | 0,005 / 0,019 | 8·10⁻⁵ / 5·10⁻⁵ | 0 / 0 | 14 |
| 13 | 106 819 | 19 / 21 | 1,46 / 1,62 | 9·10⁻⁴ / 0,003 | 0 / 2·10⁻⁵ | 0 / 0 | 3 |
| 14 | 298 507 | 19 / 20 | 1,36 / 1,43 | 1,4·10⁻⁴ / 7,5·10⁻⁴ | 0 / 0 | 0 / 0 | 1 |
| 15 | 838 056 | 19 / 21 | 1,27 / 1,40 | 4·10⁻⁵ / 1,2·10⁻⁴ | 0 / 0 | 0 / 0 | 1 |

**Předpovědi:**
- P1 platí: max $W/\ell$ na úrovních 12–15 (1,67 / 1,62) nepřesáhl úrovně 8–11 (2,25 / 2,12).
- P2 platí: podíl s $W\ge2\ell$ klesl z 0,0101 / 0,0043 na 0 / 0.
- P3 platí: žádné porušení s $W\ge3{,}5\ell+4$.
- P4 platí: žádné plus-porušení v režimu stran.

**Post-hoc rozbor** (`posthoc.py`, `posthoc_l8_15.txt`; nepředregistrováno):
- Na každé úrovni má nejdelší porušení kofaktor $r$ s $\log_3r\in[16{,}5;\,20{,}1]$, většinou u hranice tabulky
  $\log_3(4\cdot10^9)=20{,}2$.
- Absolutní maximum $W$ stojí kolem 18–21 a počty hlav s pevným $W\ge16$ s $\ell$ neklesají (minus: 7, 4, 10, 8, 14, 9, 17, 35).
- Pokles $\max W/\ell$ a podílů s $\ell$ je proto hlavně artefakt pokrytí. Potvrzení P1 a P2 je slabé, jak předregistrace
  předpokládala.
- Nejlepší porušení mají strukturované hlavy a děliče. Například $a=6803$ (minus, $W=18$) má $M=3280=(3^8-1)/2$ a hlava
  $a=4373=2\cdot3^7-1$ z pilotu je dvoubloková.

**Štítky.**
- Každé nalezené porušení je `COMPUTATIONALLY VERIFIED`: explicitní horní mez s přesnými hodnotami z tabulky, jedna implementace.
- Podíly jsou dolní meze na podíl porušujících hlav, `COMPUTATIONALLY VERIFIED` pro danou metodu.
- Trendy jsou `OBSERVATION` a kvůli pokrytí skoro bez síly.
- Čísla v tabulce nepotvrzují, že by kterákoli hlava (Q) splňovala.

## Rozbor: kde konstrukce selže (heuristika, bez štítku)

Dlouhé porušení u hlavy $a$ potřebuje rozklad $a3^K-c=xy$ s $\delta(x)+\delta(y)\le\delta(a)+2$. Podle Lemmatu 3 z T0050 je
k dispozici nejvýš $\Delta(a)+C(c)+2$ jednotek „rezervy“ a ta na délce úseku nezávisí.
- **Periodické mechanismy** spotřebují aspoň $C(d)\ge1$ rezervy za každou periodu (Věta 2, Tvrzení 3). Nedají tedy $W\to\infty$.
- **Neperiodické shody:** levný dělitel $M\approx3^{K+\ell-\rho}$ a kofaktor $r\approx3^\rho$ s malým defektem.
  - Pro pevné $(M,K,c)$ je přípustná jen jedna zbytková třída hlav modulo $M$, tedy podíl asi $1/M\approx3^{\rho-K-\ell}$
    hlav úrovně $\ell$.
  - Podíl hlav s porušením délky $W$ je proto zhruba $3^{-W}\sum_\rho N_{\rm levné}\,3^{\rho-\ell}\,P_\rho$. Zde $P_\rho$ je
    pravděpodobnost, že kofaktor délky $\rho$ má defekt $\le\delta(a)+2-\delta(M)$.
  - Pro $\rho\le\ell$ je $P_\rho\approx1$. Pro $\rho>\ell$ rozhodují velké odchylky rozdělení defektu. Ty mohou dát faktor
    $e^{\lambda\ell}$, takže typický práh vychází $W^*\approx(\lambda/\ln3)\ell+O(\log\ell)$, tedy lineární.
  - Hodnotu $\lambda$ neznáme. Data ji změřit nemohou, protože kofaktory jsou omezené tabulkou.
- **Závěr heuristiky.** (Q_lin) je věrohodná s nějakým $A_1$. Pohřbení by vyžadovalo, aby rezerva rostla s $W$, což odporuje
  Lemmatu 3.
- **Kde konstrukce selže přesně.** Každá konstrukce s pevným mechanismem platí za periodu. Neperiodické shody jsou vzácné.
  Převod na důkaz by potřeboval stejnoměrnou dolní mez typu „přebytek roste s délkou bloku“, tedy funkci $g(W)\to\infty$
  z Lemmatu 3 v T0050. Pro obecné zápisy (s odčítáním malých čísel v cestě a s děliči mimo periodu) ji neumíme. Digitální
  metody (Věta W, Lemma 2⁻) dávají jen $g(W)\approx\log_2W$, odtud exponenciální práh z T0050.

## Jak reprodukovat

Větev `research/loop`, adresář `research/atlas2/T0054-Qlin/`, Python 3.13, tabulka EXP-0011 (`cost.bin`, 4·10⁹ bajtů):
```
python3 revsearch.py <cost.bin> 6 7 30 20 6 > pilot_l6_7.txt                     # 14 s (pilot)
python3 revsearch.py <cost.bin> 8 15 36 20 6 viol.json > revsearch_l8_15.txt     # 52 s, 1 jádro, < 1 GB
python3 posthoc.py viol.json > posthoc_l8_15.txt                                 # < 1 s
python3 pumpcheck.py <cost.bin> 4000 54 > pumpcheck.txt                          # 5 s
```
`viol.json` (1,4 MB) není v repozitáři. Jeho SHA-256 je `ec01c7ac0ec32c40463b73559639dd7246d09744ca0e71785bc3617056f1ca7f` a je
deterministický. Skripty importují `qlib.py` a `ub.py` z `T0050-Q-long/`.

## Co ověřeno a co ne

- Ověřeno:
  - Věta 2 a Tvrzení 3: ruční důkazy (krátké). Věta 2 má i numerickou kontrolu.
  - Poznámka 1: plyne z definice.
  - Nalezená porušení: explicitní horní meze s přesnými hodnotami z tabulky.
- Neověřeno:
  - (Q_lin) ani (Q_lin^Q). Žádná hlava v tomto úkolu nemá dokázané (Q) pro všechna dlouhá $W$.
  - Heuristika v Rozboru (hodnota $\lambda$).
  - Použitelnost Altmanových polynomů nízkého defektu (`UNVERIFIED`, z paměti).
- V Leanu nic. Věta 2 by šla formalizovat snadno, ale cenu nemá, protože se týká jen jedné třídy certifikátů.

## Návrh dalšího kroku

1. **Odložit (Q).** Podle pravidla „dvakrát stejná překážka bez nové metody“ přerušit cestu k $X^c$ přes (Q). Shrnutí
   překážky: chybí stejnoměrná dolní mez $g(W)\to\infty$ pro přebytek ceny rozkladů čísla $a3^K-c$.
2. **Nová metoda (výzkumný průzkum):** ověřit v literatuře, co Altmanova teorie polynomů nízkého defektu dokazuje o číslech
   s dlouhými bloky. Konkrétně: zda pro pevné $r$ umí rozhodnout „$\delta(a3^K-c)\ge r$ pro všechna $K\ge K(r)$“, a jak $K(r)$
   roste. Lineární $K(r)$ by dalo (Q⁻) s lineárním prahem.
3. **Přesměrovat úsilí** na T0055 (Lean) a na T0049-self (amortizace výpůjček), kde překážka je jiného typu.
