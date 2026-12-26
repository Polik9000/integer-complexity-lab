# T0040 · Délka stabilizace a stabilní defekt: H-0008 neplatí

> **Stav po PR #33.** Otázku polynomiální meze později rozhodl R-0399. Exponenciální dolní mez platí bez prvočíselné hypotézy. Existence limity růstové báze zůstává otevřená. Níže zachováváme postup a závěry k datu úkolu.

Zadání `…/loop/tasks/T0040.md` (recenzent): zjistit, zda Věta W a Věta A s prahem $2^{\Lambda+O(\log\Lambda)}$ dávají
$K(n)\le2^{O(\delta_{st})}$ nebo $\mathrm{poly}(\delta_{st})$, a případně snížit odhad na lineární tvar H-0008 ($K\le2\delta_{st}-2$).

Značení: $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $\delta_{st}(n)=C_*(n)-3\log_3n$, $K(n)$ je první index minima,
$\Delta(n)=C(n)-C_*(n)$ a $s$ je trojkový ciferný součet. $F(a,b)$ je rekurence cest (rukopis, T0003) a $\gamma(a)$ okraj
z Lemmatu 4 v T0030.

## Verdikt

**Outcome A: lineární tvar H-0008 je vyvrácen. Konstrukce navíc ukazuje, že polynomiální mez nejspíš neplatí vůbec
(podmíněně, H-0014).**
1. *Krok 1.* Exponenciální mez $K(n)\le2^{\delta_{st}(n)+O(\log(\delta_{st}+2))}$ už je dokázaná: R-0358, T0031 Důsledek 3. Na otázku
   „$2^{O(\delta_{st})}$?“ je tedy odpověď ano, a to bez nové práce. Polynomiální mez metoda nedává. Pokud platí H-0014, polynomiální mez neplatí vůbec
   (bod 5).
2. **Věta 1 (posunutá konstrukce):** z jednoho čísla $a\equiv-1\pmod{3^h}$ s levným zápisem a bez levného rozkladu se vyrobí
   nestabilní $N$ s $K(N)\ge h$ a $\delta_{st}(N)<\delta(a)+2$.
3. **Důsledek 2 (H-0008 je `REFUTED`):** prvočíslo $a=482\cdot3^{14}-1=2305391057$ zapsané 64 jedničkami dává $N$ s $K(N)\ge14$ a
   $\delta_{st}(N)<7{,}13$. H-0008 by přitom vyžadovala $K(N)\le2\delta_{st}(N)-2<12{,}26$.
4. **Věta 3 (rodina $a_m$):** pro $a_m=1+4(3^m+1)\bigl(1+\tfrac{3^m-3}2(3^{2m-1}+1)\bigr)$ platí $a_m\equiv-1\pmod{3^{3m-1}}$
   a $\delta(a_m)<3{,}142+\lfloor\log_2(m-1)\rfloor+\mathrm{popcount}(m-1)-1$ ($m\ge5$). Pro $m=5,7,18,155,295$ je $a_m$ prvočíslo (dokázáno) a dává
   $K\ge3m-1$. Pro $m=295$ to je $K\ge884$ při $\delta_{st}<16{,}11$, tedy $K>54\,\delta_{st}$.
5. **Důsledek 4 (podmíněný):** je-li $a_m$ prvočíslo pro nekonečně mnoho $m$, pak $K(n)>3\cdot2^{(\delta_{st}(n)-5{,}15)/2}$ na
   posloupnosti $n$ s $\delta_{st}(n)\to\infty$. Žádná mez $K\le\mathrm{poly}(\delta_{st})$ by pak neplatila a exponenciální tvar R-0358 by byl správný až na konstantu
   v exponentu. Pro prvočísla s $m-1=2^t$ by se shodoval i základ 2.

## Proč by úspěch byl kvalitativně nový (stručně)

Číslo $n$ je nestabilní, když se vyplatí ho vynásobit trojkou: $3^jn$ se zapíše levněji než $n$ s $j$ trojkami navíc. $K(n)$ říká,
kolikrát nejvýš je potřeba násobit, a $\delta_{st}$ měří, jak „drahé“ číslo je. H-0008 tvrdila, že $K$ roste nejvýš lineárně
s $\delta_{st}$. Ukazujeme konkrétní (obrovská) čísla, kde je $K$ mnohem větší. Ta čísla vznikají z čísel končících dlouhou řadou
trojkových dvojek, která se dají zapsat levně.

