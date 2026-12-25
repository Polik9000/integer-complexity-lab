# T0053 · Podmínka (ii) bez omezeného $\Delta$: dichotomie a prvočíselné hlavy

Zadání `…/loop/tasks/T0053.md` (recenzent): cesta k $\#U(X)\ge X^c$ potřebuje vedle prahu (Q) i podmínku (ii), tedy
polynomiální podíl členů blokové rodiny s omezeným $\Delta(a)$ a s podmínkou z Důsledku 2 v T0039.
1. Horní mez $\Delta(a)\le B$ pro většinu členů.
2. Stačí podíl $\ge X^{-\varepsilon}$.
3. Předregistrovaný test na nových členech dřív, než se dokazuje; oponentura v novém kontextu.

**Značení** (T0039, T0041, T0047):
- $C=\|\cdot\|$, $\delta(n)=C(n)-3\log_3n$, $C_*(n)=\min_{j\ge0}(C(3^jn)-3j)$, $\Delta(n)=C(n)-C_*(n)\ge0$;
- $U$ je množina nestabilních čísel ($K(n)\ge1$) a $\#U(X)=|U\cap[1,X]|$;
- $s$ je trojkový ciferný součet, $\ell=\ell_a$ splňuje $3^\ell\le a<3^{\ell+1}$, pro $a\equiv2\pmod3$ je $b=(a+1)/3$;
- $\mu(a)$, $\gamma(a)$ a $F(a,b)$ jsou jako v T0039 Větě 1;
- (Q)$(a;t,T)$ je jako v T0047 a $\psi(d)=1+\log_2\bigl((d+2)^2(14{,}5+2{,}53\log_2(d+2))\bigr)$ (Věta W, R-0356);
- $T_0:=2^{3+2\psi(2)}\approx2^{21{,}6}$.

## Oprava zadání

- **Bod 1 není potřeba.** Člen s $\Delta(a)\ge1$ je sám nestabilní číslo (Lemma D). Omezené $\Delta$ proto stačí vyžadovat jen
  od členů s $\Delta(a)=0$, a tam platí triviálně. Podmínka „$\Delta(a)\le c_0$“ z T0041 Důsledku 7 a T0050 Tvrzení 2 z cesty
  k $X^c$ úplně vypadává (Věta 1).
- **Bod 1 v původním znění je mimo dosah dnešních metod.** Horní mez $\Delta(a)\le B$ je dolní mez $C_*(a)\ge C(a)-B$, tedy
  úloha typu (L1\*) (T0039 Tvrzení 3). Předregistrovaný test navíc ukazuje, že maximum $\Delta$ v rodině roste: na nových
  členech je $\Delta(a)\ge3$ (certifikováno výrazy). „$\Delta\le2$ pro všechny členy“ tedy neplatí.
- Rodinu není nutné brát blokovou. S prvočíselnými hlavami odpadá i aritmetická část podmínky (ii) ($\mu=\gamma=\infty$) a počet
  hlav dává věta o prvočíslech v aritmetických posloupnostech místo síta.

## Verdikt

**Outcome A pro účel úkolu.** Díra (ii) na cestě k $X^c$ je uzavřena, ale jinou cestou, než zadání navrhovalo. Bod 1 zadání
v původním znění nedokazujeme a ukazujeme, že potřeba není. Cesta k $\#U(X)\ge X^c$ teď stojí **jen na (Q) s lineárním
prahem pro stabilní prvočíselné hlavy** (Důsledek 2). Hypotéza (Q) sama zůstává otevřená (T0047, T0050).