## Věta 1 (`PROVEN` relativně k afinní rekurenci (Věta A) a Lemmatu 4 z T0030)

Potřeba je jen *kvalitativní* afinní rekurence: $C(a3^k+b)=3k+F(a,b)$ pro dost velká $k$. Lean ji má jako `column`
(`Atlas/Affine.lean`, bez `sorry`), Lemma 4 jako `Path.gap_lower`. Explicitní práh $\kappa$ z R-0308 se nepoužívá.

Nechť $a\ge2$, $h\ge1$, $a\equiv-1\pmod{3^h}$, $A:=(a+1)/3^h$, a nechť
$$\Delta(a)+2\ <\ \min\bigl(s(A),\,\gamma(a)\bigr).\tag{$*$}$$
Položme $N_k=a3^k+A$. Pak pro všechna dost velká $k$ platí $K(N_k)\ge h$ a $\delta_{st}(N_k)<\delta(a)+2$.

*Důkaz.*
- (i) $3^hN_k=a3^{k+h}+a+1=a(3^{k+h}+1)+1$, tedy $C(3^hN_k)\le C(a)+3(k+h)+1+1$ a $L_h(N_k)\le3k+C(a)+2$, pro každé $k\ge0$.
- (ii) Pro $0\le j<h$ je $3^jN_k=a3^{k+j}+x_j$ s $x_j=3^jA$ a $1\le x_j\le3^{h-1}A=(a+1)/3<a$. Podle afinní rekurence (Věta A,
  R-0308, s parametrem $\Lambda_j:=\delta(a)+C(x_j)\ge\delta(3^jN_k)$ nezávislým na $k$; $j$ je jen konečně mnoho) je pro
  $k+j\ge\kappa(\Lambda_j,a,x_j)$ hodnota
  $C(3^jN_k)=3(k+j)+F(a,x_j)$. Podle Lemmatu 4 z T0030 je $F(a,x_j)\ge C_*(a)+\min(s(x_j),\gamma(a))$, a $s(x_j)=s(A)$. Tedy
  $L_j(N_k)\ge3k+C_*(a)+\min(s(A),\gamma(a))$.
- (iii) Z ($*$): $L_h(N_k)\le3k+C_*(a)+\Delta(a)+2<3k+C_*(a)+\min(s(A),\gamma(a))\le L_j(N_k)$ pro všechna $j<h$. Minimum
  $\min_iL_i(N_k)$ se tedy nenabývá na žádném $j<h$, a $K(N_k)\ge h$; speciálně $N_k$ je nestabilní.
- (iv) $\delta_{st}(N_k)\le L_h(N_k)-3\log_3N_k\le C(a)+2-3\log_3a-3\log_3(1+A/(a3^k))<\delta(a)+2$. ∎

**Jak ověřit ($*$) bez znalosti $C_*(a)$.** Vždy $C_*(a)\ge3\log_3a$, takže $\Delta(a)\le U-3\log_3a$ pro každou horní mez $U\ge C(a)$.
Pro prvočíselné $a$ je $\gamma(a)=\infty$ (případ (ii) Lemmatu 4 je prázdný; rukopis klade $\min\emptyset=+\infty$, v Leanu platí
`Gap a H` prázdně). Pro $3\mid a$ je $\gamma(a)\le0$, takže ($*$) neplatí. Stačí tedy:

> $a$ prvočíslo, $U\ge C(a)$ (certifikát výrazem) a $s(A)\ge\lfloor U-3\log_3a\rfloor+3$. Pak $K(N_k)\ge h$ a $\delta_{st}(N_k)<U-3\log_3a+2$.

*Souvislost s daty.* Trojkoví vůdci $3^K n$ s největším $\nu_3$ v tabulce mají tvar $1+y$, kde $y$ končí dlouhou řadou dvojek:
885249, 27883521 a $3^8\cdot217697$ (`tsum.py` → `tsum.txt`; čísla z R-0321). Krok (i) je přesně tento tvar,
$3^hN=1+a(3^{k+h}+1)$. Mechanismus je zobecněním Prop. 4.3 rukopisu (T0003, Věta D), kde $a=3^\ell+3^hB_0-1$ platí za řadu dvojek
2 jedničky na číslici. Tím vychází $\delta_{st}\approx2h$ a jen lineární poměr $K\gtrsim\delta_{st}/2$.

## Důsledek 2: H-0008 je `REFUTED`

Štítek: `REFUTED`, relativně k R-0308 a T0030 Lemmatu 4, s výpočetními kroky `COMPUTATIONALLY VERIFIED`.

$a=2305391057=482\cdot3^{14}-1$:
- $a$ je prvočíslo: zkusmé dělení do $\sqrt a$ i Lemma P.
- $C(a)\le64$: výraz $1+4(3^5+1)(1+120(3^9+1))$, certifikát `certificates/atlas2/ATLAS2-T0040-482x3P14m1.json` přijatý
  `verify.py`, pozměněné kopie odmítnuty. Podle tabulky EXP-0011 je to i přesná hodnota.
- $3\log_3a=58{,}870$, takže $\delta(a)<5{,}130$ a $\Delta(a)\le5$.
- $A=482=122212_3$, $s(A)=10\ge5+3$, $3\nmid A$.

Podle Věty 1 má $N=a3^k+482$ (pro dost velké $k$) $K(N)\ge14$ a $\delta_{st}(N)<7{,}130$. H-0008 (a) by dala
$K(N)\le2\delta_{st}(N)-2<12{,}26$, spor. Forma (b) H-0008 je s (a) ekvivalentní (R-0320), takže padá také.

*Souhlas s dřívějšími výsledky.*
- R-0344 (H-0008 pro $\delta_{st}<4{,}61$, tam $K\le7$): odtud plyne $\delta_{st}(N)\ge4{,}61$, žádný spor.
- R-0321 (žádné porušení do $4\cdot10^9/3$): $N$ je astronomicky velké, protože $k$ musí překročit práh Věty A.
- R-0358 ($K\le2^{\delta_{st}+O(\log)}$): $14\ll2^{7{,}13}$.

V tabulce je to jediný případ tohoto typu, který H-0008 porušuje (`scan_prime.py`, rezerva $h-2\delta-2=1{,}74$).

## Věta 3: rodina $a_m$ (`PROVEN` algebra a meze; prvočíselnost `COMPUTATIONALLY VERIFIED` důkazem z Lemmatu P)

Pro $m\ge2$ položme $B_m=(3^m-3)/2$ a $a_m=1+4(3^m+1)\bigl(1+B_m(3^{2m-1}+1)\bigr)$. Pak:
- (a) $a_m+1=3^{3m-1}(2\cdot3^m-4)$, tedy $h=3m-1$, $A_m=2\cdot3^m-4$, $3\nmid A_m$ a $s(A_m)=2m$.
- (b) Pro $m\ge3$ je $C(a_m)\le12m+2+E(m-1)$, kde $E(n)=\lfloor\log_2n\rfloor+\mathrm{popcount}(n)-1$ pro $n\ge2$.
- (c) Pro $m\ge5$ je $\delta(a_m)<3{,}142+E(m-1)$.

*Důkaz.*
- (a) $1+B_m=(3^m-1)/2$, takže $4(3^m+1)(1+B_m)+2=2\cdot3^{2m}$. Dále
  $2\cdot3^{2m}+2(3^m+1)(3^m-3)3^{2m-1}=2\cdot3^{2m-1}\bigl(3+3^{2m}-2\cdot3^m-3\bigr)=3^{3m-1}(2\cdot3^m-4)$.
  Platí $2\cdot3^m-4\equiv2\pmod3$. Ciferně $2\cdot3^m-4=3^m+(3^m-4)$ a $3^m-4=22\dots212_3$ ($m$ číslic, součet $2m-1$), tedy $s(A_m)=2m$.
- (b) $u_n:=(3^n-1)/2$ má výraz s nejvýš $3(n-1)+E(n)$ jedničkami ($n\ge2$). Základ $u_2=4=(1+1)(1+1)$; zdvojení
  $u_{2n}=u_n(3^n+1)$ přidá $3n+1$; krok $u_{n+1}=3u_n+1$ přidá 4. Každý krok zvýší přebytek nad $3(n-1)$ o 1 a od $u_2$ je
  $\lfloor\log_2n\rfloor-1$ zdvojení a $\mathrm{popcount}(n)-1$ přičtení. Pak $B_m=3u_{m-1}$ a
  $C(a_m)\le1+4+(3m+1)+1+3+C(u_{m-1})+3(2m-1)+1\le12m+2+E(m-1)$.