1. **Lemma D (dichotomie, `PROVEN`, triviální).** Pro každé $n\ge1$ platí: buď $n\in U$, nebo $\Delta(n)=0$.
2. **Věta 1 (počet bez podmínky na $\Delta$).** `PROVEN` relativně k T0047 Větě 6′ a T0039 Větě 1.
   - Nechť $\mathcal A$ je konečná množina čísel $a\equiv2\pmod3$, $\ell_a\ge4$, a ke každému $a$ je dáno $k_a$.
   - Předpokládejme, že každé *stabilní* $a\in\mathcal A$ splňuje:
     - $s(b)\ge3$;
     - $\mu(a)+\gamma(a)\ge2$;
     - (Q)$(a;2,T_a)$ s $T_a\ge T_0$;
     - $k_a\ge5\ell_a+7+\lceil2(\delta(a)+2)/3\rceil+T_a$.
   - Pak všechna nestabilní $a\in\mathcal A$ a všechna čísla $N_a=a3^{k_a}+b$ pro stabilní $a\in\mathcal A$ jsou nestabilní.
     Závisí-li $k_a$ jen na $\ell_a$, jsou čísla $N_a$ navzájem různá a nestabilních čísel do $\max_a N_a$ je aspoň $|\mathcal A|/2$.
3. **Důsledek 2 (prvočíselné hlavy).** `PROVEN` relativně k Větě 1 a k větě o prvočíslech v aritmetických posloupnostech
   (`LITERATURE`, klasická).
   - $\mathcal P_\ell$ je množina prvočísel $a\equiv2\pmod3$ v $[3^\ell,3^{\ell+1})$ se $s(b)\ge3$.
   - Hypotéza $(\mathrm Q_{\mathrm{lin}})$: existují $A_1,B_1$ a polynom $q$ takové, že pro všechna velká $\ell$ je aspoň $|\mathcal P_\ell|/q(\ell)$
     prvočísel z $\mathcal P_\ell$ nestabilních, nebo splňuje (Q)$(a;2,A_1\ell+B_1)$.
   - Za $(\mathrm Q_{\mathrm{lin}})$ je $\#U(X)\ge X^c$ pro každé $c<1/(22/3+A_1)$ a všechna velká $X$.
   - S prahem $A_1\ell^e+B_1$ místo lineárního je $\#U(X)\ge\exp(c(\log X)^{1/e})$.
   - Podmínka (ii) i omezené $\Delta$ tu odpadají úplně.
4. **Důsledek 3 (bloková rodina).** T0041 Důsledek 7 a T0050 Tvrzení 2 platí s množinou `good` bez podmínky na $\Delta$:
   stabilní členy s $\mu(a)+\gamma(a)\ge2$ a (Q)$(a;2,\bar T)$. Nestabilní členy se počítají samy. Polynomiální podíl se tím
   převádí na aritmetiku ($\mu(a)\ge2$ právě když $\gcd(a,\prod_{m\le\ell}(3^m-1))=1$, T0039 Lemma 2b).
5. **Předregistrovaný test (`PREREG.md`, nové členy `fama`, $\ell=18,19$).**
   - P1, P3 a P4 platí.
   - **P2 neplatí:** 6 členů má certifikovaný pokles $D(a)=3$ (`COMPUTATIONALLY VERIFIED`: $C(a)$ z tabulky, $C(3a)$ výrazem
     přijatým striktním parserem).
   - P5 platí pro $\ell=18$ a neplatí pro $\ell=19$. Důvod je pokrytí: u 62,5 % členů $\ell=19$ tabulka nedovolí ani $j=1$.
     V předregistraci jsme to špatně odhadli.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: chceme ukázat, že „nestabilních“ čísel (taková, která se po vynásobení trojkou zlevní) je hodně, aspoň
mocnina $X^c$ mezi čísly do $X$. Dosavadní plán vyráběl z každého vhodného čísla $a$ jedno velké nestabilní číslo. Chtěl ale,
aby se samo $a$ vynásobením trojkou zlevnilo jen málo, a to dokázat neumíme. Všimli jsme si, že to vůbec není potřeba. Když se
$a$ zlevní, je samo nestabilní, takže ho započítáme přímo. Když se nezlevní, plán funguje. Navíc lze místo uměle sestrojených
čísel brát prvočísla, kterých je dost a u kterých odpadá i druhá technická podmínka. Ze tří podmínek tak zbývá jedna.

**Nové v repozitáři** (v přečtených zdrojích jsme tento argument nenašli; novost netvrdíme):
- dichotomie, která podmínku na $\Delta$ ruší;
- převod cesty k $X^c$ na jedinou hypotézu (Q) pro stabilní prvočíselné hlavy, s explicitním exponentem;
- data o $\Delta$ na nových členech;
- pozorování, že porušení (Q) z T0050 se hromadí u nestabilních hlav (oddíl Data).

## Lemma D a Věta 1

**Lemma D.** $\Delta(n)\ge1\iff n\in U$.

*Důkaz.* $n\in U$ znamená, že $C(3^jn)<C(n)+3j$ pro nějaké $j\ge1$. To je ekvivalentní s $C_*(n)<C(n)$, protože pro $j=0$ je
$C(3^0n)-0=C(n)$. Hodnoty jsou celočíselné. ∎

**Lemma E ((L1\*) dává nestabilitu).** Je-li $a\equiv2\pmod3$, $b=(a+1)/3$ a $C(a3^k+b)\ge3k+C(a)+3$, je $N=a3^k+b\in U$.

*Důkaz.* $3N=a(3^{k+1}+1)+1$, tedy $C(3N)\le C(a)+C(3^{k+1})+C(1)+C(1)=C(a)+3k+5\le C(N)+2<C(N)+3$. ∎

(Tento krok je obsažen v `l1star_count_sub`; zde ho píšeme pro libovolné $a$.)

**Důkaz Věty 1.**
- Nestabilní $a\in\mathcal A$ leží v $U$ podle Lemmatu D.
- Stabilní $a$: $\Delta(a)=0$, tedy $t_0=\Delta(a)+2=2$ a $2^{t_0+2\psi(t_0)+1}=T_0\le T_a$. Ověříme předpoklady Věty 6′ (T0047):
  - (i′) je (Q)$(a;2,T_a)$;
  - (ii): podle T0039 Věty 1 je $F(a,b)\ge C_*(a)+\min(s(b),1+\mu(a)+\gamma(a))\ge C_*(a)+3=C_*(a)+\Delta(a)+3$;
  - (iii) je předpoklad na $k_a$;
  - rozsah: $1\le b<3^\ell$, protože $a\le3^{\ell+1}-2$ (pro $a=3^{\ell+1}-1$ je $b=3^\ell$ a $s(b)=1$).

  Věta 6′ dává $C(N_a)\ge3k_a+C(a)+3$ a Lemma E dává $N_a\in U$.
- *Různost.* Pro $a\ne a'$ se stejným $\ell$ a $k=k(\ell)$ je $N_a-N_{a'}=(a-a')(3^k+\tfrac13)\ne0$. Nestabilní $a$ a čísla $N_{a'}$
  se mohou překrývat, proto jen $\ge\max(|\mathcal A_U|,|\mathcal A_S|)\ge|\mathcal A|/2$. ∎

*Poznámky.*
- Podmínka na $\Delta$ z T0041 Důsledku 7 sloužila jen k tomu, aby byl práh $T(t_0)$ konstantní. U stabilních členů je
  $t_0=2$ vždy, u nestabilních práh nepotřebujeme.
- V Lemmatu E nejde použít levnější $C_*(a)$ místo $C(a)$. Horní odhad pro $3N$ vede přes $a$ samo, ne přes $3^ja$. Proto
  musí Věta 6′ dávat $C(N)\ge3k+C(a)+3$ s plným $C(a)$, a odtud se bere rezerva $t_0=\Delta(a)+2$.

## Důsledek 2: prvočíselné hlavy

Pro prvočíslo $a$ je $\mu(a)=\infty$ (z $a\mid3t-1$ plyne $t\ge b$) a $\gamma(a)=\infty$ (nemá dělitele $1<d<a$). Podmínka
$\mu+\gamma\ge2$ tedy platí vždy a (ii) se redukuje na $s(b)\ge3$. To je T0037 Tvrzení 2(a) (pro prvočíselné $a$ je (A)
vyloučeno). Pro prvočíselné $a$ mluví (Q) jen o jediné hlavě $H=a$. Pro stabilní $a$ je navíc $C(a3^K)=C(a)+3K$, takže
(Q) zní celočíselně (T0047 Tvrzení 3 (c)) pro rozklady $xy$ s trojkově volnými částmi mimo $\{1,a\}$, v režimech délek z definice:
$$C(x)+C(y)\ge C(a3^K)+2\quad(a3^K-c=xy),\qquad C(x)+C(y)\ge C(a3^\beta)+3\quad(a3^\beta+L=xy).$$
Slovy: součin těsně pod nebo nad $a3^K$ nesmí být o víc než o jedničku (resp. dvě) levnější, než by odpovídalo $a3^K$.