- (c) $a_m>4\cdot3^m\cdot B_m3^{2m-1}=2\cdot3^{3m-1}(3^m-3)$, tedy $3\log_3a_m>12m-3+3\log_32+3\log_3(1-3^{1-m})$. Pro $m\ge5$ je
  poslední člen $\ge3\log_3(80/81)=-0{,}03393$, takže $3\log_3a_m>12m-1{,}1412$, a tedy $>12m-1{,}142$. (První verze uváděla 1,141;
  pro $m=5$ to z této odhadu neplyne, oprava po oponentuře, skutečná hodnota je $60-1{,}1298$.) ∎

Výraz pro $a_m$ generuje `family_am.py --expr m`. Certifikáty `ATLAS2-T0040-a{7,18,155,295}.json` (horní meze 89, 223, 1872, 3553)
přijal `verify.py`.

**Prvočísla v rodině.** Pro $2\le m\le1400$ je $a_m$ prvočíslo právě pro $m=5,7,18,155,295$ (`search_am.py` → `search_am.txt`
pro $2\le m\le600$, `search_am_range.py 601 1400` → `search_am_601_1400.txt`, 8 CPU-min). Ostatní $m$ vyřadil
Fermatův test se základem 2, a to je důkaz složenosti. Pro každé z těchto pěti $m$ je prvočíselnost dokázaná Lemmatem P.

| $m$ | $h=3m-1$ | $U$ | $\delta(a_m)<$ | $s(A_m)$ | závěr: $K(N)\ge$ | $\delta_{st}(N)<$ | $K/\delta_{st}>$ |
|---|---|---|---|---|---|---|---|
| 5 | 14 | 64 | 5,130 | 10 | 14 | 7,13 | 1,96 |
| 7 | 20 | 89 | 6,110 | 14 | 20 | 8,11 | 2,46 |
| 18 | 53 | 223 | 8,108 | 36 | 53 | 10,11 | 5,24 |
| 155 | 464 | 1872 | 13,108 | 310 | 464 | 15,11 | 30,7 |
| 295 | 884 | 3553 | 14,108 | 590 | 884 | 16,11 | 54,88 |

Mimo rozsah Věty 3 je ještě $a_1=17$. Meze v posledním sloupci počítáme z $h/(\delta(a_m)+2)$
před zaokrouhlením. Pro $m=295$ samotné $16{,}108$ nestačí. Dosazením do vzorce výše
$10^5a_{295}>199999\cdot3^{1179}$ a celočíselně $199999^{30000}>3^{18927}10^{150000}$.
Tedy $\delta(a_{295})\le3553-3\log_3a_{295}<16-1{,}8927=14{,}1073$,
takže $884/16{,}1073>54{,}88$. U ostatních řádků stačí meze ve čtvrtém sloupci.

Ve všech řádcích platí $s(A_m)\ge\lfloor\delta\rfloor+3$ a $a_m$ je prvočíslo. Podmínka ($*$) tedy platí a Věta 1 dává uvedené
závěry (`PROVEN` relativně k R-0308 a T0030 Lemmatu 4). Pro $m=5$ je to tentýž příklad jako v Důsledku 2.

**Lemma P (`PROVEN`, elementární).** Nechť $N+1=3^hA$, $3\nmid A$, $(3^h-1)^2>N$. Nechť $P,Q$ jsou celá čísla
s $\gcd(N,2QD)=1$, $D=P^2-4Q$. Označme $U_n$ koeficient u $x$ v $x^n$ v $\mathbb Z_N[x]/(x^2-Px+Q)$. Platí-li $U_{N+1}\equiv0$ a
$\gcd(U_{(N+1)/3},N)=1$, je $N$ prvočíslo.