*Důkaz Důsledku 2.*
- Položme $\bar T(\ell)=\max(A_1\ell+B_1,T_0)$ a $k(\ell)=5\ell+7+\lceil(4\ell+8)/3\rceil+\bar T(\ell)$.
  - Protože $\delta(a)\le s(a)\le2\ell+2$ (Horner), je $k(\ell)\ge5\ell+7+\lceil2(\delta(a)+2)/3\rceil+\bar T(\ell)$ pro každé $a\in\mathcal P_\ell$.
  - Protože (Q) je monotónní v $T$, plyne (Q)$(a;2,\bar T(\ell))$ z (Q)$(a;2,A_1\ell+B_1)$.
- Věta 1 pro množinu $\mathcal A_\ell\subseteq\mathcal P_\ell$ z hypotézy dává aspoň $|\mathcal P_\ell|/(2q(\ell))$ nestabilních čísel do
  $Y_\ell:=3^{\ell+2+k(\ell)}$ (je $N_a<3^{\ell+1+k}+3^\ell$).
- Počet hlav: podle věty o prvočíslech v aritmetických posloupnostech je počet prvočísel $\equiv2\pmod3$ v $[3^\ell,3^{\ell+1})$
  roven $(1+o(1))\,3^\ell/(\ell\ln3)$. Prvočísel se $s(b)\le2$ je $O(\ell^2)$, protože $b<3^\ell$ je pak $3^i$, $2\cdot3^i$ nebo $3^i+3^j$.
  Tedy $|\mathcal P_\ell|\ge3^\ell/(2\ell\ln3)$ pro velká $\ell$. Stačila by i slabší mez $3^\ell/\ell^{O(1)}$.
- Pro $Y_\ell\le X<Y_{\ell+1}$ je $\log_3X<\log_3Y_{\ell+1}=(22/3+A_1)\ell+O(1)$. Proto
  $\#U(X)\ge\#U(Y_\ell)\ge3^\ell/(4q(\ell)\ell\ln3)\ge X^{1/(22/3+A_1)}/(\log X)^{O(1)}$.
- S prahem $A_1\ell^e+B_1$ je $\log_3Y_\ell=\Theta(\ell^e)$ a vychází $\exp(c(\log X)^{1/e})$. ∎

*Číselná ilustrace (není tvrzení).* T0050 naměřil u prvočíselných hlav nejdelší porušení zhruba $4\delta(a)+O(1)\le8\ell+O(1)$.
Kdyby tento tvar platil s rezervou, bylo by $A_1\approx8$ a $c\approx1/15{,}3\approx0{,}065$. U blokové rodiny vycházelo
$c\lesssim10^{-8}$, ale hlavně kvůli hrubému odhadu $P+\ell+1\le A(\ell+r)$ s $A\ge T_0$ v Leanu.

*Nepodmíněně nic nového.* T0050 Tvrzení 1 dává pro prvočíselné $a$ (Q) s prahem $2^{\delta(a)+O(\log\delta(a))}$. S dichotomií tedy každé
stabilní prvočíslo $a\equiv2\pmod3$ se $s(b)\ge3$ dává nestabilní $N_{a,k}$ pro všechna $k\ge O(\ell)+2^{\delta(a)+O(\log\delta(a))}$. Pro
počet by to chtělo mnoho prvočísel s malým $\delta$, a takový výsledek nemáme. Tvar $\exp(c(\log\log X)^2)$ (R-0351) vychází
jinou cestou.

## Důsledek 3: bloková rodina

`l1star_count_sub` (Lean) s množinou `good`$'$ = {$l\ge4$, $\Delta(a)=0$, $\mu(a)+\gamma(a)\ge2$, (Q)$(a;2,\bar T)$} dává $|\mathtt{good}'|$
nestabilních čísel do $X_n$. Nestabilních členů je $|U_n|$ a leží pod $3^{\ell+1}\le X_n$. Odtud
$\#U(X_n)\ge\tfrac12|\{\text{členy s }\mu+\gamma\ge2\text{ nestabilní nebo s (Q)}\}|$.
- Polynomiální podíl tak stačí pro **aritmetickou** podmínku $\mu(a)\ge2$.
- Data: 22,3 % u nových členů `fama` ($\ell=18,19$); v blokové rodině 29–40 % pro lichá $n$ (T0039).
- Důkaz podílu by znamenal síto modulo prvočísla s malým řádem trojky až do $3^\ell$ (T0039 Tvrzení 4 (c)), takže prvočíselná
  cesta (Důsledek 2) je jednodušší.
- Dichotomii jsme v Leanu neformalizovali. Je to dvouřádkový argument nad `l1star_count_sub`.

## Data

**Předregistrovaný test** (`PREREG.md`, commit 573f31e v 08:03:35 UTC; skript `newmembers.py` napsán až potom; výstup
`newmembers.txt`, 5 s):

| | $\ell=18$ (32 768 členů) | $\ell=19$ (65 536 členů) |
|---|---|---|
| dostupná $j$ | $j\le1$: 20 480, $j\le2$: 12 288 | **žádné**: 40 960, $j\le1$: 24 576 |
| histogram $D$ | 0: 31 060, 1: 1601, 2: 103, **3: 4** | 0: 64 251, 1: 1205, 2: 78, **3: 2** |
| P1 podíl $D\ge1$ $\in[1,12]$ % | 5,21 % ✓ | 1,96 % ✓ |
| P2 $\max D\le2$ | **3 ✗** | **3 ✗** |
| P3 podíl $\mu\ge2$ $\in[21,25]$ % | 22,34 % ✓ | 22,34 % ✓ |
| P4 nestabilní: $\mu\ge2$ vs. $\mu<2$ | 7,72 % vs. 4,49 % ✓ | 2,92 % vs. 1,68 % ✓ |
| P5 „$\mu\ge2$ nebo $D\ge1$“ $\in[25,33]$ % | 25,82 % ✓ | **23,65 % ✗** |

- **P2 neplatí.** Pokles 3 certifikuje `drops3.py` (`drops3.txt`). Ve všech šesti případech je $j=1$ a $C(3a)=C(a)$: násobení trojkou je zadarmo.
  - $C(a)$ je přesná hodnota z tabulky EXP-0011, tedy dolní mez.
  - $C(3a)\le C(a)$ dokládá výraz rekonstruovaný z tabulky a přijatý striktním parserem (hodnota i počet jedniček).
  - Příklad: $a=393\,859\,055=3^{18}+3^{14}+3^{13}+3^{10}+3^7+3^3+11$ a $C(a)=C(3a)=62$.

  Maximum certifikovaného poklesu v rodině roste: 1 pro $\ell=10,12$, 2 pro $\ell=11$ a $13..17$ (T0039), 3 pro $\ell=18,19$. To odpovídá tomu, že
  jediná dokázaná mez je $\Delta\le r-1$. Podíl členů s $D\ge3$ je ale malý (0,012 %).
- **P5 pro $\ell=19$ neplatí kvůli pokrytí.** V předregistraci jsme napsali „pro $\ell=19$ jen $j\le1$“, ale u 62,5 % členů je
  $3a>4\cdot10^9$, takže nelze certifikovat nic. P1 tím také slábne. Je to chyba plánu, ne pozorování o rodině.
- **Průzkum (bez předpovědi):** prvočísla $a\equiv2\pmod3$ v $[3^{18},3^{18}+2\cdot10^7)$, celkem 504 914. Certifikovaně nestabilních
  je 18,47 % (histogram $D$: 0: 411 660, 1: 81 352, 2: 11 284, 3: 609, 4: 9). Větev „$a$ samo nestabilní“ v Lemmatu D je tedy
  u prvočíselných hlav $\equiv2\pmod3$ v datech velká (`OBSERVATION`).