*Důkaz.* Nechť $p\mid N$ je prvočíslo. Pak $p\nmid2QD$ a $x^2-Px+Q$ má nad $\mathbb F_{p^2}$ různé kořeny $\alpha\ne\beta$, oba nenulové.
Dosazení $x\mapsto\alpha,\beta$ dává $U_n=(\alpha^n-\beta^n)/(\alpha-\beta)$, tedy $p\mid U_n\iff\gamma^n=1$ pro $\gamma=\alpha/\beta$.
Řád $\omega$ prvku $\gamma$ dělí $N+1$, ale ne $(N+1)/3$, takže $3^h\mid\omega$. Leží-li $\alpha$ v $\mathbb F_p$, je $\omega\mid p-1$. Jinak
$\beta=\alpha^p$ a $\gamma^{p+1}=\alpha^{1-p^2}=1$. Vždy tedy $3^h\le p+1$. Kdyby $N$ bylo složené, mělo by prvočinitel
$p\le\sqrt N<3^h-1$, spor. ∎ Implementace: `lucas_prove.py`, parametry $(P,Q)=(1,3),(1,2),(1,2),(1,3),(1,2)$ pro
$m=5,7,18,155,295$.

## Důsledek 4 (podmíněný; `PROVEN` relativně k R-0308, T0030 Lemmatu 4 a předpokladu)

*Předpoklad:* $a_m$ je prvočíslo pro nekonečně mnoho $m$ (`CONJECTURE`, H-0014).

Pro každé takové $m\ge6$ platí $s(A_m)=2m\ge E(m-1)+6{,}15>\lfloor\delta(a_m)\rfloor+2$. Věta 1 proto dává $N_m$ s $K(N_m)\ge3m-1$ a
$\delta_{st}(N_m)<5{,}142+E(m-1)\le5{,}15+2\log_2(m-1)$. Odtud $K(N_m)>3\cdot2^{(\delta_{st}(N_m)-5{,}15)/2}$. Pro $m-1=2^t$ je $E=t$ a
$K(N_m)>3\cdot2^{\delta_{st}(N_m)-5{,}15}$. Podstatné je, že $m\to\infty$: $K(N_m)\to\infty$, a podle R-0358 i $\delta_{st}(N_m)\to\infty$.
Pro jediné $m$ by nerovnost platila pro všechna velká $k$, ale s omezeným $\delta_{st}$ a nic by z ní neplynulo (oprava po oponentuře).

Pak by tedy žádná mez $K\le\mathrm{poly}(\delta_{st})$ neplatila. Exponenciální horní mez R-0358 by byla správná až na konstantu
v exponentu, resp. přesně v základu 2, pokud je nekonečně mnoho prvočísel i s $m-1=2^t$.

*Heuristika* (není tvrzení): $a_m=(2x^4-4x^3-3)/3$ pro $x=3^m$. „Pravděpodobnost“ prvočíselnosti je řádu $1/\ln a_m\approx1/(4{,}4m)$
krát lokální faktor. Řada diverguje, takže se čeká nekonečně mnoho prvočísel (podobně jako u Mersennových čísel). Pět prvočísel
pro $2\le m\le1400$, z toho žádné v $601..1400$, je s takovou heuristikou slučitelné, ale nic nedokazuje.

## Proč krok 1 dál nevede, a co místo něj (rozbor)

Mez R-0358 vzniká v Lemmatu 2.2′: $\nu_3$ terminálního činitele $w=x+y$ se omezí ciferným součtem $y$, protože $y$ končí řadou
dvojek. Ciferný součet se omezí Větou W ($s\le2^{\delta+O(\log\delta)}$, ostré podle T0031 Důsledku 4). Věta 1 ukazuje, že tato ztráta
není artefakt metody. Čísla s dlouhou řadou dvojek a malým defektem, jako $3^{2^r}-1$ nebo $a_m$, se *dají* použít k velkému $K$,
pokud nemají levný rozklad ($\gamma$) a jejich „hlava“ $A$ má dost velký ciferný součet. Pro vyvrácení každé polynomiální meze tak
*stačí* (postačující podmínka, ne ekvivalence), aby mezi levnými čísly $\equiv-1\pmod{3^h}$ bylo pro neomezená $h$ dost čísel bez
levného rozkladu, například prvočísel. Věta A sama
kruh neprolomí, protože její případ $b=0$ používá právě Lemma 2.2′.

## Data a kontroly

- `scan_runs.py` → `scan_runs.txt`, `scan_gamma.py` → `scan_gamma.txt`: nejlevnější $a\equiv-1\pmod{3^h}$ v tabulce mají obvykle levný rozklad ($\gamma_C=0$).
- `scan_prime.py` → `scan_prime.txt`: všechny certifikovatelné případy ($a$ prvočíslo, $s(A)\ge\lfloor\delta\rfloor+3$) pro $h\ge6$ a
  $a\le4\cdot10^9$. Nejlepší poměr $K/\delta_{st}$ je u $h=14$, jediné porušení H-0008 je $a=2305391057$.