**Dodatečné pozorování (po testu, nepředregistrované; data T0050 `explore_small.txt`, `side.txt`).** Prvočíselných hlav
$a<2187$ je 326, z nich 20 s $\Delta_{obs}\ge1$:
- ze 101 porušení (Q⁻) ve vedlejším režimu jich 61 leží u nestabilních hlav (13 z 20 nestabilních hlav, mezi nimi 107);
- 40 porušení leží u hlav s $\Delta_{obs}=0$ (24 z 306 hlav, nejmenší 59 a 89).

Podle Důsledku 2 se porušení u nestabilních hlav na cestu k $X^c$ nepočítají. Zbylá porušení ale ukazují, že (Q) ve
vedlejším režimu neplatí ani pro stabilní hlavy, takže práh $T$ v $(\mathrm Q_{\mathrm{lin}})$ je nutný (`OBSERVATION`).

## Jak reprodukovat

Tabulka EXP-0011 (`cost.bin`, 4 000 000 001 bajtů; viz `experiments/EXP-0011-*`), kořen repozitáře `<repo>`:
```
(time (python3 newmembers.py <cost.bin> fama 18; python3 newmembers.py <cost.bin> fama 19; \
       python3 newmembers.py <cost.bin> primes 387420489 20000000)) > newmembers.txt 2>&1   # 5 s
(time python3 drops3.py <cost.bin> <repo>) > drops3.txt 2>&1                                 # < 1 s
```
Dodatečné pozorování: krátký výpočet nad `research/atlas2/T0050-Q-long/explore_small.txt` a `side.txt`
(sloupec $\Delta_{obs}$, počty u hlav podle stavu) je v `side_status.py` → `side_status.txt`.

Prostředí: Linux x86-64, Python 3, numpy, jedno jádro, celkem pod 1 CPU-min.

## Co ověřeno a co ne

- Lemma D a Lemma E: elementární, plně zde.
- Věta 1: složení T0047 Věty 6′ a T0039 Věty 1.
  - Věta 6′ je papírový důkaz, relativní k T0041 Větě 4, T0047 Větě 1 a Větě W.
  - Věta 1 z T0039 je relativní ke kalkulu cest rukopisu (T0030 Lemma 4).
- Důsledek 2: navíc věta o prvočíslech v aritmetických posloupnostech (`LITERATURE`, klasická; zdroj jsme v tomto úkolu
  znovu nečetli).
- Lean: dichotomie ani Důsledek 2 formalizované nejsou. `l1star_count_sub` je jen pro blokovou rodinu.
- Data: jedna implementace skenu. Poklesy $D=3$ jsou certifikované výrazy a striktním parserem. Ostatní počty jsou konečná
  tvrzení z jedné tabulky, trendy jsou `OBSERVATION`.
- **Neověřeno:** (Q) samo; novost.

## Návrh dalšího kroku

1. **(Q) pro stabilní prvočíselné hlavy s lineárním prahem** je teď jediná hypotéza na cestě k $X^c$. Stojí za to zaměřit na
   ni test s rozumnou silou. T0050 měl sílu téměř nulovou, protože okna předpovědí ležela za hranou tabulky. Možnost: certifikované
   horní meze pro nejlevnější most ($c=1$, $x=2$) pro malé stabilní hlavy a $K$ do 40 přes Hornerova schémata s periodou (rozbor
   v T0050), porovnané s podlahou $C(a3^K)+2$.
2. **Podíl prvočíselných hlav místo všech.** $(\mathrm Q_{\mathrm{lin}})$ stačí pro podíl $1/q(\ell)$ hlav. Lze hledat podrodinu
   prvočísel, pro kterou (Q) jde dokázat? Například hlavy $a\equiv2\pmod3$ s $s(b)$ velkým nebo s určitým koncem v trojkové soustavě.
3. Lean: dichotomie nad `l1star_count_sub` (malé, ale uzavřelo by to formálně verzi pro blokovou rodinu).

## Oponentura

(Doplní se po oponentuře v novém kontextu.)