- `check_small.py` → `check_small.txt`, `trend.py`: test (i) a ustálení $L_h-3k\le C(a)+2$ jsou identity, ne pozorování. Pro malá $k$ (hluboko pod prahem Věty A) se $K(N_k)\ge h$ v tabulce ukazuje jen
  zřídka. `trend.py` ale ukazuje očekávaný vývoj: $L_h-3k$ se ustálí na $\le C(a)+2$, zatímco $L_j-3k$ pro $j<h$ s rostoucím $k$
  pomalu roste (např. $a=233$: od $k=7$ je $K\ge2$ vidět přímo). Konečné tabulky Větu 1 nedokazují ani nevyvracejí, protože se týká
  $k$ nad prahem. Podíl případů s $K\ge h$ roste s $k$, ale velká $k$ jsou v tabulce jen u malých $a$, takže z toho nic neplyne.
- `family_am.py` → `family_am.txt` ($m\le300$), `search_am.py` → `search_am.txt` ($m\le600$), `lucas_prove.py`.

## Co ověřeno a co ne

- Věta 1 a Důsledky 2, 4 stojí na Větě A (R-0308) a Lemmatu 4 (T0030). Obojí je v repozitáři `PROVEN`, kontrolováno oponenty AI
  (same model), ne člověkem. Práh $k$ je konečný, ale astronomický: $N$ neumíme vypsat číslicemi.
- Horní meze $C(a_m)$ jsou certifikáty přijaté `verify.py`. Prvočíselnost stojí na Lemmatu P a jedné implementaci (`lucas_prove.py`);
  pro $m=5,7$ ji potvrzuje i zkusmé dělení.
- Nekonečnost prvočísel v rodině (H-0014) je otevřená.

## Oponentura (independent-context AI check, same model)

Oponent U (`red-team/phase1.md` psaný před čtením README, `phase2.md`, skripty `myprime.py`, `f3.py`, `td.c`):
- Nezávisle odvodil Větu 1. Ověřil Důsledek 2: prvočíselnost $a$ vlastním zkusmým dělením a vlastním Lucasovým testem s jinými
  $(P,Q)$; certifikát; konzistenci s R-0344, R-0358, R-0321.
- Ověřil Větu 3: počet jedniček je přesně $12m+2+E(m-1)$ pro $m=3..300$ vlastním konstruktorem a striktním parserem.
- Ověřil Lemma P (klasický $N+1$ test Morrisona / Brillhart–Lehmer–Selfridge s $F=3^h$; vlastní důkaz, druhá implementace
  s jinými parametry pro všech pět $m$) a Fermatův sken $2\le m\le1400$.
- Verdikt: žádná matematická chyba, H-0008 `REFUTED` a Outcome A jsou oprávněné.

## Oprava po oponentuře

1. Věta 3(c): konstanta 1,141 → 1,142 (odhad pro $m=5$ dával jen $1{,}14113$).
2. Věta 3(b) platí pro $m\ge3$.
3. Důsledek 4: doplněno, že podstatná je posloupnost s $\delta_{st}\to\infty$.
4. Verdikt bod 1: nemožnost polynomiální meze je podmíněná H-0014. Odstavec „převádí se na otázku“ přepsán na postačující podmínku.
5. Závislost Věty 1 zpřesněna na kvalitativní afinní rekurenci (Lean `column`) a Lemma 4 (Lean `Path.gap_lower`).
6. Doplněny výstupy `scan_runs.txt`, `scan_gamma.txt` a soubor `hypotheses/H-0014-*.md`. Opraven komentář o deterministických
   bázích Millerova–Rabinova testu: mez je vzpomínka, `UNVERIFIED`, a pro závěry se nepoužívá.

**Návrh oponenta:** krátký Lean soubor (`column` + `gap_lower` + `Nat.Prime 2305391057` + výraz se 64 jedničkami +
$C(3^n+1)\le3n+1$) by udělal z vyvrácení H-0008 `FORMALLY VERIFIED`. Navrženo jako další krok.
